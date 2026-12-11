# SIM-002 nominal simulation evidence

Designer-supplied LTspice 26.0.1 log and screenshots, 12 December 2026 02:03:25 local time, generated SIM-002_Input_Filter.net. Normal solver, trap, 27 °C, elapsed 3.579 s; successful initial operating point. The actual source files and RAW have not yet been supplied. No new execution by assistant.

Steady-state window 4.9–5.0 ms; startup peak window 0–1 ms. Signed source average uses LTspice passive convention.

```text
vout_avg = 13.9572584692 V
vout_pp = 0.0118894577026 V
il_avg = 8.90131329873 A
il_min = 8.25442695618 A
il_max = 9.54759407043 A
il_pp = 1.29316711426 A
ic_rms = 0.373398933177 A
ivin_avg = -3.46181282926 A
ivin_pp = 0.012359380722 A
vout_start_peak = 20.2283477783 V
vfilter_avg = 35.9653818857 V
vfilter_pp = 0.240211486816 V
ilf_rms = 3.46181579856 A
icf_rms = 4.2353467914 A
idamp_rms = 0.159888510063 A
```

| Quantity | Analytical estimate | SIM-002 LTspice | Relative difference |
|---|---:|---:|---:|
| Source ripple (mA pp) | 12.3965 | 12.3594 | -0.299% |
| Local input ripple (mV pp) | 255.410 | 240.211 | -5.95% |
| Delivered source average (A) | 3.47222 | 3.46181 | -0.300% |
| Input capacitor RMS (A) | 4.24666 | 4.23535 | -0.266% |

Nominal source ripple passes the 50 mA requirement; local ripple passes the internal 300 mV allocation. Calculated resistive filter losses: LF 119.8417 mW, CF 178.3412 mW, RD 9.7144 mW, total 307.8973 mW. Startup LF visually exceeds 10 A; exact peak pending. Source file and convergence review pending; no full-range or hardware compliance claim.

## Saved source inspection and next run

The designer pushed SIM-002_Input_Filter.asc in commit d0475668f5715222bd87fec633c843e99de9a657. The saved source contains the intended filter, all component values and 18 measurement directives, including startup LF peak and FILT extrema. Static review completed; new startup results, generated NET and numerical convergence remain pending. Compare 20 ns and 10 ns maximum steps with unchanged circuit parameters and adjacent 100 µs windows as described in the report. No new simulation executed by the assistant.

## Approved scope decision

Nominal SIM-002 stage is complete based on the supplied log and inspected ASC. Extra startup measurements move to SIM-003; separate timestep refinement, adjacent-window comparison and generated NET review are deferred, not passed. See ../03_Operating_Corners/README.md. No additional run was performed.
