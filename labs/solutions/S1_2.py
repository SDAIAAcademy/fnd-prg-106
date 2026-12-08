"""Lab 1.2, Parsons problems in pairs: the orders, the faded examples filled in, and a proof that
every distractor line really breaks its problem."""
import subprocess
import sys

from common import WS, PY, finish, run, replace, say, start

ORDERS = {
    "p1": ("B F J H A C G D", {"H": "E", "C": "I"}),
    "p2": ("B J C G L D H K I A F", {"L": "E", "C": "M"}),
    "p3": ("E D G J H C F A I B", {"C": "K", "G": "L"}),
    "p4": ("F E H D I G A C B", {"D": "J", "B": "K"}),
}

d = start("1.2")
sys.path.insert(0, str(WS))
from lab import assemble  # noqa: E402

for name, (order, swaps) in ORDERS.items():
    (d / f"{name}.order").write_bytes((order + "\n").encode("utf-8"))
    for right, distractor in swaps.items():
        wrong = order.replace(right, distractor)
        code, tests = assemble(d / "parsons" / f"{name}.txt", wrong)
        try:
            broke = subprocess.run([PY, "-c", code + "\n" + tests], cwd=d, capture_output=True,
                                   timeout=10).returncode != 0
        except subprocess.TimeoutExpired:
            broke = True  # the loop never ends: also a failure
        assert broke, f"{name}: distractor {distractor} in place of {right} still passes"
    say(f"{name}: {order}; each distractor in place of its twin fails the tests")

f = d / "faded.py"
replace(f, "        if h is None:\n            ____\n", "        if h is None:\n            continue\n")
replace(f, "        if best is None or ____:\n", "        if best is None or h < best:\n")
replace(f, "        ____\n        ____\n        ____\n        ____\n        ____\n",
        "        if t is None:\n            continue\n        if top is None or t > top:\n            top = t\n"
        "        if bottom is None or t < bottom:\n            bottom = t\n")
say("faded.py filled")
print(run([PY, "faded.py"], d).stdout.strip())
sys.exit(finish("1.2"))
