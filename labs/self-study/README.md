# Guided self-study: one hour

Two parts of 30 minutes, done alone and without an assistant: the first before Day 1, the
second between the two days. Both use the lab workspace (see `labs/README.md`).

## Before Day 1 (30 minutes)

1. **Set up (10 minutes).** Install uv and Git if you do not have them, then run the four set-up
   commands in `labs/README.md` until `uv run lab.py list` prints the eight labs. If something fails,
   bring the message to the first session: the trainer starts with the setup check.
2. **Warm up on tracing (15 minutes).** Start lab 1.1 (`uv run lab.py start 1.1`) and trace only
   `tracing/p1.py` on paper. Write your prediction in `predictions/p1.txt` and run
   `uv run lab.py check 1.1`; ignore what it says about p2 to p9. If a line differs, trace it again
   in a tracing aid such as Python Tutor, then write down in one sentence why.
3. **Read one traceback (5 minutes).** Run `uv run python -c "int('12.5')"` and say which line of
   the traceback names the problem and which names the place.

## Between the days (30 minutes)

1. **Plan the next tests (15 minutes).** Recall your lab 1.4 log, or reread it if your workspace is
   with you. For each defect, write on paper the hypothesis you would test next and the experiment
   that could prove it wrong. Your trainer copied the log at the end of the session, and that copy
   is the one marked: what you write between the days is practice and is not marked.
2. **One more faded example (10 minutes).** In `1.2/faded.py`, write an example 4 yourself: the
   number of known readings above a threshold, with three lines left blank, and give it to a
   colleague on Day 2.
3. **Prepare for bisection (5 minutes).** Read the "Bisect run" section of `git help bisect`
   and note what the exit codes 0, 1 and 125 mean to `git bisect run`.
