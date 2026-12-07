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
