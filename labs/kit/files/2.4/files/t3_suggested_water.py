"""The water module as the assistant suggested in transcript T3. Do not copy it into ghreport/."""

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
                step = 0   # suggested in T3: ignore negative steps
            total += step
        previous = count
    return total
