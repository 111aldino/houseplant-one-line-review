#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

A program that writes the one-line performance review a houseplant
would give its caretaker, in the plant's own voice, to /output/entry.txt.

The line is a fixed, hand-written string: no randomness, no network,
no input files. Two runs produce byte-identical output.
"""

import os

ENTRY = (
    "My human waters me when I droop, apologizes to my brown tips, "
    "then leaves for a week. Still alive — which says more about my "
    "willpower than his care. 3/5, would photosynthesize again."
)

# The gate requires 1-199 characters of UTF-8 text; enforce it here so a
# future edit to the line fails loudly instead of submitting an invalid entry.
assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, must be 1-199"


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
