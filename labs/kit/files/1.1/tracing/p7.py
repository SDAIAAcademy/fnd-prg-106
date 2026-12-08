# Round 3, program 7: a small report built from several functions
LINES = """
GH-A,06:00,31.0,12
GH-B,06:00,29.5,0
GH-A,06:15,24.0,30
GH-C,06:00,,5
GH-B,06:15,22.5,41
GH-A,06:30,26.0,0
""".strip().splitlines()


def parse(line):
    house, time, moisture, litres = line.split(",")
    return {
        "house": house,
        "time": time,
        "moisture": float(moisture) if moisture else None,
        "litres": int(litres),
    }


def group(rows):
    out = {}
    for row in rows:
        out.setdefault(row["house"], []).append(row)
    return out


def summary(rows):
    known = [r["moisture"] for r in rows if r["moisture"] is not None]
    water = sum(r["litres"] for r in rows)
    low = min(known) if known else None
    return water, low


def report(groups, threshold=25.0):
    lines = []
    for house in sorted(groups, reverse=True):
        water, low = summary(groups[house])
        flag = "DRY" if low is not None and low < threshold else "ok"
        lines.append(f"{house} {water:>3} {flag}")
    return lines


rows = [parse(line) for line in LINES]
groups = group(rows)
print(len(groups), [len(v) for v in groups.values()])
for line in report(groups):
    print(line)
print(report(groups, threshold=23.0)[1])

groups["GH-A"].append(parse("GH-A,06:45,20.0,7"))
print(rows[-1]["time"], len(rows), len(groups["GH-A"]))
print(summary(groups["GH-A"]))
