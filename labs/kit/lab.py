# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""The lab tool of FND-PRG-106: set up a workspace, start a lab, check it.

From the course folder, once:
    uv run labs/kit/lab.py setup                 a workspace in ../debug-labs (or: setup --to <folder>)
Then, inside the workspace:
    uv run lab.py list                          the labs
    uv run lab.py start 1.4                     a fresh folder 1.4/ with the lab's starting state
    uv run lab.py start 1.4 --discard           start again; the old folder moves to _discarded/
    uv run lab.py check 1.4                     is the evidence of the lab there? PASS or what is missing
    uv run lab.py record 2.3                    replay 2.3/commands.txt in pdb into 2.3/debug_session.txt
    uv run lab.py next 2.4                      lab 2.4, after the unaided attempt: the transcripts and the rest
    uv run lab.py tutor                         lab 2.4 only, after the unaided attempt: a scripted, hint-only tutor

Python standard library and git only. The checks test behaviour; they never print an answer, and they
hold no corrected code: a report is compared with a digest of the correct report.
The practice history of lab 2.1 has fixed authors (roles) and fixed dates, so its commit ids are the
same on every machine.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT = HERE / "_kit" if (HERE / "_kit").is_dir() else HERE
WS = HERE if (HERE / "_kit").is_dir() else Path.cwd()
BASE = KIT / "base"
FILES = KIT / "files"
DAY = "data/2026-10-14"
PY = sys.executable

LABS = {
    "1.1": "Paper tracing rounds",
    "1.2": "Parsons problems in pairs",
    "1.3": "From the command to the line (addition)",
    "1.4": "Seeded-bug hunt in a synthetic sensor-data codebase",
    "2.1": "Find a breaking commit by bisection",
    "2.2": "Ten error reports (addition)",
    "2.3": "Step-debug a wrong total",
    "2.4": "Four transcripts and a tutor (addition)",
}
CODEBASE = ["ghreport", "checks", "data", "run_checks.py", "README.md"]
ROLE = ("The data analyst", "analyst@example.invalid")
# SHA-256 of the correct report of the day's folder (labs/_tools/report_digest.py writes it)
EXPECTED_REPORT = "a2c5539504c541d7110967df59eae754d299ff24322dda8d71ab495cef299f2a"
# Lab 2.4: written by "start"; the rest arrives with "next 2.4", after the unaided attempt
AFTER_2_4 = ["transcripts.md", "classify.md", "TUTOR.md", "t3_suggested_water.py", "verify_t3.py", "verify.md"]


# ---------------------------------------------------------------- helpers

def run(cmd, cwd, stdin=None, timeout=60, env=None):
    e = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHON_COLORS="0", **(env or {}))
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                          input=stdin, timeout=timeout, env=e)


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def copy_tree(src: Path, dst: Path) -> None:
    for p in sorted(src.rglob("*")):
        if p.is_file() and "__pycache__" not in p.parts:
            target = dst / p.relative_to(src)
            target.parent.mkdir(parents=True, exist_ok=True)
            # the same bytes on every system: no line-ending conversion
            target.write_bytes(p.read_bytes().replace(b"\r\n", b"\n"))


def codebase(dst: Path, overlay: str | None = None) -> None:
    for name in CODEBASE:
        src = BASE / name
        if src.is_dir():
            copy_tree(src, dst / name)
        else:
            write(dst / name, src.read_text(encoding="utf-8"))
    if overlay:
        copy_tree(FILES / overlay, dst)


def report(folder: Path, target: str = DAY) -> subprocess.CompletedProcess:
    return run([PY, "-m", "ghreport", target], folder)


def is_expected_report(text: str) -> bool:
    return hashlib.sha256(text.encode("utf-8")).hexdigest() == EXPECTED_REPORT


def regression_checks(folder: Path) -> list[str]:
    f = folder / "checks" / "check_regressions.py"
    if not f.exists():
        return []
    return re.findall(r"^def (check_\w+)\(", f.read_text(encoding="utf-8"), re.M)


def failing_on_start(folder: Path, overlay: str) -> tuple[list[str], list[str]]:
    """Run the participant's regression checks against the lab's starting code."""
    names = regression_checks(folder)
    with tempfile.TemporaryDirectory() as t:
        codebase(Path(t), overlay)
        shutil.copy(folder / "checks" / "check_regressions.py", Path(t) / "checks" / "check_regressions.py")
        out = run([PY, "run_checks.py", "check_"], Path(t)).stdout
    failed = [n for n in names if f"FAIL check_regressions.{n}:" in out]
    return names, failed


def filled(text: str) -> bool:
    return bool(re.sub(r"[\s_:\-|#*>]|TODO", "", text))


class Result:
    def __init__(self, lab: str):
        self.lab, self.problems, self.notes = lab, [], []

    def need(self, ok: bool, what: str) -> None:
        if not ok:
            self.problems.append(what)

    def note(self, text: str) -> None:
        self.notes.append(text)

    def finish(self) -> int:
        for n in self.notes:
            print(n)
        if self.problems:
            print(f"NOT YET lab {self.lab}:")
            for p in self.problems:
                print(f"  - {p}")
            return 1
        print(f"PASS lab {self.lab}")
        return 0


# ---------------------------------------------------------------- starting states

def start_1_1(d: Path) -> None:
    copy_tree(FILES / "1.1", d)
    for p in sorted((d / "tracing").glob("p*.py")):
        write(d / "predictions" / f"{p.stem}.txt", "")


def start_1_2(d: Path) -> None:
    copy_tree(FILES / "1.2", d)
    for p in sorted((d / "parsons").glob("p*.txt")):
        write(d / f"{p.stem}.order", "")


def start_codebase(overlay: str):
    def make(d: Path) -> None:
        codebase(d, overlay)
        log = FILES / "common" / "DEBUG_LOG.md"
        if not (d / "DEBUG_LOG.md").exists():
            write(d / "DEBUG_LOG.md", log.read_text(encoding="utf-8"))
    return make


def start_2_1(d: Path) -> None:
    copy_tree(FILES / "2.1" / "start", d)
    write(d / "DEBUG_LOG.md", (FILES / "common" / "DEBUG_LOG.md").read_text(encoding="utf-8"))
    history = json.loads((FILES / "2.1" / "history.json").read_text(encoding="utf-8"))
    repo = d / "repo"
    repo.mkdir()
    git = ["git", "-c", "core.autocrlf=false", "-c", "commit.gpgsign=false", "-c", "tag.gpgsign=false",
           "-c", "core.hooksPath=.no-hooks", "-c", "init.defaultBranch=main"]
    run(git + ["init", "-q"], repo)
    run(["git", "config", "core.autocrlf", "false"], repo)
    for path in sorted((BASE / "data").rglob("*.csv")):
        write(repo / "data" / path.relative_to(BASE / "data"), path.read_text(encoding="utf-8"))
    for c in history:
        for path, text in c["files"].items():
            write(repo / path, text)
        env = {"GIT_AUTHOR_NAME": ROLE[0], "GIT_AUTHOR_EMAIL": ROLE[1], "GIT_COMMITTER_NAME": ROLE[0],
               "GIT_COMMITTER_EMAIL": ROLE[1], "GIT_AUTHOR_DATE": c["date"], "GIT_COMMITTER_DATE": c["date"]}
        run(git + ["add", "-A"], repo, env=env)
        done = run(git + ["commit", "-q", "-m", c["message"]], repo, env=env)
        if done.returncode:
            raise SystemExit(done.stdout + done.stderr)
        if c.get("tag"):
            run(git + ["tag", c["tag"]], repo, env=env)


def start_files(lab: str):
    def make(d: Path) -> None:
        copy_tree(FILES / lab, d)
    return make


def start_2_4(d: Path) -> None:
    start_codebase("2.4/start")(d)
    write(d / "BUG_REPORT.md", (FILES / "2.4" / "files" / "BUG_REPORT.md").read_text(encoding="utf-8"))


def started_entry(d: Path) -> bool:
    """An unaided log entry has begun: symptom, reproduction and at least one hypothesis written."""
    text = (d / "DEBUG_LOG.md").read_text(encoding="utf-8") if (d / "DEBUG_LOG.md").exists() else ""
    for block in re.split(r"^## ", text, flags=re.M)[1:]:
        fields = dict(re.findall(r"^- \*\*(\w[\w ]*)\*\*:(.*)$", block, re.M))
        if all(filled(fields.get(k, "")) for k in ("Symptom", "Reproduce", "Hypotheses")):
            return True
    return False


def next_2_4() -> int:
    d = WS / "2.4"
    if not d.is_dir():
        print("no folder 2.4/: run: uv run lab.py start 2.4")
        return 1
    if not started_entry(d):
        print("Not yet: first the unaided attempt. In 2.4/DEBUG_LOG.md, write at least the symptom, the "
              "command that reproduces it and one hypothesis.")
        return 1
    for name in AFTER_2_4:
        if not (d / name).exists():
            write(d / name, (FILES / "2.4" / "files" / name).read_text(encoding="utf-8"))
    print("lab 2.4: transcripts.md, classify.md, TUTOR.md, verify.md and the T3 files are in 2.4/")
    return 0


START = {
    "1.1": start_1_1,
    "1.2": start_1_2,
    "1.3": start_codebase("1.3"),
    "1.4": start_codebase("1.4"),
    "2.1": start_2_1,
    "2.2": start_files("2.2"),
    "2.3": start_codebase("2.3"),
    "2.4": start_2_4,
}


# ---------------------------------------------------------------- checks

def check_1_1(d: Path, r: Result) -> None:
    right = total = 0
    for p in sorted((d / "tracing").glob("p*.py")):
        actual = run([PY, p.name], d / "tracing").stdout.splitlines()
        pred_file = d / "predictions" / f"{p.stem}.txt"
        predicted = pred_file.read_text(encoding="utf-8").splitlines() if pred_file.exists() else []
        predicted = [line.rstrip() for line in predicted]
        r.need(any(predicted), f"predictions/{p.stem}.txt is empty: write the output you predict, one line per print")
        same = sum(1 for a, b in zip(actual, predicted) if a.rstrip() == b)
        right += same
        total += len(actual)
        if predicted:
            if same == len(actual) and len(predicted) == len(actual):
                r.note(f"{p.stem}: every line as predicted")
            else:
                first = next((i + 1 for i, (a, b) in enumerate(zip(actual, predicted)) if a.rstrip() != b),
                             min(len(actual), len(predicted)) + 1)
                r.note(f"{p.stem}: {same} of {len(actual)} lines as predicted; first difference at line {first}"
                       f" (trace again, then run it)")
    r.note(f"score: {right} of {total} lines ({100 * right // max(total, 1)}%)")


def assemble(problem: Path, order: str) -> tuple[str, str]:
    lines, tests, in_tests = {}, [], False
    for raw in problem.read_text(encoding="utf-8").splitlines():
        if raw.startswith("#") or not raw.strip():
            continue
        if raw.strip() == "TESTS":
            in_tests = True
            continue
        if in_tests:
            tests.append(raw)
        else:
            key, _, code = raw.partition(": ")
            lines[key.strip()] = code
    letters = re.findall(r"[A-Za-z]", order)
    code = "\n".join(lines.get(x.upper(), f"# unknown letter {x}") for x in letters)
    return code, "\n".join(tests)


def check_1_2(d: Path, r: Result) -> None:
    for p in sorted((d / "parsons").glob("p*.txt")):
        order = (d / f"{p.stem}.order")
        text = order.read_text(encoding="utf-8") if order.exists() else ""
        if not text.strip():
            r.need(False, f"{p.stem}.order is empty")
            continue
        code, tests = assemble(p, text)
        try:
            done = run([PY, "-c", code + "\n" + tests], d, timeout=10)
            ok = done.returncode == 0
            why = (done.stderr.strip().splitlines() or ["?"])[-1]
        except subprocess.TimeoutExpired:
            ok, why = False, "it never finished (a loop that does not end?)"
        r.note(f"{p.stem}: {'passes its tests' if ok else 'does not pass yet: ' + why.split(':')[0]}")
        r.need(ok, f"{p.stem}: the order does not pass its tests")
    done = run([PY, "faded.py"], d, timeout=10)
    r.note(f"faded.py: {'passes' if done.returncode == 0 else 'does not pass yet'}")
    r.need(done.returncode == 0, "faded.py: fill the blanks until its checks pass")


TRACER = r"""
import runpy, sys, json
edges, dry = set(), set()
def name(frame):
    f = frame.f_code.co_filename.replace("\\", "/")
    if "/ghreport/" not in f:
        return None
    return "ghreport/" + f.split("/ghreport/")[-1] + ":" + frame.f_code.co_name
def prof(frame, event, arg):
    if event == "call":
        me, up = name(frame), (name(frame.f_back) if frame.f_back else None)
        if me and up:
            edges.add((up, me))
    if event == "return" and "step" in frame.f_locals and name(frame):
        dry.add(name(frame))
sys.argv = ["ghreport", sys.argv[1]]
sys.setprofile(prof)
try:
    runpy.run_module("ghreport", run_name="__main__")
except SystemExit:
    pass
sys.setprofile(None)
print(json.dumps({"edges": sorted(edges), "dry": sorted(dry)}))
"""


def check_1_3(d: Path, r: Result) -> None:
    q = (d / "QUESTIONS.md").read_text(encoding="utf-8")
    answers = re.findall(r"^Answer:(.*)$", q, re.M)
    r.need(len(answers) >= 5 and all(filled(a) for a in answers), "QUESTIONS.md: write an answer after every 'Answer:'")
    steps = [s.strip() for s in (d / "callpath.txt").read_text(encoding="utf-8").splitlines()
             if s.strip() and not s.startswith("#")]
    r.need(len(steps) >= 2, "callpath.txt: one 'file:function' per line, from the entry point down")
    if len(steps) < 2:
        return
    done = run([PY, "-c", TRACER, DAY + "/GH-A.csv"], d)
    try:
        seen = json.loads(done.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        r.need(False, "the codebase did not run: start the lab again with --discard")
        return
    edges = {tuple(e) for e in seen["edges"]}
    norm = [s.replace("\\", "/").replace(" ", "") for s in steps]
    r.need(norm[0].endswith("__main__.py:main"), "callpath.txt: start at the function the command runs first")
    for a, b in zip(norm, norm[1:]):
        r.need((a, b) in edges, f"callpath.txt: {a} does not call {b} when the report runs")
    r.need(norm[-1] in seen["dry"], "callpath.txt: end at the function that works out the litres of water")


def check_codebase_lab(d: Path, r: Result, overlay: str, need_checks: int, target: str = DAY) -> None:
    out = report(d, target)
    r.need(out.returncode == 0, "the report still stops with an error on the day's folder")
    r.need(is_expected_report(out.stdout),
           "the report for the day's folder is not yet what the bug reports expect")
    own = run([PY, "run_checks.py"], d)
    r.need(own.returncode == 0, "python run_checks.py: a check fails on your code")
    names, failed = failing_on_start(d, overlay)
    r.note(f"regression checks: {len(names)} written, {len(failed)} fail on the starting code as they should")
    r.need(len(failed) >= need_checks,
           f"write at least {need_checks} regression check(s) in checks/check_regressions.py that fail "
           f"on the starting code and pass on yours")


def log_entries(d: Path) -> list[str]:
    text = (d / "DEBUG_LOG.md").read_text(encoding="utf-8") if (d / "DEBUG_LOG.md").exists() else ""
    blocks = re.split(r"^## ", text, flags=re.M)[1:]
    good = []
    for b in blocks:
        fields = dict(re.findall(r"^- \*\*(\w[\w ]*)\*\*:(.*)$", b, re.M))
        if fields and all(filled(v) for v in fields.values()):
            good.append(b.splitlines()[0])
    return good


def check_1_4(d: Path, r: Result) -> None:
    check_codebase_lab(d, r, "1.4", 3)
    entries = log_entries(d)
    r.need(len(entries) >= 3, "DEBUG_LOG.md: one complete entry per defect (every field filled)")


def check_2_1(d: Path, r: Result) -> None:
    answer = [w for line in (d / "answer.txt").read_text(encoding="utf-8").splitlines()
              if not line.lstrip().startswith("#") for w in line.split()]
    r.need(bool(answer), "answer.txt: write the id of the first bad commit")
    if not answer:
        return
    repo = d / "repo"
    full = run(["git", "rev-parse", "--verify", "--quiet", answer[0] + "^{commit}"], repo).stdout.strip()
    r.need(bool(full), "answer.txt: that is not a commit of repo/")
    if not full:
        return

    def readings(rev: str) -> str:
        with tempfile.TemporaryDirectory() as t:
            arch = run(["git", "archive", "--format=tar", "-o", str(Path(t) / "a.tar"), rev], repo)
            if arch.returncode:
                return "?"
            import tarfile
            with tarfile.open(Path(t) / "a.tar") as tar:
                tar.extractall(Path(t) / "w", filter="data")
            out = report(Path(t) / "w", DAY + "/GH-A.csv").stdout
            m = re.search(r"\((\d+) readings\)", out)
            return m.group(1) if m else "?"

    good = readings("v1.1")
    r.need(readings(full) != good, "answer.txt: the report at that commit still counts the readings as v1.1 did")
    r.need(readings(full + "^") == good, "answer.txt: the commit before it is already wrong, so it is not the first bad one")
    r.need(len(log_entries(d)) >= 1, "DEBUG_LOG.md: one complete entry for the search")


def check_2_2(d: Path, r: Result) -> None:
    rows = [ln for ln in (d / "answers.csv").read_text(encoding="utf-8").splitlines()[1:] if ln.strip()]
    done = 0
    for ln in rows:
        parts = [p.strip() for p in ln.split(",", 3)]
        if len(parts) == 4 and parts[1] and parts[2] and filled(parts[3]):
            done += 1
    r.note(f"answers.csv: {done} of 10 reports answered (the trainer's debrief marks them)")
    r.need(done >= 10, "answers.csv: a file, a line and a cause for every report")


def check_2_3(d: Path, r: Result) -> None:
    check_codebase_lab(d, r, "2.3", 1)
    s = d / "debug_session.txt"
    text = s.read_text(encoding="utf-8") if s.exists() else ""
    r.need("(Pdb)" in text, "debug_session.txt: record the session with: uv run lab.py record 2.3")
    r.need(re.search(r"^\(Pdb\) (b|break|tbreak) ", text, re.M) is not None and "Breakpoint" in text,
           "debug_session.txt: the session must set the breakpoint that exposed the fault")
    r.need(len(log_entries(d)) >= 1, "DEBUG_LOG.md: one complete entry for the wrong total")


def check_2_4(d: Path, r: Result) -> None:
    check_codebase_lab(d, r, "2.4/start", 1)
    if not (d / "classify.md").exists() or not (d / "verify.md").exists():
        r.need(False, "the transcripts are not there yet: after your unaided log entry, run: uv run lab.py next 2.4")
        r.need(len(log_entries(d)) >= 1, "DEBUG_LOG.md: one complete entry for your unaided attempt")
        return
    c = (d / "classify.md").read_text(encoding="utf-8")
    rows = re.findall(r"^\| *T(\d) *\| *(keeps|erodes) *\| *([^|]*)\|", c, re.M | re.I)
    r.need(len({n for n, _, why in rows if filled(why)}) == 4,
           "classify.md: keeps or erodes, with a reason, for each of T1 to T4")
    v = (d / "verify.md").read_text(encoding="utf-8")
    answers = re.findall(r"^Answer:(.*)$", v, re.M)
    r.need(len(answers) >= 3 and all(filled(a) for a in answers), "verify.md: answer every question")
    r.need(len(log_entries(d)) >= 1, "DEBUG_LOG.md: one complete entry for your unaided attempt")


CHECK = {"1.1": check_1_1, "1.2": check_1_2, "1.3": check_1_3, "1.4": check_1_4,
         "2.1": check_2_1, "2.2": check_2_2, "2.3": check_2_3, "2.4": check_2_4}


# ---------------------------------------------------------------- pdb recording and the tutor stand-in

def record(lab: str) -> int:
    d = WS / lab
    cmds = [c.rstrip() for c in (d / "commands.txt").read_text(encoding="utf-8").splitlines()
            if c.strip() and not c.lstrip().startswith("#")]
    if not cmds:
        print("commands.txt is empty: write the pdb commands that exposed the fault, one per line")
        return 1
    if cmds[-1] not in ("q", "quit", "exit"):
        cmds.append("quit")
    target = (d / "commands.txt").read_text(encoding="utf-8").split("\n", 1)[0]
    m = re.match(r"#\s*run:\s*(.+)", target)
    args = m.group(1).split() if m else ["-m", "ghreport", DAY + "/GH-D.csv"]
    done = run([PY, "-m", "pdb"] + args, d, stdin="\n".join(cmds) + "\n")
    out = done.stdout.replace(str(d) + os.sep, "").replace(str(d), ".")
    out = re.sub(r"[A-Za-z]:\\[^\s()]*\\(?=[\w.]+\.py)|/[^\s()]*/(?=[\w.]+\.py)", "", out)
    parts = out.split("(Pdb) ")
    lines = [parts[0]]
    for cmd, part in zip(cmds, parts[1:]):
        lines.append(f"(Pdb) {cmd}\n{part}")
    text = "".join(lines)
    write(d / "debug_session.txt", text)
    print(text)
    print(f"written: {lab}/debug_session.txt")
    return 0


HINTS = [
    (r"\b(fix|code|write|patch|solution|answer|correct line)\b",
     "I will not write the fix. Tell me your current hypothesis and the test that would prove it wrong."),
    (r"\b(where|start|begin|which file)\b",
     "Start from the symptom: which number in the report is wrong, and for which house? Then find the function that "
     "computes that key of the summary."),
    (r"\b(none|missing|empty|blank)\b",
     "Good thread. What does the code do with a reading that has no value, compared with what the report should do? "
     "Print the list the minimum is taken over."),
    (r"\b(zero|0\.0|0 %)\b",
     "Where could a zero come from when no sensor reported zero? Look for a place where a missing value is replaced."),
    (r"\b(test|check|regression)\b",
     "A regression check builds the smallest rows by hand that show the fault, and asserts what the report should say. "
     "Does yours fail on the starting code?"),
]


def tutor() -> int:
    if not (WS / "2.4" / "transcripts.md").exists():
        print("The tutor comes after the unaided attempt of lab 2.4: start your log entry, then run: "
              "uv run lab.py next 2.4")
        return 1
    print("Tutor stand-in for lab 2.4 (scripted, hint-only, no model). Type a question; an empty line ends.")
    print("It asks about your thinking and never writes code. Compare its pattern with the transcripts.")
    asked = 0
    while True:
        try:
            q = input("you> ").strip()
        except EOFError:
            break
        if not q:
            break
        asked += 1
        reply = next((h for rx, h in HINTS if re.search(rx, q, re.I)),
                     "What have you tried so far, and what did you expect to see? Say it in one sentence first.")
        print(f"tutor> {reply}")
    print(f"{asked} question(s). Note in verify.md how your questions changed what you learnt.")
    return 0


# ---------------------------------------------------------------- command line

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("setup")
    s.add_argument("--to", default=None)
    sub.add_parser("list")
    st = sub.add_parser("start")
    st.add_argument("lab", choices=sorted(LABS))
    st.add_argument("--discard", action="store_true")
    ch = sub.add_parser("check")
    ch.add_argument("lab", choices=sorted(LABS))
    rc = sub.add_parser("record")
    rc.add_argument("lab", choices=["2.3"])
    nx = sub.add_parser("next")
    nx.add_argument("lab", choices=["2.4"])
    sub.add_parser("tutor")
    a = ap.parse_args()

    if a.cmd == "setup":
        if KIT is not HERE and (HERE / "_kit").is_dir():
            print("this is already a workspace")
            return 1
        course = HERE.parents[1]
        to = Path(a.to) if a.to else course.parent / "debug-labs"
        to.mkdir(parents=True, exist_ok=True)
        for name in ("base", "files"):
            copy_tree(KIT / name, to / "_kit" / name)
        write(to / "lab.py", (HERE / "lab.py").read_text(encoding="utf-8"))
        print(f"workspace ready: {to.name}/ (cd there, then: uv run lab.py list)")
        return 0
    if a.cmd == "list":
        for k, v in LABS.items():
            print(f"{k}  {v}")
        return 0
    if a.cmd == "start":
        d = WS / a.lab
        if d.exists():
            if not a.discard:
                print(f"{a.lab}/ exists: add --discard to start again (the old folder moves to _discarded/)")
                return 1
            n = 1
            while (WS / "_discarded" / f"{a.lab}-{n}").exists():
                n += 1
            (WS / "_discarded").mkdir(exist_ok=True)
            shutil.move(str(d), str(WS / "_discarded" / f"{a.lab}-{n}"))
        d.mkdir()
        START[a.lab](d)
        print(f"lab {a.lab} ready in {a.lab}/: {LABS[a.lab]}")
        return 0
    if a.cmd == "check":
        d = WS / a.lab
        if not d.is_dir():
            print(f"no folder {a.lab}/: run: uv run lab.py start {a.lab}")
            return 1
        r = Result(a.lab)
        CHECK[a.lab](d, r)
        return r.finish()
    if a.cmd == "record":
        return record(a.lab)
    if a.cmd == "next":
        return next_2_4()
    if a.cmd == "tutor":
        return tutor()
    return 2


if __name__ == "__main__":
    sys.exit(main())
