"""Checks the codebase came with. Add your regression checks to checks/check_regressions.py."""
from ghreport.clean import clean_rows, out_of_range
from ghreport.water import litres_used


def row(time, temp=22.0, rh=60.0, moisture=40.0, count=0):
    return {"time": time, "house": "GH-T", "logger": "LG-T", "temp_c": temp, "rh_pct": rh,
            "moisture_pct": moisture, "water_count": count}


def check_out_of_range_names_the_measure():
    assert out_of_range(row("2026-01-01T00:00:00+03:00", rh=104.0)) == ["rh_pct"]


def check_repeated_reading_is_dropped():
    t = "2026-01-01T00:00:00+03:00"
    kept, notes = clean_rows([row(t), row(t)])
    assert len(kept) == 1, kept
    assert len(notes) == 1, notes


def check_counter_wrap():
    rows = [row("2026-01-01T00:00:00+03:00", count=9990), row("2026-01-01T00:15:00+03:00", count=5)]
    assert litres_used(rows) == 15
