# EV & Hybrid Master Technician Handbook – build pipeline

Rebuilds each handbook module as ONE A4-landscape, two-column PDF from two source books
(Book 1: "EV & Hybrid Technician Notes"; Book 2: "EV & Hybrid Master Technician Handbook").

**Private repository.** `sources/` holds the two source books (Book 1 and Book 2); only invited collaborators may access them.
Book 1 contains third-party images, so keep this repo private. Do not commit extracted images or finished PDFs (see `.gitignore`).

## Layout
- `sources/` the two source PDFs the build reads from.
- `pipeline/` shared tools: source parsing, equation rendering (stacked fractions), page layout.
- `module1/` Module 1 build (Electrical Principles, Measurement & Diagnosis) – delivered, 121 pages.
- `module2/` Module 2 build (High-Voltage Battery Systems & Battery Diagnosis), one file per task.
- `docs/WORKFLOW.md` task list, rules, who is working on what.

## Rules (from the project brief)
1. Technical accuracy first, correct mathematics second, correct image placement third, design fourth.
2. Fractions: numerator above, denominator below. Every equation kept together, variables defined.
3. Images only where they support the nearby explanation; each caption stays with its image; figures numbered sequentially; no repeated photo within a module; report unusable images.
4. Never invent specifications or values. Report unclear or contradictory source content.
5. No quizzes or answer keys.
6. Each module is built in tasks. The finished PDF is delivered ONCE, at the end of the module.
