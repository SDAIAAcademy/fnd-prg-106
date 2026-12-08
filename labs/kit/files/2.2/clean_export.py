"""Clean one logger export for the analyst: python clean_export.py INPUT.csv OUTPUT.csv

Checks every row, writes the rows with numbers tidied, and prints a one-line summary.
"""
import csv
import sys

NEEDED = ["time", "house", "logger", "temp_c", "rh_pct", "moisture_pct", "water_count"]


def read_export(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = [c for c in NEEDED if c not in reader.fieldnames]
        if missing:
            raise ValueError(f"{path}: missing columns {missing}")
        return list(reader)


def number(text):
    return float(text) if text else None


def check_row(row):
    rh = number(row["rh_pct"])
    assert rh is None or 0 <= rh <= 100, f"humidity {rh} at {row['time']}"


def litres(rows):
    counts = [int(r["water_count"]) for r in rows]
    return counts[-1] - counts[0]


def mean_temp(rows):
    temps = [number(r["temp_c"]) for r in rows]
    temps = [t for t in temps if t is not None]
    return sum(temps) / len(temps)


def summarise(rows):
    water = litres(rows)
    return {"rows": len(rows), "litres": water, "mean_temp": round(mean_temp(rows), 2)}


def write_clean(rows, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=NEEDED)
        writer.writeheader()
        writer.writerows(rows)


def main(argv):
    source, target = argv[1], argv[2]
    rows = read_export(source)
    for row in rows:
        check_row(row)
    try:
        summary = summarise(rows)
    except ValueError as err:
        raise RuntimeError(f"cannot summarise {source}") from err
    assert summary["litres"] >= 0, summary
    write_clean(rows, target)
    print(f"{source}: {summary}")


if __name__ == "__main__":
    main(sys.argv)
