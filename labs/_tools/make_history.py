# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Write the practice history of lab 2.1: twenty commits of ghreport, one of which breaks the report.

    uv run labs/_tools/make_history.py

Writes labs/kit/files/2.1/history.json: for each commit its message, its fixed date, an optional tag
and the full text of every file it adds or changes. The lab tool replays it with a role as the
author, so the commit ids are the same on every machine. The breaking commit is listed in
labs/solutions/answer_key.md, never in the lab's own files.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "kit" / "base"
OUT = ROOT / "kit" / "files" / "2.1" / "history.json"


def base(path: str) -> str:
    return (BASE / path).read_text(encoding="utf-8")


def sub(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, old
    return text.replace(old, new)


INIT = '"""ghreport: the greenhouse grower\'s daily report, one per house, from logger files."""\n\nVERSION = "{}"\n'

LOAD_1 = sub(base("ghreport/load.py"), '    """\'23.4\' -> 23.4; an empty cell (the sensor gave no value) -> None."""\n', "")

MAIN_1 = '''"""Command line: python -m ghreport FILE [...]"""
import sys

from .load import read_rows


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    for path in args:
        rows = read_rows(path)
        print(f"House {rows[0]['house']}  {rows[0]['time'][:10]}  ({len(rows)} readings)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
'''

MAIN_2 = '''"""Command line: python -m ghreport FILE [...]"""
import sys

from .load import read_rows
from .summary import summarise
from .report import format_report


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    for path in args:
        rows = read_rows(path)
        print(format_report(summarise(rows)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
'''

MAIN_4 = sub(sub(MAIN_2, "from .summary import summarise\n", "from .clean import clean_rows\nfrom .summary import summarise\n"),
             "        rows = read_rows(path)\n", "        rows = read_rows(path)\n        rows, notes = clean_rows(rows)\n")
MAIN_4 = sub(MAIN_4, "from .load import read_rows\nfrom .clean import clean_rows\n", "from .load import read_rows\nfrom .clean import clean_rows\n")

MAIN_BASE = base("ghreport/__main__.py")
MAIN_10 = sub(sub(MAIN_BASE, "print(format_report(summarise(rows), notes))", "print(format_report(summarise(rows)))"),
              '''    if not paths:
        print("usage: python -m ghreport FILE_OR_FOLDER [...]", file=sys.stderr)
        return 2
''', "")
MAIN_12 = sub(MAIN_10, "print(format_report(summarise(rows)))", "print(format_report(summarise(rows), notes))")

SUMMARY_HEAD = '"""One house\'s day in a few numbers."""\n'
SUMMARY_FUNCS = '''

def known(values):
    return [v for v in values if v is not None]


def mean(values):
    values = known(values)
    if not values:
        return None
    return sum(values) / len(values)
'''
SUMMARY_2 = SUMMARY_HEAD + SUMMARY_FUNCS + '''

def summarise(rows):
    temps = [r["temp_c"] for r in rows]
    return {
        "house": rows[0]["house"],
        "day": rows[0]["time"][:10],
        "readings": len(rows),
        "mean_temp_c": mean(temps),
    }
'''
SUMMARY_3 = sub(sub(SUMMARY_2, '    temps = [r["temp_c"] for r in rows]\n',
                    '    temps = [r["temp_c"] for r in rows]\n    humidity = known(r["rh_pct"] for r in rows)\n'),
                '        "mean_temp_c": mean(temps),\n',
                '        "mean_temp_c": mean(temps),\n        "max_temp_c": max(known(temps), default=None),\n'
                '        "min_rh_pct": min(humidity, default=None),\n')
SUMMARY_6 = sub(sub(SUMMARY_3.replace(SUMMARY_HEAD, SUMMARY_HEAD + "\nDRY_BELOW = 25.0\nREADINGS_PER_HOUR = 4\n"),
                    '    humidity = known(r["rh_pct"] for r in rows)\n',
                    '    humidity = known(r["rh_pct"] for r in rows)\n'
                    '    dry = [r for r in rows if r["moisture_pct"] is not None and r["moisture_pct"] < DRY_BELOW]\n'),
                '        "min_rh_pct": min(humidity, default=None),\n',
                '        "min_rh_pct": min(humidity, default=None),\n        "dry_hours": len(dry) / READINGS_PER_HOUR,\n')
SUMMARY_7 = sub(SUMMARY_6, "\nDRY_BELOW = 25.0\nREADINGS_PER_HOUR = 4\n",
                "\nDRY_BELOW = 25.0        # soil moisture in percent: the growing manager's threshold\n"
                "READINGS_PER_HOUR = 4   # one reading every 15 minutes\n")
SUMMARY_8 = base("ghreport/summary.py")
assert SUMMARY_8 == sub(sub(SUMMARY_7, SUMMARY_HEAD, SUMMARY_HEAD + "from .water import litres_used\n"),
                        '        "dry_hours": len(dry) / READINGS_PER_HOUR,\n',
                        '        "dry_hours": len(dry) / READINGS_PER_HOUR,\n        "water_litres": litres_used(rows),\n')

REPORT_BASE = base("ghreport/report.py")
REPORT_12 = sub(REPORT_BASE, "{value:.2f}", "{value:.1f}")
REPORT_8 = sub(sub(REPORT_12, "def format_report(summary, notes):", "def format_report(summary):"),
               '''        f"  notes              {len(notes)}",
    ]
    lines += [f"    - {n}" for n in notes]
''', "    ]\n")
REPORT_6 = sub(REPORT_8, "        f\"  irrigation water   {show(summary['water_litres'], ' L')}\",\n", "")
REPORT_3 = sub(REPORT_6, "        f\"  dry hours          {show(summary['dry_hours'], ' h')}\",\n", "")
REPORT_2 = sub(sub(REPORT_3, "        f\"  max temperature    {show(summary['max_temp_c'], ' C')}\",\n", ""),
               "        f\"  min humidity       {show(summary['min_rh_pct'], ' %')}\",\n", "")

CLEAN_BASE = base("ghreport/clean.py")
COMMENT = "# The grower's own plausibility limits, not an industry standard\n"
CLEAN_5 = sub(CLEAN_BASE, COMMENT, "")
CLEAN_4 = '''"""Drop repeated readings."""


def clean_rows(rows):
    """Return (kept rows, notes). A repeated (logger, time) is dropped."""
    seen = set()
    kept = []
    notes = []
    for row in rows:
        key = (row["logger"], row["time"])
        if key in seen:
            notes.append(f"{row['time']} repeated reading dropped")
            continue
        seen.add(key)
        kept.append(row)
    return kept, notes
'''
BAD = ('        key = (row["logger"], row["time"])\n', '        key = (row["logger"], row["time"][:13])\n')
CLEAN_13 = sub(CLEAN_5, *BAD)
CLEAN_15 = sub(CLEAN_BASE, *BAD)

WATER_BASE = base("ghreport/water.py")
WATER_8 = sub(WATER_BASE, '''    """Litres used over the rows: the sum of the counter's steps, in time order."""
    ordered = sorted(rows, key=lambda r: r["time"])
    total = 0
    previous = None
    for row in ordered:''', '''    """Litres used over the rows: the sum of the counter's steps."""
    total = 0
    previous = None
    for row in rows:''')

README_BASE = base("README.md")
README_1 = '''# ghreport

The greenhouse grower's daily report from the loggers of houses GH-A to GH-F.

    python -m ghreport data/2026-10-14/GH-A.csv
'''
README_16 = '''# ghreport

The greenhouse grower's daily report. Each of the six houses, GH-A to GH-F, has one sensor
logger (LG-A to LG-F) that writes a reading every 15 minutes: air temperature, relative humidity,
soil moisture and the irrigation water meter's counter, which counts litres and wraps from 9999
to 0. The data analyst runs:

    python -m ghreport data/2026-10-14            # every house's report for one day
    python -m ghreport data/2026-10-14/GH-A.csv   # one house
    python run_checks.py                          # the checks
'''

COMMITS = [
    ("2026-09-01", "Read a logger file and count its readings",
     {"README.md": README_1, "ghreport/__init__.py": INIT.format("1.0"), "ghreport/load.py": LOAD_1,
      "ghreport/__main__.py": MAIN_1}, None),
    ("2026-09-03", "Add a summary with the mean temperature",
     {"ghreport/summary.py": SUMMARY_2, "ghreport/report.py": REPORT_2, "ghreport/__main__.py": MAIN_2}, None),
    ("2026-09-05", "Show the highest temperature and the lowest humidity",
     {"ghreport/summary.py": SUMMARY_3, "ghreport/report.py": REPORT_3}, None),
    ("2026-09-08", "Drop repeated readings", {"ghreport/clean.py": CLEAN_4, "ghreport/__main__.py": MAIN_4}, None),
    ("2026-09-10", "Blank out values outside the plausibility limits", {"ghreport/clean.py": CLEAN_5}, "v1.0"),
    ("2026-09-14", "Add dry hours", {"ghreport/summary.py": SUMMARY_6, "ghreport/report.py": REPORT_6}, None),
    ("2026-09-16", "Explain the dry threshold and the reading interval", {"ghreport/summary.py": SUMMARY_7}, None),
    ("2026-09-19", "Add irrigation water from the meter's counter",
     {"ghreport/water.py": WATER_8, "ghreport/summary.py": SUMMARY_8, "ghreport/report.py": REPORT_8}, None),
    ("2026-09-22", "Count water in time order", {"ghreport/water.py": WATER_BASE}, None),
    ("2026-09-24", "Accept a folder as well as files",
     {"ghreport/__main__.py": MAIN_10, "ghreport/__init__.py": INIT.format("1.1")}, "v1.1"),
    ("2026-09-29", "Add a check runner and three checks",
     {"run_checks.py": base("run_checks.py"), "checks/check_basics.py": base("checks/check_basics.py")}, None),
    ("2026-10-01", "List the notes under each report",
     {"ghreport/__main__.py": MAIN_12, "ghreport/report.py": REPORT_12}, None),
    ("2026-10-05", "Simplify the repeated-reading key", {"ghreport/clean.py": CLEAN_13}, None),
    ("2026-10-07", "Show two decimals in the report", {"ghreport/report.py": REPORT_BASE}, None),
    ("2026-10-09", "Say where the plausibility limits come from",
     {"ghreport/clean.py": CLEAN_15, "ghreport/__init__.py": INIT.format("1.2")}, "v1.2"),
    ("2026-10-13", "Describe the water counter in the README", {"README.md": README_16}, None),
    ("2026-10-15", "Print a usage line when no file is given", {"ghreport/__main__.py": MAIN_BASE}, None),
    ("2026-10-20", "Add a docstring to to_number", {"ghreport/load.py": base("ghreport/load.py")}, None),
    ("2026-10-22", "State that all data is synthetic", {"README.md": README_BASE}, None),
    ("2026-10-26", "Release 1.3", {"ghreport/__init__.py": INIT.format("1.3")}, "v1.3"),
]


def main() -> None:
    out = []
    for i, (day, message, files, tag) in enumerate(COMMITS):
        entry = {"date": f"{day}T{10 + i % 6:02d}:00:00+03:00", "message": message, "files": files}
        if tag:
            entry["tag"] = tag
        out.append(entry)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_bytes((json.dumps(out, indent=1, ensure_ascii=False) + "\n").encode("utf-8"))
    print(f"wrote {len(out)} commits to {OUT.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
