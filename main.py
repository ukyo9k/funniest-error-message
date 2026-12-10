#!/usr/bin/env python3
"""Write one error message for an everyday human problem to /output/entry.txt.

Deterministic, standard library only, no network access. The entry line is
a single sentence of at most 25 words with a realistic error code attached.
"""

import os

ENTRY = "Error 507: Insufficient storage \u2014 your closet is full, but your brain insists you have nothing to wear."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    # Create /output only if it is missing; never delete or recreate it.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
