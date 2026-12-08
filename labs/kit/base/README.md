# ghreport

The greenhouse grower's daily report. Each of the six houses, GH-A to GH-F, has one sensor
logger (LG-A to LG-F) that writes a reading every 15 minutes: air temperature, relative humidity,
soil moisture and the irrigation water meter's counter, which counts litres and wraps from 9999
to 0. The data analyst runs:

    python -m ghreport data/2026-10-14            # every house's report for one day
    python -m ghreport data/2026-10-14/GH-A.csv   # one house
    python run_checks.py                          # the checks

Python 3.11 or later, standard library only. All data is synthetic: the grower, its houses and
its readings are invented.
