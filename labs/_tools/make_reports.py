# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = []
# ///
"""Write the ten error reports of lab 2.2 by really running clean_export.py on ten small inputs.

    uv run labs/_tools/make_reports.py

Each input is built from the first rows of GH-A, with one planted problem. The tracebacks are the
real output of Python 3.12 (the version is pinned above so the reports are the same on every run);
paths are cut to file names, so no report holds a path of the machine that made it.
Writes labs/kit/files/2.2/reports/R01.txt to R10.txt.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "kit"
OUT = KIT / "files" / "2.2" / "reports"
SRC = (KIT / "base" / "data" / "2026-10-14" / "GH-A.csv").read_text(encoding="utf-8").splitlines()
HEADER, ROWS = SRC[0], SRC[1:7]


def rows_with(change) -> list[str]:
    cells = [r.split(",") for r in ROWS]
    change(cells)
    return [",".join(c) for c in cells]


def setcell(i, col, value):
    def f(cells):
        cells[i][col] = value
    return f


def blank_temps(cells):
    for c in cells:
        c[3] = ""


def wrap(cells):
    for c, v in zip(cells, ["9990", "9990", "9991", "9999", "4", "12"]):
        c[6] = v


CASES = [
    # (name in export/, file content as bytes or None for missing, the path typed in the command)
    ("GH-A_2026-10-14.csv", HEADER + "\n" + "\n".join(ROWS) + "\n", "exports/GH-A_2026-10-14.csv"),
    ("GH-B_2026-10-14.csv", "", None),
    ("GH-C_2026-10-14.csv", HEADER.replace("rh_pct", "humidity") + "\n" + "\n".join(ROWS) + "\n", None),
    ("GH-D_2026-10-14.csv", HEADER + "\n" + "\n".join(rows_with(setcell(3, 3, "n/a"))) + "\n", None),
    ("GH-E_2026-10-14.csv", HEADER + "\n" + "\n".join(rows_with(setcell(4, 4, "104.0"))) + "\n", None),
    ("GH-F_2026-10-14.csv", HEADER + "\n" + "\n".join(rows_with(blank_temps)) + "\n", None),
    ("GH-A_2026-10-15.csv", HEADER + "\n" + "\n".join(rows_with(setcell(2, 6, ""))) + "\n", None),
    ("GH-B_2026-10-15.csv", HEADER + "\n", None),
    ("GH-C_2026-10-15.csv", None, None),  # written as bytes below: a legacy single-byte degree sign
    ("GH-D_2026-10-15.csv", HEADER + "\n" + "\n".join(rows_with(wrap)) + "\n", None),
]


def clean_paths(text: str, base: str) -> str:
    text = text.replace(base + os.sep, "").replace(base.replace("\\", "/") + "/", "")
    return re.sub(r'File "([^"<]+)"', lambda m: f'File "{Path(m.group(1)).name}"', text)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        base = str(Path(t).resolve())
        shutil.copy(KIT / "files" / "2.2" / "clean_export.py", Path(t) / "clean_export.py")
        (Path(t) / "export").mkdir()
        (Path(t) / "clean").mkdir()
        for i, (name, content, typed) in enumerate(CASES, 1):
            path = Path(t) / "export" / name
            letter, date = name[3], name[5:15]

            def local(text: str) -> str:
                return text.replace("GH-A", f"GH-{letter}").replace("LG-A", f"LG-{letter}").replace(
                    "2026-10-14T", f"{date}T")
            if content is not None:
                content = local(content)
            if i == 9:
                data = local(HEADER + "\n" + "\n".join(ROWS) + "\n").encode("utf-8")
                lines = data.split(b"\n")
                cells = lines[3].split(b",")
                cells[3] = cells[3] + b"\xb0"
                lines[3] = b",".join(cells)
                path.write_bytes(b"\n".join(lines))
            else:
                path.write_bytes(content.encode("utf-8"))
            arg = typed or f"export/{name}"
            cmd = ["python", "clean_export.py", arg, f"clean/{name}"]
            done = subprocess.run([sys.executable] + cmd[1:], cwd=t, capture_output=True, text=True,
                                  env=dict(os.environ, PYTHON_COLORS="0", PYTHONDONTWRITEBYTECODE="1"))
            raw = path.read_bytes()
            head = raw.decode("utf-8", errors="backslashreplace").splitlines()[:5]
            parts = [f"Report R{i:02d}", "", "Command, run in the analyst's folder:", "", "    " + " ".join(cmd), ""]
            if i == 1:
                parts += ["The folder holds export/ and clean/; export/ holds:", ""]
                parts += [f"    {p.name}" for p in sorted((Path(t) / "export").iterdir())]
                parts += [""]
            elif raw:
                parts += [f"First lines of {arg} (a byte that is not UTF-8 is shown as \\x..):", ""]
                parts += ["    " + ln for ln in head] + [""]
            else:
                parts += [f"{arg} is 0 bytes long.", ""]
            parts += ["What the terminal showed:", ""]
            parts += ["    " + ln for ln in clean_paths(done.stdout + done.stderr, base).rstrip().splitlines()]
            (OUT / f"R{i:02d}.txt").write_bytes(("\n".join(parts) + "\n").encode("utf-8"))
            last = (done.stderr.strip().splitlines() or ["(no error)"])[-1]
            print(f"R{i:02d}: {last}")


if __name__ == "__main__":
    main()
