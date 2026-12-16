# Module 3, Task 4 report

Lessons 3.14-3.17, stacked on `m3-task3`. Code: `module3/figs4.py`, `lessons_g.py`, `lessons_h.py`, `task4.py` (shared helper `lib3.py` gained one fix, see below). Build: `export M3_IMG="$PWD/build/img3/"; python3 module3/figs.py && python3 module3/figs4.py && python3 module3/task4.py` (the earlier figure scripts are not needed for this task). Not for delivery.

## Result
- **19 pages** (task part only), **7 figures** (numbered 23-29), 4 lessons, 21 worked examples in the fixed order (given, required, formula, variables, substitution, answer, interpretation).

| Lesson | Title | Built from |
|---|---|---|
| 3.14 | DC-DC Converter Architecture, Control and Diagnosis | Book 1 3.5 (pp.759-771) + Book 2 5.6 (pp.304-312) + Book 2 2.7 (p.23) |
| 3.15 | Onboard Charger: AC-to-DC Conversion, Power Factor and Charging Control | Book 1 3.6 (pp.772-787) + Book 2 5.7 (pp.312-321) + Book 2 2.8 (p.23) |
| 3.16 | Electrical Noise, EMI and Common-Mode Effects | Only the scattered passages (see below) |
| 3.17 | Motor-Control Communication and ECU Integration | Book 1 3.26 (pp.1118-1135) |

## Lesson 3.16 (no dedicated source lesson)
Book 1's outline lists "3.18 Electrical Noise & EMI" as not started, and Book 2 has no EMI lesson. The lesson uses only these passages: Book 1 lessons 3.2 and 3.4 (switching speed, switching frequency and EMI), 3.6 (the OBC EMI filter, pp.775-776), 3.11 and 3.27 (resolver twisted pairs, shielding and noise, pp.868-883 and 1136-1145), 3.24 (gate-loop ringing and common-mode transient immunity, pp.1086-1103), 3.26 (CAN differential signalling, p.1122) and the bearing lessons (pp.916-933 and 1193-1206); Book 2 p.20-26 (noise coupling into PWM sensors), 5.3, 5.5, 5.7 and 5.12. It contains no thresholds, standards, calculations or measured values, because the sources give none. This is stated in the lesson.

## Source issues found
1. **Book 1 pp.1118-1119** begins with the end of lesson 3.25 (its summary, section 22) before 3.26 starts; removed.
2. **Case data differ between the books.** The OBC "DC works, AC fails" case appears in both: Book 1 p.787 gives OBC temperature 35 C and a 40 A battery limit, Book 2 p.321 gives 31 C and DC link 0 V. One merged table is used (31 C) and the choice is noted in the lesson. The DC-DC low-voltage case also appears twice (Book 1: 398 V, 38 C, derated; Book 2: 360 V, 45 C, 18 A); both are kept as one case plus a one-line note.
3. Truncated tables rebuilt from page text or images: Book 1 pp.768, 770 (DC-DC protection and live data), 784 (OBC faults), 1126-1129 (communication fault tables), 1134 (fault patterns); Book 2 pp.305, 307, 310, 311, 313, 314, 319, 321.
4. Book 2 p.312 holds an empty "formulas" table (formulas lost); the formulas were rebuilt from the lesson text.
5. Book 2 contains pasted image URLs and an uploaded-file token in the text (pp.304, 313, 314); removed.
6. No arithmetic errors found in these lessons; all values recalculated (see checks).
7. Power-factor example values differ between the books (Book 1: 230 V x 32 A x 0.99 = 7,286.4 W; Book 2: 230 V x 16 A x 0.98 = 3,606.4 W); both are valid examples of the same formula. Only Book 1's single-phase and three-phase examples are used (Book 2's are dropped as duplicates).

## Images
All 10 source images on the lessons' pages were rejected as unrelated: vehicle-ECU and telematics icons (p.762), two cyber-security diagrams from ESCRYPT and BIS Research (pp.764-765), a HiCom engine-ECU screenshot (Siemens SIM2K, foreign labels, p.775), a battery-module photo (p.776), an iCarsoft scan-tool photo and a Fiat ECU-info screenshot (pp.777), and three risk-assessment matrices (pp.778, 781, 783). Book 1 pp.1118-1135 contain no images. Seven schematics and charts were drawn from the lessons' own text and numbers and captioned "prepared for this handbook": DC-DC chain, voltage-drop in the feed (14.0 V, 11.9 V, 12 A, 0.175 ohm, 25.2 W), OBC chain, AC against DC fast-charging paths, EMI sources/coupling/affected circuits, control hierarchy, and requested against permitted torque (250/170 Nm and 280/165 Nm).

## Merged or dropped as duplicate
- Book 2 5.6 formulas and its example set (14 V, 100 A, 1.4 kW, 93.3 %, 3.75 A): dropped as duplicates of the Book 1 chain (14.2 V, 120 A, 94 %, 4.53 A); Book 2's key message (output current far exceeds HV input current) is kept.
- Book 2 5.6 workshop case merged with Book 1's (see above). Book 2 2.7's voltage-drop case (0.175 ohm, 25.2 W) is kept as a worked example.
- Book 2 5.7 power-factor examples kept (0.909, 0.968); its single- and three-phase examples dropped (Book 1's kept).
- Book 1 "key engineering principles" lists and Book 2 "professional technician takeaways": folded into each lesson's key points.

## Checks and limits
- All worked values recalculated (buck 12 V, boost 24 V, 1,704 W, 4.53 A, 108.8 W, 0.175 ohm / 25.2 W, 325.2 V, PF 0.909 / 0.968, 7,286.4 W, 10.97 kW, 0.55 kW, 7 kW / 20 A, 80 Nm, 115 Nm): all agree with the sources.
- Every page rendered and inspected at 60 dpi; extracted text scanned for raw LaTeX, stray underscores, chat leftovers and site names (none). Not checked: a physical print proof.
- `lib3.table()` now appends a spacer after each table, because two consecutive tables could overlap. This also affects earlier tasks' layouts slightly when rebuilt.
- Cross-references ("Lesson 3.5", "3.16", "3.17") assume the final numbering.

## Notes on Task 3 (the other account's branch `m3-task3`, not changed)
It builds (12 pages, figures 17-22) and its source cases are present, but these worked examples and cases do not come from either book and should be removed or labelled as the author's own illustrations: the ripple example (100 A pulse, 20 us, 500 uF, 4 V) and "halving the capacitance gives 8 V"; the discharge-time calculation (20 kohm, 500 uF, 360 V to 60 V, 17.9 s) and the "discharge too slow" scan-data table (218 V / 132 V / 49 V / 18 V); the degraded-interface example (252.5 W, 0.15 / 0.10 / 0.20 K/W, 123.1 C to 148.4 C); and the thermal cases with a doubled module-to-coolant difference (93 C / 128 C, 38 K / 73 K, 119.3 A / 150 A). Book 1's output-waveform lesson (3.25, pp.1104-1117) is also much shorter than the source (its twelve-row fault-isolation matrix and several diagnostic sections are reduced). Book 1 pages 730-742, 1050-1065, 1066-1085 and 1104-1117 do contain no images, as its report says.
