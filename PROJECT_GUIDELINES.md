# Project guidelines

## Learning and design

I study the Colorado Boulder Power Electronics courses and Erickson's Fundamentals of Power Electronics alongside this project. I solve the relevant problems and apply the same methods to the converter. Previous calculations are useful references, not final decisions.

For each step, record the physical reasoning, equations, numerical calculations, alternatives, decision and verification method. Keep requirements, assumptions and derived values separate. Calculate electrical stresses, losses and numerical component requirements first. Defer actual manufacturer part numbers, candidate datasheet comparisons, bank configurations and BOM decisions to the dedicated component-selection stage. Use generic illustrative electrical models until then. Keep calculated electrical targets separate from part selection. No integrated buck or PWM controller is planned; a separate gate driver is allowed. Design the inductors instead of selecting ready-wound parts.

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

## Layout preference

Keep the simple v0.3.2 report layout, with decimal section numbering at all levels (1.3.1, 1.3.1.1). The v0.4 custom cover and page styling were not adopted. Do not change the body font until a font has been selected after comparing rendered samples. From the Documentation directory, preview with `quarto preview Design_Report.qmd --to typst`.

## Incremental teaching and report synchronization (mandatory)

Update the living report in the same conversation turn as each substantive technical explanation, calculation or diagram, not only at the end of a numbered design step. Keep the sequence and level of detail from the teaching discussion, including physical reasoning, intermediate calculations, assumptions, tables and every materially useful circuit diagram, waveform and chart. Translate to natural technical English; preserve the substance. Reproduce interactive charts as labeled static SVGs with clearly specified operating points or illustrative assumptions. Do not replace a set of distinct explanations or plots with one summary chart. When a calculation is an exercise, document the method and mark the numerical result pending until reviewed. Commit each meaningful incremental change and update the roadmap only when the corresponding step is complete.

Before every commit, inspect the entire changed section and verify all math delimiters, figure references and table structure. When substituting text in JavaScript, use a replacement callback or split/join so literal double-dollar display-math delimiters are not interpreted as replacement escapes. Fetch the committed report again and verify zero standalone single-dollar lines and paired display-math fences. If local Quarto rendering is unavailable, explicitly state that PDF rendering remains unverified. Keep the existing default Quarto/Typst typography and table layout.

## Scope discipline

Keep each new analytical step focused on the physical principle, derivation, project calculation and design implication. Include necessary diagrams and preserve the teaching explanation in the report, but defer detailed treatment of later-phase topics to their designated phases. Avoid repetitive examples and unrelated theory. Do not remove existing derivations or change the report structure solely to shorten new sections.
