# SIM-001 reference execution results

LTspice 26.0.1 for Windows, designer-supplied run on 2026-12-07 17:09:54 local time. Reference netlist unchanged. Normal solver, trap integration, 27 °C, successful operating point, elapsed 3.594 s. Measurement window 4.9–5.0 ms.

| Quantity | Analytical reference | LTspice result | Relative difference (%) |
|---|---:|---:|---:|
| Average output voltage (V) | 14.000000 | 13.991078 | -0.0637 |
| Average inductor current (A) | 8.928571 | 8.922882 | -0.0637 |
| Minimum inductor current (A) | 8.280423 | 8.274734 | -0.0687 |
| Maximum inductor current (A) | 9.576720 | 9.571037 | -0.0593 |
| Inductor current ripple (A pp) | 1.296296 | 1.296303 | 0.0005 |
| Capacitive output ripple (mV pp) | 11.914488 | 11.919022 | 0.0381 |
| Output capacitor RMS current (A) | 0.374209 | 0.374301 | 0.0247 |
| Average unfiltered input current (A) | 3.472222 | 3.470014 | -0.0636 |
| Unfiltered input current ripple (A pp) | 9.576720 | 9.570957 | -0.0602 |

RAW cross-check: 256161 points, 13 variables. Average Vout 13.9910754 V and 13.9910782 V in adjacent 100 µs windows; average IL 8.92288175 A and 8.92288208 A. Original raw/log remain local. The reference run is verified; editable schematic pending. Input filter not included.

## Schematic-generated netlist run, 2026-12-08

LTspice 26.0.1, 15:37:20 local time, elapsed 3.783 s. Supplied generated netlist and log reviewed. Numerical equivalence verified. Exact log values:

```text
vout_avg=13.9910745611 V
vout_pp=0.0119190216064 V
il_avg=8.92287969194 A
il_min=8.27473258972 A
il_max=9.57103347778 A
il_pp=1.29630088806 A
ic_rms=0.374300719756 A
ivin_avg=-3.47001250171 A
ivin_pp=9.57095428677 A
vout_start_peak=20.8176517487 V
```

Steady-state window 4.9–5 ms; startup peak window 0–1 ms. CALC-054 predicts 20.843513 V at 152.634 µs. Supplied ASC is stale (V1/V2, missing values and directives); do not mark reproducible schematic complete until current ASC saved and reviewed. No new RAW extraction performed.

## Updated saved schematic (8 December 2026)

The updated SIM-001_Ideal_Buck.asc is archived unchanged. Static inspection confirms the expected values, topology, node labels, PWM, model definitions, transient settings and ten measurements, resolving the earlier stale ASC issue. Prior NET/LOG numerical comparison remains the simulation evidence; the updated ASC was not rerun by the assistant. SIM-001 nominal reference is complete. Keep it unchanged when creating SIM-002.
