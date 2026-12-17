#!/usr/bin/env python3
"""A data analyst, explained through a million shopping baskets.

Revision: grandma herself closes the line, so the analogy lands at home.
"""

import os
from pathlib import Path

ENTRY = (
    "Grandma, I'm a data analyst: I count a million shopping baskets, "
    "then tell the boss why everyone buys soup when it rains, including you."
)
CAP = 200


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= CAP, len(text)
    assert len(text.split()) <= 25, len(text.split())
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        folder = Path(configured)
    elif Path("/output").is_dir() and os.access("/output", os.W_OK):
        folder = Path("/output")
    else:
        folder = Path(__file__).resolve().parent / "output"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"{len(text)} chars, {len(text.split())} words: {text}")


if __name__ == "__main__":
    main()
