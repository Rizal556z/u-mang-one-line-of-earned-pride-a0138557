#!/usr/bin/env python3
"""One Line of Earned Pride — make.fun entry.

Writes a single line (1 to 240 characters) to /output/entry.txt:
a quiet, earned moment of pride for someone in a scene.
Pure Python standard library only; no network, no model calls.
"""

import os
import sys

ENTRY = (
    "After four years of failing his driving test, Uncle Budi passed "
    "on the seventh try and parked so straight the instructor took a photo."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def validate(line: str) -> None:
    """Enforce the competition gate: 1-240 chars, single line, not blank."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not (1 <= len(line) <= 240):
        raise ValueError(f"entry must be 1-240 characters, got {len(line)}")


def main() -> int:
    validate(ENTRY)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
