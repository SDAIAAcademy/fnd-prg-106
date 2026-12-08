---
course: "Code Reading and Debugging without Assistance"
code: "FND-PRG-106"
version: "2027.1.0"
lab: "2.3"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-106/labs/D2_3_step_debug.html"
---

# Lab 2.3 · Step-debug a wrong total

One house's water total is wrong on one input file: find the iteration in the debugger, record the session, fix it

Day 2 · Session 3: Debugger, assertions and logging

### Goal

One house's water total is wrong on one input file: GH-D says 10168 L where the meter moved by a little over 300. Stop the program in a step debugger at the iteration that inflates the total, look at the state there, record the session that exposed the fault, then fix it with a regression check. Your log entry is part of the debugging log your trainer assesses, as it stands at the end of this session.

## What you need

- The lab workspace: `uv run lab.py start 2.3` writes the codebase, `BUG_REPORT.md`, `commands.txt` and `DEBUG_LOG.md`
- A step debugger: `pdb`, which comes with Python, used below. The debugger in VS Code or Thonny does the same with clicks; the recorded session uses pdb
- AI policy: **off**

### Reproduce 3 min

```bash
# file: terminal
cd 2.3
uv run python -m ghreport data/2026-10-14/GH-D.csv
```

### Start pdb, break, step and print 10 min

```bash
# file: terminal
uv run python -m pdb -m ghreport data/2026-10-14/GH-D.csv
```

At the `(Pdb)` prompt: `b ghreport/water.py:12` sets a breakpoint, `c` runs to it, `p previous, count` prints values, `n` runs the next line, `w` shows the call stack, `q` quits. Notice how many times you would have to press `c` to see all 96 readings.

### Make the breakpoint conditional 8 min

A condition after a comma makes pdb stop only when it is true: `b ghreport/water.py:LINE, CONDITION`. Choose the line and the condition that stop only where the total grows wrongly. Print the values there, and the times of the rows around it. Write your hypothesis in the log before you change any code.

### Record the session 5 min

Put the pdb commands that exposed the fault into `commands.txt`, one per line, then, from `2.3`:

```bash
# file: terminal
cd ..
uv run lab.py record 2.3
cd 2.3
```

It replays your commands in pdb and writes `2.3/debug_session.txt`, the same on every system, with no paths of your machine in it.

### Regression check, then the fix 9 min

Write the check in `checks/check_regressions.py` from the smallest rows that show the fault, see it fail, then fix `ghreport/water.py`. The meter really does wrap from 9999 to 0 in another house: `uv run python run_checks.py` must still pass `check_counter_wrap`.

### Log, then check the lab 5 min

```bash
# file: terminal
cd ..
uv run lab.py check 2.3
```

### ✱ Stretch

Replace the breakpoint with one targeted logging line (the `logging` module, level DEBUG) that prints only suspicious steps, and compare what each shows you.

## Check yourself

1. What did the state at the breakpoint show that the total alone could not?
2. Why is "ignore negative steps" not a fix here?
3. When would you choose a logging line over a breakpoint?
