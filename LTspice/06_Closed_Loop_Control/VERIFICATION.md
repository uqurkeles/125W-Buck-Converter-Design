# SIM-006 verification

LTspice 26.2.1. The two schematics use standard LTspice symbols and have no external model dependency. Both passed the schematic layout checker.

## Files

| Test | Editable schematic | LTspice evidence | Postprocessed results |
|---|---|---|---|
| A | [Type III ASC](SIM-006A_Type_III.asc) | [NET](SIM-006A_Type_III.net), [LOG](SIM-006A_Type_III.log) | [AC comparison CSV](SIM-006A_Type_III_measurements.csv), [Bode plot](SIM-006A_Type_III_bode.svg) |
| B | [Integrated ASC](SIM-006B_Closed_Loop.asc) | [NET](SIM-006B_Closed_Loop.net), [LOG](SIM-006B_Closed_Loop.log) | [B1 comparison](SIM-006B_Closed_Loop_open_loop.csv), [steady-state CSV](SIM-006B_Closed_Loop_measurements.csv), [load-step CSV](SIM-006B_Closed_Loop_load_steps.csv), [steady plots](SIM-006B_Closed_Loop_steady.svg), [load-step plots](SIM-006B_Closed_Loop_load_steps.svg), [initialization plot](SIM-006B_Closed_Loop_initialization.svg) |
| Averaged diagnostic | | | [Comparison with CALC-092/105](SIM-006B_Closed_Loop_averaged_loop.csv) |

## Results

A passed all 13 reference frequencies. Maximum differences were 0.000150 dB and 0.000449°. At 8 kHz LTspice measured 5.292429 dB and +59.840449°, or −9.671331 dB from VOUT_TEST to the positive-signed VC response.

B completed 24 conditions with zero solver errors. The four B1 open-loop runs tracked SIM-004. Average VOUT increased by 3.61–5.70 mV. The largest absolute differences were 0.014 mVpp output ripple, 0.012 mApp source ripple, 0.090 W input power and 0.084 W load power. The largest delivered switch-duty difference from the scheduled duty was 0.0161 percentage points.

All eleven B2 conditions, including the 2 ns repeat, passed R03, R06 and R07. VOUT averaged 13.999957–14.000078 V. The maxima were 38.39 mVpp output ripple and 16.65 mApp source ripple. The largest average-output shift across adjacent 40-cycle windows was 0.060 mV.

| VIN | Load step | VOUT min/max at 20 ns | Sustained R03 return | Peak inductor current | R05 |
|---:|---|---:|---:|---:|---|
| 24 V | 50 → 125 W | 12.633 / 14.221 V | 102.85 µs | 10.194 A | PASS |
| 24 V | 125 → 50 W | 13.689 / 15.495 V | 100.53 µs | 9.205 A | PASS |
| 36 V | 50 → 125 W | 12.893 / 14.143 V | 85.01 µs | 10.285 A | PASS |
| 36 V | 125 → 50 W | 13.816 / 15.192 V | 83.46 µs | 9.379 A | PASS |

All nine B3 conditions, including repeat timestep settings, passed R05. No post-step EA rail saturation, skipped cycles or duty limiting appeared. The final windows showed settling without a sustained low-frequency oscillation. The largest 20 ns versus 10 ns change in output extrema was 3.93 mV. For the focused 24 V load increase, 20 ns versus 2 ns changed the minimum by 2.28 mV. CALC-094 is included in the load-step CSV as a separate averaged reference.

The initial numerical fixture produced substantial windup in the unconstrained EA model. Across closed-loop runs the minimum internal state was -2012.5 V. No EA saturation persisted in the final measurement windows. The internal state is a mathematical model variable and startup is outside the R03/R05 pass claim.

## Test implementation and provenance

- A uses the actual series and parallel R/C branches, 22 Ω output isolation, 46 kΩ/10 kΩ feedback divider, and an independent 2.5 V reference. The 1 GH bias inductor gives U1B a DC feedback path across its integrating branch. The measured DC operating point was VFB = 2.500000 V, BUF = 2.499975 V and VC = 2.499975 V. The measured normalized complex ratio, including the fixture, is compared against the supplied finite-gain CSV. An ideal 5 V rail is present. The linear AC amplifier works around the measured bias.
- In each amplifier, a transconductance of 2π × GBW × Cp drives a parallel R/C state, with Rp = A0 / (2π × GBW × Cp). With Cp = 1 nF, the pole is 100 Hz, DC gain is 100,000 and GBW is 10 MHz. B limits the behavioral output to 0–5 V. The upstream one-pole state is free to wind up and is recorded independently. Transient rail saturation, op-amp slew, output current and recovery of real hardware require separate validation.
- B copies the SIM-004 switch, diode, filter, windings, separate ESR/shunt resistors and damping. SIM-005B supplies qualified HI, including 50 ns reset/stop and 90 ns START timing. FAULT_OK and ENABLE are held valid. RUN selects scheduled VC only for B1 and the live error-amplifier output for B2/B3. The oscillator retains 1 nF in all cases, including CASE_ID=1.
- The transient fixture uses `uic`. Output capacitor state starts at 14 V. Initial output and input inductor currents are IREF and D × IREF. Input filter and damping capacitor states start at VIN − (RF + RIN) × D × IREF. The buffer state and SUM start at 2.5 V. EA internal and output states start at scheduled VC, and the C1 series node starts at 2.5 V. The high-frequency C3 series node is unforced. The first millisecond is measured separately. No source holds VC during B2 or B3. This fixture represents a numerical initial state for verification.
- B3 holds VIN constant and transitions resistive conductance over 1 µs from 3.000 ms. The 3.92 Ω base and a parallel extra conductance `1/1.568 − 1/3.92` give the two specified terminal resistances. Pout is computed at the load branch, and input power and ripple are measured at VIN with the independent auxiliary rails outside that branch.
- The postprocessor uses consecutive measured RESET falling edges at 2.5 V to select the final and prior 40 complete cycles. HI duty uses the 2.5 V logic crossing and delivered switch duty uses the 0.5 V S1 threshold. A cycle above 86.8% HI duty is counted as near the approximately 87.06% limiter plateau, and a cycle below 0.1% is counted as skipped. Step extrema start at 3.000 ms. Band return is the first sustained return through the end of the 5 ms record. SIM-004 comparisons use its verified measurement CSV.
- The averaged diagnostic uses the CALC-092 filtered CCM transfer with updated input and output conduction losses, nominal PWM gain 0.386378 V⁻¹, the actual finite-gain compensator and the CALC-105 hypothetical exact 2.5 µs delay. Its four nominal crossover frequencies were 5.590–7.936 kHz, with 66.86–89.33° calculated phase margin. This is an averaged-model comparison. A switching-loop margin measurement remains open. Optional B4 line steps, 190 kHz sensitivity and additional CALC-094 stress-passive load steps were outside this run set.

To regenerate the CSV and SVG files from local RAW files, run `python -B measure_sim006.py ac`, `python -B measure_sim006.py full` and `python -B measure_sim006.py averaged`. The B1 CSV was also extracted from a separate first run of IDs 0–3 before enabling the full sweep. Large switching RAW data are local.