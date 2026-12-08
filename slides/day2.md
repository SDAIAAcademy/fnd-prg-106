---
course: "Code Reading and Debugging without Assistance"
code: "FND-PRG-106"
version: "2027.1.0"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-106/slides/day2.html"
---

# Code Reading and Debugging without Assistance

## Day 2: Hunt with method and tools

Bisection, tracebacks, the debugger and logging, then assistants afterwards

#### [day2#title] Hunt with method and tools

*SDAIA Academy · Code Reading and Debugging without Assistance*

Day 2: Bisection, tracebacks, the debugger and logging, then assistants afterwards

Data & AI Foundations Track · 2 teaching days · 4 sessions · 4 labs · FND-PRG-106

#### [day2#agenda] Hunt with method and tools

*Today*

- **Session 1 · Bisecting history**: When it worked before: halve the commits between a good and a bad version until one is left
- **Session 2 · What a traceback tells you**: Read a traceback from the bottom up, and tell the line where a fault surfaced from the line where it was made
- **Session 3 · Debugger, assertions and logging**: Stop a program where its state goes wrong: breakpoints, conditions, stepping, assertions and targeted logs
- **Session 4 · Assistants afterwards**: What the evidence says about delegating practice, how to use an assistant without losing the skill, and verifying a fix

#### [day2#review-day1] Which step of the method comes next?

*Review of Day 1*

**Question:** You have one command that shows a wrong maximum temperature for one house, and you have shrunk the input to three hand-made rows that still show it. What do you do next?

- A. Write the regression check and move on
- B. Run the six full files again, this time with more prints
- C. State one hypothesis and the test that could prove it wrong
- D. Rewrite the maximum function from scratch, more carefully this time

### Session 1: Bisecting history

#### [day2#s1] Bisecting history

*Session 1*

- Write a probe that tells a good commit from a bad one by exit code
- Find the first bad commit with git bisect or by hand over tagged versions
- Read the breaking change and say why the existing checks missed it

#### [day2#when-it-worked-before] When it worked before, the history can find the change that broke it

*Bisecting history*

- You need one **good** version and one **bad** one
- Test the commit halfway between them; keep the half that holds the change
- Repeat until one commit is left: the **first bad commit**
- Then read only that commit's diff

**7** tests are enough for 100 commits (2 to the 7th is 128)

#### [day2#probe-exit-codes] A probe is a small program that answers good or bad by its exit code

*The probe*

| Exit code | git bisect run reads it as |
| --- | --- |
| `0` | good: the fault is not here |
| `1` to `127`, except 125 | bad: the fault is here |
| `125` | cannot test this commit: skip it |

A probe tests one thing: the symptom in the bug report. Try it on the good end and the bad end before you trust it.

#### [day2#bisect-run] Four commands run the whole search

*The commands*

```bash
# file: terminal
git bisect start <bad> <good>        # for example: main v2.0
git bisect run python ../probe.py      # Git checks out, runs, marks, repeats
git bisect log                         # what was tested, and the verdicts
git bisect reset                       # back to where you started
```

> **What goes wrong.** Forgetting `git bisect reset`: you stay on an old commit and later edits land in the wrong place. Run `git status` when in doubt.

#### [day2#bisect-by-hand] Tagged versions let you search by hand

*Without bisect*

**v1.0** good → **v1.1** good → **v1.2** bad → **v1.3** bad

The change lies between v1.1 and v1.2. List those commits with `git log --oneline v1.1..v1.2` and halve them with `git checkout <id>`. Finish with `git checkout main`.

#### [day2#probe-behaviour] Test the symptom, not the whole output

*A probe that lies*

- **Fragile.** "The report's text equals last month's." Any harmless change, such as a new line or another number format, marks a commit bad.
- **Sound.** "The count the bug report is about equals what the good version printed." Only the change you are hunting marks a commit bad.

#### [day2#read-the-diff] Read the first bad commit's diff, and ask why the checks missed it

*After the search*

Bisection finds the change, not the reason. The diff of one commit is short; the question "which check should have caught this?" gives you the regression check.

#### [day2#check-bisect] What did the bisect find?

*Checkpoint*

**Question:** You run `git bisect start main v2.0`, then `git bisect run` with a probe that exits 1 when the monthly total differs from v2.0's. It names commit K, whose only change is the number of decimals printed. What is the most likely explanation?

- A. Commit K really broke the total
- B. The probe compares text, so a format change looks like a fault
- C. Bisect skipped the real commit while halving the range of commits
- D. v2.0 must have been bad as well, so the search started wrong

#### [day2#lab-2-1] Find a breaking commit by bisection

Lab 2.1 · 40 min

Twenty commits of the report codebase, one of which loses readings: a probe, git bisect run and the first bad commit

[D2_1_bisect.html](https://sdaiaacademy.github.io/fnd-prg-106/labs/D2_1_bisect.html)

- [ ] Reproduce at main and at v1.1 (5 min)
- [ ] Write probe.py on the reading count and try it on both ends (10 min)
- [ ] Run git bisect run, read the log and the bad commit's diff (12 min)
- [ ] Write answer.txt and the log entry, then reset the bisect (8 min)
- [ ] Check the lab (5 min)
- [ ] ✱ Stretch: Search the same history by hand over the tags v1.0 to v1.3 and count your checkouts against the bisect's

### Session 2: What a traceback tells you

#### [day2#s2] What a traceback tells you

*Session 2*

- Read a traceback from the last line up to the first frame in your own code
- Tell the line where an error surfaced from the line or input that caused it
- Read a chained exception and a failing assertion's message

#### [day2#bottom-up] Read a traceback from the bottom up

*Reading a traceback*

1. **1 · Last line** the error type and its message
2. **2 · Last frame** the line that raised it
3. **3 · Your last frame** the deepest line in your own code
4. **4 · Up the path** who called it, with what

"Most recent call last": the top frame is where the program started, the bottom one where it stopped.

#### [day2#surfaced-vs-made] The line where an error surfaces is often not the line that made it

*The central idea*

```
# file: python m2.py (Python 3.12, paths shortened)
  File "m2.py", line 7, in house_mean
    return average(mine)
  File "m2.py", line 2, in average
    return sum(values) / len(values)
ZeroDivisionError: division by zero
```

- Surfaced: line 2, a division by zero
- Made: line 6 filtered on `"h2"`, but the houses are written `"H2"`, so `mine` was empty
- Ask: **what value was wrong, and where did it come from?**

#### [day2#chained] A chained traceback prints the cause first, then the error that wrapped it

*Two errors in one report*

```
# file: python meters.py (Python 3.12, paths shortened)
  File "meters.py", line 2, in per_day
    return [int(r) for r in readings]
ValueError: invalid literal for int() with base 10: '1O'

The above exception was the direct cause of the following exception:

  File "meters.py", line 13, in summary
    raise RuntimeError(f"bad reading in {house}") from err
RuntimeError: bad reading in H2
```

The cause: a letter O typed for a zero. The wrapper adds the house. Read both, cause first.

#### [day2#assertion-messages] A failing assertion says what was believed and what was found

*Failing assertions*

```python
# file: example
assert 0 <= rh <= 100, f"humidity {rh} at {time}"
```

- The condition is the author's belief about the data
- The message prints the value that broke it
- The line is where it was **checked**, not where the value was made

#### [day2#error-types] The error type is a first hint, not a verdict

*What the type suggests*

| Type | Often means | Ask |
| --- | --- | --- |
| `FileNotFoundError` | a path, typed or built | from which folder was it run? |
| `KeyError`, `IndexError` | data of another shape than expected | which row or column is missing? |
| `ValueError` | a value that cannot be converted | which cell, in which row? |
| `TypeError` with None | a missing value got far | where did None come in? |
| `UnicodeDecodeError` | a file in another encoding | which byte, and who wrote the file? |

#### [day2#name-the-fault] Name three things for every report: the file, the line, the cause

*What to write down*

- **The file.** The code, the input file, or the command that was typed.
- **The line.** Where the fault was made: a line of code, or a row of the input.
- **The cause.** In a few words a colleague could act on.

"ValueError on line 21" is a symptom. "The export writes n/a for a missing temperature" is a cause.

#### [day2#check-traceback] Where was the fault made?

*Checkpoint*

**Question:** A traceback ends: `File "fees.py", line 40, in total`, `return price * qty`, `TypeError: unsupported operand type(s) for *: 'NoneType' and 'int'`. The frame above is line 12, `total(lookup_price(code), 3)`. Where do you look first?

- A. Line 40: the multiplication must handle None
- B. The value 3, which should be a float
- C. The first frame of the traceback, the module's start
- D. lookup_price, which returned None for that code

#### [day2#lab-2-2] Ten error reports

Lab 2.2 · 40 min

Addition: ten error reports from a cleaning script, each traced to its file, line and cause

[D2_2_ten_reports.html](https://sdaiaacademy.github.io/fnd-prg-106/labs/D2_2_ten_reports.html)

- [ ] Read clean_export.py once, top to bottom (6 min)
- [ ] Reports R01 to R05: file, line and cause (14 min)
- [ ] Reports R06 to R10, with the chained and the surfaced-elsewhere ones (14 min)
- [ ] Check completeness, then compare with your partner (6 min)
- [ ] ✱ Stretch: Change clean_export.py so that R02, R06 and R08 end with a clear message instead of a traceback

### Session 3: Debugger, assertions and logging

#### [day2#s3] Debugger, assertions and logging

*Session 3*

- Run a program under a step debugger, set breakpoints and print state
- Use a conditional breakpoint to stop at the one iteration that matters
- Choose between an assertion, a targeted log line and a breakpoint

#### [day2#pdb-start] A debugger stops the program so you can look at its state

*A step debugger*

```bash
# file: terminal
python -m pdb -m invoices march
python -m pdb tool.py input.csv
```

| Command | Does |
| --- | --- |
| `b file.py:42` | breakpoint at a line |
| `c` | run to the next breakpoint |
| `n` / `s` | next line / step into a call |
| `p expr` | print a value |
| `w` / `up` | call stack / the caller's frame |
| `q` | quit |

#### [day2#conditional-breakpoint] A conditional breakpoint stops at one iteration out of thousands

*Stop only where it matters*

```
# file: (Pdb)
b fees.py:38, qty < 0
c
p code, qty, price
w
```

- The condition is any Python expression, evaluated at that line each time
- Choose a condition that is true only where the state goes wrong
- Then print the neighbours: the row before, the row after, the index

#### [day2#breakpoint-builtin] breakpoint() opens the debugger exactly where you put it

*From inside the code*

```python
# file: example
for line in lines:
    amount = line["qty"] * line["price"]
    if amount > 500:
        breakpoint()      # pdb starts here, with every local name
    total += amount
```

Remove it before you commit. Setting the environment variable `PYTHONBREAKPOINT=0` turns every `breakpoint()` off.

#### [day2#step-next-up] Next stays in the function; step goes into calls; up looks at the caller

*Moving around*

- **n.** Runs the current line, calls included, and stops at the next line of the same function.
- **s.** Stops inside the first function the current line calls.
- **up, down.** Move between frames to read the caller's names, without running anything.

#### [day2#assertions-beliefs] An assertion turns a belief about the state into a check that runs every time

*Assertions*

```python
# file: example
codes = [line["code"] for line in lines]
assert len(codes) == len(set(codes)), "an invoice line appears twice"
```

Write one where your hypothesis says the state goes wrong: if it fires, you learn where; if it never fires, the hypothesis is ruled out.

#### [day2#targeted-logging] Log one suspicious value, not everything

*Targeted logging*

```python
# file: example
import logging
log = logging.getLogger(__name__)

if amount > 500 or line["qty"] < 0:
    log.debug("line %s qty %d price %.2f", line["code"], line["qty"], line["price"])
```

- Turned on with `logging.basicConfig(level=logging.DEBUG)`, off by default
- Works where you cannot attach a debugger: a scheduled job, a colleague's machine

#### [day2#choose-the-tool] Choose the tool by what you need to see

*Which tool when*

| You need | Use |
| --- | --- |
| to look around at one moment, with names you did not plan to print | a breakpoint, conditional if the moment is rare |
| to watch one value over a whole run, or on another machine | a targeted log line |
| to be told whenever a belief is broken, now and later | an assertion, then a regression check |

#### [day2#check-debugger] Which breakpoint?

*Checkpoint*

**Question:** A monthly total over 3,000 rows is too high on one file only. The total is built at line 25, `total += amount`, and no single amount should exceed 500. Which pdb command gets you to the faulty row fastest?

- A. b invoices.py:25, amount > 500
- B. b invoices.py:25
- C. b at the return of the total
- D. s, repeated from the first line

#### [day2#lab-2-3] Step-debug a wrong total

Lab 2.3 · 40 min

One house's water total is wrong on one input file: find the iteration in the debugger, record the session, fix it

[D2_3_step_debug.html](https://sdaiaacademy.github.io/fnd-prg-106/labs/D2_3_step_debug.html)

- [ ] Reproduce the GH-D total (3 min)
- [ ] Start pdb, set a breakpoint in the water function, step and print (10 min)
- [ ] Make the breakpoint conditional and find the step that inflates the total (8 min)
- [ ] Record the session that exposed the fault (5 min)
- [ ] Regression check, then the fix; keep the counter wrap working (9 min)
- [ ] Log entry, then check the lab (5 min)
- [ ] ✱ Stretch: Replace the breakpoint with one targeted logging line and compare what each one shows you

### Session 4: Assistants afterwards

#### [day2#s4] Assistants afterwards

*Session 4*

- Summarise what two trials found about skill when practice is delegated
- Classify assistant use that keeps debugging skill and use that erodes it
- Verify a suggested fix with checks before accepting it, and own the result

#### [day2#trial-high-school] Practice with an unrestricted assistant raised practice scores and lowered exam scores

*Evidence 1 · a field trial*

| Item | Value |
| --- | --- |
| Practice, unrestricted assistant | +48% |
| Practice, guarded tutor | +127% |
| Exam without it, unrestricted | -17% |

Nearly a thousand high-school mathematics students in one school; changes relative to a control group without access. The guarded tutor's exam effect was not distinguishable from the control's.

#### [day2#trial-coding-skills] Developers who learnt a new library with an assistant understood it less

*Evidence 2 · a coding trial*

**50% vs 67%** quiz scores, with and without the assistant

- 52 mostly junior developers, randomised; a short task, then a quiz
- The **largest gap was on debugging** questions
- The assistant group finished about two minutes faster, a difference that was not statistically significant

#### [day2#patterns-keep-erode] Asking for explanations kept the skill; handing over the work eroded it

*How it was used mattered*

- **Keeps the skill.** Conceptual questions only; asking for code with an explanation; generating code, then checking your own understanding of it.
- **Erodes it.** Delegating the code; asking a question or two, then delegating the rest; asking the assistant to debug or verify for you.

In the coding trial, the delegating patterns averaged below 40% on the quiz; the patterns on the left averaged 65% or higher.

#### [day2#hint-only-tutor] A hint-only tutor answers your question with a question

*A tutor, not a solver*

**Learner:** The water total of one house is far too high. Can you write the fix?

**Tutor (good example):** I will not write the fix. Tell me your current hypothesis and the test that would prove it wrong.

The lab's tutor is a scripted stand-in that works without a network. A hosted assistant can play the same part with the course's instruction pasted first.

#### [day2#verify-a-fix] A plausible result is not a verified fix

*Before you accept a fix*

1. Reproduce the original fault, so you know what "fixed" will look like
2. Run the **existing checks**: a fix can break what used to work
3. Add a regression check that **failed before** the fix
4. Read the diff and say why it fixes the cause, in your own words

> **What goes wrong.** A suggested check that passes proves little if it was written to fit the suggested fix.

#### [day2#accountability] You are accountable for any fix you accept, whoever suggested it

*Responsible use*

- The growing manager acts on the figure, not on who wrote the line
- "The assistant said so" is not evidence; your checks and your log are
- Paste only public or synthetic material into a hosted assistant; never data that is not public

#### [day2#check-assistant-use] Which request keeps the skill?

*Checkpoint*

**Question:** After twenty minutes alone on a wrong maximum, a learner writes to an assistant. Which message keeps the debugging with the learner?

- A. Here is the whole module and its error message: find the bug and fix it
- B. Write me a test that proves my fix works
- C. I think values are compared as text: how does max() order strings?
- D. Is my fix correct? Just answer yes or no, no need for reasons

#### [day2#lab-2-4] Four transcripts and a tutor

Lab 2.4 · 40 min

Addition: an unaided fix first, then four transcripts classified, a hint-only tutor, and a suggested fix verified

[D2_4_transcripts_tutor.html](https://sdaiaacademy.github.io/fnd-prg-106/labs/D2_4_transcripts_tutor.html)

- [ ] Unaided: reproduce, fix and check the zero humidity, logging as you go (10 min)
- [ ] Classify the four transcripts, with reasons (10 min)
- [ ] Ask a hint-only tutor about the same defect, after your attempt (10 min)
- [ ] Verify T3's suggested fix on a copy and answer verify.md (8 min)
- [ ] Check the lab (2 min)
- [ ] ✱ Stretch: Rewrite T1's first message so that it keeps the thinking with the learner

#### [day2#wrap-up] Three things to keep

*Day 2 · wrap-up*

- **Halve, everywhere.** Input, code and history: each test halves what is left to search.
- **Surfaced is not made.** Read the traceback from the bottom, then ask where the bad value came from.
- **Own the fix.** Attempt alone first; ask for explanations, not answers; verify before you accept.

#### [day2#next] The supervised practical

*Next*

Two hours on lab machines with assistants blocked: trace three programs, then find and fix two seeded defects with a log and a regression check each. Your debugging log from the labs is the copy taken at the end of labs 1.4, 2.1 and 2.3.
