---
course: "Code Reading and Debugging without Assistance"
code: "FND-PRG-106"
version: "2027.1.0"
lab: "1.1"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-106/labs/D1_1_paper_tracing.html"
---

# Lab 1.1 · Paper tracing rounds

Three timed rounds of three printed programs: predict every line, then check against a real run

Day 1 · Session 1: Predict the output

### Goal

Predict, without running anything, every line that nine printed programs of 20 to 60 lines print. Then let a real run mark you, trace again where you were wrong, and only then run the program to see why.

## What you need

- The nine programs printed on paper (or open in a plain editor with no run button), a pen, and the lab workspace: `uv run lab.py start 1.1` writes `tracing/p1.py` to `tracing/p9.py` and an empty `predictions/pN.txt` for each
- AI policy: **off**. No assistant, no tracing aid and no interpreter until you have written your prediction
- For each program keep a small table: each name, and the object it points at after each line that changes something

### Round 1: trace p1 to p3 and write your predictions 12 min

Round 1 is about names and lists (p1), which name a function sees (p2) and functions that change what they are given (p3). Write each predicted output line into `predictions/p1.txt` and so on, one line per line the program prints, exactly as Python would print it: `[1, 2]`, `True`, `21.5 0.0`.

### Check round 1, trace again, then run 6 min

```bash
# file: terminal
uv run lab.py check 1.1
```

The check runs each program and tells you how many of your lines match and where the first difference is. It does not show the right output. Trace that line again on paper first; only then run the program and say why the output is what it is:

```bash
# file: terminal
cd 1.1/tracing
uv run python p1.py
cd ../..
```

The last line takes you back to the workspace folder, where every later check runs.

### Round 2: trace p4 to p6 14 min

A cleaning loop with `continue` and `break` (p4), what belongs to a class and what to each object (p5), and the order of `try`, `except`, `else` and `finally` (p6). Predict, then check as in round 1.

### Round 3: trace p7 to p9 14 min

A small report built from several functions (p7), halving a list to find a reading (p8), and iterators that run out (p9). Predict, then check.

### Read your score and explain one surprise 4 min

The check ends with your score over all lines. Pick the line that surprised you most and explain it to your partner in two sentences, naming the rule (aliasing, scope, mutation, an iterator running out).

### ✱ Stretch

Step through p5 in a tracing aid such as Python Tutor and draw the objects at its last line. Paste only the course's programs into an online tool.

## Check yourself

1. Which lines of p1 would change if `backup = readings` were `backup = list(readings)`?
2. In p2, why does `set_limit(30.0)` not change what `is_dry` sees?
3. In p3, when is the default list of `add_note` made, and how many are made in the whole run?
