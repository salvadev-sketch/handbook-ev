# Module 3 overlap map (Book 1 / Book 2)

Status: consolidation step, before any building. Prepared from the source PDFs in `sources/` and the combined text in `docs/`.

**How the verdicts were set:** by lesson size, section headings, a keyword count in both books, and spot checks of matching worked examples. I have NOT yet read every lesson end to end. Each verdict is confirmed again when its task is built, and anything that changes is reported then.

## 1. Source facts that change the plan

1. **Book 1 Module 3 is 38 lessons, not 15** (PDF pages 709-1293). Lessons 3.1-3.15 are the detailed lessons. Lessons 3.16-3.38 continue after a progress report that appears in the text.
2. **Book 1 contains two lesson sequences.** Lessons 3.16-3.32 follow an OLD curriculum (for example 3.18 "Motor Control Algorithms", 3.26 "Motor Control Communication and ECU"). The text itself says an "official" list replaced it (p.~1240 area: 3.18 Electrical Noise & EMI, 3.19 Power Electronics Thermal Management, 3.20 Inverter Fault Diagnosis, 3.21-3.38 motors). Lessons 3.33-3.38 follow the official titles. The old-sequence lessons are kept by Book 1 as "supplementary", not deleted. They contain the deepest diagnostic material, so they are used, ordered by topic, not by number.
3. **Book 1 has repeated drafts.** 3.7 and 3.8 each appear 2-3 times (pp.788-827 and 803-840). Use the latest, fullest draft: 3.7 = pp.817-827, 3.8 = pp.828-840. 3.23 has a repeated heading (p.1066 and a stub). 3.25 has no title page (completion note p.1118, content from p.1104).
4. **Book 1 chat leftovers** to strip: the Module 3 opening page repeats a paragraph about high-voltage batteries copied from Module 2 (p.709); progress tables, curriculum corrections, "Lesson n completed", "Next official lesson" teasers, "Yes, I remember it" replies, stopping-point corrections (pp.~1240-1246 and after each lesson).
5. **Book 2 Module 5 has 15 lessons (5.1-5.15, pp.260-393), not 30.** No further 5.x headings exist in the text.
6. **Book 2 Module 2 "Power Electronics" is a short summary (pp.20-26, lessons 2.1-2.12).** Lessons 2.13-2.18 (knowledge check, answer key, record template, glossary, references, limitations) are dropped as instructed.
7. **Book 2 DTC lessons 9.4 (pp.707-715) and 9.5 (pp.716-724) contain NO real DTC code numbers.** They describe fault groups only. No code numbers will be invented.
8. The two books share worked examples (5 mJ at 10 kHz = 50 W; 100 Ω precharge resistor; copper temperature coefficient 0.00393). No disagreement found so far (see section 4).

## 2. Overlap map

B1 = Book 1 lesson (PDF pages). B2 = Book 2 lesson (PDF pages).

### Part A: power electronics

| # | Topic | B1 | B2 | Verdict |
|---|---|---|---|---|
| A1 | Power-electronics overview, power conversion | intro only (p.709-710) | 5.1 (260-267), 2.1 (20) | Only in Book 2 as a standalone overview |
| A2 | Traction inverter architecture and operation | 3.1 (710-718) | 5.2 (268-277), 2.3 (21) | Book 1 deeper (regen operation, safety); Book 2 adds construction and cooling summary |
| A3 | Three-phase bridge switching states | 3.16 (953-964) | part of 5.2, 5.4 | Book 1 deeper (old sequence) |
| A4 | Power semiconductors: IGBT, MOSFET, SiC | 3.2 (719-729) | 5.3 (278-285), 2.2 (20) | Book 1 deeper; Book 2 adds a gate-driver section |
| A5 | PWM, duty cycle, SVPWM, dead time | 3.4 (743-758) | 5.4 (286-293), 2.4 (21) | Book 1 deeper (SVPWM, modulation index, 3 workshop cases, scope analysis) |
| A6 | Switching and conduction losses | 3.21 (1034-1049), equations in 3.2 | 5.3, 2.4 | Book 1 deeper; same 5 mJ / 10 kHz example in both |
| A7 | DC link, ripple, precharge | 3.3 (730-742) | 5.5 (294-303), 2.5 (21) | Book 1 deeper; Book 2 adds an RC time-constant example (100 Ω x 2000 µF = 0.2 s) |
| A8 | DC-link faults, capacitor degradation | 3.23 (1066-1085) | part of 5.5 | Book 1 deeper |
| A9 | Gate drive, signals, protection | 3.24 (1086-1103) | 5.3 gate-driver section, 2.6 (22) | Book 1 deeper |
| A10 | Inverter output waveforms, phase-current distortion, harmonics | 3.25 (1104-1117) | none | Only in Book 1 |
| A11 | Phase-current control, d/q regulation | 3.17 (965-988) | part of 5.4 "Vector Control" | Book 1 deeper |
| A12 | Inverter thermal management and cooling | 3.22 (1050-1065) | 2.9 (24), part of 5.2 | Book 1 deeper |
| A13 | Overcurrent, overvoltage, desaturation protection | spread over 3.3, 3.24 | 5.5 protection section | Same content, combine |
| A14 | DC-DC converter | 3.5 (759-771) | 5.6 (304-311), 2.7 (23) | Book 1 deeper (topologies, calculations, 2 simulated cases); Book 2 adds fault list |
| A15 | Onboard charger power stages, PFC | 3.6 (772-787) | 5.7 (312-321), 2.8 (23) | Book 1 deeper overall; Book 2 more detail on power-factor correction |
| A16 | Motor-control ECU communication | 3.26 (1118-1135) | none | Only in Book 1 |
| A17 | Electrical noise and EMI | scattered (EMI filter, common-mode, shielding, dv/dt, ringing) | scattered, minimal | No dedicated lesson in either book; build only from the scattered content |

### Part B: electric motors

| # | Topic | B1 | B2 | Verdict |
|---|---|---|---|---|
| B1 | Motor fundamentals, construction, cooling | 3.7 final draft (817-827) | 5.8 (322-331) | Book 1 deeper; Book 2 adds power calculations |
| B2 | PMSM operation, torque, d/q axes, field weakening | 3.8 final draft (828-840), 3.33 official (1241-1245) | 5.9 (332-338) | Book 1 deeper; Book 2 adds back-EMF section |
| B3 | Induction motors, slip, V/f, vector control | 3.9 (841-855) | 5.10 (339-346) | Book 1 deeper |
| B4 | Switched reluctance, other motor types, comparison | 1 mention only | 5.10 SRM section and technology comparison | Only in Book 2 (BLDC: 2 mentions in Book 1, none in Book 2) |
| B5 | Torque-speed, control, MTPA, field weakening | 3.10 (856-867), 3.18 (989-1003) | 5.13 (366-372) torque command | Book 1 deeper |
| B6 | Electrical frequency, rotor speed | 3.19 (1004-1017) | part of 5.8 | Book 1 deeper |
| B7 | Resolver, rotor position, speed feedback | 3.11 (868-883), 3.27 (1136-1145) | 5.11 (347-355) | Book 1 deeper on resolver; Book 2 adds encoder detail (incremental/absolute) and calibration |
| B8 | Motor temperature sensing, thermal protection | 3.12 (884-898) | 5.12 temperature section | Book 1 deeper |
| B9 | Winding faults, insulation testing | 3.13 (899-915), 3.30 (1177-1192), 3.36 (1258-1267) | 5.12 | Three Book 1 lessons overlap each other: merge into one sequence |
| B10 | Bearings, mechanical damage | 3.14 (916-933), 3.31 (1193-1206), 3.37 (1268-1278) | 5.12 | Three Book 1 lessons overlap: merge |
| B11 | Rotor eccentricity, air gap, vibration | 3.32 (1207-1218) | 5.12 vibration | Book 1 deeper |
| B12 | Torque ripple, mechanical oscillation | old 3.33 (1219-1231) | none | Only in Book 1 (Book 1 calls it supplementary) |
| B13 | Motor noise and acoustic diagnosis | (1232-1240) | none | Only in Book 1 (supplementary) |
| B14 | Regeneration, four-quadrant operation | 3.20 (1018-1033), 3.34 (1246-1250) | 5.13 (366-372) | Book 1 deeper; merge |
| B15 | Motor losses and efficiency | 3.35 (1251-1257), sections in 3.7-3.9 | 5.8 efficiency section | Merge |
| B16 | PMSM advanced diagnosis | 3.28 (1146-1159) | 5.9 diagnostic section | Book 1 deeper |
| B17 | Induction motor advanced diagnosis | 3.29 (1160-1176) | 5.10 | Book 1 deeper |
| B18 | Motor current waveform analysis | 3.15 (934-952) | part of 5.15 | Book 1 deeper |
| B19 | E-axle and mechanical drivetrain | none | 5.14 (373-382) | Only in Book 2 |

### Part C: diagnosis

| # | Topic | B1 | B2 | Verdict |
|---|---|---|---|---|
| C1 | Inverter and motor DTC analysis | scan-tool sections inside lessons | 9.4 (707-715) | Book 2 gives the structure; Book 1 gives scan-data detail. No code numbers in either |
| C2 | DC-DC and OBC DTC analysis | scan-tool sections in 3.5, 3.6 | 9.5 (716-724) | Same as above |
| C3 | Integrated motor and inverter diagnosis | 3.38 (1279-1293) | 5.15 (383-393) | Both; merge |
| C4 | Workshop diagnostic cases | cases inside nearly every lesson (3.3 to 3.15) | 5.15, 2.11 (25) | Both; Book 2 cases are labelled fictional training scenarios and stay labelled |

## 3. Scope items the sources cannot support

The task brief lists topics the sources barely cover. Only what the sources say will be written:

- GaN devices: 1 passing mention in Book 1, none in Book 2.
- Wound-rotor motors: not in either book.
- Isolated converter topologies (LLC, phase-shifted): not in either book; flyback is mentioned 3 times in Book 1.
- Active short-circuit: not in either book.
- Shaft voltage and bearing currents: only brief mentions (Book 1 bearing damage section).

## 4. Disagreements between the books

None found so far. Checked: switching-loss example, precharge resistance, copper temperature coefficient. Book 2 uses different illustrative values from Book 1 in some worked examples (for example winding 0.040 Ω at 80 °C against Book 1's 0.050 Ω at 120 °C); these are different examples, not conflicts, and both calculate correctly. A full value cross-check runs inside each task.

## 5. To drop

- Book 2: lessons 2.13-2.18, all quizzes, answer keys, glossaries, templates.
- Book 1: all progress, curriculum-correction and "next lesson" text; earlier drafts of 3.7 and 3.8; the copied battery paragraph on p.709.
