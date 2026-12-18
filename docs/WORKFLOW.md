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
| 5 | 2.17–2.20 contactors/precharge, HVIL, isolation, pyro/service disconnect | not started |
| 6 | 2.21–2.23 thermal management, degradation, thermal runaway | not started |
| 7 | 2.24–2.25 battery DTCs, workshop cases (reuse DTC status diagram, Book 1 p.484) | not started |
| 8 | assemble module PDF, contents, figure numbers, page-by-page checks | not started |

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

## Module 3 tasks
Plan: `docs/module-3-map.md` (two-book overlap map). Task reports: `docs/module-3-task1-report.md`, `docs/module-3-task2-report.md`.
| Task | Lessons | Status |
|---|---|---|
| 1 | 3.1-3.4 power-electronics intro, inverter architecture, power semiconductors, three-phase bridge switching | built, checked (branch `m3-task1`) |
| 2 | 3.5-3.8 PWM, phase-current control and FOC, switching and conduction losses, gate-driver circuits | built, checked (branch `m3-task2`, stacked on `m3-task1`) |
| 3 | DC link, DC-link faults, inverter protection, thermal management, output waveforms | not started |
| 4 | 3.14-3.17 DC-DC converter, onboard charger, EMI material, motor-control communication | built, checked (Claude's build on branch `m3-task4-claude`, stacked on `m3-task3`; the other account's Task 4 is on `m3-task4`) |
| 5 | Motor fundamentals, PMSM, induction, switched reluctance, motor comparison | not started |
| 6 | Torque-speed control, frequency, regeneration, losses, e-axle | not started |
| 7 | Position sensing, temperature sensing, windings, bearings, eccentricity, torque ripple, noise | not started |
| 8 | Waveform analysis, advanced PMSM and induction diagnosis, DTCs, integrated diagnosis, workshop cases | not started |
| 9 | assemble module PDF, contents, figure numbers, page-by-page checks | not started |

Source PDFs are read from `sources/` (override with `B1_PDF` / `B2_PDF`). Module 3 figures are drawn by `module3/figs.py` (`M3_IMG` sets the output folder).
