# Bug reports on ghreport, day 2026-10-14

Three reports reached the data analyst on the same morning. Each may have one cause or several,
and two may share a cause: that is for you to find. All data is synthetic; people appear as roles.

## Report 1, from the growing manager

> I ran the whole day with `python -m ghreport data/2026-10-14` and it printed GH-A and GH-B, then
> stopped with a long error. GH-C never came out. The irrigation technician says the GH-C soil
> sensor was being cleaned for an hour in the afternoon.

## Report 2, from the growing manager

> The notes under GH-B go on for a whole screen, the same humidity note again and again. And when I
> run the whole day, houses that had no problem at all get notes too.

## Report 3, from the irrigation technician

> GH-E dried out around midday. I counted the soil-moisture readings below 25 % in the file myself:
> there are eleven of them, so the report should say 2.75 dry hours. It says 2.

## What to hand in

- The fixes in `ghreport/`.
- One regression check per defect in `checks/check_regressions.py`: it fails on the code you
  started from and passes on your fix (`python run_checks.py`).
- One complete entry per defect in `DEBUG_LOG.md`.
