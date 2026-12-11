# SIM-003: Operating corners and tolerance screening

Approved balanced scope: 12 runs (3 input voltages × 2 nominal resistive loads × 2 coupled component conditions). No separate SIM-002 timestep or startup rerun required. The deferred checks are not passed.

## Run
Use the standalone SIM-003_Operating_Corners.cir directly, or Save As from SIM-002 to SIM-003_Operating_Corners.asc and parameterize the six fields below. No need to run both. Designer owns the ASC.

| Field | Value |
|---|---|
| VIN | {VIN_DC} |
| R1 | {RLOAD} |
| L1 | {LO} |
| LF | {LFI} |
| CF | {CFI} |
| VCTRL | PULSE(0 1 0 1n 1n {DUTY*TSW-1n} {TSW}) |

Add the following directives once:

```spice
.step param VIN_DC list 24 28 36
.step param PLOAD list 50 125
.step param CASE_ID list 0 1
.param VOUT_REF=14
.param RLOAD=VOUT_REF*VOUT_REF/PLOAD
.param DUTY=VOUT_REF/VIN_DC
.param FSW=if(CASE_ID,190k,200k)
.param TSW=1/FSW
.param LO=if(CASE_ID,26.4u,33u)
.param LFI=if(CASE_ID,8u,10u)
.param CFI=if(CASE_ID,60.50u,68u)
```

Keep existing 18 measurements, .tran 0 5m 0 20n and .options plotwinsize=0. The final 100 µs contains an integer number of periods at either switching frequency. Run, open the SPICE Error Log and retain the full step mapping and measurement tables. Designer log reviewed; see Results.csv and Results.md.

## Review
Source ripple 50 mA pp; output ripple 100 mV pp; average output voltage 13.58–14.42 V (open-loop screening); CCM via IL_min; worst peak and RMS stress; local input ripple 300 mV internal allocation; startup LF peak and local rail extrema. Other tolerances, realistic loss models, closed-loop transients and surge tests remain pending. See report for assumptions.

## Results

All 12 sampled steady-state cases passed the screening criteria. Worst LF positive startup peak 16.327 A and output startup peak 24.217 V require later design attention. Saved ASC reviewed; no additional run required under the approved scope.

## Saved source and phase handoff

The designer pushed the saved SIM-003 ASC in commit 2f09503e8a11da73bd10813d8aa23966626cbfec. Static inspection confirms the intended parameterization, topology and 18 measurements. The previously supplied log is the simulation evidence; no new execution or independent generated NET review. Phase 1 is complete within the agreed preliminary scope. Startup, full efficiency and physical verification remain open.
