# Module 3 hand-over prompts (one per account)

Give each account its own block below. Tasks 1-5 are done (branch `m3-module`). Each account works on ONE task and must not touch another task's lesson file.
Branch names: `m3-task6`, `m3-task7`, `m3-task8` (each created from `m3-module`), pull request into `m3-module` (or `main` once `m3-module` is merged). Task 9 starts only after Tasks 6-8 are merged.

## Prompt for Account A: Task 6 (lessons 3.26-3.30)
```
You are helping finish "Module 3: Inverter, Converter & Electric Motor Diagnosis" of the EV & Hybrid Master Technician Handbook, in the repo salvadev-sketch/handbook-ev (public). Your job is Task 6 only: lessons 3.26-3.30. Create branch m3-task6 from m3-module.

Read first, in this order: docs/module3-authoring-guide.md (rules, markup, pitfalls, checks, examples already used), docs/module-3-map.md (source page numbers), and module3/lessons_16_20.txt and module3/lessons_21_25.txt as style models.

Write module3/lessons_26_30.txt, add any new figures to module3/build.py (unique names, before the FIGS=dict line), build it with `cd module3; python3 build.py m3_task6.pdf $PWD/lessons_26_30.txt`, and check it as the guide says (script-check every number, view every page as an image, no stray underscores). Commit lessons_26_30.txt and build.py only (never PDFs or images), push the branch, open a pull request.

Lessons and sources (page numbers are PDF pages, see the map):
3.26 Winding Faults and Insulation Testing: Book 1 3.13 (pp.899-915), 3.30 (1177-1192), 3.36 (1258-1267); Book 2 5.12.1-5.12.3 (pp.356-360). The three Book 1 lessons overlap: merge into one sequence. Use the Book 2 winding resistance / temperature example, 500 V insulation example and the 100/98/72 A imbalance example here.
3.27 Bearing Faults and Mechanical Damage: Book 1 3.14 (916-933), 3.31 (1193-1206), 3.37 (1268-1278); Book 2 5.12.4 (pp.361-362), including shaft voltage and bearing current only as far as the books state it. Merge the overlapping Book 1 lessons. Use the Book 2 "humming, 3,000 rpm, 170/130 Nm, 108 C" case here (the vibration part).
3.28 Rotor Eccentricity, Air Gap and Vibration: Book 1 3.32 (1207-1218); Book 2 5.12 vibration part.
3.29 Torque Ripple and Mechanical Oscillation: Book 1 supplementary lesson (pp.1219-1231). Only in Book 1.
3.30 Motor Noise and Acoustic Diagnosis: Book 1 supplementary lesson (pp.1232-1240). Only in Book 1.

Rules: never invent specifications or fault-code meanings; label derived examples; draw your own schematics (prepared for this handbook); reject watermarked, foreign-language or mismatched source images; no quizzes or answer keys. Earlier lessons already promise: 3.11 and 3.23 point to 3.26 for winding tests and to 3.27 for bearings; honour these and do not repeat examples already used (list in the guide).

When finished, reply with a text report: lessons and page counts, derived examples, source contradictions, images rejected, checks done (maths by script, pages viewed), what could not be inspected. Do not paste tokens or secrets anywhere.
```

## Prompt for Account B: Task 7 (lessons 3.31-3.35)
```
You are helping finish "Module 3: Inverter, Converter & Electric Motor Diagnosis" of the EV & Hybrid Master Technician Handbook, in the repo salvadev-sketch/handbook-ev (public). Your job is Task 7 only: lessons 3.31-3.35. Create branch m3-task7 from m3-module.

Read first: docs/module3-authoring-guide.md, docs/module-3-map.md, and module3/lessons_16_20.txt and module3/lessons_21_25.txt as style models.

Write module3/lessons_31_35.txt, add figures to module3/build.py (unique names), build with `cd module3; python3 build.py m3_task7.pdf $PWD/lessons_31_35.txt`, check as the guide says, commit lessons_31_35.txt and build.py only, push, open a pull request.

Lessons and sources:
3.31 E-Axle and Mechanical Drivetrain: Book 2 5.14 (pp.373-382). Only in Book 2.
3.32 Motor Current Waveform Analysis: Book 1 3.15 (pp.934-952); Book 2 5.15 part and 5.12.3 only if not already used in Task 6 (coordinate: the 100/98/72 A example is reserved for lesson 3.26).
3.33 PMSM Advanced Diagnosis: Book 1 3.28 (1146-1159), Book 1 3.33 official lesson (1241-1245) and Book 2 5.9 diagnostic section (pp.332-338). Lesson 3.17 already covers PMSM construction and operation: cross-reference, do not repeat.
3.34 Induction Motor Advanced Diagnosis: Book 1 3.29 (1160-1176); Book 2 5.10 (pp.339-346). Lesson 3.18 already covers induction motor theory.
3.35 Inverter and DC-Link Fault Diagnosis: Book 1 3.23 (1066-1085) DC-link faults and capacitor degradation, Book 1 3.20 / 3.22 inverter fault material as the map shows, Book 2 9.4 (pp.707-715) inverter and motor fault groups, Book 2 5.5 protection. Lessons 3.7, 3.8 and 3.10 already cover DC link, gate drive and cooling theory: cross-reference. Book 2 9.4 has NO real DTC numbers: describe fault groups only.

Rules: never invent specifications or fault-code meanings; label derived examples; draw your own schematics; reject watermarked or mismatched images; no quizzes or answer keys. Honour the forward references in the guide (3.11 points to 3.32 for current waveform analysis and to 3.33 for winding tests).

Finish with a text report as in the guide. Do not paste tokens or secrets anywhere.
```

## Prompt for Account C: Task 8 (lessons 3.36-3.38)
```
You are helping finish "Module 3: Inverter, Converter & Electric Motor Diagnosis" of the EV & Hybrid Master Technician Handbook, in the repo salvadev-sketch/handbook-ev (public). Your job is Task 8 only: lessons 3.36-3.38. Create branch m3-task8 from m3-module.

Read first: docs/module3-authoring-guide.md, docs/module-3-map.md, and module3/lessons_21_25.txt as style model.

Write module3/lessons_36_38.txt, add figures to module3/build.py (unique names), build with `cd module3; python3 build.py m3_task8.pdf $PWD/lessons_36_38.txt`, check as the guide says, commit lessons_36_38.txt and build.py only, push, open a pull request.

Lessons and sources:
3.36 DC-DC Converter and Onboard Charger Fault Analysis: scan-tool and fault sections of Book 1 3.5 (pp.759-771) and 3.6 (pp.772-787); Book 2 9.5 (pp.716-724) fault groups, 5.6 (pp.304-311) fault list and 5.7 (pp.312-321). Lessons 3.13 and 3.14 already cover the converter and charger power stages: cross-reference. No DTC numbers exist in the sources: describe fault groups only.
3.37 Integrated Motor and Inverter Diagnosis: Book 1 3.38 (pp.1279-1293) and Book 2 5.15 (pp.383-393). Merge. Tie together the data parameters and methods introduced in lessons 3.21-3.35 by cross-reference.
3.38 Workshop Diagnostic Cases: the cases scattered in Book 1 lessons 3.3 to 3.15, Book 2 5.15 and 2.11 (p.25). Use only cases not already used as worked examples in lessons 3.1-3.35 (see the guide); keep Book 2 cases labelled as fictional training scenarios; no fabricated values.

Rules as in the guide. Finish with a text report as in the guide. Do not paste tokens or secrets anywhere.
```

## Prompt for Account D: Task 9 (assembly) - start only after Tasks 6-8 are merged
```
You are finishing "Module 3: Inverter, Converter & Electric Motor Diagnosis" of the EV & Hybrid Master Technician Handbook, in the repo salvadev-sketch/handbook-ev (public). Your job is Task 9: assembly of the single module PDF. Create branch m3-task9 from m3-module after lessons_01_05, 06_10, 11_15, 16_20, 21_25, 26_30, 31_35 and 36_38 are all present.

Read docs/module3-authoring-guide.md first. Start from module3/assemble.py (copied from the Module 5 assembly; it still has Module 5 text: docstring, cover title, FILES list, document title, output name, and a Module 5 title line in common.py near line 110). Fix all of them for Module 3, with lesson numbers 3.1-3.38 and the file list 01_05 06_10 11_15 16_20 21_25 26_30 31_35 36_38.

Required: cover page; contents page with CHECKED page numbers (build, read the page numbers back from the PDF, compare with the contents entries); continuous figure numbering across the module; a cross-reference check (every "Lesson 3.n" mentioned exists and says what is claimed; known fix: lesson 3.23 refers to 3.32 for current waveform analysis); page-by-page visual check of the whole PDF (tables, equations, figures, clipping); `pdftotext` shows no stray "_" or backslash; consolidated maths re-check by script for the examples in all lessons.

Deliver the single PDF to the user (do not commit the PDF). Final report must give: total page count; lessons included; content from the sources NOT incorporated; images rejected and why; whether maths and image placement were checked; what could not be inspected. Do not paste tokens or secrets anywhere.
```
