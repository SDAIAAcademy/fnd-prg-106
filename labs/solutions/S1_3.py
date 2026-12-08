"""Lab 1.3 (addition), from the command to the line: answers found by reading, and the call path."""
import re
import sys

from common import PY, finish, run, say, start

ANSWERS = [
    "ghreport/__main__.py runs first (python -m runs a package's __main__ module); its function main "
    "expands folders into files, then reads, cleans, summarises and prints each one.",
    "read_rows and to_number, both in ghreport/load.py: read_rows reads the CSV with csv.DictReader, "
    "to_number turns each measure into a float, or None for an empty cell.",
    "LIMITS at the top of ghreport/clean.py. 104.0 is above 100.0, so out_of_range names rh_pct, flag "
    "writes a note, and clean_rows sets the value to None: it is left out of the minimum humidity.",
    "The line 'if key in seen:' in clean_rows (ghreport/clean.py), with the key (logger, time). It "
    "appends a note 'repeated reading dropped', which the report prints under notes.",
    "The dry_hours line of summarise in ghreport/summary.py: len(dry) / READINGS_PER_HOUR. Readings "
    "come every 15 minutes, so four readings make one hour.",
    "summarise in ghreport/summary.py, at rows[0]['house']: an IndexError (list index out of range), "
    "because read_rows and clean_rows return an empty list without complaint.",
]
CALLPATH = ["ghreport/__main__.py:main", "ghreport/summary.py:summarise", "ghreport/water.py:litres_used"]

d = start("1.3")
q = d / "QUESTIONS.md"
text = q.read_text(encoding="utf-8")
parts = re.split(r"^Answer:$", text, flags=re.M)
assert len(parts) == len(ANSWERS) + 1
text = parts[0] + "".join(f"Answer: {a}{p}" for a, p in zip(ANSWERS, parts[1:]))
q.write_bytes(text.encode("utf-8"))
(d / "callpath.txt").write_bytes(("\n".join(CALLPATH) + "\n").encode("utf-8"))
say("check answer 6 by experiment: a file with a header and no rows")
(d / "empty.csv").write_bytes(b"time,house,logger,temp_c,rh_pct,moisture_pct,water_count\n")
print(run([PY, "-m", "ghreport", "empty.csv"], d).stderr.strip().splitlines()[-1])
(d / "empty.csv").unlink()
sys.exit(finish("1.3"))
