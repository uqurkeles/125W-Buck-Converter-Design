"""Measure SIM-006 LTspice waveforms, with cycle-aligned transient windows."""
import argparse
from array import array
from bisect import bisect_left
import csv
import cmath
import html
import math
import mmap
from pathlib import Path
import re
import struct

ROOT = Path(__file__).resolve().parent
A = "SIM-006A_Type_III"
B = "SIM-006B_Closed_Loop"
RUNS = [[0,24,50,0,20],[0,24,125,0,20],[0,36,50,0,20],[0,36,125,0,20],[1,24,50,0,20],[1,24,125,0,20],[1,36,50,0,20],[1,36,125,0,20],[1,28,50,0,20],[1,28,125,0,20],[1,24,50,1,20],[1,24,125,1,20],[1,36,50,1,20],[1,36,125,1,20],[2,24,50,0,20],[2,24,125,0,20],[2,36,50,0,20],[2,36,125,0,20],[2,24,50,0,10],[2,24,125,0,10],[2,36,50,0,10],[2,36,125,0,10],[1,24,125,0,2],[2,24,50,0,2]]
BETA = 10 / 56


def read_raw(stem):
    with (ROOT / (stem + ".raw")).open("rb") as source, mmap.mmap(source.fileno(), 0, access=mmap.ACCESS_READ) as raw:
        encoding = "utf-16-le" if raw[1] == 0 else "ascii"
        marker = "Binary:\n".encode(encoding)
        offset = raw.find(marker)
        hdr = raw[:offset].decode(encoding)
        columns = re.findall(r"^\s*\d+\s+(\S+)\s+\S+\s*$", hdr.rsplit("Variables:", 1)[1], re.M)
        complex_data = "Flags: complex" in hdr
        if complex_data:
            fmt = struct.Struct("<" + "dd" * len(columns))
        else:
            fmt = struct.Struct("<d" + "f" * (len(columns) - 1))
        data = [array("d") for _ in range(len(columns))]
        last = -1
        for pos in range(offset + len(marker), len(raw), fmt.size):
            vals = fmt.unpack_from(raw, pos)
            if complex_data:
                yield dict(zip(columns, (complex(*vals[i:i + 2]) for i in range(0, len(vals), 2))))
                continue
            if vals[0] < last:
                yield dict(zip(columns, data))
                data = [array("d") for _ in columns]
            last = vals[0]
            for dst, val in zip(data, vals):
                dst.append(val)
        if not complex_data:
            yield dict(zip(columns, data))


def csv_out(name, rows):
    with (ROOT / name).open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def graph(filename, title, panels):
    width, height = 1100, 65 + sum(p[4] + 64 for p in panels)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
           '<rect width="100%" height="100%" fill="white"/><g font-family="Arial,sans-serif" fill="#203347">',
           f'<text x="25" y="31" font-size="22" font-weight="bold">{html.escape(title)}</text>']
    y = 58
    for label, unit, (x0, x1), curves, ph, lines in panels:
        finite = [v for _, ys, _ in curves for v in ys] + lines
        lo, hi = min(finite), max(finite)
        dy = max(hi-lo, 1e-6) * .06
        lo, hi = lo-dy, hi+dy
        xx = lambda x: 112 + 958*(x-x0)/(x1-x0)
        yy = lambda v: y + ph*(hi-v)/(hi-lo)
        svg.append(f'<text x="25" y="{y-9}" font-size="14" font-weight="bold">{html.escape(label)}</text>')
        for i in range(6):
            vx, vy = x0+(x1-x0)*i/5, lo+(hi-lo)*i/5
            px, py = xx(vx), yy(vy)
            svg.extend([f'<path d="M{px:.2f} {y}v{ph} M112 {py:.2f}h958" fill="none" stroke="#e0e8ef"/>',
                        f'<text x="103" y="{py+4:.2f}" text-anchor="end" font-size="11">{vy:.4g}</text>',
                        f'<text x="{px:.2f}" y="{y+ph+17}" text-anchor="middle" font-size="11">{vx:.4g}</text>'])
        for lim in lines:
            svg.append(f'<path d="M112 {yy(lim):.2f}h958" fill="none" stroke="#ad5260" stroke-dasharray="5 4"/>')
        for xs, vals, color in curves:
            points = " ".join(f"{xx(x):.2f},{yy(v):.2f}" for x,v in zip(xs,vals))
            svg.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="1.35"/>')
        svg.append(f'<text x="25" y="{y+ph+17}" font-size="11">{html.escape(unit)}</text>')
        y += ph + 64
    svg.append("</g></svg>")
    (ROOT / filename).write_text("\n".join(svg), encoding="utf-8")


def ac():
    f, g = [], []
    for pt in read_raw(A):
        f.append(pt["frequency"].real)
        g.append(-pt["V(vc)"] / (BETA * pt["V(out)"]))
    lf = [math.log10(x) for x in f]
    mag = [20 * math.log10(abs(z)) for z in g]
    phase = [math.degrees(cmath.phase(z)) for z in g]
    for i in range(1,len(phase)):
        phase[i] += 360 * round((phase[i-1]-phase[i])/360)

    def interp(x, ys):
        j = max(1, min(len(lf)-1, bisect_left(lf, x)))
        return ys[j-1] + (ys[j]-ys[j-1]) * (x-lf[j-1])/(lf[j]-lf[j-1])

    rows = []
    with (ROOT / "type_iii_ac_reference.csv").open() as file:
        for ref in csv.DictReader(file):
            hz = float(ref["frequency_Hz"])
            gain, phi = interp(math.log10(hz),mag), interp(math.log10(hz),phase)
            mref, pref = float(ref["positive_normalized_gain_dB"]), float(ref["phase_deg"])
            rows.append(dict(frequency_Hz=hz, measured_dB=gain, reference_dB=mref,
                             gain_error_dB=gain-mref, measured_deg=phi, reference_deg=pref,
                             phase_error_deg=phi-pref, vout_to_vc_dB=gain+20*math.log10(BETA),
                             screen="PASS" if abs(gain-mref)<=.1 and abs(phi-pref)<=1 else "FAIL"))
    csv_out(A+"_measurements.csv",rows)
    refs = [math.log10(r["frequency_Hz"]) for r in rows]
    xbounds = (lf[0],max(lf[-1],refs[-1]))
    graph(A+"_bode.svg","SIM-006A | Normalized compensator gain",[
        ("Magnitude (dB): LTspice blue, CSV green","log10(Hz)",xbounds,[(lf,mag,"#1d69a2"),(refs,[r["reference_dB"] for r in rows],"#278758")],175,[]),
        ("Unwrapped phase (deg): LTspice blue, CSV green","log10(Hz)",xbounds,[(lf,phase,"#1d69a2"),(refs,[r["reference_deg"] for r in rows],"#278758")],175,[])])
    print("AC", len(rows),"max error dB/deg", max(abs(r["gain_error_dB"]) for r in rows),max(abs(r["phase_error_deg"]) for r in rows),rows[6])


def edges(t, s, level):
    rising, falling = [], []
    for j, (a,b) in enumerate(zip(s,s[1:])):
        if (a > level) != (b > level):
            tt = t[j] + (t[j+1]-t[j])*(level-a)/(b-a)
            (rising if b>a else falling).append(tt)
    return rising, falling


def extrema(wave, name, i, j):
    part = wave[name][i:j]
    return min(part),max(part)


def average(sig, t, i, j):
    return math.fsum((t[k+1]-t[k])*(sig[k]+sig[k+1])/2 for k in range(i,j-1))/(t[j-1]-t[i])


def power_stage_reference():
    ref = ROOT.parent / "04_Nonideal_Power_Stage" / "SIM-004_Verified_Measurements.csv"
    with ref.open(encoding="utf-8-sig") as source:
        return {
            (int(r["vin_V"]), int(r["nominal_load_W"]), int(r["case_id"])):
            {k: float(v) for k, v in r.items()}
            for r in csv.DictReader(source)
        }


def duty_cycles(bounds, starts, stops):
    pulse = list(zip(starts,stops))
    widths = []
    for a,b in zip(bounds,bounds[1:]):
        k = max(0,bisect_left(starts,a)-1)
        total = 0
        while k<len(pulse) and pulse[k][0]<b:
            left,right = pulse[k]
            total += max(0,min(b,right)-max(a,left))
            k += 1
        widths.append(total/(b-a))
    return widths


def portion(t, signal, i, j, pred):
    return math.fsum(t[k+1]-t[k] for k in range(i,j-1) if pred(signal[k]))


def reduce_trace(wave, name, low, high, scale=1):
    t=wave["time"]
    v=wave[name]
    i,j=bisect_left(t,low),bisect_left(t,high)
    xs,ys=[],[]
    step=max(1,(j-i)//760)
    for k in range(i,j,step):
        l=min(j,k+step)
        samples = v[k:l]
        ids = sorted({samples.index(min(samples)),samples.index(max(samples))})
        for ix in ids:
            xs.append(t[k+ix]*1000)
            ys.append(v[k+ix]*scale)
    return xs,ys


def transient(run, wave, refs):
    mode, vin, load, case, dt = RUNS[run]
    t=wave["time"]
    vo=wave["V(out)"]
    il=wave["I(L1)"]
    source=wave["I(VIN)"]
    state=wave["V(ea_state)"]
    reset=edges(t,wave["V(reset)"],2.5)[1]
    # The power switch threshold is 0.5 V. Measure logic duty at 2.5 V and delivered switch duty at 0.5 V.
    start,stop=edges(t,wave["V(hi)"],2.5)
    gate_start,gate_stop=edges(t,wave["V(hi)"],.5)
    assert t[-1] >= .0049999 and len(reset)>81, (run,t[-1],len(reset))
    bounds=reset[-41:]
    prior=reset[-81:-40]
    duty=duty_cycles(bounds,start,stop)
    gate=duty_cycles(bounds,gate_start,gate_stop)
    i,j=(bisect_left(t,tm) for tm in (bounds[0],bounds[-1]))
    ii,jj=(bisect_left(t,tm) for tm in (prior[0],prior[-1]))
    dur=t[j-1]-t[i]
    out_avg=average(vo,t,i,j)
    out_pp=max(vo[i:j])-min(vo[i:j])
    source_pp=max(source[i:j])-min(source[i:j])
    start_i=bisect_left(t, .001)
    step_i=bisect_left(t,.003)
    final_load=(175-load) if mode==2 else load
    p_out=math.fsum((t[k+1]-t[k])*(vo[k]**2+vo[k+1]**2)/2 for k in range(i,j-1))*final_load/(14**2*dur)
    ss_pass = 13.58<=out_avg<=14.42 and out_pp<=.1 and source_pp<=.05
    il_lo,il_hi=extrema(wave,"I(L1)",i,j)
    vcmin,vcmax=extrema(wave,"V(vc)",i,j)
    localmin,localmax=extrema(wave,"V(filt)",i,j)
    prior_pp=max(vo[ii:jj])-min(vo[ii:jj])
    duty_expected=expected_duty(vin,load)
    row=dict(run=run, stage=("B1","B2","B3")[mode], vin_V=vin, initial_load_W=load, final_load_W=final_load,
             case_id=case, max_step_ns=dt, window_start_ms=bounds[0]*1000, window_end_ms=bounds[-1]*1000,
             frequency_kHz=.04/(bounds[-1]-bounds[0]), duty_pct=100*sum(duty)/40,
             switch_duty_pct=100*sum(gate)/40, Vout_avg_V=out_avg,Vout_pp_mV=out_pp*1000,
             R03="PASS" if 13.58<=out_avg<=14.42 else "FAIL", R06="PASS" if out_pp<=.1 else "FAIL",
             R07="PASS" if source_pp<=.05 else "FAIL", Isource_pp_mA=source_pp*1000,IL_min_A=il_lo,IL_max_A=il_hi,
             Vc_min_V=vcmin,Vc_max_V=vcmax,Filt_min_V=localmin,Filt_max_V=localmax,
             Pin_W=-vin*average(source,t,i,j),Pout_W=p_out,
             prev_Vout_avg_V=average(vo,t,ii,jj),prev_Vout_pp_mV=prior_pp*1000,
             prev_Isource_pp_mA=(max(source[ii:jj])-min(source[ii:jj]))*1000,
             avg_window_shift_mV=(out_avg-average(vo,t,ii,jj))*1000,
             skipped_last40=sum(d<.001 for d in duty), clipped_last40=sum(d>=.868 for d in duty),
             first_1ms_Vout_min_V=min(vo[1:start_i]),first_1ms_Vout_max_V=max(vo[1:start_i]),
             first_1ms_IL_peak_A=max(il[:start_i]),EA_state_min_V=min(state),EA_state_max_V=max(state),
             EA_saturated_first_1ms_us=portion(t,state,0,start_i,lambda s:s<0 or s>5)*1e6,
             EA_saturated_final_window_us=portion(t,state,i,j,lambda s:s<0 or s>5)*1e6,
             Vm_equiv_expected_duty_pct=100*duty_expected if mode==0 else "", steady_screen="PASS" if ss_pass else "FAIL")
    ref=refs.get((vin,load,0),{})
    checks=[("vout_avg","Vout_avg_V",1),("vout_pp","Vout_pp_mV",1000),("isource_pp","Isource_pp_mA",1000),
            ("il_min","IL_min_A",1),("il_max","IL_max_A",1),("pin_avg","Pin_W",1),("pout_avg","Pout_W",1)]
    for key,column,scale in checks:
        row["ref_"+column]=ref[key]*scale if mode==0 and key in ref else ""
        row["delta_"+column]=row[column]-ref[key]*scale if mode==0 and key in ref else ""
    if mode!=2:
        return row,None
    limitlo,limithi=11.2,16.8
    rsp=vo[step_i:]
    details=dict(run=run, vin_V=vin, from_W=load, to_W=final_load, max_step_ns=dt,
                 Vout_min_V=min(rsp),Vout_max_V=max(rsp), R05="PASS" if min(rsp)>=limitlo and max(rsp)<=limithi else "FAIL",
                 IL_peak_A=max(il[step_i:]), Filt_min_V=min(wave["V(filt)"][step_i:]),Filt_max_V=max(wave["V(filt)"][step_i:]),
                 Vc_min_V=min(wave["V(vc)"][step_i:]),Vc_max_V=max(wave["V(vc)"][step_i:]),
                 EA_state_min_V=min(state[step_i:]),EA_state_max_V=max(state[step_i:]),
                 EA_saturated_us=portion(t,state,step_i,len(t),lambda s:s<0 or s>5)*1e6)
    for label,lo,hi in [("R05",limitlo,limithi),("R03",13.58,14.42)]:
        last=next((k for k in range(len(t)-1,step_i-1,-1) if not lo<=vo[k]<=hi),None)
        details[label+"_sustained_return_us"]=0 if last is None else ((t[last+1]-.003)*1e6 if last+1<len(t) else "not returned")
    pre_end=bisect_left(reset,.003)-1
    pre_i,pre_j=(bisect_left(t,z) for z in [reset[pre_end-40],reset[pre_end]])
    details.update(pre_Vout_avg_V=average(vo,t,pre_i,pre_j),pre_Vout_pp_mV=(max(vo[pre_i:pre_j])-min(vo[pre_i:pre_j]))*1000)
    ref_values={(24,50):(12.624,14.230,99.0),(24,125):(13.693,15.500,96.3),
                (36,50):(12.887,14.134,79.0),(36,125):(13.838,15.196,78.3)}
    ref_min,ref_max,ref_return=ref_values[(vin,load)]
    details.update(CALC094_min_V=ref_min,CALC094_max_V=ref_max,CALC094_R03_return_us=ref_return)
    step_duty=duty_cycles([z for z in reset if z>=.003],start,stop)
    details.update(skipped_cycles=sum(d<.001 for d in step_duty),clipped_cycles=sum(d>=.868 for d in step_duty),
                   final_Vout_pp_mV=out_pp*1000,adjacent_Vout_pp_mV=prior_pp*1000,
                   final_vs_previous_avg_mV=row["avg_window_shift_mV"],final_steady_screen=row["steady_screen"])
    return row,details


def expected_duty(vin, power):
    i=power/14
    aa=.021397*i
    bb=vin+.45+.01*i
    cc=14+.45+.037*i
    return 2*cc/(bb+math.sqrt(bb*bb-4*aa*cc))


def sw(first):
    name=B
    log=(ROOT/(name+".log")).read_text(encoding="utf-8-sig",errors="replace")
    runs=[int(k) for k in re.findall(r"(?im)^\.step run=(\d+)",log)]
    assert "Total elapsed time" in log and runs
    refs=power_stage_reference()
    rows, steps, panels, zoom, startup = [],[],[],[],[]
    for run,wave in zip(runs,read_raw(name),strict=True):
        row,detail=transient(run,wave,refs)
        rows.append(row)
        if detail:
            steps.append(detail)
        if run in (0,5,11,22):
            for signal,label,color in [("V(out)","OUT (V)","#1d69a2"),("V(hi)","HI (V)","#24836b"),("I(L1)","IL (A)","#a7583d")]:
                x,y=reduce_trace(wave,signal,.00496,.00499)
                zoom.append((f"Run {run}: {label}","ms",(4.96,4.99),[(x,y,color)],95,[]))
        if run == 5:
            for signal,label,color,limits in [("V(out)","OUT (V)","#1d69a2",[13.58,14.42]),
                                             ("V(vc)","VC (V)","#24836b",[0,5]),
                                             ("V(ea_state)","EA unconstrained internal state (V)","#a7583d",[0,5])]:
                x,y=reduce_trace(wave,signal,1e-9,.001)
                startup.append((label,"ms",(1e-6,1),[(x,y,color)],115,limits))
        if run in (14,15,16,17):
            for signal,label,color,limits in [("V(out)","OUT (V)","#1d69a2",[11.2,16.8]),("I(L1)","IL (A)","#a7583d",[]),
                                             ("V(vc)","VC (V)","#24836b",[]),("V(filt)","FILT (V)","#784dac",[])]:
                x,y=reduce_trace(wave,signal,.0029,.0042)
                panels.append((f"{detail['vin_V']} V, {detail['from_W']} to {detail['to_W']} W: {label}","ms",(2.9,4.2),[(x,y,color)],100,limits))
        print(run,row["stage"],row["steady_screen"],round(row["Vout_avg_V"],6),
              round(row["Vout_pp_mV"],3),round(row["Isource_pp_mA"],3),round(row["duty_pct"],5),
              ("",detail)[detail is not None])
    print("Transients completed",len(rows))
    csv_out(name+("_open_loop.csv" if first else "_measurements.csv"),rows)
    if not first:
        csv_out(name+"_load_steps.csv",steps)
        graph(name+"_steady.svg","SIM-006B | Steady-state switching",zoom)
        graph(name+"_load_steps.svg","SIM-006B | Resistive load transitions",panels)
        graph(name+"_initialization.svg","SIM-006B | 24 V / 125 W numerical initialization",startup)


def averaged():
    prior = [(6.334,75.17,6.130,74.61),(5.815,89.12,5.595,89.16),
             (8.232,67.69,7.941,66.65),(7.962,76.08,7.666,75.45)]
    freqs = [10**(k/4000*5) for k in range(4001)]
    rows = []
    for run, (mode, vin, load, case, dt) in enumerate(RUNS[:4]):
        d, current, rload = expected_duty(vin,load),load/14,196/load
        local_vin = vin-.021397*d*current
        e = local_vin+.45+.01*current
        mag,phase = [],[]
        for f in freqs:
            s = 2j*math.pi*f
            zi = 1/(1/10000+1/(133+1/(s*12e-9)))
            zf_ea = 1/(1/(3010+1/(s*39e-9))+s*680e-12)
            gain = zf_ea/(22+zi)
            a = 1e5/(1+s/(2*math.pi*100))
            gact = gain/(1+(1+gain)/a)*a/(1+a)
            xp = rload*(1+s*.02321*68e-6)/(1+s*68e-6*(rload+.02321))
            z = .037-.01*d+s*33e-6+xp
            zf = 1/(1/(.021397+s*10e-6)+1/(.0099423+1/(s*68e-6))+1/(.38+1/(s*272e-6)))
            plant = xp*(e-d*current*zf)/(z+d*d*zf)
            loop = gact*BETA*.386378*plant*cmath.exp(-s*2.5e-6)
            angle = math.degrees(cmath.phase(loop))
            phase.append(angle if not phase else angle+360*round((phase[-1]-angle)/360))
            mag.append(20*math.log10(abs(loop)))
        crossings = [i for i in range(1,len(mag)) if mag[i-1]*mag[i]<=0]
        oldfc,oldpm,ref_fc,ref_pm=prior[run]
        for i in crossings:
            fraction = -mag[i-1]/(mag[i]-mag[i-1])
            fc=freqs[i-1]*(freqs[i]/freqs[i-1])**fraction/1000
            pm=180+phase[i-1]+(phase[i]-phase[i-1])*fraction
            rows.append(dict(vin_V=vin,load_W=load,crossover_kHz=fc,phase_margin_deg=pm,
                             CALC092_kHz=oldfc,CALC092_deg=oldpm,CALC105_kHz=ref_fc,CALC105_deg=ref_pm))
    csv_out(B+"_averaged_loop.csv",rows)
    print("Averaged diagnostic", rows)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("stage",choices=["ac","first","full","averaged"])
    args=parser.parse_args()
    if args.stage=="ac":
        ac()
    elif args.stage=="averaged":
        averaged()
    else:
        sw(args.stage=="first")