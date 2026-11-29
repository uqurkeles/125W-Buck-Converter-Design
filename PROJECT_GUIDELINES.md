# Project guidelines

## Learning and design

I study the Colorado Boulder Power Electronics courses and Erickson's Fundamentals of Power Electronics alongside this project. I solve the relevant problems and apply the same methods to the converter. Previous calculations are useful references, not final decisions.

For each step, record the physical reasoning, equations, numerical calculations, alternatives, decision and verification method. Keep requirements, assumptions and derived values separate. Calculate component stresses when selecting actual components. No integrated buck or PWM controller is planned; a separate gate driver is allowed. Design the inductors instead of selecting ready-wound parts.

## Documentation

The main report is Documentation/Design_Report.qmd. Use Quarto, Typst and VS Code. Update the report as each step is completed, not at the end of the project. Render a PDF at major milestones. Store figures in Documentation/Figures.

Explain the physical meaning of equations and use circuit diagrams, waveforms and plots where useful. Tables summarize rather than replace the explanation. Record calculation IDs, design decisions, assumptions, sources and validation status. Include Maple calculations, LTspice waveforms, MATLAB plots, Altium schematic and PCB images, BOM and measured results as they become available. Keep archived simulations separate from current design evidence.

## Writing

Use plain, natural technical English. Write in the first person where it helps explain a decision. Avoid em dashes, marketing language, unnecessary headings and inflated claims. Do not describe unperformed tests as completed. Distinguish analytical predictions, simulations and measurements.

## Version control

Commit meaningful changes at the end of each completed step. Update the roadmap and report together. Use issues for unresolved technical questions. Do not commit credentials, proprietary material, copyrighted course handouts or restricted component libraries. Link to original references instead.

## Report layout and derivations

Start the main report on a fresh page after the contents. Give major completed design sections enough visual separation. Do not reduce the report to formulas and summary tables: retain the full reasoning from the design discussion, starting with physical laws, showing algebraic steps and numerical substitutions, and using annotated circuit diagrams and physically consistent waveforms. Clearly label illustrative plots and provisional values. Keep unfinished sections concise until they are studied.

Keep equations in their relevant derivation sections. Do not append separate Maple equation summaries that interrupt the technical narrative. Check that display math uses paired double-dollar delimiters on separate lines and that diagram labels do not overlap symbols or wires before committing.

## Visual standard (v0.4)

Use an A4 report with a separate cover, design overview and contents page. Use readable serif body text, sans-serif headings, dark navy and restrained gray accents. Prefer Source Serif 4 and Source Sans 3 when installed; use local fallback fonts otherwise. Keep the math font legible. Use decimal section numbers through level 3 and unnumbered lower-level headings. Number selected final equations using Quarto cross-references, not every intermediate step. Number figures, place captions below them and refer to them in the text. Use consistent current (green), voltage (blue), reference (amber), limit (red) and guide (gray) colors in diagrams. Keep future tasks in ROADMAP.md instead of adding empty sections to the report. Preserve the full derivations, assumptions and evidence. Review the rendered PDF for page breaks, label overlap and equations before calling a revision final.

From the Documentation directory, use:

    quarto preview Design_Report.qmd --to typst
