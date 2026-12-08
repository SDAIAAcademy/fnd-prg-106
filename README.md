<!-- academy:title -->
# Code Reading and Debugging without Assistance

قراءة الرموز البرمجية وتصحيح أخطائها دون مساعدة

Data & AI Foundations Track · SDAIA Academy · FND-PRG-106 · Level 100

Read unfamiliar code and predict what it does, then find and fix faults alone with a method, a debugger and a bisected history, and know when an assistant helps or hurts

Participants practise reading unfamiliar code and finding faults without help, the skills most at risk when practice is delegated to an assistant. Through predict-the-output drills, hand tracing, Parsons problems and seeded-bug hunts in a small data-processing codebase, they learn a repeatable method: reproduce, isolate, hypothesise, test, fix, and add a regression check.

**Format:** Workshop: two days of drills and a supervised practical

**Course page:** https://sdaiaacademy.github.io/fnd-prg-106/
<!-- /academy:title -->

## Outcomes

| | Outcomes | Level | Evidence |
|---|---|---|---|
| LO1 | Read unfamiliar code and state its output, including the effects of aliasing, scope and mutation, given printed programs of 20 to 60 lines | Awareness | a supervised drill with at least 80% correct |
| LO2 | Explain what a traceback or failing assertion reveals about where and what a fault is, given ten error reports from a cleaning script | Awareness | the faulty line and cause named for seven of ten |
| LO3 | Apply the reproduce, isolate, hypothesise, test and fix method to locate defects, keeping a log, given a codebase with seeded defects and no assistant | Applied | a log of hypotheses and tests, with a fix and regression check per defect |
| LO4 | Use a step debugger, breakpoints and targeted logging to inspect program state, given a program that gives a wrong total on one input file | Applied | a recorded session showing the breakpoint that exposed the fault |
| LO5 | Distinguish assistant use that keeps debugging skill, such as asking for explanations, from use that erodes it, given four assistant debugging transcripts | Awareness | each transcript classified with reasons, matching the reference on three of four |

<!-- academy:units -->
## Units

| Unit | Title | Sessions | Slides |
|---|---|---|---|
| Day 1 | Read before you run | Predict the output; Parsons problems and faded examples; Finding your way in a codebase; Reproduce, shrink, isolate, fix | [`slides/day1.html`](slides/day1.html) |
| Day 2 | Hunt with method and tools | Bisecting history; What a traceback tells you; Debugger, assertions and logging; Assistants afterwards | [`slides/day2.html`](slides/day2.html) |
| Practical | Supervised practical |  | [`slides/practical.html`](slides/practical.html) |
<!-- /academy:units -->

## Case study

**The greenhouse grower.** A private grower of vegetables under glass, fictional and unnamed, with
six greenhouses coded GH-A to GH-F and one sensor logger per house. A small Python package,
`ghreport`, turns each logger's 15-minute readings (temperature, humidity, soil moisture and the
irrigation water meter's counter) into a daily report per house. Every lab works on synthetic
logger files for one day, generated with a fixed seed, with defects seeded on purpose, a history
with one breaking commit, and one file that gives a wrong water total. People appear only as roles
(the growing manager, the data analyst, the irrigation technician); the thresholds in the code are
the grower's own rules, not an industry standard.

## How the course is organised

A workshop of two days, then a supervised practical. Twelve hours in all:

| Part | Minutes | What |
|---|---|---|
| Guided self-study, before Day 1 | 30 | Set up, trace one program, read one traceback (`labs/self-study/README.md`) |
| Day 1 | 300 | Four sessions of 75 minutes: 25 of slides and demonstration, then a 50-minute lab |
| Guided self-study, between the days | 30 | Reread the lab 1.4 log and plan the next tests, write one faded example, read about `git bisect run` |
| Day 2 | 240 | Four sessions of 60 minutes: 20 of slides and demonstration, then a 40-minute lab |
| Supervised practical | 120 | A 10-minute briefing, Part A (35 minutes), Part B (70 minutes), 5 minutes to hand in |

Instruction is 180 minutes and labs 360 minutes; the minute marks on the slides add up to these
plans. Five labs are the entry's lab list, in its order (1.1, 1.2, 1.4, 2.1, 2.3); three are
additions, marked as such on their pages (1.3, 2.2, 2.4), for the outcomes on reading a codebase,
on tracebacks and on assistants. Labs are pages: the work happens on paper and in a terminal,
with Python and Git. `labs/README.md` explains the lab tool.

## AI policy

AI-off for every drill, lab and the practical. In the final session only, after an unaided
attempt, participants use an AI-tutor to compare interaction patterns. In this course that tutor
is a scripted, hint-only stand-in that needs no network (`uv run lab.py tutor`), or a hosted
assistant the trainer's organisation allows, given the course's hint-only instruction first.

## Assessment

- Supervised AI-off practical: trace three programs, then find and fix two seeded defects (70%)
- Debugging log from the lab (30%)

**Passing:** 60% overall, with at least one defect fixed and covered by a regression check.

**Authenticity:** Supervised practical on lab machines with assistants blocked.

**Certificate:** completion with assessed work.

The debugging log is the participant's `DEBUG_LOG.md` of labs 1.4, 2.1 and 2.3, as the trainer copies it at the end of each of those lab sessions. The practical's
paper (three programs to trace, and a copy of the report codebase on another synthetic day with two
seeded defects that differ from every lab's), its key, the builder that loads it on lab machines,
the marking guide for the practical and the rubric for the log, and model log entries are kept by
the Academy in a trainer pack outside this public repository, so that they do not defeat the
assessment. All of them are written. The lab solutions are public because they are practice: they
write placeholder log entries only, and no practical item repeats them. The evidence for LO2, LO4
and LO5 is gathered in labs 2.2, 2.3 and 2.4 under supervision; it carries no marks, and the
references for 2.2 and 2.4 are public with the lab solutions. The practice questions in
`assessments/bank.json` are not part of the mark. The lab workspaces must be removed from the lab machines before the practical, because they hold the
unseeded version of its codebase (`labs/README.md`, for the trainer).

## Responsible use

Covers accountability for any accepted fix, including one an assistant suggested; the transcript
exercise examines over-reliance. All code and data are synthetic.

## What was run, and what was not

- Every lab's starting state was checked to fail its lab check with a NOT YET message, and every
  lab solution was run in full and passed (`labs/solutions/run_all.py`), on Windows 11 with
  Python 3.14.7 through uv 0.13.5 and Git 2.54. The timings it prints are of that machine only.
  The lab tool and the solutions were not run on macOS or Linux; they are Python, write LF line
  endings and set `core.autocrlf=false` in the practice repository.
- The commands in the terminal boxes of every lab page were run in order, as written, in a fresh
  workspace in Git Bash on Windows, without any participant work in between: every folder change
  held, and the commands that need participant work first (the faded blanks, the probe, the pdb
  commands, the 2.4 log entry) stopped with the lab's own message. A second walk with that work
  done (a finished probe, a pdb command file, a started 2.4 entry) ran `git bisect run`,
  `record 2.3`, `next 2.4`, the tutor and `verify_t3.py` through. Nothing was walked in
  PowerShell at first. The review then typed the pages' commands in Windows PowerShell 5.1 on
  solved lab folders, using the PowerShell lines the pages give: `findstr` for `grep`, one folder
  per `ls` (`ls` with three folders fails there, as lab 1.3 warns) and `$LASTEXITCODE` for `$?`.
  Everything else ran as written, `git bisect run` included; pdb and the tutor were fed by a pipe.
- The three generators in `labs/_tools/` were run again and gave byte-identical files; the ten
  error reports of lab 2.2 are real output of Python 3.12.14, the version the generator pins.
- No lab calls a model. The tutor step of lab 2.4 was run with the scripted stand-in only; it was
  never tried with a hosted assistant.
- No lab has been run end to end by participants, and the lab and practical timings are planned,
  not measured with a cohort. The practical's paper and key were checked by running their code;
  nobody has sat the practical yet.

<!-- academy:labs -->
## Labs

Every lab is a page in `labs/`, opened from the course page and from the lab slide of its session.

| | Session | Lab | File |
|---|---|---|---|
| 1.1 | Day 1 · Session 1 | Paper tracing rounds | [`D1_1_paper_tracing.html`](labs/D1_1_paper_tracing.html) |
| 1.2 | Day 1 · Session 2 | Parsons problems in pairs | [`D1_2_parsons_pairs.html`](labs/D1_2_parsons_pairs.html) |
| 1.3 | Day 1 · Session 3 | From the command to the line | [`D1_3_command_to_line.html`](labs/D1_3_command_to_line.html) |
| 1.4 | Day 1 · Session 4 | Seeded-bug hunt in a synthetic sensor-data codebase | [`D1_4_seeded_bug_hunt.html`](labs/D1_4_seeded_bug_hunt.html) |
| 2.1 | Day 2 · Session 1 | Find a breaking commit by bisection | [`D2_1_bisect.html`](labs/D2_1_bisect.html) |
| 2.2 | Day 2 · Session 2 | Ten error reports | [`D2_2_ten_reports.html`](labs/D2_2_ten_reports.html) |
| 2.3 | Day 2 · Session 3 | Step-debug a wrong total | [`D2_3_step_debug.html`](labs/D2_3_step_debug.html) |
| 2.4 | Day 2 · Session 4 | Four transcripts and a tutor | [`D2_4_transcripts_tutor.html`](labs/D2_4_transcripts_tutor.html) |
<!-- /academy:labs -->

## Prerequisites

- FND-PRG-101 Python Programming for Data and AI
- Runs terminal commands; Git commands are supplied

<!-- academy:tools -->
## Tools

Each line is a capability; the examples are interchangeable.

- **Step debugger:** pdb, the debugger in VS Code or Thonny
- **Tracing and drill aids:** Python Tutor, Runestone Academy exercises
- **History bisection:** git bisect, manual search over tagged versions
<!-- /academy:tools -->

<!-- academy:sources -->
## Sources

### Evidence on delegating practice

- [Bastani and others (2025), Generative AI without guardrails can harm learning: evidence from high school mathematics, PNAS 122(26)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/)
- [Shen and Tamkin (2026), How AI Impacts Skill Formation (arXiv 2601.20245)](https://arxiv.org/abs/2601.20245)
- [How AI assistance impacts the formation of coding skills (research post on the same trial)](https://www.anthropic.com/research/AI-assistance-coding-skills)

### Python: debugger, tracebacks, assertions and logging

- [pdb: the Python debugger](https://docs.python.org/3/library/pdb.html)
- [breakpoint() built-in function](https://docs.python.org/3/library/functions.html#breakpoint)
- [traceback: print or retrieve a stack traceback](https://docs.python.org/3/library/traceback.html)
- [The assert statement](https://docs.python.org/3/reference/simple_stmts.html#the-assert-statement)
- [logging: logging facility for Python](https://docs.python.org/3/library/logging.html)
- [Default argument values (the tutorial's warning on mutable defaults)](https://docs.python.org/3/tutorial/controlflow.html#default-argument-values)

### Tools

- [git bisect documentation](https://git-scm.com/docs/git-bisect)
- [Debugging Python in VS Code](https://code.visualstudio.com/docs/python/debugging)
- [Thonny](https://thonny.org/)
- [Python Tutor](https://pythontutor.com/)
<!-- /academy:sources -->
