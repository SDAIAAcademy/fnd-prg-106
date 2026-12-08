"""Lab 2.2 (addition), ten error reports: the reference reading of each report.

The file is the one to open and change (the code, the input file, or the command typed); the line
is where the fault is, which is not always the line at the bottom of the traceback.
"""
import sys

from common import finish, say, start

KEY = [
    ("R01", "the command", "-", "typed exports/ for export/: the file exists, the path does not (FileNotFoundError at open, line 12)"),
    ("R02", "clean_export.py", "14", "a 0-byte file has no header, so reader.fieldnames is None; read_export never checks for an empty file"),
    ("R03", "the input file", "1", "the header says humidity instead of rh_pct; the script's own check at line 16 says so"),
    ("R04", "the input file", "5", "temp_c is n/a at 00:45; number() at line 21 cannot read it; the RuntimeError at line 60 only wraps the ValueError above it"),
    ("R05", "the input file", "6", "humidity 104.0 at 01:00 is out of range; the assertion at line 26 did its job"),
    ("R06", "clean_export.py", "37", "every temp_c is empty, so the list is empty and mean_temp divides by zero; no guard for no known value"),
    ("R07", "the input file", "4", "water_count empty at 00:30; int('') fails at line 30, wrapped by the RuntimeError at line 60"),
    ("R08", "clean_export.py", "31", "a header and no rows: counts is empty and counts[-1] fails; litres has no guard"),
    ("R09", "the input file", "4", "a byte 0xb0 (a degree sign in a legacy encoding) after 16.4 at 00:30; it surfaces at line 14 because csv reads ahead"),
    ("R10", "clean_export.py", "31", "litres ignores the counter wrap from 9999 to 0, so it is negative; the assertion at line 61 only notices it"),
]

d = start("2.2")
lines = ["report,file (clean_export.py, the input file or the command),line,cause in a few words"]
lines += [f"{r},{f},{ln},{c}" for r, f, ln, c in KEY]
(d / "answers.csv").write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
say("answers.csv written; the lab check only counts complete rows")
sys.exit(finish("2.2"))
