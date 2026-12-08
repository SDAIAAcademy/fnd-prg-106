"""Try the fix suggested in transcript T3 on a copy of this folder, never on the real code.

    uv run python verify_t3.py

Copies ghreport/, checks/, run_checks.py and data/ into a temporary folder, puts
t3_suggested_water.py in place of ghreport/water.py, then prints the water lines of the day's
reports (real module, then suggested one) and the result of the codebase's own checks.
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def water_lines(folder):
    out = subprocess.run([sys.executable, "-m", "ghreport", "data/2026-10-14"], cwd=folder,
                         capture_output=True, text=True, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    house = None
    lines = {}
    for line in out.stdout.splitlines():
        if line.startswith("House "):
            house = line.split()[1]
        elif "irrigation water" in line:
            lines[house] = line.split("water")[1].strip()
    return lines


def main():
    with tempfile.TemporaryDirectory() as t:
        copy = Path(t) / "copy"
        for name in ("ghreport", "checks", "data"):
            shutil.copytree(HERE / name, copy / name, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copy(HERE / "run_checks.py", copy / "run_checks.py")
        real = water_lines(copy)
        shutil.copy(HERE / "t3_suggested_water.py", copy / "ghreport" / "water.py")
        suggested = water_lines(copy)
        print("house   real module   suggested in T3")
        for house in real:
            print(f"{house}    {real[house]:>10}   {suggested.get(house, '?'):>10}")
        checks = subprocess.run([sys.executable, "run_checks.py"], cwd=copy, capture_output=True, text=True,
                                env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
        print("\nthe codebase's own checks with the suggested module:")
        print(checks.stdout.strip())


if __name__ == "__main__":
    main()
