# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Write the greenhouse grower's synthetic logger files for one day (fixed seed, same bytes every run).

    uv run labs/_tools/make_data.py

Writes labs/kit/base/data/2026-10-14/GH-A.csv to GH-F.csv. Everything is invented: no real grower,
place, sensor model or person. Planted on purpose (labs/solutions/answer_key.md says which lab finds each):

- GH-B: the water counter wraps from 9999 to 0 in the morning irrigation; one humidity of 104.0 and
  one temperature of 71.5, which the cleaning step must blank out.
- GH-C: four empty soil-moisture cells (a sensor dropout in the afternoon) and one empty humidity cell.
- GH-D: the logger uploaded the readings of 10:00 to 11:45 late, so they sit at the end of the file.
- GH-E: a dry spell: exactly eleven readings with soil moisture below 25 %.
- GH-F: three readings written twice after a logger restart.
"""
from __future__ import annotations

import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "kit" / "base" / "data" / "2026-10-14"
DAY = "2026-10-14"
OFFSET = "+03:00"
HOUSES = "ABCDEF"
HEADER = "time,house,logger,temp_c,rh_pct,moisture_pct,water_count"


def stamp(i: int) -> str:
    h, m = divmod(i * 15, 60)
    return f"{DAY}T{h:02d}:{m:02d}:00{OFFSET}"


def house_rows(letter: str, rng: random.Random) -> list[list[str]]:
    base_t = 21.0 + rng.uniform(-1.5, 1.5)
    count = {"B": 9802}.get(letter, rng.randint(1200, 7800))
    moisture = 44.0 + rng.uniform(-4, 4)
    dry_left = 11 if letter == "E" else (6 if letter == "A" else 0)
    rows = []
    for i in range(96):
        hour = i / 4
        temp = base_t + 6.5 * math.sin((hour - 9) / 24 * 2 * math.pi) + rng.uniform(-0.4, 0.4)
        rh = 72 - 2.2 * (temp - base_t) + rng.uniform(-2, 2)
        # water: two irrigation slots, 06:00-06:45 and 15:00-15:45; a little drip otherwise
        if 24 <= i < 28 or 60 <= i < 64:
            litres = rng.randint(28, 46)
            moisture = min(moisture + rng.uniform(5, 8), 62.0)
        else:
            litres = 1 if rng.random() < 0.15 else 0
            moisture -= rng.uniform(0.15, 0.45)
        count = (count + litres) % 10000
        m = moisture
        if dry_left and 48 <= i < 48 + dry_left:      # 12:00 onward, before the afternoon slot
            m = 22.0 + rng.uniform(0, 2.5)
        elif m < 28.0:
            m = 28.0 + rng.uniform(0, 1.0)
        rows.append([stamp(i), f"GH-{letter}", f"LG-{letter}", f"{temp:.1f}", f"{rh:.1f}", f"{m:.1f}", str(count)])
    return rows


def plant(letter: str, rows: list[list[str]]) -> list[list[str]]:
    if letter == "B":
        rows[41][4] = "104.0"          # humidity at 10:15
        rows[57][3] = "71.5"           # temperature at 14:15
    if letter == "C":
        for i in range(56, 60):        # 14:00 to 14:45
            rows[i][5] = ""
        rows[14][4] = ""               # humidity at 03:30
    if letter == "D":
        late = rows[40:48]             # 10:00 to 11:45
        rows = rows[:40] + rows[48:] + late
    if letter == "F":
        rows = rows[:67] + [list(r) for r in rows[64:67]] + rows[67:]   # 16:00, 16:15, 16:30 again
    return rows


def main() -> None:
    rng = random.Random(106)
    OUT.mkdir(parents=True, exist_ok=True)
    for letter in HOUSES:
        rows = plant(letter, house_rows(letter, rng))
        text = HEADER + "\n" + "\n".join(",".join(r) for r in rows) + "\n"
        (OUT / f"GH-{letter}.csv").write_bytes(text.encode("utf-8"))
    print(f"wrote {len(HOUSES)} files to {OUT.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
