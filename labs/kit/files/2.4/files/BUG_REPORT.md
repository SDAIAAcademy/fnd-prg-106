# Bug report: a humidity nobody measured, from the growing manager

> The reports for 2026-10-14 say the minimum humidity in GH-B and GH-C was 0.00 %. No greenhouse
> of ours has ever been that dry, and the sensors never send 0. The other four houses look normal.

    uv run python -m ghreport data/2026-10-14/GH-C.csv

## The order of this lab

1. **Unaided first (10 minutes).** No assistant, no tutor. Reproduce, shrink, hypothesise, test,
   fix, and add a regression check. Write your entry in `DEBUG_LOG.md` as you go, even if you do
   not finish.
2. **Four transcripts.** Read `transcripts.md` and fill `classify.md`.
3. **The tutor.** Only now: ask a tutor about this same defect. Use the scripted stand-in
   (`uv run lab.py tutor` in the workspace) or a hosted chat assistant your trainer allows, with
   `TUTOR.md` pasted as your first message. Never paste data that is not public.
4. **Verify a suggested fix.** Answer `verify.md`.
