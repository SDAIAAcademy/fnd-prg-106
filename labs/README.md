# Code Reading and Debugging without Assistance: labs

Eight labs for the SDAIA Academy course **FND-PRG-106 Code Reading and Debugging without
Assistance (قراءة الرموز البرمجية وتصحيح أخطائها دون مساعدة)**: four of 50 minutes on Day 1 and
four of 40 minutes on Day 2. Every lab works on the daily report codebase of **the greenhouse
grower**, a fictional, unnamed grower with six greenhouses (GH-A to GH-F), one sensor logger each.
All code and data are synthetic and people appear as roles only. Each lab starts from its own
starting folder, written by the lab tool, so no lab depends on another.

AI policy: **off** for every lab, as for the supervised practical. In lab 2.4 only, after an
unaided attempt, you compare your work with a hint-only tutor.

## Set up once

You need Git, uv and a terminal (Git Bash, PowerShell, or the terminal on macOS or Linux). No
model, key or paid account is needed. From the course folder:

```bash
git --version                       # any recent version
uv --version
uv run labs/kit/lab.py setup        # writes the workspace ../debug-labs
cd ../debug-labs
uv run lab.py list
```

`setup --to <folder>` writes the workspace somewhere else (keep the path short on Windows). The
workspace holds `lab.py` and the kit's files in `_kit/`. `uv run python` gives you Python 3.11 or
later without installing it yourself; the code uses the standard library only.

## Each lab

```bash
uv run lab.py start 1.4             # a fresh folder 1.4/ with the lab's starting state
uv run lab.py check 1.4             # is the evidence there? PASS, or what is still missing
uv run lab.py start 1.4 --discard   # start again; the old folder moves to _discarded/
```

The checks test behaviour (does the report now match what the bug reports expect, does each of
your regression checks fail on the starting code and pass on yours, is the bad commit really the
first bad one) and never print an answer. Lab 2.3 adds `uv run lab.py record 2.3`, which replays
your pdb commands into `debug_session.txt`. Lab 2.4 adds `uv run lab.py next 2.4`, which opens the
transcripts once your unaided log entry has begun, and `uv run lab.py tutor`, a scripted, hint-only
stand-in for a tutor that needs no network and no model.

| Lab | What you do | Entry lab or addition |
|---|---|---|
| 1.1 | Paper tracing rounds: nine printed programs, predicted line by line | entry |
| 1.2 | Parsons problems in pairs, with distractor lines, and faded examples | entry |
| 1.3 | From the command to the line: map the codebase and its call path by reading | addition |
| 1.4 | Seeded-bug hunt in a synthetic sensor-data codebase | entry |
| 2.1 | Find a breaking commit by bisection | entry |
| 2.2 | Ten error reports from a cleaning script: file, line and cause | addition |
| 2.3 | Step-debug a wrong total | entry |
| 2.4 | An unaided fix, four assistant transcripts, a tutor, and a suggested fix verified | addition |

## Line endings and systems

The kit writes every file with LF line endings and the practice repository of lab 2.1 sets
`core.autocrlf=false`, so the files and the commit ids are the same on Windows, macOS and Linux.
The scripts are Python, not shell, so they run unchanged on all three. The kit and every solution
were run on Windows 11 with Python 3.14 and Git 2.54; they were not run on macOS or Linux.

## For the trainer

`labs/solutions/` holds one solution script per lab and `answer_key.md`. Run them all on a fresh
workspace (each lab's starting state must fail its check, each solution must pass it):

```bash
uv run labs/solutions/run_all.py ../debug-labs-check
```

The solutions write placeholder log entries only: the debugging log is assessed, so model entries
and the marking guide are kept with the practical outside this repository. For an assessed cohort,
write the workspaces on the lab machines (`setup --to`), then leave the course folder itself off
those machines: the workspace holds everything the labs need, and nothing from `labs/solutions/`.
The workspace's `_kit/base` is still the corrected codebase from which the starting states are
made, so a participant who compares it with a lab folder sees the fix. Likewise
`_kit/files/2.4/files/` holds the lab 2.4 transcripts from the first day (`next 2.4` only copies
them into `2.4/`), and transcript T4 walks through the fault of lab 2.3. The labs rely on
supervision, as the practical does.

The assessed debugging log is the `DEBUG_LOG.md` of labs 1.4, 2.1 and 2.3 as it stands at the end
of each of those lab sessions: copy it then, before anyone leaves the room. Work added later, at
home or between the days, is practice and is not marked.

Before Part B of the practical, remove every lab workspace and any copy of this course from the
lab machines. The practical's codebase is the lab codebase with its two defects seeded, so
`_kit/base` and every finished lab folder (1.3, 1.4, 2.3, 2.4) hold the unseeded version of the
practical's files: a `diff` against them would show both of its defects.

`labs/_tools/` holds the generators of the data, the error reports and the practice history.
`labs/self-study/README.md` is the guided self-study (pre-work and the work between the days).
