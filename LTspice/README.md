# LTspice

Switching and averaged circuit models, simulation settings and measurement summaries.

## Phase 1 models

- [01_Ideal_Buck](01_Ideal_Buck/README.md): SIM-001 near-ideal buck reference netlist and run instructions. Reference and schematic-generated netlist runs verified; updated editable schematic archived.

Use the project directories rather than the LTspice installation folder. Keep the schematic (.asc), reference netlist (.cir) and selected plot settings (.plt) in Git. Generated .raw and .log files are ignored; retain reviewed measurement summaries and report figures separately. The 02_Input_Filter and 03_Operating_Corners reference directories are prepared.

- [02_Input_Filter](02_Input_Filter/README.md): SIM-002 damped LC input filter reference netlist and nominal run results. Nominal stage complete; additional checks deferred under approved scope.

- [03_Operating_Corners](03_Operating_Corners/README.md): SIM-003 12-condition targeted sweep completed and compared; saved ASC inspected; approved Phase 1 scope complete.
