"""Measure SIM-005 LTspice transient RAW waveforms at interpolated crossings."""
import bisect
import csv
import html
import re
import statistics as stats
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
A = "SIM-005A_Oscillator"
B = "SIM-005B_Oscillator_PWM"
REF = list(csv.DictReader((HERE / "nominal_reference.csv").open()))
COMMANDS = [float(row["vc_V"]) for row in REF] + [.249, .25, .251] + [2] * 4
TESTS = ["constant"] * 13 + ["near threshold"] * 3 + ["Vc dip", "fault", "enable", "disabled"]


def raw_steps(stem):
    payload = (HERE / (stem + ".raw")).read_bytes()
    encoding = "utf-16le" if payload[1] == 0 else "ascii"
    marker = "Binary:\n".encode(encoding)
    split = payload.index(marker)
    header = payload[:split].decode(encoding)
    names = re.findall(r"^\s*\d+\s+(\S+)\s+\S+\s*$", header.rsplit("Variables:", 1)[1], re.M)
    flags = re.search(r"^Flags: (.*)$", header, re.M)[1].split()
    assert "real" in flags and "FastAccess" not in flags
    fmt = "<d" + ("d" if "double" in flags else "f") * (len(names) - 1)
    rows = struct.iter_unpack(fmt, memoryview(payload)[split + len(marker):])
    previous = -1
    columns = [[] for _ in names]
    for row in rows:
        if row[0] < previous:
            yield dict(zip(names, columns))
            columns = [[] for _ in names]
        for column, sample in zip(columns, row):
            column.append(sample)
        previous = row[0]
    yield dict(zip(names, columns))


def edges(wave, signal, level=2.5):
    times = wave["time"]
    samples = wave[signal]
    rise, fall = [], []
    for i, (a, b) in enumerate(zip(samples, samples[1:])):
        if (a > level) != (b > level):
            cross = times[i] + (times[i + 1] - times[i]) * (level - a) / (b - a)
            (rise if b > a else fall).append(cross)
    return rise, fall


def between(values, start, stop):
    return values[bisect.bisect_left(values, start):bisect.bisect_left(values, stop)]


def write_csv(name, rows):
    with (HERE / name).open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def plot(name, title, pages):
    width, panel = 1140, 74
    height = 54 + sum(55 + panel * len(signals) for _, _, _, signals, _ in pages)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
           '<rect width="100%" height="100%" fill="#fff"/>',
           '<g font-family="Arial, sans-serif" fill="#182538">',
           f'<text x="24" y="30" font-size="21" font-weight="bold">{html.escape(title)}</text>']
    y = 55
    for label, wave, bounds, signals, marks in pages:
        start, stop = bounds
        ts = wave["time"]
        first = max(0, bisect.bisect_left(ts, start) - 1)
        last = min(len(ts), bisect.bisect_right(ts, stop) + 1)
        x = lambda t: 145 + (t - start) / (stop - start) * 967
        svg.append(f'<text x="24" y="{y}" font-size="15" font-weight="bold">{html.escape(label)}</text>')
        y += 12
        for shown, signal, top, color in signals:
            for tick in range(9):
                xx = 145 + tick * 967 / 8
                svg.append(f'<path d="M{xx:.1f} {y}v{panel - 14}" stroke="#e5eaf0"/>')
            svg.append(f'<path d="M145 {y + panel - 14}h967 M145 {y}h967" stroke="#bec9d5"/>')
            svg.append(f'<text x="24" y="{y+29}" font-size="13">{html.escape(shown)}</text>')
            svg.append(f'<text x="104" y="{y+10}" font-size="11">{top:g} V</text>')
            svg.append(f'<text x="104" y="{y+60}" font-size="11">0 V</text>')
            for tm in marks:
                if start < tm < stop:
                    svg.append(f'<path d="M{x(tm):.1f} {y}v{panel - 14}" stroke="#bf5964" stroke-dasharray="4 3"/>')
            values = wave[signal]
            points = " ".join(f"{max(145,min(1112,x(ts[i]))):.2f},{y + (panel - 14)*(1-values[i]/top):.2f}" for i in range(first, last))
            svg.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="1.5"/>')
            y += panel
        for tick in range(9):
            xx = 145 + tick * 967 / 8
            moment = (start + (stop - start) * tick / 8) * 1e6
            svg.append(f'<text x="{xx:.1f}" y="{y}" text-anchor="middle" font-size="11">{moment:.2f}</text>')
        svg.append(f'<text x="24" y="{y}" font-size="12">Time (us)</text>')
        y += 43
    svg.append("</g></svg>")
    (HERE / name).write_text("\n".join(svg))


def oscillator(wave, supply, max_step):
    start, end = 50e-6, 100e-6
    reset_rises, reset_falls = edges(wave, "V(reset)")
    falls = between(reset_falls, start, end)
    rises = between(reset_rises, start, end)
    period = (falls[8] - falls[0]) / 8
    reset = stats.mean(next(t for t in falls if t > r) - r for r in rises if r < falls[-1])
    level1 = between(edges(wave, "V(vramp)", .5)[0], start, end)[0]
    level2 = next(t for t in edges(wave, "V(vramp)", 2)[0] if t > level1)
    bounds = slice(bisect.bisect_left(wave["time"], start), None)
    ramp = wave["V(vramp)"][bounds]
    return dict(supply_V=supply, maxstep_ns=max_step, vset_V=stats.mean(wave["V(vset)"][bounds]),
                ramp_min_mV=min(ramp) * 1e3, ramp_max_V=max(ramp), slope_V_per_us=1.5e-6 / (level2 - level1),
                current_uA=stats.mean(wave["I(B_CHARGE)"][bounds]) * 1e6, frequency_kHz=1e-3 / period,
                period_us=period * 1e6, reset_ns=reset * 1e9)


def pwm(wave, index):
    command = COMMANDS[index]
    reset_rises, reset_falls = edges(wave, "V(reset)")
    starts = edges(wave, "V(start)")[0]
    highs, lows = edges(wave, "V(hi)")
    comparator = edges(wave, "V(raw_ok)" if command <= 2.32558 else "V(duty_ok)")[1]
    boundaries = between(reset_falls, 65e-6, 100e-6)
    periods, on, off, delay_start, delay_stop, counts = [], [], [], [], [], []
    ready_to_start, start_to_q, clear_margin = [], [], []
    clr_releases = edges(wave, "V(clr)")[0]
    for a, b in zip(reset_falls, reset_falls[1:]):
        assert len(between(starts, a, b)) == 1, (index, a)
        assert len(between(highs, a, b)) <= 1, (index, a)
    for a, b in zip(boundaries, boundaries[1:]):
        period = b - a
        h = between(highs, a, b)
        ss = between(starts, a, b)
        assert len(ss) == 1, (index, a, ss)
        assert len(h) <= 1, (index, a, h)
        ready_to_start.append(ss[0] - a)
        periods.append(period)
        counts.append(len(h))
        pulse = 0.0
        if h:
            lower = between(lows, h[0], b)
            assert len(lower) == 1, (index, a, lower)
            pulse = lower[0] - h[0]
            delay_start.append(h[0] - a)
            start_to_q.append(h[0] - ss[0])
            released = between(clr_releases, a - 1e-9, ss[0])
            assert released, (index, a, ss)
            clear_margin.append(ss[0] - released[-1])
            stops = between(comparator, h[0], lower[0] + 2e-9)
            if stops:
                delay_stop.append(lower[0] - stops[-1])
        on.append(pulse)
        off.append(period - pulse)
    assert periods and 190 <= 1e-3 / stats.mean(periods) <= 210
    assert all(100 * h / p <= 90 for h, p in zip(on, periods))
    for r in reset_rises:
        if r >= reset_falls[-1]:
            break
        f = next(f for f in reset_falls if f > r)
        bounds = slice(bisect.bisect_left(wave["time"], r + 1e-9), bisect.bisect_left(wave["time"], f))
        assert max(wave["V(hi)"][bounds]) < .01, (index, r)
        assert max(wave["V(clr)"][bounds]) < .01, (index, r)
    assert min(wave["V(hi)"]) >= -.01 and max(wave["V(hi)"]) <= 5.01
    startup = starts[0]
    assert not between(highs, 0, startup - 1e-9)
    measured_eligible = int(any(counts))
    if index < 13:
        nominal = REF[index]
        nominal_on, nominal_duty = float(nominal["hi_on_us"]), float(nominal["hi_duty_pct"])
        assert measured_eligible == int(nominal["nominal_eligible"])
    elif index in (13, 15):
        assert measured_eligible == int(index == 15)
        nominal_on = max(0, (command - .051446) / .520216 + .05 - .09) if index == 15 else 0
        nominal_duty = 100 * nominal_on / 4.975123
    else:
        nominal_on = nominal_duty = None
    passed = ""
    if 16 <= index <= 18:
        a = max(t for t in reset_falls if t < 55.9e-6)
        next_start = next(t for t in starts if t > 56.4e-6)
        rise_during_cycle = between(highs, a, next_start - 1e-9)
        interrupted = between(lows, 55.9e-6, 56.4e-6)
        later = between(highs, next_start - 1e-9, next_start + 3e-9)
        q_low = wave["V(q_pwm)"][bisect.bisect_left(wave["time"], 56.3e-6)] < .01
        assert len(rise_during_cycle) == 1 and rise_during_cycle[0] < 55.9e-6
        assert len(interrupted) == 1 and len(later) == 1 and q_low, (index, interrupted, later, q_low)
        passed = f"fall {interrupted[0]*1e6:.6f} us; next HI {later[0]*1e6:.6f} us"
    elif index == 19:
        assert not highs and max(wave["V(q_pwm)"]) < .01
        passed = "no HI or Q pulses throughout"
    duty = 100 * sum(on) / sum(periods)
    return dict(scenario=index, test=TESTS[index], vc_V=command, hi_eligible=measured_eligible,
                cycles=len(periods), starts_per_cycle=1, pulses_per_cycle=max(counts), skipped_cycles=counts.count(0),
                period_us=1e6 * stats.mean(periods), hi_on_us=1e6 * stats.mean(on),
                duty_pct=duty, min_off_us=1e6 * min(off),
                ready_to_start_ns=1e9 * stats.mean(ready_to_start),
                ready_to_hi_ns=1e9 * stats.mean(delay_start) if delay_start else "",
                start_to_hi_ns=1e9 * stats.mean(start_to_q) if start_to_q else "",
                min_clr_release_before_start_ns=1e9 * min(clear_margin) if clear_margin else "",
                comparator_to_hi_fall_ns=1e9 * stats.mean(delay_stop) if delay_stop else "",
                nominal_on_us=nominal_on, nominal_duty_pct=nominal_duty,
                on_error_ns=(1e6 * stats.mean(on) - nominal_on) * 1e3 if nominal_on is not None else "",
                duty_error_pp=duty - nominal_duty if nominal_duty is not None else "",
                transient_result=passed)


def main():
    ramp = ("VRAMP", "V(vramp)", 2.6, "#176ca4")
    reset = ("RESET", "V(reset)", 5, "#9b3d70")
    hi = ("HI", "V(hi)", 5, "#00876a")
    start = ("START", "V(start)", 5, "#6b59b3")
    logic = lambda name: (name.upper(), f"V({name})", 5, "#6b59b3")
    a_rows = []
    for index, wave in enumerate(raw_steps(A)):
        a_rows.append(oscillator(wave, (4.9, 5.0, 5.1)[index % 3], (2, 1)[index // 3]))
        if index == 1:
            plot(A + "_waveforms.svg", "SIM-005A | Behavioral oscillator", [
                 ("5.0 V / 2 ns | steady-state cycles", wave, (50e-6, 65e-6), [ramp, reset], []),
                 ("Reset crossing detail", wave, (54.5e-6, 55e-6), [ramp, logic("set_raw"), reset, logic("clear_raw")], [])])
    assert len(a_rows) == 6
    write_csv(A + "_measurements.csv", a_rows)
    b_rows, dynamic = [], []
    for index, wave in enumerate(raw_steps(B)):
        row = pwm(wave, index)
        b_rows.append(row)
        if index == 11:
            plot(B + "_waveforms.svg", "SIM-005B | Duty limit at Vc = 2.40 V", [
                 ("Steady-state pulses", wave, (64e-6, 76e-6),
                 [("Vc", "V(vc)", 2.6, "#af6b26"), ramp, reset, start, logic("raw_ok"), logic("duty_ok"), logic("eligible"), logic("clr"), hi], [])])
        if 16 <= index <= 18:
            signal = [("Vc", "V(vc)", 2.6, "#af6b26"), logic("fault_ok"), logic("enable")][index - 16]
            dynamic.append((TESTS[index] + " returns valid before the next START", wave, (54.5e-6, 61.5e-6),
                            [ramp, signal, start, logic("clr"), hi], [56e-6, 56.4e-6]))
    assert len(b_rows) == 20
    write_csv(B + "_measurements.csv", b_rows)
    plot(B + "_qualification.svg", "SIM-005B | Same-cycle restart tests", dynamic)
    print("A:", a_rows[1])
    for row in b_rows:
        print(row["scenario"], row["test"], row["vc_V"], round(row["hi_on_us"], 6),
              round(row["duty_pct"], 6), row["skipped_cycles"], row["transient_result"])


if __name__ == "__main__":
    main()