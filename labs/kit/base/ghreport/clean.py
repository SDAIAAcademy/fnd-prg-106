"""Drop repeated readings and blank out values a sensor cannot have produced."""

# The grower's own plausibility limits, not an industry standard
LIMITS = {
    "temp_c": (-5.0, 55.0),
    "rh_pct": (0.0, 100.0),
    "moisture_pct": (0.0, 100.0),
}


def out_of_range(row):
    """The names of the measures in this row that fall outside LIMITS."""
    bad = []
    for name, (low, high) in LIMITS.items():
        value = row[name]
        if value is not None and not low <= value <= high:
            bad.append(name)
    return bad


def flag(row, notes=None):
    """Add one note per out-of-range value of the row to notes, and return notes."""
    if notes is None:
        notes = []
    for name in out_of_range(row):
        notes.append(f"{row['time']} {name}={row[name]} out of range")
    return notes


def clean_rows(rows):
    """Return (kept rows, notes). A repeated (logger, time) is dropped; bad values become None."""
    seen = set()
    kept = []
    notes = []
    for row in rows:
        key = (row["logger"], row["time"])
        if key in seen:
            notes.append(f"{row['time']} repeated reading dropped")
            continue
        seen.add(key)
        problems = flag(row)
        if problems:
            notes.extend(problems)
            for name in out_of_range(row):
                row[name] = None
        kept.append(row)
    return kept, notes
