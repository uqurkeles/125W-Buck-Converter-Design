# 125 W Buck Converter Design

I started this project to put the power electronics theory I have been studying into practice. The design requirements come from the MIT 6.622 Power Electronics design project. I want to go beyond the analytical design and build a converter with an independent analog control circuit, custom inductors and a PCB that I can test in the lab.

## Specifications

| Parameter | Requirement |
|---|---|
| Input voltage | 24–36 V |
| Input transient | Survive 44 V for up to 1 ms |
| Output voltage | 14 V ± 3% |
| Output power | 50–125 W, resistive load |
| Output voltage ripple | ≤ 100 mV peak-to-peak |
| Input current ripple | ≤ 50 mA peak-to-peak at the source |
| Output voltage during load steps | 14 V ± 20% |
| Efficiency | ≥ 90% across input and load range |
| Ambient temperature | -20 to +50 °C |

## Current status

Preliminary Phase 1 analytical sizing is complete. I am starting with an asynchronous buck converter to keep the gate drive simpler. This choice is provisional until complete loss, thermal and transient verification.

The provisional switching frequency is 200 kHz, output inductance is 33 µH, and input filter inductance is 10 µH. The three preliminary switching simulation stages are complete within the agreed scope, and their saved schematics and supplied results have been reviewed. The 12-condition targeted sweep met the sampled steady-state screening criteria; startup peaks remain open design risks. Phase 2 magnetic and thermal design is next. Actual component selection and full hardware verification remain deferred.

## Project files

- [Roadmap](ROADMAP.md)
- [Design report](Documentation/Design_Report.qmd)
- [Project guidelines](PROJECT_GUIDELINES.md)

I use Maple for calculations, LTspice for circuit simulation, MATLAB for modeling and control, and Altium Designer for schematic and PCB design. The report is maintained in Quarto and rendered to PDF using Typst.

## References

- [MIT OpenCourseWare, 6.622 Power Electronics, Spring 2023](https://ocw.mit.edu/courses/6-622-power-electronics-spring-2023/)
- Robert W. Erickson and Dragan Maksimović, Fundamentals of Power Electronics, 2nd edition.
- [University of Colorado Boulder, Power Electronics Specialization](https://www.coursera.org/specializations/power-electronics)

This is an independent learning and hardware design project. No hardware performance has been verified yet.
