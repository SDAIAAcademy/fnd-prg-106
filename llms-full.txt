---
course: "Code Reading and Debugging without Assistance"
code: "FND-PRG-106"
version: "2027.1.0"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-106/"
---

# Code Reading and Debugging without Assistance

Read unfamiliar code and predict what it does, then find and fix faults alone with a method, a debugger and a bisected history, and know when an assistant helps or hurts

Participants practise reading unfamiliar code and finding faults without help, the skills most at risk when practice is delegated to an assistant. Through predict-the-output drills, hand tracing, Parsons problems and seeded-bug hunts in a small data-processing codebase, they learn a repeatable method: reproduce, isolate, hypothesise, test, fix, and add a regression check.

- **Audience:** Beginners. Graduates and career changers heading for analysis, data science, data engineering or AI engineering courses, and computing graduates whose degree did not require testing, version control or reproducible environments.
- **Prerequisites:** FND-PRG-101 Python Programming for Data and AI; Runs terminal commands; Git commands are supplied
- **Case study:** The greenhouse grower: A private grower (fictional, unnamed) of vegetables under glass, with six greenhouses coded GH-A to GH-F and one sensor logger per house; a small Python codebase turns each logger's 15-minute readings (temperature, humidity, soil moisture and an irrigation water counter) into a daily report. Every lab works on synthetic logger files for one day generated with a fixed seed, with seeded defects, a history with one breaking commit and one file that gives a wrong water total; people appear only as roles.

## Outcomes

- LO1 (Awareness): Read unfamiliar code and state its output, including the effects of aliasing, scope and mutation, given printed programs of 20 to 60 lines
- LO2 (Awareness): Explain what a traceback or failing assertion reveals about where and what a fault is, given ten error reports from a cleaning script
- LO3 (Applied): Apply the reproduce, isolate, hypothesise, test and fix method to locate defects, keeping a log, given a codebase with seeded defects and no assistant
- LO4 (Applied): Use a step debugger, breakpoints and targeted logging to inspect program state, given a program that gives a wrong total on one input file
- LO5 (Awareness): Distinguish assistant use that keeps debugging skill, such as asking for explanations, from use that erodes it, given four assistant debugging transcripts

## Day 1: Read before you run

Tracing, Parsons problems, a codebase map and a method for hunting defects

#### [day1#title] Read before you run

*SDAIA Academy · Code Reading and Debugging without Assistance*

Day 1: Tracing, Parsons problems, a codebase map and a method for hunting defects

Data & AI Foundations Track · 2 teaching days · 4 sessions · 4 labs · FND-PRG-106

#### [day1#agenda] Read before you run

*Today*

- **Session 1 · Predict the output**: Trace programs of 20 to 60 lines by hand: names, objects, scope and mutation
- **Session 2 · Parsons problems and faded examples**: Order given lines into a working function, leave out the distractors, and fill faded examples
- **Session 3 · Finding your way in a codebase**: From the command a person types to the line that computes a number, across several files
- **Session 4 · Reproduce, shrink, isolate, fix**: A repeatable method for defects: reproduce, shrink, isolate by halving, hypothesise, test, fix, add a check

#### [day1#the-case] A small codebase turns sensor files into a daily report

*The case for two days*

- A **greenhouse grower** runs six houses, **GH-A to GH-F**, one logger each
- Every 15 minutes a logger records temperature, humidity, soil moisture and a water counter
- The analyst's package `ghreport` makes one report per house
- Bug reports come from the growing manager and the irrigation technician

- **By the end of Day 2.** You read code you did not write, predict it, and fix its faults alone, with a log.

> **Synthetic.** The grower, its houses, files and history are invented; people appear as roles only.

#### [day1#setup-check] Two tools and one command prove the laptop is ready

*Setup check*

```bash
# file: terminal
git --version
uv --version
uv run labs/kit/lab.py setup
cd ../debug-labs
uv run lab.py list
```

- **Git**, any recent version: the bisection lab on Day 2 uses it
- **uv**: it brings Python 3.11 or later, so nothing else to install
- A terminal: Git Bash, PowerShell, or the terminal on macOS or Linux
- The last command lists the eight labs

> **Pre-work done?** The self-study asked you to trace one program at home. Keep it open: session 1 starts from it.

#### [day1#assistants-off] Assistants stay off until the last session

*The rule of the workshop*

- **Every drill, lab and the practical.** No assistant and no tutor. Your reading, your experiments, your log.
- **Session 2.4 only.** After an unaided attempt, you compare what an AI tutor does to your thinking.

Reading and debugging are the skills most at risk when practice is handed to an assistant. Session 2.4 shows the evidence.

### Session 1: Predict the output

#### [day1#s1] Predict the output

*Session 1*

- Predict the output of a program before running it, line by line
- Keep a table of names and the objects they point at while tracing
- Spot aliasing, a shared default and a changed argument in printed code

#### [day1#predict-then-run] Predict first, then let the computer mark you

*The drill*

1. **1 · Read** the whole program once, without a pen
2. **2 · Trace** line by line, keeping a table of names
3. **3 · Write** every line you expect it to print
4. **4 · Run** and explain each difference

> **What goes wrong.** Running first and explaining afterwards feels like learning, but it trains you to accept output, not to predict it.

#### [day1#state-table] A trace table records each name and its value after each line

*Recap from FND-PRG-101*

```python
# file: trace me
total = 0
for v in [3, 5, 2]:
    if v > 2:
        total += v
print(total)
```

| After line | v | total |
| --- | --- | --- |
| 1 |  | 0 |
| 4 (v is 3) | 3 | 3 |
| 4 (v is 5) | 5 | 8 |
| 3 (v is 2) | 2 | 8 |
| 5 | 2 | prints 8 |

FND-PRG-101 traced programs of 10 to 30 lines. Here they grow to 60 lines and add three traps: aliasing, scope and mutation.

#### [day1#names-and-objects] A name points at an object; assignment moves the arrow, it never copies

*The model behind every trap*

```python
# file: example
levels = [40, 38]
spare = levels          # a second arrow
spare.append(35)        # changes the one list
print(levels)           # [40, 38, 35]
spare = [0]             # moves the arrow only
print(levels)           # [40, 38, 35]
```

- Two names, **one list**: a change through either is seen by both
- `spare = [0]` rebinds `spare`; `levels` is untouched
- `list(x)`, `x[:]` or `dict(x)` make a new object, one level deep
- Numbers and strings cannot change, so sharing them never surprises

#### [day1#aliasing-in-containers] A container can hold the same object twice

*Aliasing*

- **One object, three places.**
  ```python
  blank = {"ok": 0}
  week = [blank] * 3
  week[0]["ok"] = 7
  print(week[2]["ok"])    # 7
  ```
- **Three objects.**
  ```python
  week = [{"ok": 0} for _ in range(3)]
  week[0]["ok"] = 7
  print(week[2]["ok"])    # 0
  ```

> **Trace it.** When a list is made with `*` or filled with one name, ask how many objects exist, not how many slots.

#### [day1#scope-rule] Assigning to a name inside a function makes it local, unless you say otherwise

*Scope*

| Inside the function you write | The name is |
| --- | --- |
| only reads `threshold` | found outside: local, then enclosing, then global, then built-in |
| `threshold = 30` | a new local name; the outer one is untouched |
| `global threshold`, then assigns | the module's name, changed for everyone |
| `nonlocal seen`, then assigns | the enclosing function's name, kept between calls of the inner one |

A function that both reads and then assigns the same outer name without `global` fails with `UnboundLocalError`.

#### [day1#mutation-through-parameter] A function receives the caller's object, not a copy of it

*Mutation*

```python
# file: example
def drop_negatives(values):
    values[:] = [v for v in values if v >= 0]

def without_negatives(values):
    return [v for v in values if v >= 0]

flow = [4, -1, 6]
without_negatives(flow)
print(flow)          # [4, -1, 6]
drop_negatives(flow)
print(flow)          # [4, 6]
```

- `values[:] = ...`, `.append`, `.sort`, `.clear` change the caller's list
- `values = ...` inside the function changes nothing outside
- Methods that change a list in place return **None**

#### [day1#default-made-once] A default value is made once, when def runs, and shared by every call

*The trap that survives code review*

```python
# file: example
def remember(code, seen=[]):
    seen.append(code)
    return seen

print(remember("V1"))   # ['V1']
print(remember("V2"))   # ['V1', 'V2']
```

```python
# file: the usual cure
def remember(code, seen=None):
    if seen is None:
        seen = []
    seen.append(code)
    return seen
```

> **What goes wrong.** The first call looks right, so a test with one call passes. Trace two calls.

#### [day1#check-aliasing] What does the last line print?

*Checkpoint*

**Question:** `a = [1, 2]`, then `b = a`, then `b += [3]`, then `b = b + [4]`, then `print(a, b)`.

- A. [1, 2] [1, 2, 3, 4]
- B. [1, 2, 3] [1, 2, 3, 4]
- C. [1, 2, 3, 4] [1, 2, 3, 4]
- D. [1, 2] [1, 2, 4]

#### [day1#lab-1-1] Paper tracing rounds

Lab 1.1 · 50 min

Three timed rounds of three printed programs: predict every line, then check against a real run

[D1_1_paper_tracing.html](https://sdaiaacademy.github.io/fnd-prg-106/labs/D1_1_paper_tracing.html)

- [ ] Round 1: trace p1 to p3 on paper and write your predictions (12 min)
- [ ] Check round 1, trace again where it differs, then run the program (6 min)
- [ ] Round 2: trace p4 to p6 (14 min)
- [ ] Round 3: trace p7 to p9 (14 min)
- [ ] Read your score and explain one surprise to your partner (4 min)
- [ ] ✱ Stretch: Step through p5 in a tracing aid such as Python Tutor and draw its objects at the last line

### Session 2: Parsons problems and faded examples

#### [day1#s2] Parsons problems and faded examples

*Session 2*

- Arrange given lines into a function that passes its tests
- Say why each distractor line breaks the function
- Explain a worked example aloud, then complete a faded copy of it

#### [day1#parsons-what] A Parsons problem gives you the right lines in the wrong order

*Parsons problems*

- You choose the **order and the structure**, not the syntax
- Every line is real code: you must read each one to place it
- The function must pass its tests, so a guess shows at once
- Distractors are lines that look right and are not

```python
# file: a tiny one
A:     return n
B: def count_warm(temps, limit):
C:         if t > limit:
D:     n = 0
E:     for t in temps:
F:             n += 1
```

#### [day1#distractors] A distractor is a near miss that a test can catch

*Distractor lines*

| Right line | Distractor | The test that catches it |
| --- | --- | --- |
| `if t > limit:` | `if t >= limit:` | a value exactly at the limit |
| `if t is not None:` | `if t:` | a real reading of `0.0` |
| `for i in range(1, len(xs)):` | `for i in range(len(xs)):` | the first item, which `xs[i - 1]` pairs with the last |
| `out = []` | `out = values` | the input list after the call |

For each line you leave out, say which test it breaks. That sentence is the skill.

#### [day1#faded-examples] Read a complete example, then complete copies with more of it missing

*Faded worked examples*

1. **Example 1** complete: read it aloud, line by line
2. **Example 2** the same pattern, two lines blank
3. **Example 3** the same pattern, most lines blank

> **Why it works.** You copy the structure of the solution, not its text: each blank asks what that line is for.

#### [day1#explain-aloud] Pairs split the work: one arranges, one explains

*Explaining code aloud*

- **The arranger.** Places the lines and writes the order. Does not explain.
- **The explainer.** Says what each line does as it is placed, and stops the arranger at any line they cannot explain.

- Swap roles after every problem
- "I don't know what this line is for" is a good sentence: it is where the bug hides

#### [day1#read-tests-first] Read the tests before the code: they say what the code promises

*Where to start reading*

```python
# file: tests of a function you have not seen
assert median_known([3.0, None, 1.0]) == 2.0
assert median_known([None]) is None
assert median_known([]) is None
```

- Line 1: missing values are skipped, and the median of two is their mean
- Lines 2 and 3: no known value gives None, not an error
- Now you know what to look for in the body

#### [day1#worked-parsons] Solve one aloud: the lines, the tests, then the order

*Demonstration*

```python
# file: lines
A:     return hot
B:     hot = []
C: def hot_houses(temps, limit=30.0):
D:         if t is not None and t > limit:
E:     for house, t in temps.items():
F:             hot.append(house)
G:     hot = temps
H:         if t > limit:
```

```python
# file: tests
assert hot_houses({"H1": 31.0, "H2": None}) == ["H1"]
assert hot_houses({}) == []
```

Order: C B E D F A. G returns the dictionary itself; H fails on None.

#### [day1#parsons-evidence] Reading and ordering code is practice you can check in minutes

*Why drill this way*

- A Parsons problem isolates **structure**: loops, conditions and order, with no typing errors in the way
- A faded example moves you from reading a solution to producing one, a step at a time
- Both give an answer the tests can mark at once, so you practise many times in one session
- Both are the practice an assistant would otherwise do for you

#### [day1#check-parsons] Which line is the distractor?

*Checkpoint*

**Question:** A function must return the number of readings strictly above `limit`, ignoring missing ones (None). Its test includes a reading exactly equal to `limit` and a reading of None. Which of these lines must be left out?

- A. n = 0
- B. if v is not None and v > limit:
- C. return n
- D. if v is not None and v >= limit:

#### [day1#lab-1-2] Parsons problems in pairs

Lab 1.2 · 50 min

Four Parsons problems with distractor lines and three faded examples, one partner arranging, one explaining

[D1_2_parsons_pairs.html](https://sdaiaacademy.github.io/fnd-prg-106/labs/D1_2_parsons_pairs.html)

- [ ] Pair up: one arranges p1, the other explains each line aloud; swap for p2 (12 min)
- [ ] p3 and p4, swapping roles; say why each left-out line is wrong (14 min)
- [ ] Check the orders and fix any that fail their tests (6 min)
- [ ] Faded examples: read example 1 aloud, fill examples 2 and 3 (14 min)
- [ ] Name one distractor that looked right and the test that caught it (4 min)
- [ ] ✱ Stretch: Write a Parsons problem for your partner from clean_rows, with two distractors of your own

### Session 3: Finding your way in a codebase

#### [day1#s3] Finding your way in a codebase

*Session 3*

- Find the entry point that a command runs in a multi-file package
- Follow a value through the call path with search and reading alone
- Explain what a module does aloud before changing it

#### [day1#python-m] The command a person types tells you which file runs first

*Entry points*

| Command | Runs first |
| --- | --- |
| `python tool.py` | `tool.py`, from the top |
| `python -m tool` (a package) | `tool/__main__.py` |
| `python -m tool.sub` | `tool/sub.py` |
| an installed command `tool` | the function named in the project's metadata |

Then look for the guard `if __name__ == "__main__":` and the function it calls: that is where the work starts.

#### [day1#imports-are-a-map] The import lines of each file are a map of who uses whom

*The map*

```bash
# file: terminal
grep -n "^from\|^import" pkg/*.py
grep -n "def " pkg/*.py
grep -rn "THRESHOLD" pkg
```

- The first line lists every dependency, file by file
- The second lists every function and where it lives
- The third finds where a name is defined and every place it is used
- On Windows without Git Bash: your editor's search, or `findstr /n`

#### [day1#follow-one-value] Follow one value from where it is printed back to where it is made

*Reading with a question*

1. **1 · The output** find the format string that prints it
2. **2 · The key** which dictionary key or variable fills it
3. **3 · The maker** the function that sets that key
4. **4 · Its inputs** where those come from, one level at a time

> **Read with a question.** "Where does this number come from?" is answered in minutes; "how does this package work?" is never finished.

#### [day1#call-path] A call path names each function between the command and the line

*A call path*

```
# file: callpath.txt of an invented package
shop/__main__.py:main
shop/orders.py:load_orders
shop/money.py:parse_amount
```

- One line per call, from the outside in
- Each line is a **file** and a **function**
- The last line is where the value is computed
- Later, a traceback prints the same path for you, when something fails

#### [day1#explain-a-module] Explain a module in three sentences before you change it

*Explaining code aloud*

1. **What it is for**: one sentence a non-programmer would understand
2. **What goes in and what comes out**: its functions' arguments and returns
3. **What it assumes**: the order of rows, a unit, a column that must exist

> **What goes wrong.** The third sentence is the one people skip, and it is where most faults hide: an assumption that a later file breaks.

#### [day1#top-down-bottom-up] Read top down to see the plan, bottom up to see what a line really does

*Two ways in*

- **Top down.** Start at the entry point and read only the names of the functions it calls. You get the plan of the program in a minute.
- **Bottom up.** Start at one line and trace its inputs by hand. You get the truth about that line, whatever the names promise.

Switch when the plan stops answering your question. A function called `clean` may not clean what you think.

#### [day1#predict-the-failure] Predict where an odd input would fail before you try it

*From reading to debugging*

- An empty file, a missing cell, a row out of order, a value at the limit
- Trace the odd input through the call path on paper and name the line that fails
- Then run it: a correct prediction means you understand the code; a wrong one shows you where you do not

> **In the lab.** Question 6 asks you to predict one failure by reading, then test it.

#### [day1#check-entry-point] Where do you start reading?

*Checkpoint*

**Question:** A colleague runs `python -m invoices summary march`. The package `invoices/` has `__init__.py`, `__main__.py`, `load.py`, `summary.py` and `tests/`. The printed total is wrong. Which file do you open first?

- A. invoices/__main__.py, to see what the command calls
- B. invoices/summary.py, because the command says summary
- C. invoices/__init__.py, because it runs first
- D. the tests/ folder, to see what is checked

#### [day1#lab-1-3] From the command to the line

Lab 1.3 · 50 min

Addition: map the report codebase by reading, write the call path of the water figure, and explain it aloud

[D1_3_command_to_line.html](https://sdaiaacademy.github.io/fnd-prg-106/labs/D1_3_command_to_line.html)

- [ ] Start the lab, run the report once and list the files (5 min)
- [ ] Find the entry point and answer questions 1 and 2 (10 min)
- [ ] Follow the data with search and reading: questions 3 to 5 (15 min)
- [ ] Write the call path of the water figure in callpath.txt (8 min)
- [ ] Predict question 6, then explain two answers aloud to your partner (8 min)
- [ ] Check the lab (4 min)
- [ ] ✱ Stretch: Draw the module map: which file imports which, and which function the command never calls

### Session 4: Reproduce, shrink, isolate, fix

#### [day1#s4] Reproduce, shrink, isolate, fix

*Session 4*

- Reproduce a reported fault with one command and shrink it to a few rows
- Isolate a fault by halving the input and the code, testing one hypothesis at a time
- Fix a defect and add a regression check that failed before the fix

#### [day1#the-method] Six steps turn a bug report into a fix you can defend

*A repeatable method*

1. **Reproduce** one command, every time
2. **Isolate** shrink the input, halve the code
3. **Hypothesise** one cause you can test
4. **Test** an experiment that could prove it wrong
5. **Fix** the cause, not the symptom
6. **Guard** a regression check

> **Write it down as you go.** The log is the evidence of method, wrong hypotheses included.

#### [day1#reproduce] A fault you cannot reproduce on demand cannot be fixed with confidence

*Step 1 · Reproduce*

- Turn the report into **one command** that shows the wrong output every time
- Write down what it prints and what it should print
- If it fails only sometimes, find what differs between runs: the input, the order, the time

> **What goes wrong.** Fixing what you think the reporter meant. Reproduce their exact words first.

#### [day1#shrink] The smallest failing input points at the fault

*Step 2 · Shrink*

```python
# file: an invented example: 2,000 rows, wrong mean
rows = load("week.csv")        # fails
rows = rows[:1000]             # still fails?
rows = rows[:500]              # still fails?
...
rows = [{"temp": "9.5"},
        {"temp": "10.0"}]      # two rows fail
```

- Cut the input in half and keep the half that still fails
- Stop when every row left is needed
- Two rows that fail tell you more than two thousand
- The shrunk case becomes your regression check

#### [day1#halve-input] Halving finds one bad item among a thousand in about ten tries

*Step 3 · Isolate the input*

**10** halvings narrow 1,000 items to one (2 to the 10th is 1,024)

- Run on the first half of the files; then on the half of that half that fails
- Two halves that both fail: each holds a bad item, or the fault needs something they share
- Neither half fails: the fault needs items from both halves, such as an order or a state carried between files

#### [day1#halve-code] Check the data at the halfway point of the pipeline

*Step 3 · Isolate the code*

**load** rows right? → **clean** rows right? → **summarise** numbers right? → **format** text right?

- Print or assert the value between two stages: right there means the fault is later; wrong means earlier
- Each check halves the code left to read

#### [day1#hypothesis-log] Each hypothesis gets one test that could prove it wrong

*Steps 4 and 5 · Hypothesise and test*

| Hypothesis | Test | Result |
| --- | --- | --- |
| 1. the file has a malformed number | print the rows near the failure | ruled out: the cells are well formed |
| 2. the comparison works on text | `print(type(row["temp"]))` | kept: `<class 'str'>` |

Ruling a hypothesis out is progress. Write it in the log, with the test.

#### [day1#regression-check] A regression check fails before the fix and passes after it

*Step 6 · Fix, then guard*

```python
# file: checks/check_regressions.py (invented example)
def check_max_compares_numbers():
    rows = [{"temp": 9.5}, {"temp": 10.0}]
    assert highest(rows) == 10.0
```

1. Write the check from the shrunk case
2. Run it on the unfixed code: it must **fail**
3. Fix the cause
4. Run it again: it must pass, and so must every other check

> **What goes wrong.** A check written after the fix often passes on the old code too, and then it guards nothing.

#### [day1#traceback-recap] A traceback's last line names the error; the lines above it name the path

*Recap from FND-PRG-101*

Read it from the bottom: the error type and message, then the last frame in your own code. Session 2.2 goes further.

#### [day1#check-method] What is the next step?

*Checkpoint*

**Question:** A report of six files prints a wrong total for one house. You can reproduce it with one command. You suspect the cleaning step but have not checked anything yet. What do you do next?

- A. Rewrite the cleaning step more carefully, since that is where you suspect the fault
- B. Write a regression check for the whole report before touching anything else
- C. Run that house's file alone, printing the rows before and after cleaning
- D. Run all six files again with more output

#### [day1#lab-1-4] Seeded-bug hunt in a synthetic sensor-data codebase

Lab 1.4 · 50 min

Three bug reports traced to their defects, each fixed, guarded by a regression check and logged

[D1_4_seeded_bug_hunt.html](https://sdaiaacademy.github.io/fnd-prg-106/labs/D1_4_seeded_bug_hunt.html)

- [ ] Read the three reports; reproduce each with one command (8 min)
- [ ] Shrink each failing case to a few rows (8 min)
- [ ] Hypothesise and test by halving input and code; log each test (16 min)
- [ ] A regression check per defect: see it fail, then fix (12 min)
- [ ] Run all checks, finish the log, check the lab (6 min)
- [ ] ✱ Stretch: Run each file alone: which defect shows in every file, which in one only?

#### [day1#wrap-up] Three things to keep

*Day 1 · wrap-up*

- **Predict before you run.** A name points at an object; trace the arrows, then let the run mark you.
- **Read with a question.** From the command to the line, one call at a time, and say it aloud.
- **Method over hunches.** Reproduce, shrink, halve, test one hypothesis, fix, and guard it.

#### [day1#next] Day 2: hunt with method and tools

*Next*

Before then, 30 minutes of guided self-study: reread your lab 1.4 log and plan the next test for each defect, write one faded example for a colleague, and read the "Bisect run" section of `git help bisect`.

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
