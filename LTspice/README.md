# LTspice

Switching and averaged circuit models, simulation settings and measurement summaries.

## Phase 1 models

- [01_Ideal_Buck](01_Ideal_Buck/README.md): SIM-001 near-ideal buck reference netlist and run instructions. Reference and schematic-generated netlist runs verified; updated editable schematic archived.

Use the project directories rather than the LTspice installation folder. Keep the schematic (.asc), reference netlist (.cir) and selected plot settings (.plt) in Git. Generated .raw and .log files are ignored; retain reviewed measurement summaries and report figures separately. The 02_Input_Filter reference directory is now prepared; 03_Operating_Corners will be created when needed.

- [02_Input_Filter](02_Input_Filter/README.md): SIM-002 damped LC input filter reference netlist and nominal run results. ASC/NET and convergence review pending.
