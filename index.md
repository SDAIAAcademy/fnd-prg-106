---
course: "Code Reading and Debugging without Assistance"
code: "FND-PRG-106"
version: "2027.1.0"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-106/index.html"
---

# Code Reading and Debugging without Assistance

قراءة الرموز البرمجية وتصحيح أخطائها دون مساعدة

Data & AI Foundations Track · 2 teaching days · 12 hours · Level 100

Read unfamiliar code and predict what it does, then find and fix faults alone with a method, a debugger and a bisected history, and know when an assistant helps or hurts

Participants practise reading unfamiliar code and finding faults without help, the skills most at risk when practice is delegated to an assistant. Through predict-the-output drills, hand tracing, Parsons problems and seeded-bug hunts in a small data-processing codebase, they learn a repeatable method: reproduce, isolate, hypothesise, test, fix, and add a regression check.

**Who it is for:** Beginners. Graduates and career changers heading for analysis, data science, data engineering or AI engineering courses, and computing graduates whose degree did not require testing, version control or reproducible environments.

**Format:** Workshop: two days of drills and a supervised practical

## The case study

**The greenhouse grower.** A private grower (fictional, unnamed) of vegetables under glass, with six greenhouses coded GH-A to GH-F and one sensor logger per house; a small Python codebase turns each logger's 15-minute readings (temperature, humidity, soil moisture and an irrigation water counter) into a daily report. Every lab works on synthetic logger files for one day generated with a fixed seed, with seeded defects, a history with one breaking commit and one file that gives a wrong water total; people appear only as roles.

## The course

### Day 1: Read before you run

Slides: https://sdaiaacademy.github.io/fnd-prg-106/slides/day1.md

- **Session 1: Predict the output**
  - Predict the output of a program before running it, line by line
  - Keep a table of names and the objects they point at while tracing
  - Spot aliasing, a shared default and a changed argument in printed code
  - [Lab 1.1: Paper tracing rounds (50 min)](https://sdaiaacademy.github.io/fnd-prg-106/labs/D1_1_paper_tracing.html)
- **Session 2: Parsons problems and faded examples**
  - Arrange given lines into a function that passes its tests
  - Say why each distractor line breaks the function
  - Explain a worked example aloud, then complete a faded copy of it
  - [Lab 1.2: Parsons problems in pairs (50 min)](https://sdaiaacademy.github.io/fnd-prg-106/labs/D1_2_parsons_pairs.html)
- **Session 3: Finding your way in a codebase**
  - Find the entry point that a command runs in a multi-file package
  - Follow a value through the call path with search and reading alone
  - Explain what a module does aloud before changing it
  - [Lab 1.3: From the command to the line (50 min)](https://sdaiaacademy.github.io/fnd-prg-106/labs/D1_3_command_to_line.html)
- **Session 4: Reproduce, shrink, isolate, fix**
  - Reproduce a reported fault with one command and shrink it to a few rows
  - Isolate a fault by halving the input and the code, testing one hypothesis at a time
  - Fix a defect and add a regression check that failed before the fix
  - [Lab 1.4: Seeded-bug hunt in a synthetic sensor-data codebase (50 min)](https://sdaiaacademy.github.io/fnd-prg-106/labs/D1_4_seeded_bug_hunt.html)

### Day 2: Hunt with method and tools

Slides: https://sdaiaacademy.github.io/fnd-prg-106/slides/day2.md

- **Session 1: Bisecting history**
  - Write a probe that tells a good commit from a bad one by exit code
  - Find the first bad commit with git bisect or by hand over tagged versions
  - Read the breaking change and say why the existing checks missed it
  - [Lab 2.1: Find a breaking commit by bisection (40 min)](https://sdaiaacademy.github.io/fnd-prg-106/labs/D2_1_bisect.html)
- **Session 2: What a traceback tells you**
  - Read a traceback from the last line up to the first frame in your own code
  - Tell the line where an error surfaced from the line or input that caused it
  - Read a chained exception and a failing assertion's message
  - [Lab 2.2: Ten error reports (40 min)](https://sdaiaacademy.github.io/fnd-prg-106/labs/D2_2_ten_reports.html)
- **Session 3: Debugger, assertions and logging**
  - Run a program under a step debugger, set breakpoints and print state
  - Use a conditional breakpoint to stop at the one iteration that matters
  - Choose between an assertion, a targeted log line and a breakpoint
  - [Lab 2.3: Step-debug a wrong total (40 min)](https://sdaiaacademy.github.io/fnd-prg-106/labs/D2_3_step_debug.html)
- **Session 4: Assistants afterwards**
  - Summarise what two trials found about skill when practice is delegated
  - Classify assistant use that keeps debugging skill and use that erodes it
  - Verify a suggested fix with checks before accepting it, and own the result
  - [Lab 2.4: Four transcripts and a tutor (40 min)](https://sdaiaacademy.github.io/fnd-prg-106/labs/D2_4_transcripts_tutor.html)

### Practical: Supervised practical

Slides: https://sdaiaacademy.github.io/fnd-prg-106/slides/practical.md

## Outcomes

- **LO1** Read unfamiliar code and state its output, including the effects of aliasing, scope and mutation, given printed programs of 20 to 60 lines (Awareness) Evidence: a supervised drill with at least 80% correct
- **LO2** Explain what a traceback or failing assertion reveals about where and what a fault is, given ten error reports from a cleaning script (Awareness) Evidence: the faulty line and cause named for seven of ten
- **LO3** Apply the reproduce, isolate, hypothesise, test and fix method to locate defects, keeping a log, given a codebase with seeded defects and no assistant (Applied) Evidence: a log of hypotheses and tests, with a fix and regression check per defect
- **LO4** Use a step debugger, breakpoints and targeted logging to inspect program state, given a program that gives a wrong total on one input file (Applied) Evidence: a recorded session showing the breakpoint that exposed the fault
- **LO5** Distinguish assistant use that keeps debugging skill, such as asking for explanations, from use that erodes it, given four assistant debugging transcripts (Awareness) Evidence: each transcript classified with reasons, matching the reference on three of four

## Tools

- **Step debugger:** pdb, the debugger in VS Code or Thonny
- **Tracing and drill aids:** Python Tutor, Runestone Academy exercises
- **History bisection:** git bisect, manual search over tagged versions

## Prerequisites

- FND-PRG-101 Python Programming for Data and AI
- Runs terminal commands; Git commands are supplied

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

---

SDAIA Academy · Data & AI Foundations Track · Code Reading and Debugging without Assistance

Course version 2027.1.0 · engine 1.0.0 · built 2026-12-08 · commit dfd8cc1
