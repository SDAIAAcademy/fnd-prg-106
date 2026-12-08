"""Lab 1.4, seeded-bug hunt: reproduce each report, shrink it, test hypotheses, fix, add a regression
check that fails before the fix and passes after it, and log every step."""
import sys

from common import solution_log, PY, append, finish, replace, run, say, show, start

d = start("1.4")
DAY = "data/2026-10-14"

say("reproduce report 1: the day stops at GH-C")
show([PY, "-m", "ghreport", f"{DAY}/GH-C.csv"], d)
say("shrink: one line of GH-C with an empty moisture cell is enough")
lines = (d / DAY / "GH-C.csv").read_text(encoding="utf-8").splitlines()
empty = next(ln for ln in lines if ",," in ln)
(d / "one_row.csv").write_bytes((lines[0] + "\n" + empty + "\n").encode("utf-8"))
show([PY, "-m", "ghreport", "one_row.csv"], d)
(d / "one_row.csv").unlink()

say("reproduce report 2: GH-B alone, then the whole day (halving the input)")
out = run([PY, "-m", "ghreport", f"{DAY}/GH-B.csv"], d).stdout
print([ln for ln in out.splitlines() if "notes" in ln])
say("test the hypothesis: flag() returns the same list on every call")
show([PY, "-c", "from ghreport.clean import flag\nr = {'time': 't', 'temp_c': 99.0, 'rh_pct': 50.0, "
      "'moisture_pct': 40.0}\na = flag(r)\nb = flag(r)\nprint(a is b, len(b))"], d)

say("reproduce report 3: GH-E dry hours")
print([ln for ln in run([PY, "-m", "ghreport", f"{DAY}/GH-E.csv"], d).stdout.splitlines() if "dry" in ln])

say("the regression checks, written before the fixes")
append(d / "checks" / "check_regressions.py", '''

def check_empty_cell_is_none():
    from ghreport.load import to_number
    assert to_number("") is None
    assert to_number(" 23.4 ") == 23.4


def check_notes_do_not_leak_between_rows():
    from ghreport.clean import clean_rows
    bad = row("2026-01-01T00:00:00+03:00", rh=104.0)
    good = row("2026-01-01T00:15:00+03:00")
    kept, notes = clean_rows([bad, good])
    assert len(notes) == 1, notes
    kept, notes = clean_rows([row("2026-01-02T00:00:00+03:00")])
    assert notes == [], notes


def check_dry_hours_count_quarters():
    from ghreport.summary import summarise
    rows = [row(f"2026-01-01T00:{m:02d}:00+03:00", moisture=20.0) for m in (0, 15, 30)]
    assert summarise(rows)["dry_hours"] == 0.75
''')
show([PY, "run_checks.py"], d)  # the three new checks fail on the starting code

say("the fixes")
replace(d / "ghreport" / "load.py", "    return float(text.strip())",
        '    text = text.strip()\n    if text == "":\n        return None\n    return float(text)')
replace(d / "ghreport" / "clean.py", 'def flag(row, notes=[]):\n    """Add one note per out-of-range value of the row to notes, and return notes."""\n',
        'def flag(row, notes=None):\n    """Add one note per out-of-range value of the row to notes, and return notes."""\n'
        '    if notes is None:\n        notes = []\n')
replace(d / "ghreport" / "summary.py", "len(dry) // READINGS_PER_HOUR", "len(dry) / READINGS_PER_HOUR")
show([PY, "run_checks.py"], d)
show([PY, "-m", "ghreport", f"{DAY}/GH-E.csv"], d)

solution_log(d, ['Defect 1: the day stops at GH-C', 'Defect 2: notes repeat and leak into other houses', 'Defect 3: dry hours in whole hours only'])
sys.exit(finish("1.4"))
