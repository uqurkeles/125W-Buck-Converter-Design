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


### Source ownership and synchronization

Use GitHub main as the shared source of truth. The designer owns native engineering source files (LTspice ASC and PLT, MATLAB, Maple and Altium design files). The assistant owns the living report, report figures, roadmap and explicitly separate reference CIR files. Read the designer's pushed source files for review; do not create, replace or upload the designer's local native source paths from the assistant side unless explicitly coordinating an ownership change. Never publish a copy of an untracked local source to the same incoming remote path independently.

Before starting a work session, save the native application files and check git status. With a clean working tree, use git pull --ff-only. At the end of local work, stage the intended source files, commit, then use git pull --rebase and git push. If a conflict occurs, stop and inspect it; do not use force push, reset --hard, or git clean to resolve it automatically. Prefer Git commits for recovery and history over manual backup copies. If a local untracked source also exists on the remote, commit the local source before rebasing; identical additions can be reconciled by Git, while different additions require review.

The assistant must fetch the latest main head before editing, limit commits to the owned paths, and update the branch without force using the expected head. The designer should synchronize before opening or changing files affected by assistant commits. Shared files require explicit handoff rather than concurrent edits.

Keep generated LTspice RAW, LOG and schematic-generated NET files out of routine commits; keep ASC, reference CIR and useful PLT files tracked. When numerical evidence is needed, explicitly retain the small relevant log or netlist (or an extracted measurement summary) in Git, with its run and source provenance. Do not mark a run verified solely because a schematic was pushed. Large waveform data remain local unless deliberately archived.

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

## Joint scope decisions and learning pace

Before each principal design or simulation step, explain the proposed sequence, engineering purpose, learning outcome, consequence of skipping or deferring it, and relative priority and approximate designer effort. Recommend a balanced scope, then ask the designer to decide when there is a meaningful tradeoff between learning, verification and time. Do not unilaterally close a checkpoint, waive a test or expand optional analyses. Group useful measurements and parameter sweeps where practical. Prioritize checks that can change design decisions or establish requirements; preserve optional checks as deferred rather than passed, and revisit them if discrepancies, limited margins or material risks arise. Continue to explain the physical origin of important equations and parameters without redundant exercises. A proposed workflow is not an approved change to verification scope until the designer agrees.
