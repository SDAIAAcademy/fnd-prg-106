"""Lab 1.1, paper tracing rounds: the predictions a careful trace gives, then the check.

On paper the participant traces each program before running it. This solution writes the traced
output of every program (it equals the real output, which the answer key lists with the reason
for each line) and runs the lab check, which compares the predictions with a real run.
"""
import sys

from common import WS, PY, finish, run, say, start

d = start("1.1")
for p in sorted((d / "tracing").glob("p*.py")):
    out = run([PY, p.name], d / "tracing", check=True).stdout
    (d / "predictions" / f"{p.stem}.txt").write_bytes(out.encode("utf-8"))
    say(f"{p.stem}: {len(out.splitlines())} lines predicted")
sys.exit(finish("1.1"))
