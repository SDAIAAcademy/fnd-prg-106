---
course: "Code Reading and Debugging without Assistance"
code: "FND-PRG-106"
version: "2027.1.0"
lab: "1.2"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-106/labs/D1_2_parsons_pairs.html"
---

# Lab 1.2 · Parsons problems in pairs

Four Parsons problems with distractor lines and three faded examples, one partner arranging, one explaining

Day 1 · Session 2: Parsons problems and faded examples

### Goal

In pairs, put given lines of code in order so that each function passes its tests, leaving out the lines that look right but are not. Then read a complete worked example aloud and complete two faded copies of it.

## What you need

- A partner, and the lab workspace: `uv run lab.py start 1.2` writes `parsons/p1.txt` to `p4.txt`, an empty `pN.order` for each, and `faded.py`
- AI policy: **off**. The tests in each problem file are the only judge
- Each problem lists lines labelled with letters, with their indentation, and its tests under `TESTS`. Two lines in each are distractors

### p1, then p2, swapping roles 12 min

One partner, the arranger, writes the letters in order into `p1.order` (for example `C A F`). The other, the explainer, says aloud what each line does as it is placed, and stops the arranger at any line they cannot explain. Swap roles for p2.

### p3 and p4 14 min

Same roles, swapped again. For each line you leave out, say which test it would break and why. A distractor that would make the function loop for ever counts as breaking it.

### Check the orders 6 min

```bash
# file: terminal
uv run lab.py check 1.2
```

The check assembles your lines and runs the tests. It says which problems pass and the kind of error for the others, never the order. Fix and check again.

### Faded examples 14 min

Open `faded.py`. Example 1 is complete: the explainer reads it aloud, line by line. Example 2 has two blanks (`____`), example 3 has five. Fill them, then run the file until it prints that all examples pass, and check the lab once more:

```bash
# file: terminal
cd 1.2
uv run python faded.py
cd ..
uv run lab.py check 1.2
```

### One distractor that looked right 4 min

As a pair, name the distractor that fooled you longest and the test that caught it. Your trainer collects one from each pair.

### ✱ Stretch

Write a Parsons problem for your partner from `clean_rows` in the report codebase (lab 1.3 has it), with two distractors of your own and tests that catch both.

## Check yourself

1. In p2, which test tells `>` from `>=`, and which one catches a wrong start value of `inside`?
2. In p4, why is `if v:` wrong when `if v is not None:` is right?
3. What did explaining aloud catch that the tests did not?
