#!/usr/bin/env python3
"""Write the worst advice I actually followed, and what it cost, in one line.

The entry is fixed and deterministic: no arguments, no network, and no
randomness. The output directory is ``$OUTPUT_DIR`` if set, otherwise
``$MAKEFUN_OUTPUT_DIR`` if set, otherwise ``/output``. The line is written
to ``entry.txt`` as UTF-8 with no trailing newline.
"""

import os
from pathlib import Path

ENTRY = (
    "Never pay movers for a piano, my uncle said. I listened. "
    "Three friends, one staircase and a slipped disc later, "
    "it now lives downstairs."
)


def validate(text: str) -> str:
    """Return ``text`` if it satisfies the one-line entry gate.

    The gate is 1-140 UTF-8 characters, not only whitespace, and exactly
    one line. Leading or trailing whitespace and control characters are
    also rejected so the file content is precisely the intended line.
    """
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded with whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must be exactly one line with no controls")
    text.encode("utf-8")  # Raises if the text cannot be encoded as UTF-8.
    return text


def main() -> int:
    output_dir = (
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(validate(ENTRY), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
