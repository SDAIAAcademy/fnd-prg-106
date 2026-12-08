---
course: "Code Reading and Debugging without Assistance"
code: "FND-PRG-106"
version: "2027.1.0"
deck: "practical"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-106/slides/practical.html"
---

# Code Reading and Debugging without Assistance

## Practical: Supervised practical

Trace three programs, then find and fix two seeded defects, with assistants blocked

#### [practical#title] Supervised practical

*SDAIA Academy · Code Reading and Debugging without Assistance*

Practical: Trace three programs, then find and fix two seeded defects, with assistants blocked

Data & AI Foundations Track · 2 teaching days · FND-PRG-106

#### [practical#practical-rules] Two parts, on lab machines, without any assistant

*Briefing*

- **Part A · 35 minutes.** Trace three printed programs. Write the output you predict for each, line by line. No computer.
- **Part B · 70 minutes.** Find and fix two seeded defects in a small codebase, with a log entry and a regression check for each.

> **Authenticity.** Supervised practical on lab machines with assistants blocked.

#### [practical#practical-hand-in] Three things leave the room with your name on them

*What you hand in*

1. Part A: your three predictions, on the paper
2. Part B: the codebase folder with your fixes, your regression checks and its `DEBUG_LOG.md`
3. Your debugging log from the labs (1.4, 2.1 and 2.3): the copies your trainer took at the end of those sessions

#### [practical#practical-marking] Seventy per cent from the practical, thirty from your log

*How it is marked*

| Assessment | Weight |
| --- | --- |
| Supervised AI-off practical: trace three programs, then find and fix two seeded defects | 70% |
| Debugging log from the lab | 30% |

**Passing:** 60% overall, with at least one defect fixed and covered by a regression check. **Certificate:** completion with assessed work.

#### [practical#practical-setup] Check the machine, then put everything away

*Before Part A*

```bash
# file: terminal
cd practical
uv run python run_checks.py
uv run python -m ghreport data
```

Both commands must run. The report may show wrong numbers: that is Part B. Then close the laptop lid for Part A.

#### [practical#part-a] Trace three programs: write every line each one prints

*Part A*

##### Part A

Keep a table of names and the objects they point at. Write the output exactly as Python prints it.

#### [practical#part-b] Two defects: reproduce, isolate, hypothesise, test, fix, guard

*Part B*

##### Part B

One log entry per defect, every field filled. A fix without a regression check that failed before it does not count toward the pass rule.

#### [practical#practical-hand-in-now] Save, run the checks once more, and hand in

*Hand in*

- Run `uv run python run_checks.py` and leave its output on screen
- Save `DEBUG_LOG.md`
- Leave the folder as it is: the trainer collects it from the machine
