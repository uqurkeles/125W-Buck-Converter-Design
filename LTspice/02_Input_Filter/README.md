# SIM-002: Buck converter with damped input filter

Status: designer-supplied nominal schematic run log and screenshots reviewed. Source ripple 12.359 mA pp (nominal pass); Saved ASC inspected; nominal stage complete within the approved scope.

## File arrangement
- SIM-002_Input_Filter.cir: standalone reference netlist.
- SIM-002_Input_Filter.asc: create by opening the verified SIM-001 schematic and using Save As in this directory. Do not edit SIM-001.
- Keep the .asc and .cir in Git. Generated .raw/.log are local. The two sources share a base name, so running one may overwrite generated data from the other; retain the earlier output separately when needed.

## Schematic changes
1. Insert LF (10u, Series Resistance 10m) between IN and the new FILT node.
2. CF (68u, equivalent series resistance 9.942m, ESL 0) from FILT to ground.
3. RD (0.38 ohm) from FILT to DAMP.
4. CD (272u, series resistance 0, ESL 0) from DAMP to ground.
5. Connect S1 power input to FILT, not IN. Keep VIN, VCTRL, S1, D1, L1, C1, R1 and all existing SIM-001 settings.
6. Add five new measurement directives from the reference netlist. Preserve the existing Ivin_pp and Ivin_avg measurements; they now refer to the filtered source current.
7. Save, inspect the generated netlist, run and check settling at the end. Inspect -I(VIN), V(FILT), I(CF), I(L1), V(OUT) with separate plot panes. Read the SPICE log.

## Interpretation
Nominal prescribed-current harmonic calculation predicts about 12.4 mA pp source ripple, 255 mV local voltage ripple and 4.25 A main input capacitor RMS current. These are analytical estimates, not simulation results. The 50 mA source ripple requirement and 300 mV internal local voltage allocation must be checked in the new run. The ordinary initial operating point precharges the input capacitors, so this run does not test input hot-plug, inrush or 44 V surge survival.

See the design report for the parameter derivation and analytical assumptions. No actual parts selected.

## 12 December 2026 results

See [Results.md](Results.md) for the fifteen exact log measurements and analytical comparison. Nominal source ripple 12.359 mA pp, local input ripple 240.211 mV pp, filter resistive loss 0.307897 W. The full-duration screenshot suggests a startup LF current above 10 A; measure its exact peak. The designer owns and pushes the saved ASC. Do not mark source reproducibility or full-range verification complete until reviewed.

## Saved source inspection and next run

The designer pushed SIM-002_Input_Filter.asc in commit d0475668f5715222bd87fec633c843e99de9a657. The saved source contains the intended filter, all component values and 18 measurement directives, including startup LF peak and FILT extrema. Static review completed; new startup results, generated NET and numerical convergence remain pending. Compare 20 ns and 10 ns maximum steps with unchanged circuit parameters and adjacent 100 µs windows as described in the report. No new simulation executed by the assistant.

## Approved scope decision

Nominal SIM-002 stage is complete based on the supplied log and inspected ASC. Extra startup measurements move to SIM-003; separate timestep refinement, adjacent-window comparison and generated NET review are deferred, not passed. See ../03_Operating_Corners/README.md. No additional run was performed.
