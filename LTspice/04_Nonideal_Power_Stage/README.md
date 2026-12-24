# SIM-004 — Nonideal power-stage switching reference

## Scope
Use the same asynchronous buck topology as SIM-003. Replace the ideal conduction models with provisional hot resistances, diode intercept/slope, separate winding and shunt resistance, and upstream bypass/disconnect effective resistance. Use no controller yet: duty is recalculated at each line/load point from a conduction-only approximate volt-second balance. The source starts powered and the converter starts open-loop; this is not a startup, precharge, or protection qualification. Do not implement this unprotected startup on physical hardware.

| Case ID | fs | Lout | Cout | Lf | Cf |
|---:|---:|---:|---:|---:|---:|
| 0 | 201 kHz | 33 uH | 68 uF | 10 uH | 68 uF |
| 1 | 190 kHz | 26.4 uH | 54.4 uF | 8 uH | 60.5028 uF |

Both cases use the provisional upper modeled capacitor ESRs (9.9423 mΩ input, 23.21 mΩ output), Rd=0.38 Ω and Cd=272 uF. CASE_ID=1 is a targeted stress combination, not a complete or guaranteed worst-case tolerance sweep. The source ripple omits auxiliary branches.

## LTspice
1. Open SIM-004_Nonideal_Power_Stage.cir in LTspice and Run. No external model files needed. The text netlist is the reference; the editable schematic can be created by copying SIM-003 and updating the parameters and circuit.
2. Plot V(OUT), I(LO), -I(VIN), V(FILT), V(SW). For ripple zoom to final 5–10 cycles; use measurement windows for reported values.
3. Open View > SPICE Error Log (Ctrl+L). Compare all 12 conditions against the independent Python reference. This is a preliminary open-loop check, not final R03/R06/R07/R08 verification. Check adjacent-window Vout and source ripple for convergence; if needed extend duration and reduce max step to 10 ns.
4. Save the exact log and circuit revision in this folder for review. If a parser error occurs, share the error log instead of treating reference numbers as LTspice results.
5. Do not add compensator or actual driver until the baseline is reconciled.

Screening: Vout_avg=13.58–14.42 V at individually scheduled duty; output ripple <=100 mV p-p; source ripple <=50 mA p-p excluding auxiliary circuitry; IL_min>0 for the fixed CCM comparison. Conduction-only efficiency is not the converter efficiency requirement. Missing: actual models, device transients, nonlinear magnetics, core/AC copper loss, auxiliary supply and controller current, PCB parasitics, hot-plug, soft-start, load steps and fault response.

## Independent check
python periodic_ccm_reference.py (NumPy/SciPy). The script solves the two linear topologies' exact state transition over one cycle for a periodic fixed point and samples the waveforms, checking CCM and average power balance. It uses the same fixed pulse timing (instantaneous edges) and linear components, but is not a SPICE engine. Small differences may arise from the finite OFF resistance and edge timing in LTspice. The designer subsequently ran the editable schematic in LTspice 26.2.1; generated NET and all 204 log measurements were verified. See SIM-004_Verified_Measurements.csv and Design Report v0.5.64. Native ASC archival and reduced-timestep check remain pending.
