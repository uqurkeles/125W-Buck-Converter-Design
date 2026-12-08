# SIM-001: Near-ideal asynchronous buck

Status: nominal reference run verified; updated editable schematic archived. See [Results.md](Results.md).

## Files

- SIM-001_Ideal_Buck.cir: standalone reference netlist.
- SIM-001_Ideal_Buck.asc: create this editable schematic in LTspice; it is not yet supplied.
- Generated .raw and .log files remain local (ignored by Git).
- Record reviewed measurement values and relevant plots after execution.

## Run the reference

1. Open SIM-001_Ideal_Buck.cir in LTspice (File > Open; choose All Files or netlists if needed).
2. Run the transient analysis.
3. In the waveform viewer, use Add Trace to select V(OUT), I(L1), V(SW), I(C1), and -I(VIN).
4. Inspect the startup transient and zoom into 4.975–5.000 ms (five switching periods). Confirm the oscillations have settled.
5. Open View > SPICE Error Log (or the applicable log command in the installed version). Read the .meas outputs over 4.9–5.0 ms (20 periods). Ivin_avg uses the passive source sign; negate it for delivered source current.
6. Compare with the analytical values in the design report. Do not treat these values as simulated data before running the model.

## Draw the editable schematic

Save a new schematic as SIM-001_Ideal_Buck.asc in this folder. Place two voltage sources, the voltage-controlled switch (sw), diode, inductor, capacitor, load resistor and ground. The reference netlist defines the nodes, pin polarities, values, model directives and simulation commands. Name nodes IN, SW, OUT and PWM. Connect the diode anode to ground and cathode to SW, and connect the switch control input to PWM with its control return grounded. Name components VIN, VCTRL, S1, D1, L1, C1 and R1 to match measurement expressions. Set switch value SW_IDEAL and diode value D_IDEAL; paste the two .model statements, parameter statements, transient/options and measurement directives as SPICE directives. Set inductor/capacitor series resistance to zero explicitly. Compare View SPICE Netlist with the reference before running.

The output capacitor value of 68 uF is an illustrative effective simulation value. The 0–1 V control stimulus is not a physical MOSFET gate drive. The filter and all actual component selections are deferred.

References: [Analog Devices, Voltage-Controlled Switch](https://www.analog.com/en/resources/analog-dialogue/articles/how-to-add-a-voltage-controlled-switch.html); [Analog Devices, Simple Idealized Diode](https://www.analog.com/en/resources/technical-articles/ltspice-simple-idealized-diode.html).

## Reason for the settings

The .model directives are local definitions using the built-in SW and idealized D models. Use Edit > SPICE Directive (or the period key), and set the symbol Value fields to the matching model names. Set L1 series resistance to zero explicitly (the dialog defaults to 1 mΩ); set C1 ESR and ESL to zero. Leave unspecified parasitic and rating fields blank. The reference analysis `.tran 0 5m 0 20n` uses 5 ms total duration, stores from time zero, and limits adaptive integration steps to 20 ns. The `.options plotwinsize=0` setting disables waveform compression, not the adaptive solver. See the report's explanation for the physical and numerical justification. Rename V1 to VIN or adapt the I(VIN) measurements to the actual source name. The editable schematic remains unverified.

## Editable schematic first-run follow-up (8 December 2026)

Screenshot shows qualitative startup ringing and settling near 14 V. Exact schematic netlist and measurements remain pending. Zoom to 4.975–5 ms for five periods, separate plot panes, and add the reference .meas statements to the schematic (avoid duplicates), plus `.meas TRAN Vout_start_peak MAX V(OUT) FROM=0 TO=1m`. Review the log and send the .asc, .net and .log files for comparison. The ideal averaged model predicts 20.844 V at 152.6 µs; the screenshot is consistent but not an exact numerical measurement.

## 8 December numerical review

The generated NET and LOG confirm the equivalent run. The supplied ASC was an earlier unsaved configuration. Save the current schematic with Ctrl+S and send the updated ASC. See Results.md for the verified measurements. Keep the earlier reference CIR unchanged.

## Updated saved schematic (8 December 2026)

The updated SIM-001_Ideal_Buck.asc is archived unchanged. Static inspection confirms the expected values, topology, node labels, PWM, model definitions, transient settings and ten measurements, resolving the earlier stale ASC issue. Prior NET/LOG numerical comparison remains the simulation evidence; the updated ASC was not rerun by the assistant. SIM-001 nominal reference is complete. Keep it unchanged when creating SIM-002.
