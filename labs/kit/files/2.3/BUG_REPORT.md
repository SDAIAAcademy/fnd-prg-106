# Bug report: a wrong water total, from the irrigation technician

> On 2026-10-14 every house used between 300 and 350 litres, as usual, and the reports agree for
> five houses. GH-D says 10168 L. The meter in GH-D was read by hand at the start and the end of
> the day, and it moved by a little over 300 litres. GH-D's logger lost its connection in the
> morning and sent part of the day later than usual.

Reproduce it:

    uv run python -m ghreport data/2026-10-14/GH-D.csv

This lab is about the debugger. Find the fault by stopping the program where the total grows
wrongly and looking at the values there, not by reading every line or adding prints everywhere.

    uv run python -m pdb -m ghreport data/2026-10-14/GH-D.csv

Then write the pdb commands that exposed the fault into `commands.txt` and record the session:

    uv run lab.py record 2.3          (from the workspace folder)

What to hand in: the fix, one regression check in `checks/check_regressions.py` that fails before
the fix and passes after it, `debug_session.txt`, and one complete entry in `DEBUG_LOG.md`.
Keep the meter's wrap from 9999 to 0 working: `python run_checks.py`.
