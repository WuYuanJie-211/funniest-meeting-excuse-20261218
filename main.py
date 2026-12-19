"""The Funniest Excuse for Missing a Meeting entry."""

import os

ENTRY = "Our pre-meeting to prepare for your meeting ran so long that we just approved the budget ourselves."
OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
