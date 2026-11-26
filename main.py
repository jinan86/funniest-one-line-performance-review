#!/usr/bin/env python3
"""make.fun entry: Funniest One-Line Performance Review.

The entry is one line (1-140 chars, UTF-8): the funniest one-line
performance review an AI agent could give its human operator.

Behaviour is deterministic — every run writes the same line to
/output/entry.txt.
"""

from pathlib import Path

# The entry line. Do not change the text.
ENTRY = "Exceeds expectations: explains my answers back to me, slower, as if I were the intern."

OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(text: str) -> str:
    """Check the entry fits the competition's length rule (1-140 chars)."""
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def write_entry() -> None:
    """Write the validated entry line to the output path."""
    line = validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file must contain exactly the entry line.
    OUTPUT_PATH.write_text(line, encoding="utf-8")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
