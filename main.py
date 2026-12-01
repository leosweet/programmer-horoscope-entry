#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes a single hand-written horoscope line to /output/entry.txt.
Standard library only. No randomness, no clock, no network, so every
run produces byte-identical output.
"""

import os
import sys

ENTRY = (
    "This week the stars align your merge conflicts with your standup, "
    "so you'll spend the morning explaining code you didn't write to "
    "people who didn't read it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    ) or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
