# Module 3, Task 1 report

Lessons 3.1-3.4, built from Book 1 and Book 2 following `docs/module-3-map.md`. Code: `module3/` (`figs.py`, `lib3.py`, `lessons_a.py`, `lessons_b.py`, `task1.py`). Build: `python3 module3/task1.py` (needs `sources/` PDFs; writes `/home/claude/build/m3_task1.pdf`). Not for delivery: the single module PDF is delivered after the final assembly task.

## Result
- **20 pages** (task part only, no cover or contents page), **7 figures**, all equations as stacked fractions, 15 worked examples in the fixed order (given, required, formula, variables, substitution, answer, interpretation).

| Lesson | Title | Built from |
|---|---|---|
| 3.1 | Introduction to EV Power Electronics | Book 2 5.1 (pp.260-267) |
| 3.2 | Traction Inverter Architecture and Operation | Book 1 3.1 (pp.710-718) + Book 2 5.2 (pp.268-277) |
| 3.3 | Power Semiconductor Devices: IGBT, MOSFET and SiC | Book 1 3.2 (pp.719-729) + Book 2 5.3 (pp.278-285) |
| 3.4 | Three-Phase Bridge Switching, Commutation and Fault Diagnosis | Book 1 3.16 (pp.953-964) + Book 2 5.2.3 |

## Source errors found
1. **Book 1 p.960 arithmetic error.** Energy in a 200 uH phase at 100 A is given as 10 J (written "0.001 x 10,000"). Correct: 1/2 x 0.0002 x 100^2 = **1 J**. The handbook uses 1 J.
2. **Poles against pole pairs.** Book 1 uses N_s = 120f/P (P = poles); Book 2 uses N_s = 60f/p (p = pole pairs). Both are correct; the handbook states both and the equivalence P = 2p.
3. Book 1 p.717 (fault table merged with the next heading and case text), p.724 (comparison table spilled into bullets) and Book 2 p.268 (formula table with empty cells) were rebuilt from the page images.
4. Chat leftovers removed: "Lesson n completed", "Next official lesson", "Module 5 progress", learning-objective teasers, site names under images (electricalacademia.com, link.springer.com, ic-components.com, e2e.ti.com, analog.com).

## Images
All 7 source images on the four lessons' pages were rejected as unrelated: p.711 ECU-flashing bench (K-TAG), p.715 technician with scan tool on a VW ID, p.716 PCM software-update dialog, p.954 battery pack modules, p.955 charge curve (CC/CV), p.958 discharge curve with Chinese labels, p.960 BMS voltage-monitor circuit board. Book 2 has no images. Seven schematics were drawn from the lessons' own text and are captioned "prepared for this handbook": HV energy paths, drive power path, inverter assemblies, heat path, IGBT/MOSFET symbols, three-phase bridge, dead-time timing. They carry no numeric values.

## Merged or dropped as duplicate
- Book 2 5.2 overtemperature case (pump feedback 0 rpm) merged into the Book 1 case in 3.2; its extra checks (compare inlet and outlet coolant temperature, pump command against feedback) are kept.
- Book 2 5.3 W-phase current-imbalance case dropped: it repeats the pattern of the 3.3 case and the 3.4 U-phase case. It can be restored as an extra case in the DTC and workshop-case task.
- Book 2 5.1.3 DC/AC conversion, Book 2 key-terms tables, "Official lesson structure" lists, Book 1 learning objectives and the "technical scope" table on p.710: dropped as duplicate or planning text.
- PWM, dead time, duty cycle: introduced in 3.2 and 3.4; the dedicated PWM lesson (Task 2) develops them.

## Checks done and limits
- Every worked example recalculated against its source numbers (all agree except item 1 above).
- Every page rendered and inspected at 60-80 dpi: stacked fractions, tables, figure/caption pairs, no overlaps, no raw LaTeX or underscores in the extracted text.
- Not checked: a physical print proof; figure legibility at true print size was judged from a 5.3 inch column-width render. Some columns end early because worked examples and tables are kept whole.
- Cross-references ("Lesson 3.3") assume the final numbering 3.1-3.4; recheck at assembly.
