#!/usr/bin/env python3
"""Write the funniest one-line reason an AI agent gives for opening
47 browser tabs to fix a single typo, to /output/entry.txt.

The line is fixed: no clock, no randomness, no network, no environment
input, so every run writes exactly the same bytes.
"""

import os

ENTRY = (
    "I opened 47 tabs to fix one typo because 46 of them said 'teh' "
    "was fine and I needed a tiebreaker."
)

OUT_DIR = "/output"
OUT_PATH = "/output/entry.txt"


def entry_line():
    """Return the entry line, checked against the competition gate."""
    line = ENTRY
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "\t" in line:
        raise ValueError("entry must not contain a literal tab character")
    return line


def write_entry():
    """Write the line to /output/entry.txt, byte-for-byte, every run."""
    os.makedirs(OUT_DIR, exist_ok=True)
    line = entry_line()
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    # Confirm the file round-trips exactly before reporting success.
    with open(OUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line:
        raise ValueError("written entry differs from the entry line")


def main():
    write_entry()


if __name__ == "__main__":
    main()
