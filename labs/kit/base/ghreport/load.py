"""Read one logger file into a list of rows (dictionaries with numbers, not text)."""
import csv

MEASURES = ("temp_c", "rh_pct", "moisture_pct")


def to_number(text):
    """'23.4' -> 23.4; an empty cell (the sensor gave no value) -> None."""
    text = text.strip()
    if text == "":
        return None
    return float(text)


def read_rows(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for record in csv.DictReader(f):
            row = {
                "time": record["time"],
                "house": record["house"],
                "logger": record["logger"],
            }
            for name in MEASURES:
                row[name] = to_number(record[name])
            row["water_count"] = int(record["water_count"])
            rows.append(row)
    return rows
