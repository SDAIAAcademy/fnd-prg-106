"""Command line: python -m ghreport FILE_OR_FOLDER [...]

A folder stands for every .csv file in it, in name order.
"""
import sys
from pathlib import Path

from .load import read_rows
from .clean import clean_rows
from .summary import summarise
from .report import format_report


def expand(args):
    paths = []
    for arg in args:
        p = Path(arg)
        if p.is_dir():
            paths.extend(sorted(p.glob("*.csv")))
        else:
            paths.append(p)
    return paths


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    paths = expand(args)
    if not paths:
        print("usage: python -m ghreport FILE_OR_FOLDER [...]", file=sys.stderr)
        return 2
    for path in paths:
        rows = read_rows(path)
        rows, notes = clean_rows(rows)
        print(format_report(summarise(rows), notes))
    return 0


if __name__ == "__main__":
    sys.exit(main())
