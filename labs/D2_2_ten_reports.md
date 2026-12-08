---
course: "Code Reading and Debugging without Assistance"
code: "FND-PRG-106"
version: "2027.1.0"
lab: "2.2"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-106/labs/D2_2_ten_reports.html"
---

# Lab 2.2 · Ten error reports

Addition: ten error reports from a cleaning script, each traced to its file, line and cause

Day 2 · Session 2: What a traceback tells you

### Goal

Addition to the entry's lab list, for the outcome on tracebacks. The analyst's cleaning script failed ten times on ten logger exports. For each error report, name the file to change (the script, the input file, or the command typed), the line, and the cause, from the report alone.

## What you need

- The lab workspace: `uv run lab.py start 2.2` writes `clean_export.py`, `reports/R01.txt` to `R10.txt` and `answers.csv`
- Each report holds the command, the first lines of the input file and what the terminal showed. The reports are real output of the script, made with Python 3.12; newer versions underline the failing part of a line a little differently
- AI policy: **off**. Do not run anything: the reports are all you get

### Read the script once 6 min

Read `clean_export.py` top to bottom with line numbers (most editors show them). Write down in one line what each function assumes about its input.

### Reports R01 to R05 14 min

For each report, read the last line first (the error type and message), then go up to the last frame in `clean_export.py`. Decide whether the fault is in the code, the input or the command. Fill one row of `answers.csv`: report, file, line, cause in a few words.

### Reports R06 to R10 14 min

One of these chains one error to another, as R04 did; one fails on a line far from the bad byte; one surfaces in an assertion although the fault is elsewhere. For each, name where the fault was made, not only where it surfaced.

### Check, then compare with your partner 6 min

```bash
# file: terminal
uv run lab.py check 2.2
```

The check only counts complete rows. Compare your ten answers with your partner's; where you differ, each explains their reading of the report. The trainer's debrief marks them.

### ✱ Stretch

Change `clean_export.py` so that R02, R06 and R08 end with one clear message for the analyst instead of a traceback, then make up an input for each and run it.

## Check yourself

1. In R04, which of the two errors would you report to the analyst, and why?
2. R03 and R05 both end with an error the script raised on purpose. What is the difference between them and R06?
3. Why does R09 fail on line 14 when the bad byte is on line 4 of the file?
