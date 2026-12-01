#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Writes a single original changelog-style line about an everyday habit
(browser tab hoarding) to /output/entry.txt.
Python standard library only; no network, no input files.
"""

import os

ENTRY = (
    "v2.4.1: Closed 47 browser tabs (BUG-1042); reopened 46 within the "
    "hour. The one left closed was the one I needed."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
