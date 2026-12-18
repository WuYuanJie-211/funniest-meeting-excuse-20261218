#!/usr/bin/env python3
"""Write the meeting excuse entry to /output/entry.txt."""

import os

TEXT = 'You told us to "protect our deep work," so I aggressively defended mine from your calendar invite.'
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
