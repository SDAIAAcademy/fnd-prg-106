"""Lab 2.1, find a breaking commit by bisection: a probe on the reading count, git bisect run,
the first bad commit, and the log."""
import re
import sys

from common import solution_log, PY, finish, replace, run, say, show, start

d = start("2.1")
repo = d / "repo"

say("the probe: test the number of readings, not the text (other commits changed the format)")
replace(d / "probe.py", """# Your part: decide from out.stdout whether this commit is good or bad, and exit with 0 or 1.
# Test what the bug report is about, not the exact text: other commits changed the format.
sys.exit(125)
""", """m = re.search(r"\\((\\d+) readings\\)", out.stdout)
if not m:
    sys.exit(125)
sys.exit(0 if m.group(1) == "96" else 1)
""")
say("check the probe on both ends before trusting it")
for rev in ("v1.1", "main"):
    run(["git", "checkout", "-q", rev], repo, check=True)
    print(rev, "exit", run([PY, "../probe.py"], repo).returncode)

say("bisect")
show(["git", "bisect", "start", "main", "v1.1"], repo)
text = show(["git", "bisect", "run", PY.replace("\\", "/"), "../probe.py"], repo)
bad = re.search(r"^([0-9a-f]{7,40}) is the first bad commit", text, re.M).group(1)
log = run(["git", "bisect", "log"], repo).stdout
show(["git", "bisect", "reset"], repo)
show(["git", "show", "--stat", "--format=%h %s", bad], repo)
show(["git", "show", "--format=", bad], repo)

(d / "answer.txt").write_bytes(f"{bad[:7]}\n".encode("utf-8"))
solution_log(d, ['The readings that went missing'])
print(log)
sys.exit(finish("2.1"))
