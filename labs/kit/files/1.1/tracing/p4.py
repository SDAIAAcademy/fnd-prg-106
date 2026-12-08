# Round 2, program 4: a cleaning loop with continue, break and a running total
readings = [
    ("GH-A", "06:00", 31.0),
    ("GH-A", "06:15", None),
    ("GH-B", "06:00", 29.5),
    ("GH-A", "06:30", 24.0),
    ("GH-B", "06:15", -1.0),
    ("GH-B", "06:30", 22.5),
    ("GH-A", "06:45", 26.0),
]

total = 0.0
used = 0
skipped = []
for house, time, moisture in readings:
    if moisture is None:
        skipped.append(time)
        continue
    if moisture < 0:
        print("stop at", house, time)
        break
    total += moisture
    used += 1

print(used, total)
print(skipped)

kept = [r for r in readings if r[2] is not None and r[2] >= 0]
kept.sort(key=lambda r: r[2])
print(kept[0][1], kept[-1][1])

by_house = sorted(kept, key=lambda r: r[0])
print([r[1] for r in by_house])

dry = 0
i = 0
while i < len(kept):
    if kept[i][2] < 25:
        dry += 1
    i += 2
print(dry, i)

label = "dry" if dry else "fine"
print(f"{label}: {total / used:.2f}")
