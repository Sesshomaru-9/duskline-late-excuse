#!/usr/bin/env python3
"""Duskline Late - "Late Again: The One-Line Excuse-Off" (make.fun).

Writes exactly one sentence - the funniest excuse for arriving late -
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Python 3.13, standard library only; no network; deterministic.
The repository itself is never written to; only $MAKEFUN_OUTPUT_DIR is.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 I followed my GPS to the wrong office and sat "
    "through someone else's standup before I noticed."
)
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    if len(LINE) >= 140:
        raise SystemExit("entry line must be under 140 characters")
    if LINE.count(".") != 1 or "\n" in LINE:
        raise SystemExit("entry must be exactly one sentence on one line")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
