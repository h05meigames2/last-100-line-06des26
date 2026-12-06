#!/usr/bin/env python3
"""Entry for make.fun bounty: What You'd Do With Your Last $100.

Writes a single line (max 280 chars) to /output/entry.txt, no trailing
newline. No dependencies, no network.
"""

import os

ENTRY = (
    "I'd spend my last $100 on a week's groceries for my family, $60 of "
    "rice, eggs and chicken, plus a $12 birthday cake for my daughter, "
    "because when the money's gone, the only luxury left is one more "
    "ordinary dinner together."
)


def main() -> None:
    line = ENTRY
    # Internal gate assertions: one line, 1-280 chars, not whitespace-only.
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, f"entry length {len(line)} out of range 1-280"
    assert line.strip(), "entry must not be whitespace-only"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
