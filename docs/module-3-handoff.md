# Module 3 handoff: prompt for the next assistant

Copy everything below the line into the other account, and give it access to this repository (collaborator invite, or its own short-lived fine-grained token with Contents read and write on this repo only). Never commit a token.

---

You are finishing **Module 3 – Inverter, Converter & Electric Motor Diagnosis** of the EV & Hybrid Master Technician Handbook, in the private repo `github.com/salvadev-sketch/handbook-ev`.

## Read first
`README.md`, `docs/WORKFLOW.md`, `docs/module-3-map.md` (two-book overlap map), `docs/module-3-task1-report.md` to `task3-report.md`, then `module3/`. The task reports and Tasks 1-5 are on branch **`m3-task5`** (it contains Tasks 1-4 too), not on `main`. Start your work from it: `git checkout -b m3-task6 origin/m3-task5`.

## Status
| Task | Content | State |
|---|---|---|
| 1 | Lessons 3.1-3.4, figures 1-7 | done |
| 2 | Lessons 3.5-3.8, figures 8-16 | done |
| 3 | Lessons 3.9-3.13 (12 pages), figures 17-22 | done |
| 4 | Lessons 3.14-3.17 (DC-DC, onboard charger, EMI, motor-control communication; 11 pages), figures 23-28 | done, branch `m3-task4` |
| 5 | Lessons 3.18-3.21 (motor fundamentals, PMSM, induction, switched reluctance and comparison; 14 pages), figures 29-41 | done, branch `m3-task5` |
| 6 | Torque-speed control, frequency, regeneration, losses, e-axle | **next** |
| 7 | Position and temperature sensing, windings, bearings, eccentricity, torque ripple, noise | to do |
| 8 | Waveform analysis, advanced PMSM and induction diagnosis, DTCs, integrated diagnosis, workshop cases | to do |
| 9 | Assemble ONE PDF with contents, sequential figures and page checks | to do |

Number new lessons on from 3.22 and figures on from 42.

## Which Task 4 to use (owner's decision)
Two builds of Lessons 3.14-3.17 exist. The owner chose the one on branch **`m3-task4-claude`** (19 pages, figures 23-29, every worked example in the full seven-step form with all variables defined, one lesson per page start) over the one on `m3-task4`. This does not change your work: keep building Tasks 6-8 on `m3-task5` as planned. At Task 9, assemble Lessons 3.14-3.17 from `m3-task4-claude` instead of `m3-task4`; the assembler renumbers figures, so the 23-28 against 23-29 difference does not matter. Its report `docs/module-3-task4-report.md` also lists problems found in the Task 3 build (worked examples and cases that are in neither book, and a shortened output-waveform lesson); fix or label them before assembly.

## Source pages (B1 = Book 1 PDF pages, B2 = Book 2 PDF pages, both in `sources/`)
- **Task 5:** fundamentals B1 817-827 (latest draft), B2 322-331. PMSM B1 828-840 and 1241-1245, B2 332-338. Induction B1 841-855, B2 339-346. Switched reluctance and comparison B2 339-346.
- **Task 6:** torque-speed and control B1 856-867 and 989-1003. Frequency B1 1004-1017. Regeneration B1 1018-1033 and 1246-1250, B2 366-372. Losses B1 1251-1257. E-axle B2 373-382.
- **Task 7:** resolver B1 868-883 and 1136-1145, B2 347-355. Temperature B1 884-898. Windings B1 899-915, 1177-1192, 1258-1267. Bearings B1 916-933, 1193-1206, 1268-1278. Eccentricity B1 1207-1218. Torque ripple B1 1219-1231. Noise B1 1232-1240.
- **Task 8:** waveforms B1 934-952. PMSM diagnosis B1 1146-1159. Induction diagnosis B1 1160-1176. Integrated B1 1279-1293, B2 383-393. DTCs B2 707-724 (they contain NO real code numbers; invent none).

## How to work
1. One task at a time. Report in **text only** (lessons, page count, fixes, images used or rejected, limits), then **wait for the owner to confirm**. Deliver no PDF until the whole module is finished.
2. Follow the pattern of `module3/lessons_e.py` and `task3.py` (helpers in `lib3.py`: h1, h2, p, bl, nl, table, calc, case, box, fig, eq). Diagrams go in a `figsN.py` like `figs3.py`.
3. Accuracy first, then maths, image placement, design. Never invent specifications or values; flag conflicts between the books with both page numbers. No quizzes or answer keys. Label workshop data as simulated.
4. Worked calculations: given, required, formula, variables, substitution, answer with unit, interpretation. Recheck every result.
5. Check every source image against its lesson; reject unrelated, foreign-language or watermarked ones and report them.
6. Commit each task on its own branch `m3-taskN`, stacked on the previous one, with `docs/module-3-taskN-report.md`. Do not commit PDFs or extracted images.

## Build
```
pip install -r requirements.txt
export M3_IMG="$PWD/build/img3/"   # keep the trailing slash
mkdir -p "$M3_IMG"
python3 module3/figs.py && python3 module3/figs2.py && python3 module3/figs3.py && python3 module3/figs4.py && python3 module3/figs5.py
python3 module3/task5.py           # writes under /home/claude/build/
```

## Known traps
- **Book 1 stores its pictures about 700 pages after the text they belong to** (motor images pp.1524-1589, converter and charger images pp.1461-1486, resolver and sensor images pp.1589-1625, winding-damage images pp.1625+). "No images on these pages" is wrong: search those ranges with `pdfimages -list` and match each picture to its lesson. `module3/figs5.py` shows how to extract and pick them. Tasks 3 and 4 used drawn figures only and can be revisited with source images.
- Book 1 repeats drafts and contains chat leftovers; two lesson sequences exist (see the map).
- Book 2 equations are raw LaTeX with lost symbols; rebuild them from context.
- Two tables with no flowable between them can overlap or merge; render the pages and look at them.
- An equation such as `THD_V=` can be split in two by the equation helper; wrap the name in `\mathrm{}`.
- For Task 9, `module4/assemble.py` on `main` is a working model (contents page, renumbering, no blank last page). Also check cross-references such as "Lesson 3.x".
