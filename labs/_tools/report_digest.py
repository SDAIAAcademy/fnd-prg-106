# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Print the SHA-256 of the correct day report, for the constant EXPECTED_REPORT in labs/kit/lab.py.

    uv run labs/_tools/report_digest.py

The lab checks compare a participant's report with this digest, so the checker holds no corrected
code and prints nothing of the expected report. The correct code is the kit's base codebase.
"""
import hashlib
import os
import subprocess
import sys
import tempfile
from pathlib import Path

KIT = Path(__file__).resolve().parents[1] / "kit"
sys.path.insert(0, str(KIT))
import lab  # noqa: E402

with tempfile.TemporaryDirectory() as t:
    lab.codebase(Path(t))
    out = subprocess.run([sys.executable, "-m", "ghreport", lab.DAY], cwd=t, capture_output=True, text=True,
                         encoding="utf-8", env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1")).stdout
print(hashlib.sha256(out.encode("utf-8")).hexdigest())
