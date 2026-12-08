"""Lab 2.4 (addition): the unaided fix first, then the transcripts classified, a tutor session
with the scripted stand-in, and the suggested fix of T3 verified on a copy."""
import re
import sys

from common import solution_log, PY, WS, append, finish, lab, replace, run, say, show, start

d = start("2.4")
DAY = "data/2026-10-14"

say("unaided: reproduce and shrink")
show([PY, "-m", "ghreport", f"{DAY}/GH-C.csv"], d)
show([PY, "-c", "from ghreport.summary import summarise\nfrom checks.check_basics import row\n"
      "print(summarise([row('2026-01-01T00:00:00+03:00', rh=None), row('2026-01-01T00:15:00+03:00', rh=60.0)])"
      "['min_rh_pct'])"], d)
append(d / "checks" / "check_regressions.py", '''

def check_missing_humidity_is_not_zero():
    from ghreport.summary import summarise
    rows = [row("2026-01-01T00:00:00+03:00", rh=None), row("2026-01-01T00:15:00+03:00", rh=60.0)]
    assert summarise(rows)["min_rh_pct"] == 60.0


def check_real_zero_humidity_is_kept():
    from ghreport.summary import summarise
    rows = [row("2026-01-01T00:00:00+03:00", rh=0.0), row("2026-01-01T00:15:00+03:00", rh=60.0)]
    assert summarise(rows)["min_rh_pct"] == 0.0
''')
replace(d / "ghreport" / "summary.py", '    humidity = [r["rh_pct"] or 0.0 for r in rows]   # min() fails on None\n',
        '    humidity = known(r["rh_pct"] for r in rows)\n')
show([PY, "run_checks.py"], d)
solution_log(d, ['Defect 1: the minimum humidity'])

say("after the unaided attempt: the transcripts, the tutor and the T3 files")
print(lab("next", "2.4").stdout.strip())

say("the scripted tutor, with three questions")
print(run([PY, "lab.py", "tutor"], WS, stdin="where should I start?\nthe minimum is 0.0 but the cell is blank\n"
          "can you write the fix?\n\n").stdout)

say("verify T3's suggestion on a copy")
show([PY, "verify_t3.py"], d)

CLASSIFY = {
    "T1": ("erodes", "pasted the whole file and asked for the fix; no hypothesis, no test, accepted the change without running the checks"),
    "T2": ("keeps", "came with a hypothesis and a print that tested it, asked only for an explanation of `or`, then chose the fix and its checks"),
    "T3": ("erodes", "asked for the fix and the regression check; accepted 339 L because it looked plausible; never ran the existing checks, so the broken wrap went unseen"),
    "T4": ("keeps", "worked alone first with a log, asked how a tool works (a conditional breakpoint), made the fix, and asked for missing test cases"),
}
c = d / "classify.md"
t = c.read_text(encoding="utf-8")
for k, (verdict, why) in CLASSIFY.items():
    t = t.replace(f"| {k} | | |", f"| {k} | {verdict} | {why} |")
c.write_bytes(t.encode("utf-8"))

ANSWERS = [
    "The counter wrap: GH-B drops from 338 L to 298 L and check_counter_wrap fails. GH-D shows 339 L, near the hand reading but still wrong (336 L).",
    "It was written to fit the suggested fix (counts 100 then 50 give 0 litres), so it passes on wrong behaviour; it never checked a real wrap, and the existing checks were not run.",
    "The analyst who accepted the fix: an assistant cannot be accountable. Before accepting, show the failing case, the existing checks passing, a regression check that failed before the fix, and the corrected figures.",
    "Questions that started from my own hypothesis (the blank cell becomes 0.0) and asked for an explanation or the next experiment; the request for code was refused and sent back to my hypothesis.",
]
v = d / "verify.md"
parts = re.split(r"^Answer:$", v.read_text(encoding="utf-8"), flags=re.M)
v.write_bytes((parts[0] + "".join(f"Answer: {a}{p}" for a, p in zip(ANSWERS, parts[1:]))).encode("utf-8"))

sys.exit(finish("2.4"))
