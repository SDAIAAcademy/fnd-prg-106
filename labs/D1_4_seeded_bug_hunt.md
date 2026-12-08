---
course: "Code Reading and Debugging without Assistance"
code: "FND-PRG-106"
version: "2027.1.0"
lab: "1.4"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-106/labs/D1_4_seeded_bug_hunt.html"
---

# Lab 1.4 · Seeded-bug hunt in a synthetic sensor-data codebase

Three bug reports traced to their defects, each fixed, guarded by a regression check and logged

Day 1 · Session 4: Reproduce, shrink, isolate, fix

### Goal

Three bug reports have reached the data analyst. Find the defects behind them with the method: reproduce, shrink, isolate, hypothesise, test, fix, and add a regression check. Keep a log as you go: it is the debugging log your trainer assesses, as it stands at the end of this session.

## What you need

- The lab workspace: `uv run lab.py start 1.4` writes the report codebase with seeded defects, `BUG_REPORTS.md` and `DEBUG_LOG.md`
- AI policy: **off**. No assistant, no tutor. Prints, small experiments and reading are your tools; the debugger comes on Day 2
- The log template in `DEBUG_LOG.md`: one entry per defect, every field filled, wrong hypotheses kept

### Reproduce each report with one command 8 min

```bash
# file: terminal
cd 1.4
uv run python -m ghreport data/2026-10-14
uv run python -m ghreport data/2026-10-14/GH-B.csv
uv run python run_checks.py
```

Write the symptom and the command that shows it every time into the log before you change anything.

### Shrink each failing case 8 min

Find the smallest input that still fails: one file instead of six, a few rows instead of 96. Copy the header and the rows you need into a small file, or build rows by hand with the `row()` helper in `checks/check_basics.py`.

### Hypothesise and test, by halving 16 min

Write a hypothesis, then the one experiment that could prove it wrong. Halve the input (which half of the files, which half of the rows) and halve the code (does the fault exist after `read_rows`? after `clean_rows`?) until one line is left. Log each test and what it showed, kept or ruled out.

### Regression check first, then the fix 12 min

For each defect, write a function `check_...` in `checks/check_regressions.py` that builds the shrunk case and asserts what the report should say. Run it and see it fail. Then fix the code and see it pass.

### Run everything, finish the log, check 6 min

```bash
# file: terminal
uv run python run_checks.py
uv run python -m ghreport data/2026-10-14
cd ..
uv run lab.py check 1.4
```

The check runs your regression checks against the code you started from (each must fail there) and against yours (each must pass), and compares the day's report with what the bug reports expect. It never shows the expected report.

### ✱ Stretch

Run each of the six files alone: which defect shows in every file, which in one only, and what does that mean for testing on one file?

## Check yourself

1. Which of your hypotheses did a test rule out, and what did the test show?
2. Why must a regression check fail on the code before the fix?
3. Two reports might share a cause. How did you decide whether they did?
