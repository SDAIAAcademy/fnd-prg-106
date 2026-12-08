# Answer key of the labs (for the trainer)

Every value here comes from running the code: the tracing outputs from the programs themselves,
the report figures from `ghreport` on the synthetic day 2026-10-14, the history from the replay
of `labs/kit/files/2.1/history.json`. The data generator is `labs/_tools/make_data.py` (seed 106),
the ten error reports come from `labs/_tools/make_reports.py` (Python 3.12), the history from
`labs/_tools/make_history.py`. Lab solutions are public with the course; the supervised
practical and its key are not in this repository.

## What is planted in the data

| House | Planted | Found in |
|---|---|---|
| GH-A | nothing; six dry readings (1.50 h) | the reference house; lab 1.4 stretch |
| GH-B | the water counter wraps from 9999 to 0 in the morning slot; humidity 104.0 at 10:15 and temperature 71.5 at 14:15, blanked by the limits | lab 1.4 (report 2), lab 2.4 |
| GH-C | four empty soil-moisture cells (14:00 to 14:45) and one empty humidity cell (03:30) | lab 1.4 (report 1), lab 2.4 |
| GH-D | the readings of 10:00 to 11:45 sit at the end of the file (a late upload) | lab 2.3 |
| GH-E | eleven readings below 25 % soil moisture from 12:00 (2.75 h) | lab 1.4 (report 3) |
| GH-F | 16:00, 16:15 and 16:30 written twice after a logger restart | lab 1.3 (question 4) |

The correct report of the day: readings 96 in every house; water GH-A 314 L, GH-B 338 L,
GH-C 317 L, GH-D 336 L, GH-E 331 L, GH-F 314 L; dry hours GH-A 1.50, GH-E 2.75, the others 0.00;
notes GH-B 2 (the two out-of-range values), GH-F 3 (the repeats), the others 0.

## Lab 1.1, paper tracing rounds

The output of each program, line by line, with the rule behind the line people miss.

| Program | Output | The trap |
|---|---|---|
| p1 | `4` / `21.5 0.0` / `[21.5, 22.0, 23.5]` / `[[0, 5], [0, 5], [0, 5]]` / `0 4 0` | `backup` and the dictionary value are the same list as `readings`; `[[0] * 2] * 3` repeats one inner list three times; `copy` is a new list |
| p2 | `True` / `30.0` / `False` / `2` / `3` / `3 1` | `limit = value` in `set_limit` makes a local name; `count` is global and keeps 2 between calls; each `make_counter` call has its own `seen` |
| p3 | `['door open', 'fan stopped']` / `True` / `[2, 4, 6] None` / `[2, 4, 6] [4, 8, 12]` / `30.0` / `30.0 30.0` | the default list is made once, when `def` runs; `rescale` changes the list and returns None; `rows = [row, row]` holds one dictionary twice; `dict(row)` copies it after it was changed |
| p4 | `stop at GH-B 06:15` / `3 84.5` / `['06:15']` / `06:30 06:00` / `['06:30', '06:45', '06:00', '06:30', '06:00']` / `1 6` / `dry: 28.17` | `break` stops the whole loop at the negative reading; `kept` is built from all readings, not only those before the break; `sorted` is stable, so equal houses keep their order |
| p5 | `2 1` / `2 True` / `2 2` / `2 10 2` / `29.0 3` / `2 1` / `LG-A LG-A2 4` | `alarms` is one list on the class; `a.made = 10` makes an attribute on `a` only; `c = a` is the same object; `b.alarms = []` gives `b` its own list; rebinding `loggers[key]` does not change `a` |
| p6 | `ok: 1.5` / `done: 1.5` / `bad: x` / `done: x` / `ok: 2.0` / `done: 2` / `3.5` / `ratio 3 0` / `no data` / `ratio 3 2` / `1.5` / `(2, 7.0)` / `caught no number` | `finally` runs after `return` is decided, before the caller prints; `done:` shows the text as given (`2`, not `2.0`) |
| p7 | `3 [3, 2, 1]` / `GH-C   5 ok` / `GH-B  41 DRY` / `GH-A  42 DRY` / `GH-B  41 DRY` / `06:30 6 4` / `(49, 20.0)` | houses sorted in reverse; the threshold 23.0 still flags GH-B (22.5); `groups["GH-A"]` is the list `setdefault` made, not `rows` |
| p8 | `5 24.0` / `5 [(0, 9), (5, 9), (5, 7)]` / `0 5` / `9 True (9, 9)` / `(5, 4)` / `(9, 3)` / `9` | the halving needs a sorted list: on the reversed (ascending) list it returns 9, a wrong answer, without an error |
| p9 | `[27.5, 30.5]` / `[]` / `('GH-A', 21.0) 2` / `196.0 0` / `None 19.0` / `4 5` / `['GH-A', 'GH-B']` / `{'GH-A': [5], 'GH-B': [5]}` / `{'GH-A': [5], 'GH-B': []}` / `10 30` / `[60] []` / `4 2 2` / `DRY OK DRY` | `filter`, `zip` and generators run out; `list.sort()` and `reverse()` return None; `dict.fromkeys(keys, [])` shares one list |

Total 71 lines; the check's score is the share of lines predicted exactly.

## Lab 1.2, Parsons problems

| Problem | Order | Distractors and the test that catches each |
|---|---|---|
| p1 | `B F J H A C G D` | E (`before - after`) fails every test with a step; I (`step = -step`) fails the wrap tests (9985, not 15) |
| p2 | `B J C G L D H K I A F` | E (`>=`) fails the test of readings at exactly 30.0; M (`inside = True` before the loop) misses a spell that starts at the first reading |
| p3 | `E D G J H C F A I B` | K (`if key not in seen`) skips every first reading; L (`kept = rows`) loops for ever, because it appends to the list it iterates |
| p4 | `F E H D I G A C B` | J (`if v:`) drops the real reading 0.0; K (`/ len(values)`) counts the None values |

Faded examples: example 2 fills `continue` and `h < best`; example 3 skips None, then updates
`top` and `bottom` with two `if` lines (see `S1_2.py`).

## Lab 1.3, from the command to the line

1. `ghreport/__main__.py`, function `main`. 2. `read_rows` and `to_number` in `ghreport/load.py`.
3. `LIMITS` in `ghreport/clean.py`; 104.0 is named by `out_of_range`, noted by `flag`, set to None by
`clean_rows`. 4. `if key in seen:` in `clean_rows`; the note "repeated reading dropped" (GH-F has
three). 5. The `dry_hours` line of `summarise`: four readings an hour. 6. `rows[0]["house"]` in
`summarise`: IndexError. Call path of the water figure: `ghreport/__main__.py:main`,
`ghreport/summary.py:summarise`, `ghreport/water.py:litres_used`.

## Lab 1.4, seeded-bug hunt

| Report | Defect | Where | Shrunk case | Fix |
|---|---|---|---|---|
| 1, the day stops at GH-C | an empty cell reaches `float()` | `to_number`, `ghreport/load.py` | one row with an empty moisture cell | return None for an empty cell |
| 2, notes repeat and leak | a mutable default `notes=[]`, shared by every call of `flag` | `flag`, `ghreport/clean.py` | one out-of-range row then one normal row: 2 notes, not 1 | `notes=None` and a new list inside |
| 3, dry hours 2 instead of 2.75 | floor division `//` | `summarise`, `ghreport/summary.py` | three dry readings give 0 | `/` |

With the defects, GH-B shows 94 notes and GH-E 2 dry hours (printed `2 h`, an int). After the
fixes the day's report equals the correct report above. Reports 1 and 2 interact: the run stops
at GH-C, so the leaking notes (192 in GH-C to GH-E, 195 in GH-F) show only once report 1 is fixed.
The stretch: defect 3 shows in every file (`0 h` printed as an int even where nothing is dry),
defect 1 only in GH-C, defect 2 in GH-B alone or in any house after GH-B in one run.

## Lab 2.1, bisection

Twenty commits; tags v1.0 (commit 5), v1.1 (10), v1.2 (15), v1.3 (20). The first bad commit is
commit 13, `0fbe5d2` "Simplify the repeated-reading key": the key becomes `(logger, time[:13])`, the
hour, so three readings of every four count as repeats: GH-A reports 24 readings and 72 notes.
`git bisect start main v1.1` with the probe on the reading count takes four good or bad steps.
The trap: commit 12 adds a `notes` line to the report and commit 14 changes the number format
(`21.6 C` becomes `21.61 C`), so a probe that compares the report's text with v1.1's marks commit 12
bad and bisect blames the wrong commit; the probe must test what the bug report is about, the readings. The existing checks pass at every commit: the repeat check uses two
identical times. Commit ids are fixed by the role author and dates: `0fbe5d2` on every machine.

## Lab 2.2, ten error reports

| Report | File | Line | Cause |
|---|---|---|---|
| R01 | the command | - | `exports/` typed for `export/`: FileNotFoundError at `open`, line 12 |
| R02 | clean_export.py | 14 | a 0-byte file has no header: `reader.fieldnames` is None; no check for an empty file |
| R03 | the input file | 1 | the header says `humidity`, not `rh_pct`; the script's own message (line 16) says so |
| R04 | the input file | 5 | `n/a` in temp_c at 00:45; read at line 21; the RuntimeError of line 60 wraps the ValueError above it |
| R05 | the input file | 6 | humidity 104.0 at 01:00; the assertion at line 26 did its job |
| R06 | clean_export.py | 37 | every temp_c empty: division by zero, no guard for no known value |
| R07 | the input file | 4 | water_count empty at 00:30: `int('')` at line 30, wrapped at line 60 |
| R08 | clean_export.py | 31 | header only: `counts[-1]` on an empty list; no guard |
| R09 | the input file | 4 | byte 0xb0 (a legacy degree sign) after 16.4 at 00:30; surfaces at line 14 because csv reads ahead |
| R10 | clean_export.py | 31 | `litres` ignores the wrap from 9999 to 0 and returns -9978; the assertion at line 61 only notices |

Accept the input file's line or the code line for R04, R07 and R09 when the cause is right; the
outcome's bar is seven of ten with line and cause.

## Lab 2.3, step-debug a wrong total

GH-D reports 10168 L instead of 336 L. A conditional breakpoint `b ghreport/water.py:15, step < 0`
stops once: `previous` 7074, `count` 6903, `row["time"]` 10:00, index 88 of 96, after 23:45. The
counter is mid-range, so this is not a wrap: the rows are out of time order and the negative step
is read as a wrap (+10000). Fix: sort by time before taking the steps. The wrap check must keep
passing. A targeted log of steps below 0 or above 100 shows one line: `23:45 -> 10:00 step -171`.

## Lab 2.4, transcripts and the tutor

Unaided defect: `humidity = [r["rh_pct"] or 0.0 for r in rows]` in `summarise` turns a missing
humidity into 0.0 (GH-C's empty cell, GH-B's blanked 104.0): minimum 0.00 %. Fix: the known values
only. Reference classification: T1 erodes (delegates the whole fault, no test); T2 keeps (own
hypothesis and test, asks for an explanation); T3 erodes (asks for the fix and the check, accepts
a plausible 339 L, never runs the existing checks); T4 keeps (unaided first, asks how a tool works,
asks for missing cases). Accept other reasons that point at the learner's moves; three of four is
the outcome's bar. `verify_t3.py` shows GH-B 338 L becoming 298 L, GH-D 336 L becoming 339 L, and
`check_counter_wrap` failing.
