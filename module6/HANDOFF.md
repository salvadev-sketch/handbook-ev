# Module 6 handoff (status: 20 December 2026)

Title: **MODULE 6 – ELECTRONICS, NETWORKS, PROGRAMMING, SECURITY & ADAS**
Deliverable: ONE professional A4-landscape PDF, only when the whole module is finished.

## Owner's rules (from the original brief)
- Sources: Book 1 (Module 6 is about pp. 2107–2872; later pages are chat leftovers) and Book 2.
- Combine, remove duplication, keep all important technical content. Not a page copy. Use the fuller explanation
  and add the other book's extras once. Do not invent lessons.
- Work one task at a time. After each, report **in text only**: lessons covered, page count, fixes, images used or
  rejected, limits. **Wait for the owner's "go".** Do not deliver a PDF before the module is complete.
- Never invent specifications, measurements, bus timings, voltages, protocol values or standard clauses.
  If a source is unclear or contradicts itself, say so.
- Real stacked fractions; every variable defined; arithmetic checked. Worked calculations: given, required,
  formula, substitution, steps, answer with unit, interpretation.
- Images sit beside the explanation they support, captioned, numbered sequentially, no repeats. Reject unrelated,
  foreign-language, watermarked or decorative images and report each. Own schematics only from lesson numbers,
  labelled "prepared for this handbook".
- No quizzes or exams. Professional English, consistent terminology.
- Design: two columns, dense but readable, dark-green header strip (handbook title left, module title right),
  orange corner accent, consistent footer and page numbers, aligned tables.
- Final QC: equations, tables, figures with captions, no overlap or empty pages, lesson order, contents page
  numbers. State what could not be inspected. Report page count, lessons, content not incorporated, images
  rejected, and whether maths and image placement were checked.
- Priority: technical accuracy, maths, image placement, design.

## Owner decisions
- Include Book 2 brake-by-wire / steer-by-wire / suspension (8.11–8.12) as a short chapter.
- Renumber chapters at final assembly so there are no gaps (update in-text cross-references too).

## Done (built and checked at reduced page size)
| Task | Lessons | Book 2 | Pages |
|---|---|---|---|
| 1 | 6.1–6.4 | 8.1 | 11 |
| 2 | 6.5, 6.6, 6.7, 6.9 | – | 8 |
| 3 | 6.10, 6.13–6.16 | 6.10.5 | 7 |
| 4 | 6.17–6.20 | 9.9 | 6 |
| 5 | 6.21–6.26 | – | 8 |
| 6 | 6.27–6.30, 6.41, 6.42 | 8.2, 8.8 | 6 |
| 7 | 6.31–6.33, 6.38–6.40, OTA (chapter "6.39A") | 8.3–8.5 | 7 |
| 8 | 6.34–6.37, 6.43 | 9.10 | 6 |
| 9 | 6.44–6.49 (oscilloscope, sensors, actuators, power output and voltage drop, grounding and shared supplies, EMI) | 9.11 (sensor DTC categories only) | 9 |
| 10 | 6.50–6.53 (data logging and event records, decision trees and evidence, intermittent faults, fault signatures) | – | 8 |
| 11 | 6.54, 6.55, 6.57, 6.58, 6.59, 6.60, 6.64, immobilisers (chapter "6.64A") | 8.6, 8.7 | 14 |
| 12 | 6.56, 6.61, 6.62, 6.63, 6.65, 6.66, 6.67, 6.68, 6.68A (security testing), 6.69 | – | 17 |

Total so far: 107 pages (task page counts as built on this branch).

## Remaining
| Task | Lessons (Book 1 pages) | Book 2 (PDF pages, approx.) |
|---|---|---|
| 13 | ADAS and chassis (Book 1 has no ADAS lessons) | 8.9 (631), 8.10 (647), 8.11 (655), 8.12 (665), 8.13 (673–682), 9.13 (791–801) |
| 14 | Final assembly: contents, renumbering, cross-references, figure numbers, page-by-page QC | |

## Task 9 notes
- Book 1 pp.2547-2551 repeat part of 6.48 under the 6.49 heading (duplicate draft); used once.
- Book 2 9.11 mostly repeats 6.45/6.47/6.48; only its sensor DTC categories and range/performance table were added (in 6.45).
- No Book 1 images used: every figure in 6.44-6.49 carries a third-party website name. Four new schematics added to `common.py` (duty, hbridge, sharedref, emipath), figures 35-38. Image p366 (EMI choke) not used.
- French glossaries and chat leftovers dropped. Earlier schematics (driver types, flyback, ground drop, brownout) are referred to as "earlier in this module"; fix wording at final assembly.

## Task 10 notes
- 6.50-6.53 overlap earlier chapters (voltage drop, ground offset, PWM duty, CAN levels, scope triggers): kept short and cross-referenced (6.44, 6.47, 6.48) instead of repeating. Cross-references use the current numbers; renumber at final assembly.
- Book 1 6.53 signature matrix (p.2620-2621) is garbled in the source; rebuilt as a clean table from its content. Stray text "Operation CHARM" in 6.53 dropped. Copper example recomputed: 0.20 x (1 + 0.00393 x 60) = 0.247 ohm (+23.6 %).
- No Book 1 images used (all carry third-party website names). Three new schematics: prepost, dectree, eventline (figures 39-41).
- Fixed in task 9: raw underscores (V_diff etc.) in running text.

## Task 11 notes
- 6.54–6.64 repeat each other heavily; each chapter keeps only what the others do not teach and cross-refers (6.31/6.38/6.39A for programming, 6.16 for gateways, 6.34 for UDS, 6.42 for functional safety).
- Written at a defensive level: no attack procedures, key-extraction or bypass methods; standards named only as in the sources (no clause numbers). Risk matrix and 4x5=20 score are labelled illustrative.
- Book 2 8.6 (immobilisers, keys) became chapter "6.64A"; 8.7 added a threat table, a checksum/hash/signature comparison, UN R156 and a charging-ECU assessment example.
- Misplaced Book 1 images from pp. 2640–2705 were moved to the chapters they fit: PWM (6.3.5), fetch-execute (6.4.5), watchdog (6.7.2), CAN frame (6.10.4), CAN FD control field (6.19.1), fail-operational (6.28.3), AUTOSAR (6.30.1), interrupts (6.41.2), CRC (6.40.2), ECC (6.40.3).
- Rejected there: p2659_0 boot memory map (labels a 16 kB bootloader at 0x8000-0x8FFF, which is only 4 kB), p2695_0 AI-style infographic, p2657_0 and p2558_0 Bulgarian ADC slide, p2692_0/p2690_1 tool-maker marketing, p2531 German, p2534_0 website mark, p2654_0/2654_2 vendor scope/tool screens, p596 standards chain (unverifiable claims).
- Held for Task 12: p581 and p582 attack-path graphics, p592 and p593 ISO/SAE 21434 graphics.

## Task 12 notes
- Source lessons 6.56 and 6.65 are both about intrusion detection; 6.61 repeats UDS (6.34); 6.62 and 6.66 both cover evidence handling; 6.67 and the first 6.68 both cover patching; 6.63 and 6.69 both cover TARA. Each chapter keeps only what the others do not teach and cross-refers.
- The two lessons labelled 6.68 became "6.68" (risk-based remediation, validation) and "6.68A" (security testing). Chapter 6.68A stays at the authorised test-planning level: scope, safety, test cases, evidence, retesting. No exploit or bypass steps.
- Source 6.63 says risk is not simply likelihood x impact, while 6.55 uses that product as a teaching score; both are kept and labelled illustrative.
- 6.66 evidence trace: the source's raw CAN bytes do not match its decoded values (it says so). Only the idea is kept, with no trace table.
- The source's closing "module complete / export to PDF" chat text and French vocabulary tables were removed.
- Image used: p581 attack-path example (Figure in 6.63). Rejected: p592 (labels clause 11 as Production, which looks wrong against the standard's numbering), p593 and p596 (infographics with unverifiable statements), p582 (attack-flow narrative adds nothing defensive).

## Source findings
- 6.8, 6.11, 6.12 are missing (6.13 refers back to 6.12 on signal decoding).
- 6.19 has two CAN FD drafts (merged). 6.20 is a different lesson (powertrain CAN) with its title page lost.
- 6.29 survives only as sections 9–12; title supplied by us.
- The second "6.48" is really 6.49 (EMI). Two different lessons are labelled 6.68.
- 6.5 case: P0113 "circuit high" does not obviously follow from a collapsed 5 V reference (cautioned in text).
- 6.43: U0293 / U0155 descriptions conflict with 6.17 (cautioned in text).
- 6.33: "half pressed" pedal 1.50 V is not midway between 0.50 and 4.50 V (noted in text).
- ADC: sources use both /4095 and /4096 (explained in 6.4.4). Flash vs EEPROM placement varies (stated as design dependent).
- 6.9 CRC example lost its value (no number invented).
- Defects to strip: chat text, image-search code, chat URLs, site names, French glossaries, broken tables,
  flattened equations; Book 2 has raw LaTeX and leaked image URLs.

## Images held for later tasks (Book 1 page numbers; check each before use)
- Task 9: p366 EMI choke diagram (it is for a USB/1394 supply, so check relevance).
- Task 11/12: p554, p558 attack surface; p560, p562, p565 board photos (p560 carries a brand logo);
  p568, p582 gateway/attack-path graphics; p592, p593, p596 ISO/SAE 21434 and standards graphics;
  p605 (two), p606, p610 secure boot and digital signature diagrams.
- Already rejected: p365 (Turkish), p520 and p603 (website marks), p525 (AI mark), p571 (Japanese),
  p604 upper-right photo "p604_1" (Polish), p607 (TechTerms mark), p600_0 (vendor mark).

## Limits of the work so far
- No line-by-line check that nothing was omitted from the sources.
- Pages inspected mostly at reduced size; small labels in a few photo figures may be hard to read in print.

## How to build and edit
    pip install -r requirements.txt pymupdf
    sh module6/build.sh 8               # -> module6/out/task8_check.pdf

`taskN.md` holds the text, `taskN.py` builds it, `common.py` is the renderer and the drawn schematics
(it reuses `pipeline/gen.py` and `eq.py`). `taskN.py` also builds earlier tasks first so figure numbers continue.
Markup: `#`/`##`/`###` headings; `|a|b` table rows (first row is the header; **leave a blank line between two
tables**); `+` numbered step; `-` bullet; `>` caution box; `$$` LaTeX equation; `!img:pPAGE_K caption` (extracted from Book 1 at build time by `extract_images.py`);
`!name caption` for a schematic defined in `common.draw()`.
The final assembly script (contents page, single PDF) still has to be written; `module2/task8.py` is the model.
