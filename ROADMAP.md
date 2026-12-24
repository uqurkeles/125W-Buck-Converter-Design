# Project roadmap

## Phase 1: Power stage
- [x] 1.1 Design requirements and operating limits (CALC-001)
- [x] 1.2 Topology comparison (CALC-002, preliminary decision DD-001)
- [x] 1.3.1 Switching states
- [x] 1.3.2 Inductor volt-second balance (CALC-003)
- [x] 1.3.3 Capacitor charge balance (CALC-004)
- [x] 1.3.4 Current and voltage waveforms
- [x] 1.4 Preliminary switching frequency selection (CALC-005–007, DD-002: 200 kHz provisional)
- [x] 1.5 Preliminary output inductor sizing and CCM boundary
  - [x] 1.5.1 Ripple ratio definition
  - [x] 1.5.2 Candidate inductance comparison (CALC-008)
  - [x] 1.5.3 Light-load ripple and CCM boundary (CALC-009)
  - [x] 1.5.4 RMS current and relative winding losses (CALC-010)
  - [x] 1.5.5 Inductance tolerance and initial design decision (CALC-011, DD-003: 33 µH provisional)
- [x] 1.6 Preliminary output capacitor sizing, ESR and ESL
  - [x] 1.6.1 Output capacitor role
  - [x] 1.6.2 Ideal effective capacitance (CALC-012)
  - [x] 1.6.3 ESR and ESL contributions (CALC-013 and CALC-014)
  - [x] 1.6.4 Capacitor RMS ripple current and ESR loss (CALC-015–016)
  - [x] 1.6.5 Effective capacitance derating (CALC-017)
  - [x] 1.6.6 Preliminary load-transient sizing (CALC-018–019; closed-loop verification pending)
  - [x] 1.6.7 Parallel capacitor bank calculations (CALC-020; no part selection)
- [x] 1.7 Semiconductor electrical stresses and preliminary loss requirements (verification pending)
  - [x] 1.7.1–1.7.5 Current waveforms, average, RMS and peak stresses (CALC-021)
  - [x] 1.7.6 Blocking voltage stress and conditional rating requirements (CALC-022–023; voltage verification pending)
  - [x] 1.7.7 MOSFET conduction loss and conditional on-resistance (CALC-024–025)
  - [x] 1.7.8 MOSFET switching transition loss and conditional timing budget (CALC-026–027)
  - [x] 1.7.9 Gate charge, Miller plateau and conditional gate-drive requirements (CALC-028–029)
  - [x] 1.7.10 MOSFET nonlinear output capacitance and conditional energy allowance (CALC-030–032)
  - [x] 1.7.11 Diode conduction losses and conditional forward characteristic (CALC-033–034)
  - [x] 1.7.12 Diode reverse recovery and junction capacitance (CALC-035–037; illustrative requirements)
  - [x] 1.7.13 Semiconductor loss summary and electrical requirements (CALC-038–039)
- [x] 1.8 Preliminary input filter design and damping (verification pending)
  - [x] 1.8.1–1.8.4 Input current waveforms, source-current distinction and harmonics (CALC-040–041)
  - [x] 1.8.5 Input capacitor RMS current, voltage ripple and ESR (CALC-042–044; preliminary)
  - [x] 1.8.6 LC filter sizing and conservative harmonic attenuation (CALC-045–046; preliminary)
  - [x] 1.8.7 Resonance and preliminary RC damping (CALC-047–049; stability and surge verification pending)
  - [x] 1.8.8 Filter losses and preliminary requirements (CALC-050–053)
- [x] 1.9 Switching simulation (approved preliminary scope; further verification deferred)
  - [x] SIM-001 near-ideal reference netlist prepared and executed; supplied log/RAW verified
  - [x] 1.9.1 Editable LTspice schematic and equivalent schematic run (NET/LOG verified earlier; updated ASC archived and inspected)
  - [x] 1.9.2 Verify reference netlist inductor and capacitor waveforms and measurements (single nominal point)
  - [x] 1.9.3 Add input LC filter and RC damping (nominal run and ASC reviewed; additional checks deferred by approved scope)
  - [x] 1.9.4 Nominal corners and tolerance analysis (12-condition targeted sweep completed; log and saved ASC reviewed)
  - [x] 1.9.5 Compare analytical and simulated results (targeted screening; startup risks retained)

## Phase 2: Magnetics and thermal design
- [ ] 2.1 Magnetic circuit fundamentals (explanation and CALC-056 recorded; learner review pending)
- [ ] 2.2 Core and material selection (manufacturer data reviewed; CALC-057; candidate screening only, learner review pending)
- [ ] 2.3 Output inductor winding and air gap (CALC-058–060 provisional ETD39 N87, 17 turns, 2 mm gap; review and nonlinear/loss/fit verification pending)
- [ ] 2.4 Input filter inductor design (CALC-061–063; candidate screening; inrush, bias and loss verification pending)
- [ ] 2.5 Copper and core losses (CALC-064–066; baseline and model sensitivity recorded; actual proximity/fringing/core loss pending)
- [ ] 2.6 Loss budget and efficiency (CALC-067–069; partial loss register; R08 unverified)
- [ ] 2.7 Thermal design and heatsink selection (CALC-070–073; conditional Rθ requirements and electrothermal examples; actual selection/validation open)

## Phase 3: Modeling and control
- [ ] 3.1 DC equivalent circuit including losses (CALC-074–076; preliminary DC conduction model; review pending)
- [ ] 3.2 Small-signal averaged model (CALC-077–079; ESR-aware two-state local plant, DC cross-check; simulation pending)
- [ ] 3.3 Transfer functions and impedances (CALC-080–082; local open-loop plant, algebraic cross-check; simulation pending)
- [ ] 3.4 Frequency response and MATLAB analysis (CALC-083–085; analytical corner and tolerance screening, CTRL-001 script prepared; MATLAB execution pending)
- [ ] 3.5 Type III compensator design (CALC-086–089; provisional PWM/feedback gain, 8 kHz candidate and rounded RC network, 72-point plant sweep; CTRL-002 prepared, not executed; learner review and full validation pending)
- [ ] 3.6 Input filter interaction (CALC-090–092; nominal and 5184-point analytical impedance screen; worst sampled ratio 0.19308; CTRL-003 prepared, not executed; full validation pending)
- [ ] 3.7 Closed-loop stability and transient simulations (CALC-093–095; Python nonlinear averaged model, 4 nominal and 4 targeted load steps within R05 envelope, 4 ideal line steps reveal stress; CTRL-004 prepared, MATLAB and switched verification pending)

## Phase 4: Analog circuit design
- [ ] 4.1 Auxiliary supplies and reference (CALC-096–099; 12 V/5 V LDO and 2.5 V precision reference candidates, conditional current/thermal and efficiency screening; actual supply load and sequencing pending)
- [ ] 4.2 Op-amp compensator (CALC-100–102; OPA2325 dual candidate, rounded RC and 22 Ω isolation, finite-gain and 4608-point screening; local capacitive-load stability and macro-model pending)
- [ ] 4.3 Oscillator and ramp generator (CALC-103–105; reference-derived current, latch/reset, 16384 illustrative endpoint cases; nominal 201 kHz, Gm 0.38638; actual simulation pending)
- [ ] 4.4 PWM comparator and qualified pulse logic (CALC-106–108; TLV3202 and D-FF candidates, 750 Ω/10 kΩ limit divider, sampled HI cap 83.806–89.864%; timing and transient revalidation pending)
- [ ] 4.5 Gate driver and bootstrap (CALC-109–112; six candidate review, UCC27211ADRMR retained, conditional 470 nF boot/3.3 Ω gate candidate; actual recharge, DCM/startup and duty verification pending)
- [ ] 4.6 Voltage and current sensing (CALC-113–116; 5 mΩ Kelvin shunt and INA293A1 provisional, 12 A threshold illustration only, static/dynamic screening and model update; real fault validation pending)
- [ ] 4.7 Protection circuits (CALC-117–121; conditional 12 A OCP, SCP latch, independent OVP, UVLO/OVLO, OTP, interlock; actual safe thresholds, timing and fault verification pending)
- [ ] 4.8 Soft-start and inrush management (CALC-122–125; 2 ms reference ramp, 10 Ω precharge with voltage-qualified bypass, four linear-filter numerical cases; actual startup, resistor pulse/SOA, boot readiness and rail budget open)
- [ ] 4.9 Complete circuit simulation
  - [x] SIM-004 lossy power stage (12-condition LTspice run and generated NET verified; native ASC archived and static source checked; independent timestep test pending)
  - [x] SIM-005 oscillator and PWM (behavioral ASC and 26 CSV conditions reviewed, baseline accepted; original LOG/NET and actual candidate model verification open)
  - [x] SIM-006 closed-loop Type III compensator (13 AC and 24 transient CSV conditions reviewed; behavioral baseline accepted; startup windup, actual models and switching-loop margin open)
  - [x] SIM-007 gate driver and bootstrap (behavioral verification report reviewed; 11 standalone low-voltage screens failed, prebias readiness failed; actual models and startup open)
  - [ ] SIM-008 sensing and protection (next: standalone sense and integrated fault tests)
  - [ ] SIM-009 soft-start and precharge
  - [ ] SIM-010 integrated requirement screening

## Phase 5: PCB
- [ ] Dedicated actual component selection and BOM (including capacitors, MOSFET, diode and other parts)
- [ ] Altium schematic
- [ ] Stackup and layout
- [ ] EMI and thermal review
- [ ] Manufacturing and assembly
- [ ] Board bring-up

## Phase 6: Validation
- [ ] Steady-state operating range
- [ ] Ripple measurements
- [ ] Efficiency measurements
- [ ] Load transient and input surge tests
- [ ] Thermal and protection tests
- [ ] Requirements verification
- [ ] Final report

Current task: Phase 3 Section 3.5 Type III compensator candidate (CALC-086–089) recorded; 8 kHz nominal crossover, 56.54° minimum illustrative delayed phase margin across 72 sampled plants (56.35° rounded RC); no final hardware or verified R10. CTRL-001 and CTRL-002 MATLAB scripts prepared but not executed. Section 3.6 CALC-090–092 recorded; retain provisional damping; Section 3.7 CALC-093–095 preliminary transient screening recorded. Phase 3 analytical study complete; hardware/switching validation and learner review pending. Phase 4 Section 4.1 CALC-096–099 recorded; provisional auxiliary supply candidates, no approved BOM. Section 4.2 CALC-100–102 recorded; OPA2325 provisional, local amplifier stability and real model pending. Section 4.3 CALC-103–105 recorded; provisional 201 kHz ramp and updated modulation gain; standalone oscillator verification pending. Section 4.4 CALC-106–108 recorded; provisional duty limit and pulse eligibility, timing and load stress revalidation pending. Section 4.5 CALC-109–112 recorded; UCC27211ADRMR retained after candidate comparison; bootstrap startup/prebias/DCM and gate timing open. Section 4.6 CALC-113–116 recorded; output-inductor sensing candidate, aggregate rL=17 mΩ pending integrated reanalysis; 12 A threshold not approved. Section 4.7 CALC-117–121 recorded; OCP magnetic/semiconductor limits, persistent fault and independent disconnect/clock supervision open; protection thresholds provisional. Section 4.8 CALC-122–125 recorded; separate reference ramp and precharge, actual integrated startup/boot/disconnect and analog current budget pending. Section 4.9 SIM-004 electrical baseline accepted: all 12 LTspice conditions and generated NET verified, 204 measurements archived, independent periodic CCM agreement confirmed. Native ASC archived and static source inspected; reduced-timestep rerun remains open. SIM-005A/B behavioral ASC and CSV reviewed; baseline accepted, raw LOG/NET and actual devices remain open. SIM-006A/B behavioral ASC and CSV evidence reviewed and baseline accepted; 13 AC and 24 transient conditions pass recorded screens. SIM-007A/B verification report reviewed: 34 standalone and 36 primary integrated runs, four load steps pass; 11 periodic bootstrap screens and prebias readiness fail. Actual driver/MOSFET models, startup and loss qualification open. SIM-008 next. Real models, original SIM-006 LOG/NET, startup windup and switching-loop phase margin remain open. Ideal line step stress, possible DCM and current limit require follow-up. R08/R09/R10 unverified. SIM-003 12-condition sweep and comparison completed from designer log. All sampled steady-state ripple and voltage screening criteria passed; LF startup peak 16.327 A and Vout startup peak 24.217 V remain risks. Saved ASC reviewed at 2f09503; Phase 1 complete within approved preliminary scope. Inrush strategy, user review and nonlinear magnetic verification pending. No repeat simulation required by approved scope. SIM-002 nominal stage closed; extra startup measurements grouped into SIM-003, convergence, adjacent-window and generated NET review deferred. SIM-001 updated ASC archived; static source review agrees with previously verified nominal NET/LOG. No new execution. Phase 1 preliminary analytical sizing is complete. Filter normal conditional current 6.140 A RMS, 6.190 A peak, 8 A initial magnetic screening; hot DCR <=13.265 mΩ for illustrative 0.5 W allocation; partial filter loss bound 0.650 W at illustrative 10 mΩ. Smallest remaining nominal conditional loss allowance 3.417 W at 36 V/50 W. Actual losses, R07, startup and stability unverified. Provisional damping reference Rd=0.38 Ω total effective resistance, Cd=272 µF effective, peak analytical current transfer 3.47 dB with main capacitor ESR, harmonic-only bound 44.36 mA, conditional steady-state damping dissipation <=59.2 mW. Startup, tolerances and control interaction unverified. Provisional input filter inductance 10 µH nominal, 8 µH minimum effective; 44.31 mA harmonic-only upper bound at minimum capacitance, maximum ESR and 190 kHz under simplified model. R07 remains unverified. Conditional effective input capacitance >=60.50 µF, ESR <=9.94 mΩ, RMS screening target 5.8 A under preliminary voltage ripple allocation and near-constant source current. No bank selected. CALC-040–041 show up to 9.577 A nominal unfiltered input ripple and approximately 47 dB fundamental-only attenuation reference at 200 kHz; total source ripple remains unverified. Nominal illustrative partial loss at 36 V is 2.024 W (50 W load) and 5.348 W (125 W load), leaving 3.531 W and 8.541 W respectively. Complete efficiency unverified. Illustrative 300 mW recovery allocation at 36 V and 210 kHz implies 39.68 nC charge threshold; avoid double counting capacitive recovery charge. No final part or allocation. Illustrative 3 W forward-conduction allocation yields 0.5442 V constant-drop limit or a joint intercept/slope constraint; not a final allocation. Illustrative 200 mW own-Coss loss allocation at 210 kHz implies Eoss <= 0.9524 µJ (energy-equivalent capacitance 1421.93 pF at 36.6 V); not a final allocation. Illustrative gate-drive analysis: 0.773 A transition-average current for 15 nC in 19.403 ns; 47.62 nC conditional total charge limit for 100 mW at 10 V, 210 kHz. No parts selected. Illustrative 1.5 W overlap-loss allocation gives 38.81 ns combined effective transition duration using conservative normal sizing values; not a final timing specification. Illustrative 1 W conduction allocation implies 19.654 mΩ hot on-resistance at 7.133 A RMS, or 13.102 mΩ at 25 °C if the temperature multiplier is 1.5; no final allocation or part selected. Ideal normal blocking reference 36 V; 44 V local-rail survival reference. Conditional rating sensitivity only: 68.25 V MOSFET and 67.5 V diode under illustrative 10 V spike and 80% utilization; no actual rating or part selected. CALC-021 normal ideal peak 10.058 A; MOSFET maximum RMS 7.133 A, diode maximum RMS 7.131 A. Output capacitor bank is not selected. Effective capacitance and ESR/ESL remain analytical design variables; actual parts deferred to Phase 5. Preliminary capacitor bank RMS screening target: 0.65 A at applicable frequency and temperature. Provisional ripple allocation: 50 mV capacitive, 40 mV ESR, 10 mV ESL. Working output inductance: 33 µH nominal, 26.4 µH minimum effective under provisional assumptions. Revisit the provisional 200 kHz frequency after semiconductor and magnetic design. Completed analytical steps do not imply that the converter requirements have been verified.
