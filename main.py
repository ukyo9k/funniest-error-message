"""Funniest Error Message for Real Life Wins.

Writes the entry line to /output/entry.txt, byte-identically every run.
"""

import os

ENTRY = "Error 507: Insufficient storage \u2014 your closet is full, but your brain insists you have nothing to wear."

# Competition gates: the entry line must fit in 180 characters and 25 words.
MAX_CHARS = 180
MAX_WORDS = 25


def check_gates(entry: str) -> None:
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry too long: {len(entry)} chars > {MAX_CHARS}")
    if len(entry.split()) > MAX_WORDS:
        raise ValueError(f"entry too wordy: {len(entry.split())} words > {MAX_WORDS}")


def main() -> None:
    check_gates(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
