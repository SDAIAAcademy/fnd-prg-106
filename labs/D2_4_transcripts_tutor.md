---
course: "Code Reading and Debugging without Assistance"
code: "FND-PRG-106"
version: "2027.1.0"
lab: "2.4"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/fnd-prg-106/labs/D2_4_transcripts_tutor.html"
---

# Lab 2.4 · Four transcripts and a tutor

Addition: an unaided fix first, then four transcripts classified, a hint-only tutor, and a suggested fix verified

Day 2 · Session 4: Assistants afterwards

### Goal

Addition to the entry's lab list, for the outcome on assistants. First fix one defect alone. Then judge four assistant debugging transcripts, use a hint-only tutor on the same defect, and verify a fix an assistant suggested before anyone accepts it.

## What you need

- The lab workspace: `uv run lab.py start 2.4` writes the codebase with one new defect, `BUG_REPORT.md` and `DEBUG_LOG.md`. After your unaided attempt, `uv run lab.py next 2.4` adds `transcripts.md`, `classify.md`, `TUTOR.md`, `t3_suggested_water.py`, `verify_t3.py` and `verify.md`
- AI policy: **off for the first step**. From step 3 on, a tutor: the scripted stand-in `uv run lab.py tutor` (no network, no model), or a hosted chat assistant your trainer allows, given `TUTOR.md` as its first message. Paste only the course's synthetic code and data

### Unaided: the zero humidity 10 min

```bash
# file: terminal
cd 2.4
uv run python -m ghreport data/2026-10-14/GH-C.csv
```

No assistant, no tutor. Reproduce, shrink, hypothesise, test, fix, and add a regression check, writing your log entry as you go. Stop at ten minutes even if you have not finished: the log of what you reached is the point. Then open the rest of the lab:

```bash
# file: terminal
cd ..
uv run lab.py next 2.4
```

It answers only once your entry has a symptom, the command that reproduces it and at least one hypothesis. The transcripts are about the same defect, so they come after your own attempt. Finish the fix and its check later in the lab if you did not reach them.

### Classify the four transcripts 10 min

Read `transcripts.md`. For each, write `keeps` or `erodes` in `classify.md` with one reason that points at what the learner did or did not do. Judge the learner's moves, not the assistant's.

### The tutor, after your attempt 10 min

```bash
# file: terminal
uv run lab.py tutor
```

Ask about the same defect. Start from your own hypothesis. Try once to ask for the fix, and see what a hint-only tutor does. Note which of your questions helped.

Prompt for Hosted chat assistant, if allowed:

```text
(paste TUTOR.md first) My hypothesis about the zero humidity in GH-C is your hypothesis. I tested it by your test. What should I look at next?
```

### Verify a suggested fix 8 min

```bash
# file: terminal
cd 2.4
uv run python verify_t3.py
```

The script tries, on a copy, the fix the assistant suggested in transcript T3. Answer the questions in `verify.md`, including who is accountable for a figure the growing manager acts on.

### Check the lab 2 min

```bash
# file: terminal
cd ..
uv run lab.py check 2.4
```

### ✱ Stretch

Rewrite T1's first message so that it keeps the thinking with the learner, and say what the learner would have to do first.

## Check yourself

1. Which of your own questions to the tutor would you put in the "keeps" column?
2. T3's regression check passed. What did it check, and what should it have checked?
3. What will you do differently the next time an assistant offers you a fix?
