# Module 3 authoring guide (how Tasks 1-5 were built)

Module 3 = "Inverter, Converter & Electric Motor Diagnosis", 38 lessons (3.1-3.38) in 9 tasks.
Tasks 1-5 (lessons 3.1-3.25) are on branch `m3-module`. **Base your branch on `m3-module`**, not on `main`, until it is merged.

## Brief rules (all lessons)
- Never invent specifications, values, thresholds or fault-code meanings. If a source is unclear or contradictory, say so in the lesson ("Source note") and in your report. No DTC code numbers exist in either book; do not make any up.
- Real stacked fractions, define every variable, check all arithmetic by running it in code.
- Worked examples: given / required / formula / substitution and steps / answer with unit / interpretation.
- Examples that are not from a source are labelled "(derived)" or "(illustrative)". Simulated source values stay labelled as simulated.
- No quizzes, exams, answer keys, glossaries, "next lesson" teasers or chat leftovers.
- Images: draw clean schematics in matplotlib, captioned "Prepared for this handbook". Do not reuse Book 1 or Book 2 images that are watermarked, foreign-language, or do not match the lesson. Do not use unrelated stock images.
- English, professional tone. A4 landscape, two columns, dark-green header strip, orange corner accent, footer with page number.
- Priority when in conflict: technical accuracy, then maths, then image placement, then design.
- Repo rules: one branch per task, pull request into `main` (or into `m3-module` if not yet merged); never commit extracted images or finished PDFs (`.gitignore`); do not edit another person's task file without telling them.

## Files
- `module3/common.py`, `module3/build.py`: build code. `module3/lessons_NN_MM.txt`: lesson text. Figures are Python functions in `build.py`.
- Build one task: `cd module3; python3 build.py m3_taskN.pdf $PWD/lessons_AA_BB.txt` (the PDF is a check copy, not committed). Look for "EQ FAIL" in the output: it means a line failed to render as maths.
- `pipeline/` has the parsers used for the source books; `sources/` holds both PDFs; `docs/module-3-map.md` is the overlap map with page numbers of every source lesson.
- Text of the books: `pdftotext -layout sources/Book1_... b1.txt` (pages are separated by form feed).

## Lesson markup (custom, parsed by build.py)
```
# 3.n | Title                     lesson start
## Section                        auto-numbered 3.n.m
### Sub-heading
= Label                           label line followed by "- " bullets
- bullet        1. numbered
! Label: text                     call-out box
| a | b                          table row, NO trailing pipe; first row is the header
@eq LATEX                        display equation
@where a = b; c = d              variable list, split on ';'
@chain name | caption             flow chart: lines "Title :: detail", ends with @end
@ex Title                         worked example: G: R: F: S: (repeat S: for long lines) A: I:  then @end
@fig name | caption               figure from the FIGS dict in build.py
```
## Pitfalls found (save yourself the time)
- Two tables in a row merge: put a text line between them.
- `X_abc` in plain text becomes a subscript only for ONE ASCII letter followed by letters (V_SIN, P_loss). For digits or Greek write "f1", "R0", "θe", "ωs" plainly. Plain text with other underscores leaks `_` into the PDF: after building, `pdftotext` the PDF and `grep -c "_"` must give 0.
- `@ex` A:, S:, F: lines that contain numbers and units must be LaTeX (`\ \mathrm{kW}`, `\ \%`, `\text{...}` for words). Plain text A: lines with `;` or `%` fail with "EQ FAIL". G:, R:, I: lines are plain text.
- Use `\frac`, not `\dfrac`. Use `T_{\mathrm{rel}}` (not `T_{rel}`).
- New figure functions go in `build.py` before the `FIGS=dict(` line and must be added to that dict; figure names (and @chain names) must be unique across the module. Names already used: rotors tslip bemf tspeed arbit phasemiss cmv dcdcblock candiff dq foc pre rc miller loss ntcdiv bridge sinepwm deadtime vectors flowdt rnet tau motor dcdc obcflow ctrlloop quadrants lossbar effmap resolver motortemp derate, plus Module 5 names (ntccurves chiller fridge hpmodes heat15 thermalarch modtemps affinity valve3 limits cccv heat ntc dtcfmt decision v2x bidir triangle cpcircuit pwm duty states ppcircuit commarch logic feedback contactor precharge) and chains path inv heat dclink gdpath gdsup feedback rthnet coolflow obc tq srmseq regenseq rdcchain posdiag.
- Figure labels must not overlap lines or each other. Open the PDF pages as images and look at every page.
- Figure numbers restart in each task build; Task 9 renumbers them.

## Required checks for every task
1. Every number in every worked example recomputed by a script.
2. Every page viewed as an image (tables, equations, figures, clipping, overlap).
3. `pdftotext` shows no stray `_` or backslash.
4. Source contradictions listed in the report (examples found so far: Book 1 3.20 case, -28 Nm at 4,200 rpm is 12.3 kW against a 4 kW limit; Book 1 3.18 case 125 Nm at 8,500 rpm = 111.3 kW against a 58 kW battery limit).
5. A text report: lessons and page counts, derived examples, source problems, images rejected, what could not be inspected. Do not deliver a PDF per task; the single module PDF comes from Task 9.

## Examples already used in lessons 3.1-3.25 (do not repeat them; cross-reference instead)
- 3.16-3.20: R(T) 0.050 to 0.0697 ohm; copper loss 1080 W and 1350 W (150 A, 0.020 ohm); N = 120f/P examples (200 Hz 8 poles, 300 Hz 8 poles); slip 5 % and -5 %; P = N T / 9550 examples; blended braking 300-180 = 120 Nm; MTPA and field weakening examples; 125 Nm at 8,500 rpm case.
- 3.21: 9,000 rpm 4 pole pairs 600 Hz; slip 2 %, 3 Hz; 8-pole 360 Hz 5,400 rpm case.
- 3.22: four quadrants, 3,000 rpm -100 Nm = -31.42 kW; 5,000 rpm 100 Nm = 52.36 kW; 98 % SoC 4 kW case; 97 % SoC 35 kW case; 160 J capacitor.
- 3.23: 110 kW to 104.5 kW; 3 I^2 R = 750 W; 100 kW x 0.98 x 0.95 = 93.1 kW.
- 3.24: 12-bit resolver 0.0879 degrees; 180 degrees in 0.01 s; 1,000 pulse encoder; 2,500 rpm 160/92 Nm case; 160/35 Nm cosine dropout case.
- 3.25: NTC table and B = 3,620 K; Pt1000 1385 ohm; 5 V divider 0.833 V; pump command 95 % with 0 rpm case.
- Reserved for later tasks (use them there): Book 2 5.12 winding example 0.040 ohm at 20 degrees C to 49.4 mOhm at 80 degrees C, 35 mOhm / 48 mOhm phase example, 500 V insulation example 50 MOhm, phase current 100/98/72 A (11.1 % deviation), bearing frequency 3,600 rpm = 60 Hz, and the "humming noise, 3,000 rpm, 170/130 Nm, 108 degrees C" case.
- Forward references promised by earlier lessons: 3.11 (winding tests 3.26 and 3.33, bearings 3.27, current waveform 3.32); 3.12 (bearings 3.27); 3.23 (winding tests 3.26, the 3.23 text says "Lesson 3.31 on current waveform analysis" but that lesson is 3.32 - fixed by the Task 9 owner); 3.24 and 3.25 refer back to 3.6, 3.10, 3.22.
