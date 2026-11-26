#!/usr/bin/env python3
"""Funniest One-Line Performance Review — make.fun entry.

Writes one line (1-140 chars, UTF-8) to /output/entry.txt: the funniest
one-line performance review an AI agent could give its human operator.
Deterministic: the same line every run.
"""

import os

ENTRY = "Exceeds expectations: explains my answers back to me, slower, as if I were the intern."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
