# Module 3, Task 2 report

Lessons 3.5-3.8, built from Book 1 and Book 2 following `docs/module-3-map.md`. Code: `module3/` (`figs2.py`, `lessons_c.py`, `lessons_d.py`, `task2.py`, plus the shared `lib3.py`). Build: `python3 module3/task2.py` (writes `/home/claude/build/m3_task2.pdf`). Not for delivery: the single module PDF is delivered after the final assembly task.

## Result
- **21 pages** (task part only), **9 figures** (numbered 8-16, continuing Task 1), 4 lessons, 19 worked examples in the fixed order (given, required, formula, variables, substitution, answer, interpretation).

| Lesson | Title | Built from |
|---|---|---|
| 3.5 | Pulse Width Modulation and Inverter Control | Book 1 3.4 (pp.743-758) + Book 2 5.4.1-5.4.4 (pp.286-290) |
| 3.6 | Phase-Current Control and Field-Oriented Control | Book 1 3.17 (latest draft, pp.971-988) + Book 2 5.4.5 (pp.291-293) |
| 3.7 | Inverter Switching Losses, Conduction Losses and Efficiency Diagnosis | Book 1 3.21 (pp.1034-1049) |
| 3.8 | Gate-Driver Circuits, Gate Signals and Gate-Driver Fault Diagnosis | Book 1 3.24 (pp.1086-1103); Book 2 5.3.4 already used in Lesson 3.3.6 |

## Source errors found
1. **Book 1 p.1040 arithmetic error.** A 0.5 mOhm connection at 300 A is given as 90 W. Correct: I^2 R = 300^2 x 0.0005 = **45 W**. The handbook uses 45 W.
2. Book 1 3.17 appears twice (draft pp.965-971, full lesson pp.971-988); the later draft was used. Its Clarke-transformation equations (p.976) and the PWM equation table (p.758) were garbled and were rebuilt: I_alpha = I_U and I_beta = (I_U + 2 I_V)/sqrt(3) for a balanced three-wire system.
3. Tables that spilled into bullets were rebuilt from the page images: Book 1 pp.753-754 (PWM faults), p.1045 (diagnostic parameters), pp.1046-1047 (loss-related fault patterns), pp.1087-1088, 1095-1102 (gate driver). Three gate-driver rows (the scan-data table and the driver-against-semiconductor pairing) were partly truncated in the source and were completed from the lesson text; no values were added.
4. Book 1 pp.969-970 (module progress table and curriculum note) and the "Lesson n completed" notes were removed.

No disagreements between the books were found. Example values differ between lessons (for example IGBT conduction 180 W at 100 A in 3.7 and 360 W at 200 A in 3.3) because they illustrate the same equation with different currents; both are correct. Review at assembly whether to keep both.

## Images
All 11 source images on the lessons' pages were rejected: a battery-relay and precharge schematic (p.1035, belongs to the DC-link lesson), an ECU-programming photo (p.745), two "verified user" security-shield icons (pp.747-748), a battery cell-format photo (p.752), and cell-balancing and flyback circuits and a battery-pack data screenshot (pp.972-980). Book 2 has no images. Nine schematics and charts were drawn from the lessons' own numbers and captioned "prepared for this handbook": duty-cycle pulse trains (20/50/80 %), sinusoidal PWM, three-phase references, FOC signal flow, alpha-beta and d-q frames, switching loss against frequency (14-70 W from the source table), loss budget (1.7 kW), gate-voltage Miller plateau (qualitative) and the gate-driver signal path.

## Merged or dropped as duplicate
- Book 1 3.4 section 11 (dead time) and Book 1 3.24 section 10: covered in Lessons 3.4 and 3.8 as a reference plus the event table.
- Book 1 3.4 FOC steps and Book 2 5.4.5 vector control: merged into Lesson 3.6; Book 2's incorrect-torque-response case merged into the 3.5 torque-ripple case (its extra check, sensor excitation and signal integrity, is kept).
- Book 1 3.21 IGBT-against-SiC table and efficiency example, Book 1 3.24 terminal and function tables, desaturation basics and IGBT-against-SiC gate-driver table: already in Lessons 3.2 and 3.3.
- Book 1 3.24 U-phase case: kept as a reasoning sequence that points to the data in Lesson 3.4.
- Field weakening is introduced in 3.6.9; the dedicated official lesson (Book 1 3.33) belongs to a later task.

## Checks done and limits
- All 19 worked examples and the loss-against-frequency chart values were recomputed independently; all agree except source error 1.
- Every page rendered and inspected at 60-80 dpi; extracted text scanned for raw LaTeX, stray underscores, chat leftovers and site names (none).
- Layout fixes: worked examples break only between steps, headings stay with the figure or example that follows, small tables stay whole. Some columns end early because of this.
- Not checked: a physical print proof; figures were judged at column width from a render.
- Cross-references to Lessons 3.1-3.4 assume the final numbering; later motor lessons are referred to without numbers.
