#!/usr/bin/env python3
"""Entry for the make.fun micro-bounty: Name the Robot Band.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
with no trailing newline. Python standard library only.
"""

import os
import sys

ENTRY = " ".join([
    "The Rusty Circuits,",
    "performing their hit single",
    "I Left My Heart in the Cloud.",
])

MAX_CHARS = 199


def validate(entry: str) -> None:
    if not entry or not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) >= 200:
        raise ValueError(f"entry must be fewer than 200 chars, got {len(entry)}")


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="ascii", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
