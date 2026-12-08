# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Run every lab twice: its starting state must NOT pass the check, its solution must.

    uv run labs/solutions/run_all.py <a new workspace folder>

Writes the workspace with the lab tool, then for each lab: start, check (must fail), solution
(must end with PASS). Each solution's output goes to <workspace>/S<lab>.log. Exit 1 on any failure.
"""
from __future__ import annotations

import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
LABS = ["1.1", "1.2", "1.3", "1.4", "2.1", "2.2", "2.3", "2.4"]


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    ws = Path(sys.argv[1]).resolve()
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHON_COLORS="0")
    py = sys.executable
    done = subprocess.run([py, str(HERE.parent / "kit" / "lab.py"), "setup", "--to", str(ws)], env=env,
                          capture_output=True, text=True)
    if done.returncode:
        print(done.stdout + done.stderr)
        return 1
    fail = 0
    for lab in LABS:
        subprocess.run([py, "lab.py", "start", lab, "--discard"], cwd=ws, env=env, capture_output=True)
        first = subprocess.run([py, "lab.py", "check", lab], cwd=ws, env=env, capture_output=True, text=True)
        if first.returncode == 0:
            print(f"FAIL {lab}: the starting state already passes")
            fail = 1
        t0 = time.perf_counter()
        sol = subprocess.run([py, str(HERE / f"S{lab.replace('.', '_')}.py"), str(ws)], cwd=ws, env=env,
                             capture_output=True, text=True, encoding="utf-8", errors="replace")
        secs = time.perf_counter() - t0
        log = ws / f"S{lab.replace('.', '_')}.log"
        log.write_bytes((sol.stdout + sol.stderr).encode("utf-8"))
        if sol.returncode == 0 and f"PASS lab {lab}" in sol.stdout:
            print(f"PASS {lab} ({secs:.1f} s on this machine)")
        else:
            print(f"FAIL {lab} (see {log.name})")
            fail = 1
    return fail


if __name__ == "__main__":
    sys.exit(main())
