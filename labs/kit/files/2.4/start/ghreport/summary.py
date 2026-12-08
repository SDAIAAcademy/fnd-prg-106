"""One house's day in a few numbers."""
from .water import litres_used

DRY_BELOW = 25.0        # soil moisture in percent: the growing manager's threshold
READINGS_PER_HOUR = 4   # one reading every 15 minutes


def known(values):
    return [v for v in values if v is not None]


def mean(values):
    values = known(values)
    if not values:
        return None
    return sum(values) / len(values)


def summarise(rows):
    temps = [r["temp_c"] for r in rows]
    humidity = [r["rh_pct"] or 0.0 for r in rows]   # min() fails on None
    dry = [r for r in rows if r["moisture_pct"] is not None and r["moisture_pct"] < DRY_BELOW]
    return {
        "house": rows[0]["house"],
        "day": rows[0]["time"][:10],
        "readings": len(rows),
        "mean_temp_c": mean(temps),
        "max_temp_c": max(known(temps), default=None),
        "min_rh_pct": min(humidity, default=None),
        "dry_hours": len(dry) / READINGS_PER_HOUR,
        "water_litres": litres_used(rows),
    }
