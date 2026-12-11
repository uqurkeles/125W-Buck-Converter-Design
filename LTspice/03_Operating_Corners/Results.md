# SIM-003 results

Designer-supplied LTspice 26.0.1 log, 12 December 2026 02:34:52 local time. All 12 steps, 18 measurement tables; elapsed 37.500 s, 27 °C, normal solver, trap. Values in Results.csv transcribed from supplied log; signed source current preserved. Filter resistive loss column calculated from RMS values. Steady-state window 4.9–5 ms; startup 0–1 ms. No independent run or NET review.

| Step | Vin (V) | Load (W) | Case | Vout avg (V) | Vout ripple (mV) | Source ripple (mA) | FILT ripple (mV) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 24 | 50 | 0 | 13.9764 | 8.131 | 5.072 | 99.417 |
| 2 | 28 | 50 | 0 | 13.9794 | 9.750 | 5.174 | 102.032 |
| 3 | 36 | 50 | 0 | 13.9833 | 11.933 | 4.949 | 100.113 |
| 4 | 24 | 125 | 0 | 13.9400 | 8.097 | 12.613 | 241.280 |
| 5 | 28 | 125 | 0 | 13.9475 | 9.722 | 12.879 | 246.582 |
| 6 | 36 | 125 | 0 | 13.9573 | 11.890 | 12.360 | 240.211 |
| 7 | 24 | 50 | 1 | 13.9767 | 11.245 | 7.407 | 111.958 |
| 8 | 28 | 50 | 1 | 13.9797 | 13.500 | 7.560 | 115.170 |
| 9 | 36 | 50 | 1 | 13.9836 | 16.527 | 7.237 | 113.041 |
| 10 | 24 | 125 | 1 | 13.9402 | 11.215 | 18.348 | 270.353 |
| 11 | 28 | 125 | 1 | 13.9476 | 13.466 | 18.768 | 276.737 |
| 12 | 36 | 125 | 1 | 13.9574 | 16.469 | 17.969 | 269.333 |

Maximum source ripple 18.768311 mA at step 11; all sampled steady-state screening criteria pass. Maximum LF positive startup peak 16.327263 A at step 10, maximum output startup peak 24.217094 V at step 9; unresolved risks. Saved source reviewed; Phase 1 handoff complete within approved scope.

## Saved source and phase handoff

The designer pushed the saved SIM-003 ASC in commit 2f09503e8a11da73bd10813d8aa23966626cbfec. Static inspection confirms the intended parameterization, topology and 18 measurements. The previously supplied log is the simulation evidence; no new execution or independent generated NET review. Phase 1 is complete within the agreed preliminary scope. Startup, full efficiency and physical verification remain open.
