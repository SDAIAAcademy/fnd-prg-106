"""Lab 2.3, step-debug a wrong total: a conditional breakpoint where the counter's step is negative,
the values that expose the fault, the recorded session, the fix and its regression check."""
import sys

from common import solution_log, PY, append, finish, lab, replace, say, show, start

d = start("2.3")
DAY = "data/2026-10-14"

say("reproduce")
show([PY, "-m", "ghreport", f"{DAY}/GH-D.csv"], d)

say("the session that exposed the fault: stop only when a step is negative")
(d / "commands.txt").write_bytes("""# run: -m ghreport data/2026-10-14/GH-D.csv
b ghreport/water.py:15, step < 0
c
p previous, count
p row["time"]
p rows.index(row), len(rows)
p [r["time"][11:16] for r in rows[38:42]]
w
""".encode("utf-8"))
print(lab("record", "2.3").stdout)

say("targeted logging, the alternative to stepping: one line for each big step")
show([PY, "-c", """
import logging
from ghreport.load import read_rows
logging.basicConfig(level=logging.DEBUG, format="%(levelname)s %(message)s")
rows = read_rows("data/2026-10-14/GH-D.csv")
for before, after in zip(rows, rows[1:]):
    step = after["water_count"] - before["water_count"]
    if step < 0 or step > 100:
        logging.debug("%s -> %s step %d", before["time"][11:16], after["time"][11:16], step)
"""], d)

say("regression check first, then the fix")
append(d / "checks" / "check_regressions.py", '''

def check_rows_out_of_time_order():
    from ghreport.water import litres_used
    rows = [row("2026-01-01T00:00:00+03:00", count=100), row("2026-01-01T00:30:00+03:00", count=130),
            row("2026-01-01T00:15:00+03:00", count=110)]
    assert litres_used(rows) == 30


def check_wrap_and_late_rows_together():
    from ghreport.water import litres_used
    rows = [row("2026-01-01T00:00:00+03:00", count=9990), row("2026-01-01T00:30:00+03:00", count=20),
            row("2026-01-01T00:15:00+03:00", count=5)]
    assert litres_used(rows) == 30
''')
replace(d / "ghreport" / "water.py", '''    """Litres used over the rows: the sum of the counter's steps."""
    total = 0
    previous = None
    for row in rows:''', '''    """Litres used over the rows: the sum of the counter's steps, in time order."""
    ordered = sorted(rows, key=lambda r: r["time"])
    total = 0
    previous = None
    for row in ordered:''')
show([PY, "run_checks.py"], d)
show([PY, "-m", "ghreport", f"{DAY}/GH-D.csv"], d)

solution_log(d, ['Defect 1: the wrong water total of GH-D'])
sys.exit(finish("2.3"))
