"""A probe for git bisect run. Run from inside repo/:

    git bisect run uv run --no-project python ../probe.py

Exit codes git bisect understands: 0 = this commit is good, 1 = bad, 125 = cannot test, skip it.
"""
import re
import subprocess
import sys

out = subprocess.run([sys.executable, "-m", "ghreport", "data/2026-10-14/GH-A.csv"],
                     capture_output=True, text=True)
if out.returncode != 0:
    print("the report did not run at this commit")
    sys.exit(125)

print(out.stdout.splitlines()[0])

# Your part: decide from out.stdout whether this commit is good or bad, and exit with 0 or 1.
# Test what the bug report is about, not the exact text: other commits changed the format.
sys.exit(125)
