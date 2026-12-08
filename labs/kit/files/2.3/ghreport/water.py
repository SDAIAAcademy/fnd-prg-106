"""Irrigation water from the meter's counter, which counts litres and wraps from 9999 to 0."""

COUNTER_WRAP = 10000


def litres_used(rows):
    """Litres used over the rows: the sum of the counter's steps."""
    total = 0
    previous = None
    for row in rows:
        count = row["water_count"]
        if previous is not None:
            step = count - previous
            if step < 0:
                step += COUNTER_WRAP
            total += step
        previous = count
    return total
