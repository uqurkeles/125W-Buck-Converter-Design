# SIM-002: Buck converter with damped input filter

Status: reference netlist and analytical setup prepared. Editable schematic construction and LTspice execution pending.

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
