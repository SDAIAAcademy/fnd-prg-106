---
course: "Code Reading and Debugging without Assistance"
code: "FND-PRG-106"
version: "2027.1.0"
lab: "1.3"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-106/labs/D1_3_command_to_line.html"
---

# Lab 1.3 · From the command to the line

Addition: map the report codebase by reading, write the call path of the water figure, and explain it aloud

Day 1 · Session 3: Finding your way in a codebase

### Goal

Addition to the entry's lab list. Find your way round the grower's report codebase by reading alone: from the command the data analyst types to the line that computes each number, written down as a call path and explained aloud.

## What you need

- The lab workspace: `uv run lab.py start 1.3` writes the codebase (`ghreport/`, `checks/`, `run_checks.py`, a day of logger files in `data/2026-10-14/`), `QUESTIONS.md` and `callpath.txt`
- AI policy: **off**. Your editor's search or `grep`, and running the report itself, are allowed; the debugger waits for Day 2

### Run the report once and list the files 5 min

```bash
# file: terminal
cd 1.3
uv run python -m ghreport data/2026-10-14/GH-A.csv
ls ghreport checks data/2026-10-14
```

In PowerShell, list one folder at a time: `ls ghreport`, then `ls checks`.

### The entry point: questions 1 and 2 10 min

`python -m ghreport` runs a package. Find which file of it runs, and which function does the work. Answer on the `Answer:` lines of `QUESTIONS.md`.

### Follow the data: questions 3 to 5 15 min

```bash
# file: terminal
grep -n "def " ghreport/*.py          # every function and where it is
grep -n "import" ghreport/*.py        # who uses whom
grep -rn "LIMITS" ghreport            # where a name is defined and used
```

On Windows without Git Bash, use your editor's search across files, or `findstr /n "def " ghreport\*.py`.

### The call path of the water figure 8 min

In `callpath.txt`, write the functions that run, from the first one the command calls down to the function that works out the litres of irrigation water, one per line as `file:function`.

### Predict question 6, then explain two answers aloud 8 min

Answer question 6 by reading only. Then explain two of your answers to your partner without looking at your notes; your partner points at the code as you speak.

### Check the lab 4 min

```bash
# file: terminal
cd ..
uv run lab.py check 1.3
```

The check runs the report while recording which function calls which, and tests your call path against that record. It needs an answer on every `Answer:` line; it does not mark their content.

### ✱ Stretch

Draw the module map: which file imports which, and which function in the package the command never calls.

## Check yourself

1. Where would you start reading if the report printed a wrong number of notes?
2. Which file would you open first if a new kind of sensor were added to the loggers?
3. What did your partner ask that made you open a file you had not read?
