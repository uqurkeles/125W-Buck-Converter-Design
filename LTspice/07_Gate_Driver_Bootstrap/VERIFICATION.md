# SIM-007 verification

## Evidence

| Test | Schematic and simulator output | Numerical results and waveforms |
|---|---|---|
| Standalone | [ASC](SIM-007A_Bootstrap.asc), [NET](SIM-007A_Bootstrap.net), [LOG](SIM-007A_Bootstrap.log), [RAW](SIM-007A_Bootstrap.raw) | [CSV](SIM-007A_Bootstrap_measurements.csv), [waveforms](SIM-007A_Bootstrap_waveforms.svg) |
| Integrated | [ASC](SIM-007B_Gate_Driver.asc), [NET](SIM-007B_Gate_Driver.net), [LOG](SIM-007B_Gate_Driver.log), [RAW](SIM-007B_Gate_Driver.raw) | [fixed-Vc first pass](SIM-007B_Gate_Driver_open_loop.csv), [full CSV](SIM-007B_Gate_Driver_measurements.csv), [load-step CSV](SIM-007B_Gate_Driver_load_steps.csv), [switching plots](SIM-007B_Gate_Driver_waveforms.svg), [load-step plots](SIM-007B_Gate_Driver_load_steps.svg) |

## Results

### A — Standalone bootstrap

LTspice completed all 34 runs. In the 24 periodic reference cases, maximum absolute min/max discrepancy was 1.416 mV, within the 10 mV numerical target. Eleven runs failed the 10 V design screen. Every pass/fail classification matched the analytical CSV. The periodic minimum across the sweep ranged from 9.592–10.335 V. The exact-reference fixture uses 12 V with a 1.35 V lumped drop to reproduce the CALC-110 target of 10.65 V. The independent supply tolerance runs use their actual declared supply and the diagnostic lumped drop.

| Diagnostic | Measured result |
|---|---|
| Cold, VDD already available | First high-side ready at 5.26 µs |
| Cold, VDD ramped over 5 µs | First ready at 10.24 µs |
| Precharged bootstrap | Ready from the first accepted samples |
| HS prebiased at 14 V | HB–HS stayed at 0 V. Recharge/UVLO readiness **failed**. |
| Approximately 87% duty | HB–HS min 10.347 V |
| Conditional 89.864% duty | HB–HS min 10.245 V |
| 89.864% with missed recharge | HB–HS min 10.079 V during the 30–80 µs gap |
| 12.3 V and prescribed −5 V HS | HB–HS max 16.337 V |
| 11.7 V and 12.3 V supply tests | HB–HS min 10.312 V and 10.911 V |

### B — Integrated driver

All 36 primary runs completed. The four fixed-Vc points produced Vout 14.095–14.196 V, a 111.2–197.8 mV increase over SIM-006B B1. The initial B1 pass lacked the saved EA state needed for its ancillary LOG measurement. The primary sweep saves that state and repeats all four B1 conditions.

| Quantity | Closed-loop 1.8 ms sweep, latest 40 cycles |
|---|---:|
| Vout average | 13.914–13.970 V |
| Output ripple including residual settling | 47.31–63.24 mVpp |
| Source ripple | 7.91–36.44 mApp |
| Minimum HB–HS during commanded HI | 11.702–11.839 V |
| Flat on-state VGS minimum | 11.402–11.838 V |
| Recharge conduction per cycle | 1751–2805 ns |
| 12 V driver input power | 0.2164–0.2219 W |
| Positive gate-current integral | 57.6–61.7 nC |
| Peak VDS | 24.519–36.654 V |

There were 0 primary threshold failures. The 1.8 ms measurements still include recovery from the initialization. Five selected runs were extended to 5 ms using the same circuit and initialization. Their average Vout was 13.999959–14.000072 V and ripple was 20.17–30.39 mVpp. The maximum adjacent-window average change in the extensions was 0.04703476629863701 mV.

| VIN | Load change | Vout min/max | R03 band return | IL peak | R05 |
|---:|---|---:|---:|---:|---|
| 24 V | 50 → 125 W | 12.629 / 14.215 V | 103.37 µs | 10.187 A | PASS |
| 24 V | 125 → 50 W | 13.696 / 15.499 V | 100.94 µs | 9.196 A | PASS |
| 36 V | 50 → 125 W | 12.894 / 14.136 V | 85.34 µs | 10.272 A | PASS |
| 36 V | 125 → 50 W | 13.824 / 15.192 V | 83.76 µs | 9.351 A | PASS |

All four load steps stayed inside 11.2–16.8 V. Their extrema differed from SIM-006B by at most 8.17 mV. Peak VDS during the steps was 36.961 V. The focused 36 V/125 W timing at maximum steps 2 ns and 1 ns was 4.20 / 4.20 ns for VDS fall and 8.51 / 8.44 ns for VDS rise. Those edges come from the generic model and do not calibrate CALC-111's illustrative Miller timing or the TI candidate's switching loss.

The separate CALC-110 4 mA HB load split, at 24 and 36 V/125 W with 470 and 220 nF and 3.3 Ω, gave a minimum-on HB–HS range of 11.659–11.820 V. Those corner results are supplemental and use the same nominal diode/recharge-path approximation.

### Diagnostic evidence

- [4 mA HB sensitivity ASC](SIM-007B_HB_Current_Sensitivity.asc), [NET](SIM-007B_HB_Current_Sensitivity.net), [LOG](SIM-007B_HB_Current_Sensitivity.log), [RAW](SIM-007B_HB_Current_Sensitivity.raw), [CSV](SIM-007B_HB_Current_Sensitivity_measurements.csv), [plot](SIM-007B_HB_Current_Sensitivity_waveforms.svg)
- [5 ms settling ASC](SIM-007B_Settling.asc), [NET](SIM-007B_Settling.net), [LOG](SIM-007B_Settling.log), [RAW](SIM-007B_Settling.raw), [CSV](SIM-007B_Settling_measurements.csv), [plot](SIM-007B_Settling_waveforms.svg)

## Models and measurement definitions

- LTspice 26.2.1. TI lists the UCC27211 family unencrypted driver archive SLUM504 and the CSD19502Q5B unencrypted PSpice archive SLPM097B. The model archive URLs were inaccessible through both direct download and the web tool in this session. Neither manufacturer model was executed. TI lists typical 48 nC total gate charge under datasheet test conditions for the candidate MOSFET. [UCC27211A](https://www.ti.com/product/UCC27211A#design-development), [CSD19502Q5B](https://www.ti.com/product/CSD19502Q5B#design-development)
- SIM-007A prescribes HS and removes charge from HB to HS with an independent current pulse whose trapezoidal area is Qcycle. The period is 4.975123 µs. The pulse starts after the low interval. The ideal HO-HS monitor is unloaded, and the separate charge sink represents the entire cycle budget. Reference cases use 10.65 V target and the CSV resistance, interval, charge and capacitance. Diagnostic cases use the listed supply and HS waveforms, a 10 kΩ equivalent leakage and high-side readiness above 6.7 V with VDD above 7 V. This is a threshold monitor without UVLO hysteresis. Prebias adds 14 V in the HS fixture, and the skipped recharge case does so from 30 to 80 µs while suspending cycle charge removal. Negative HS is a prescribed sensitivity.
- SIM-007B uses the SIM-006B qualified PWM, amplifier and power-stage passives. The high-side element is a generic VDMOS with finite channel resistance, its own body diode, nonlinear gate-drain capacitance and capacitances tied to physical terminals. Gate current flows from HB through the pull-up switch, external gate resistor and MOSFET gate impedance. It returns through the pull-down path. There is no additional imposed Qg sink. A 1 mA equivalent floating drain and 6 mA grounded VDD drain implement 7 mA total static allowance. The floating portion is lower than the separate 4 mA CALC-110 screening allowance, so this model does not reproduce that conservative load split. Recharge uses a one-way behavioral 0.65 V / 2 Ω path from VDD to HB. The 2 Ω represents the aggregate path, not an external resistor in an integrated diode branch. The pull-up/pull-down model uses 1.1 Ω / 0.7 Ω and 20 ns delay on both edges, with idealized falling lockout at the same threshold as rising. Independent 12 V input includes effective 4.7 µF and 100 nF bypass, and HI uses 27 Ω series and 10 kΩ pulldown. The existing conduction-only freewheel diode is retained.
- UCC27211ADRMR hardware reference mapping from CALC-112 is 1 VDD, 2 HB, 3 HO, 4 HS, 5 HI, 6 LI, 7 VSS, 8 LO. The equivalent circuit models only HO. SW is the Kelvin source reference. LI/VSS correspond to local ground, and LO has no connection to the power stage. This mapping is for the candidate package, not a verified vendor SPICE subcircuit pin order.
- The integrated initialization reuses the SIM-006B precharge and adds HB = 10.65 V with HS, HO and gate initially at 0 V. This fixture enables switching and regulation comparisons. It does not demonstrate converter cold start or prebias recovery. The standalone diagnostics use a prescribed HS, and cannot establish actual low-node conduction during a converter prebias event.
- Late measurements use 40 complete RESET periods and compare output average against the prior 40 periods. HI crossings use 2.5 V. HO delay uses 2.5 V differential to HS. VGS delay uses 3 V. VDS transition durations use 90% and 10% of instantaneous local input, and stable on-state VGS excludes the first 200 ns and last 50 ns of each HI pulse. Recharge time counts I(BCHG) above 1 mA. The off-state VGS check excludes 200 ns following each HI falling edge. Gate-charge estimate integrates positive external gate current. Device terminal power integrates signed VDS × ID at the series drain sensor and includes displacement current. The low-VDS/on and remaining intervals partition the integral. The remaining interval is an overlap-energy proxy, and not a device-calibrated switching-loss number. 12 V input power is reported separately. The 80 V/64 V screen is illustrative, and the simulation has no physical layout parasitics or reverse-recovery qualification.
- Reproduce the waveform CSVs and SVGs from local RAW files with `python -B measure_sim007.py a` and `python -B measure_sim007.py b`. Use the `bias` and `settle` modes for the additional runs. The waveform importer is shared with the prior SIM-006 postprocessor and does not write into that stage.