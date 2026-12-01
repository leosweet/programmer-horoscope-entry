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


# Anchor (commit f2e3ad5): "Programmer horoscope entry: one line (156 chars) written by main.py"
# Guard for that line: the entry must be 1-159 chars, non-blank, single line.
def validate_entry(entry: str) -> None:
    if not entry.strip():
        print("error: entry must not be blank", file=sys.stderr)
        raise SystemExit(2)
    if len(entry) > 159:
        print(f"error: entry is {len(entry)} chars, exceeds 159", file=sys.stderr)
        raise SystemExit(2)
    if "\n" in entry or "\r" in entry:
        print("error: entry must be a single line (no newline)", file=sys.stderr)
        raise SystemExit(2)


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    ) or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Read-back check: the file on disk must be exactly the guarded ENTRY.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        if f.read() != ENTRY:
            print("error: written entry does not match", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
