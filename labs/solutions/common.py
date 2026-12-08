"""Helpers shared by the lab solutions. Each solution is run as

    uv run --no-project python labs/solutions/S1_4.py <workspace folder>

on a workspace made by `uv run labs/kit/lab.py setup --to <workspace folder>`. It starts the lab
afresh, does the lab's steps, prints what it did and ends with the lab's own check.
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

WS = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd()
PY = sys.executable
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHON_COLORS="0")


def say(text: str) -> None:
    print(f"\n== {text}", flush=True)


def run(cmd, cwd, stdin=None, check=False):
    done = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                          input=stdin, env=ENV)
    if check and done.returncode:
        raise SystemExit(f"failed: {' '.join(map(str, cmd))}\n{done.stdout}{done.stderr}")
    return done


def lab(*args) -> subprocess.CompletedProcess:
    return run([PY, "lab.py", *args], WS)


def start(lab_id: str) -> Path:
    lab("start", lab_id, "--discard")
    return WS / lab_id


def show(cmd, cwd) -> str:
    done = run(cmd, cwd)
    text = (done.stdout + done.stderr).rstrip()
    print(text)
    return text


def replace(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert text.count(old) == 1, f"{path.name}: {old!r}"
    path.write_bytes(text.replace(old, new).encode("utf-8"))


def append(path: Path, text: str) -> None:
    path.write_bytes((path.read_text(encoding="utf-8") + text).encode("utf-8"))


def finish(lab_id: str) -> int:
    done = lab("check", lab_id)
    print(done.stdout.rstrip())
    return done.returncode


FIELDS = ("Symptom", "Reproduce", "Shrunk case", "Hypotheses", "Tests", "Fix", "Regression check")


def solution_log(d: Path, titles: list[str]) -> None:
    """Fill DEBUG_LOG.md with one entry per title, so that the lab check can run.

    The entries only point at the solution's printed output. Model log entries are not published:
    the debugging log is assessed, and the trainer keeps its model entries with the marking guide.
    """
    f = d / "DEBUG_LOG.md"
    text = f.read_text(encoding="utf-8")
    text = text[: text.index("## Defect 1:")]
    for title in titles:
        lines = [f"## {title}", ""] + [f"- **{name}**: see the solution run's printed output" for name in FIELDS]
        text += "\n".join(lines) + "\n\n"
    f.write_bytes(text.encode("utf-8"))
