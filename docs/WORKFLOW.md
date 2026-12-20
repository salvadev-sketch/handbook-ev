# Workflow

## Branches
One branch per task: `m2-task5`, `m2-task6` ... Open a pull request into `main` when the task
builds and has been checked. Do not edit another person's task file without telling them.

## Module 2 tasks
| Task | Lessons | Status |
|---|---|---|
| 1 | 2.1–2.3 architecture, electrochemistry, cell construction | built, checked |
| 2 | 2.4–2.8 chemistries, formats, packs, series/parallel, V/Ah/kWh/kW | built, checked |
| 3 | 2.9–2.12 SoC, SoH, SoP, internal resistance | built, checked |
| 4 | 2.13–2.16 imbalance, balancing, BMS, sensors | built, checked |
| 5 | 2.17–2.20 contactors/precharge, HVIL, isolation, pyro/service disconnect | built, checked |
| 6 | 2.21–2.23 thermal management, degradation, thermal runaway | built, checked. 2.23 repaired: the second draft (pp.673-678) holds no new content; conversation URL and repeated 3.5 block removed, 3.5 back in order, early-draft passages restored |
| 7 | 2.24–2.25 battery DTCs, workshop cases (DTC status diagram: Book 1 p.481, file b1-481-000) | built and checked; task7.py must be re-created (lost in a sandbox reset) |
| 8 | compare Book 2 Modules 1 and 4 against Module 2; add unique content: new lessons 2.26 (Book 2 4.12 inspection/repair/reconditioning) and 2.27 (4.13.4-4.13.5 damaged battery and emergency response), plus section 4.2.5 solid-state technology in lesson 2.4 | analysis done, not built |
| 9 | assemble module PDF, contents, figure numbers, page-by-page checks | not started |

## Per-task checklist
- [ ] Every equation mapped to LaTeX (no raw/flattened fractions); arithmetic re-checked against source numbers
- [ ] Broken source tables rebuilt (overflow bullets after a table are a known source defect)
- [ ] Chat artefacts removed (planning text, site names, conversation URLs)
- [ ] Images: relevance checked, caption written, no foreign-language or watermarked images
- [ ] Rendered pages inspected (tables, equations, figures)
- [ ] Notes listing unused content and image problems added to the task report

## Known source problems
- Book 1 repeats lessons in several drafts; use the latest, fullest draft.
- Many Book 1 images do not match the lesson they sit in; use only relevant ones.
- Book 2 equations arrive as raw LaTeX with lost symbols; rebuild from context.
- Paths in the scripts point at a local working folder; adjust `SRC` / image paths for your machine.
