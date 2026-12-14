#!/usr/bin/env python3
"""Write the funniest one-line excuse for oversleeping.

The joke turns five alarms from a safety net into a workforce: they
organise, win weekends, and choose this morning for their first strike.
That gives the oversleeping a concrete cause, a fresh comic turn, and a
punchline that lands inside a single tight line.
"""

from pathlib import Path

SETUP = "I set five alarms; they formed a union"
DETAIL = "negotiated weekends"
PUNCH = "and this morning was their first strike."


def excuse() -> str:
    """Assemble the excuse and enforce the competition gate locally."""
    line = f"{SETUP}, {DETAIL}, {PUNCH}"
    if not 1 <= len(line) <= 120:
        raise ValueError(f"excuse must be 1-120 characters, got {len(line)}")
    if "\n" in line or not line.strip():
        raise ValueError("excuse must be one non-empty line")
    return line


def main() -> None:
    line = excuse()
    # The gate counts characters, not bytes, and allows no padding:
    # write exactly the line, with no trailing newline.
    assert line == line.strip()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
