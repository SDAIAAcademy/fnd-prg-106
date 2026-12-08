"""Run every check: each function named check_* in checks/check_*.py.

    python run_checks.py            all checks
    python run_checks.py dry        only the checks whose name contains "dry"

Prints PASS or FAIL per check and exits 1 when one fails. A check is a plain function that uses assert.
"""
import importlib.util
import sys
import traceback
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def main():
    word = sys.argv[1] if len(sys.argv) > 1 else ""
    failed = passed = 0
    for file in sorted((HERE / "checks").glob("check_*.py")):
        spec = importlib.util.spec_from_file_location(file.stem, file)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        for name in sorted(n for n in dir(module) if n.startswith("check_") and word in n):
            try:
                getattr(module, name)()
            except Exception:
                failed += 1
                last = traceback.format_exc().strip().splitlines()[-1]
                print(f"FAIL {file.stem}.{name}: {last}")
            else:
                passed += 1
                print(f"PASS {file.stem}.{name}")
    print(f"{passed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
