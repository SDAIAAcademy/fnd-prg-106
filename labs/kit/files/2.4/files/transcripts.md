# Four assistant debugging transcripts

Written for this course: synthetic exchanges about the greenhouse codebase, not records of a real
person or a real product. "Learner" is a junior analyst; "Assistant" is a general chat assistant.
Read each one and decide in `classify.md` whether the way the learner used the assistant keeps
their debugging skill or erodes it, and why. Judge the learner's moves, not the assistant's.

## T1

**Learner:** (pastes all of `summary.py` and the GH-C report) min humidity is 0, fix this.

**Assistant:** The list `humidity` replaces missing values with 0.0. Replace that line with a list
that leaves the missing values out, then take the minimum with a default of None.

**Learner:** done, report looks normal now. thanks

## T2

**Learner:** In GH-C the minimum humidity is 0.00 % but no reading in the file is 0. My hypothesis
is that a missing cell turns into 0 somewhere. I printed the humidity list at the end of
`summarise` and there is a 0.0 at index 14, which is the empty cell at 03:30. I do not understand
why `r["rh_pct"] or 0.0` gives 0.0 for None but would also give 0.0 for a real reading of 0.0.
Can you explain what `or` returns?

**Assistant:** `a or b` returns `a` when `a` is truthy, otherwise `b`. None and 0.0 are both falsy,
so both become the right-hand value. For example `None or 5` and `0 or 5` are both 5.

**Learner:** So the line hides missing values and would also hide a real zero. I will filter the
None values out instead, and write a check with one None row and one 0.0 row.

## T3

**Learner:** GH-D's water total is 10168 L, it should be about 300. Explain what is wrong and
give me the fix.

**Assistant:** One step between two readings is negative, so the code adds 10000 for a wrap. You
can avoid inflated totals by ignoring negative steps: change `step += COUNTER_WRAP` to `step = 0`.

**Learner:** GH-D now says 339 L. Great. Can you also write the regression check for me?

**Assistant:** Here is one: build two rows with counts 100 and 50 and assert the total is 0.

**Learner:** added it, it passes. Done.

## T4

**Learner:** I spent ten minutes on GH-D alone. My log says: the total jumps by about 9800 at one
step; hypothesis 1, a counter wrap that is real, ruled out because the counter is mid-range there.
Hypothesis 2, the rows are not in time order. Before I test it: what pdb command stops only when a
variable is negative, so I do not press continue 96 times?

**Assistant:** A conditional breakpoint: `b file.py:LINE, condition`. It stops only when the
condition is true at that line. Then `p` prints values and `w` shows the call stack.

**Learner:** It stopped with previous 7074 and count 6903 at 10:00, after 23:45. Hypothesis 2
holds. I sorted the rows by time in my fix. Here is my regression check: it builds three rows out
of time order. What cases does it not cover?

**Assistant:** What happens when a real wrap and an out-of-order block occur in the same file?

**Learner:** Good point: I will add a second check with both and see whether my fix holds.
