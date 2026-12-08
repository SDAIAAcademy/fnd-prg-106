---
course: "Code Reading and Debugging without Assistance"
code: "FND-PRG-106"
version: "2027.1.0"
lab: "2.1"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-106/labs/D2_1_bisect.html"
---

# Lab 2.1 · Find a breaking commit by bisection

Twenty commits of the report codebase, one of which loses readings: a probe, git bisect run and the first bad commit

Day 2 · Session 1: Bisecting history

### Goal

The report used to count 96 readings a day for GH-A and now counts 24. Twenty commits sit between the version that worked and today's. Find the first bad commit by halving the history, with a probe that tells good from bad, and say why the existing checks missed it. Your log entry is part of the debugging log your trainer assesses, as it stands at the end of this session.

## What you need

- The lab workspace: `uv run lab.py start 2.1` writes `repo/` (the history, with tags v1.0 to v1.3), `BUG_REPORT.md`, `probe.py`, `answer.txt` and `DEBUG_LOG.md`
- Git. Every command is given below; no Git course is needed
- AI policy: **off**

### Reproduce at both ends 5 min

```bash
# file: terminal
cd 2.1/repo
git log --oneline --decorate
uv run python -m ghreport data/2026-10-14/GH-A.csv
git checkout v1.1
uv run python -m ghreport data/2026-10-14/GH-A.csv
git checkout main
```

Note every difference between the two reports, not only the reading count. Which of them does the bug report ask about?

### Write the probe and try it on both ends 10 min

Finish `probe.py`: exit 0 when the commit is good, 1 when it is bad, 125 when it cannot be tested. Test what the bug report is about, not the whole text of the report: other commits changed the format on purpose. Try it at `v1.1` (it must exit 0) and at `main` (it must exit 1):

```bash
# file: terminal
git checkout v1.1
uv run --no-project python ../probe.py; echo "exit $?"
git checkout main
uv run --no-project python ../probe.py; echo "exit $?"
```

In PowerShell, print the exit code with `echo "exit $LASTEXITCODE"`.

### Let Git halve the history 12 min

```bash
# file: terminal
git bisect start main v1.1
git bisect run uv run --no-project python ../probe.py
git bisect log
git show <the first bad commit>
```

Count the commits Git asked the probe to test. Read the diff of the first bad commit and explain, in one sentence, how that change loses readings.

### Answer, log, reset 8 min

Write the commit's id in `answer.txt` (the short id is enough) and one complete entry in `DEBUG_LOG.md`, with the bisect log as your tests. Then return to main:

```bash
# file: terminal
git bisect reset
```

### Check the lab 5 min

```bash
# file: terminal
cd ../..
uv run lab.py check 2.1
```

The check builds the commit you named and its parent from the history and runs the report on both: yours must be wrong and its parent right. It never names the commit.

### ✱ Stretch

Search the same history by hand over the tags v1.0 to v1.3, then halve between the last good and the first bad tag with `git checkout <id>`. Count your checkouts against the bisect's.

## Check yourself

1. Why must the probe be tried on both ends before `git bisect run`?
2. What would a probe that compared the whole report text with v1.1's have blamed?
3. The three checks of the codebase pass at every commit. Why did they not catch this change?
