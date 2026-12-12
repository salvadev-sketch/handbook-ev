# Module 4 overlap map (Book 1 / Book 2)

Status: consolidation step, nothing built yet.
Basis: lesson headings, section headings, keyword counts, and spot checks of equations, values and DTC codes. The lessons have NOT been read end to end; each verdict is re-confirmed when its task is built.
B1 = Book 1 (PDF pages). B2 = Book 2 (PDF pages). Lessons sharing a boundary page are listed with that page in both.

## 1. Source facts that differ from the brief
1. B1 Module 4 has 28 lessons (4.1-4.28), pp.1294-1679.
2. B2 Module 6 has 13 numbered lessons (6.1-6.13, pp.394-460), not 24.
3. B2 lesson 6.9 (Hybrid Control Systems and Sensors) has no heading or body: it is only announced (pp.431, 436). B1 4.23-4.24 and B2 6.10 cover the subject.
4. B2 6.8 appears twice (pp.427-431 and 432-436, about 88% alike). Merge.
5. B1 4.5 has two drafts: pp.1347-1364 (fuller) and pp.1379-1390 ("lighter version"). Use the fuller one, add anything unique from the later one.
6. B1 4.28 has two drafts: pp.1663-1674 (fuller) and pp.1674-1679 (shorter).

## 2. Overlap map
| # | Topic | Book 1 | Book 2 | Verdict |
|---|---|---|---|---|
| 1 | Introduction, components, power paths | 4.1 (1294-1306) | 6.1 (394-397) | Book 1 deeper |
| 2 | Mild hybrid, BSG/ISG, 48 V | 4.2 (1306-1321) | 6.2.1 (397), 6.12.1-6.12.2 (447-450); 3.13.2 (126-134) | Book 1 deeper; B2 adds converter efficiency example and ISG |
| 3 | Full hybrid | 4.3 (1321-1333) | 6.2.2 (398) | Book 1 deeper |
| 4 | Plug-in hybrid, charging, CD/CS, range | 4.4 (1333-1347) | 6.2.3 (399) | Book 1 deeper |
| 5 | Series hybrid | 4.5 (1347-1364, 1379-1390) | 6.2.4 (400) | Book 1 deeper |
| 6 | Parallel hybrid | 4.6 (1365-1379) | 6.2.5 (400-402) | Book 1 deeper |
| 7 | Series-parallel hybrid | 4.7 (1390-1403) | 6.2.5 (400-402) | Book 1 deeper |
| 8 | Power split, speed/torque relations | 4.8 (1403-1415) | 6.3 (402-406) | Book 1 deeper; B2 adds torque ratio and a 30/70-tooth example |
| 9 | Power-flow fundamentals | 4.9 (1415-1428) | 6.1.4 (395), 6.7.3-6.7.4 (425) | Book 1 deeper |
| 10 | Transaxle, clutches, reduction gear, differential | 4.10 (1428-1438) | 6.8 (427-436); 5.14 (373-382) | Book 2 adds clutch and mechanical diagnosis depth; merge |
| 11 | Planetary gearsets | 4.11 (1438-1448) | 6.3.1-6.3.2, 6.8.2 | Book 1 deeper |
| 12 | Motor-generators, MG1/MG2 | 4.12 (1448-1461) | 6.4 (406-410) | Same core; B2 adds power calculation and diagnosis table |
| 13 | Engine starting by motor-generator | 4.13 (1461-1473) | 6.7.1 (423) | Book 1 deeper |
| 14 | Torque blending | 4.14 (1473-1486) | 6.7.2 (424) | Book 1 deeper |
| 15 | Launch and creep | 4.15 (1486-1499) | none dedicated | Only in Book 1 |
| 16 | Low-speed electric drive | 4.16 (1499-1512) | 6.7.3 (425) | Book 1 deeper |
| 17 | Acceleration power flow | 4.17 (1512-1524) | 6.7.4 (425) | Book 1 deeper |
| 18 | Cruising and engine operation | 4.18 (1524-1536) | none dedicated | Only in Book 1 |
| 19 | Regenerative braking, brake blending | 4.19 (1536-1547) | 5.13 (366-372) | Book 1 deeper |
| 20 | Charging during operation | 4.20 (1547-1558) | 6.7.5 (426) | Book 1 deeper |
| 21 | Energy management, drive modes | 4.21 (1558-1575) | 6.1.3 (395), 6.7.5 (426) | Book 1 deeper |
| 22 | Engine stop-start | 4.22 (1575-1589) | 6.7.1 (423) | Book 1 deeper |
| 23 | Control units and communication | 4.23 (1589-1603) | 6.10 (436-441) | Book 1 deeper; B2 adds network diagnosis |
| 24 | Sensors and actuators | 4.24 (1603-1625) | none (6.9 missing) | Only in Book 1 |
| 25 | DTC diagnosis | 4.25 (1625-1638) | 9.7 (735-743) | Both strong; merge |
| 26 | Live-data interpretation | 4.26 (1638-1650) | tables in 6.4.5, 6.5.5 | Book 1 deeper |
| 27 | Powertrain fault diagnosis | 4.27 (1650-1663) | 6.13 (454-460) | Both; merge |
| 28 | Workshop cases | 4.28 (1663-1679) | 6.13 (454-460) | Book 1 deeper; B2 adds procedures and verification |
| 29 | Hybrid battery (NiMH, Li-ion, BMS, SoC/SoH) | only inside other lessons | 6.5 (410-416) | Only in Book 2 as a lesson; NiMH only in B2 |
| 30 | Hybrid inverter, boost converter, HV distribution | inverter only inside lessons | 6.6 (416-423) | Only in Book 2 as a lesson; boost converter only in B2 |
| 31 | Thermal management | sections in 4.19-4.21 | 6.11 (441-447) | Book 2 deeper |
| 32 | 12 V system and DC-DC | sections (mainly 4.2) | 5.6 (304-311), 3.x (99-134), 6.12.1 | No dedicated hybrid lesson; assemble from both |

## 3. Additions from other Book 2 modules (checked at build time)
3.13.2 (48 V mild hybrid), 5.6 (DC-DC), 5.13 (regeneration), 5.14 (e-axle mechanics), 9.7 (hybrid DTCs). Only hybrid-relevant passages will be used.

## 4. Disagreements and items to watch
No conflicting value or procedure found in the spot checks.
- Planetary examples use 30/78 teeth (B1 pp.1397, 1406, 1442) and 30/70 (B2 pp.404-405). Different examples; arithmetic checked (4,920, 4,100, 1,000 and 142.9 rpm).
- P0A80 is worded differently: B2 p.840 "Replace Hybrid Battery Pack"; B2 p.841 "Battery Pack Deterioration" (labelled illustrative); B1 p.1626 deterioration/performance. Will be presented as manufacturer-dependent.

## 5. To drop
- B2 6.12.3-6.12.5 (fuel cell / hydrogen): outside the module scope (owner to confirm).
- Duplicate drafts; completion, progress and "next lesson" notes; image link fragments (e.g. B2 pp.403, 449); the "Correction:" note on B2 p.405 (the corrected value 142.9 rpm is kept); quizzes, answer keys, glossaries, templates.
