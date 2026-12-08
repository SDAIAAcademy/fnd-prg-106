---
course: "Code Reading and Debugging without Assistance"
code: "FND-PRG-106"
version: "2027.1.0"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-106/slides/day1.html"
---

# Code Reading and Debugging without Assistance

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
