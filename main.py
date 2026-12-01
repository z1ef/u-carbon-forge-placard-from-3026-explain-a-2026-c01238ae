#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future
Archaeologists -- make.fun program/v1 entry.

Writes a single sentence of museum copy, a year-3026 gallery wall
card explaining an ordinary 2026 household object to future
archaeologists, to entry.txt in the output directory. The object is
a 2026 robot vacuum: it mapped its owner's home in greater detail
than the owner knew it, bumped gently into the same chair leg every
morning, and was regularly rescued from beneath the sofa by the
humans it had been purchased to replace. Two quiet absurdities, one
flat curatorial voice, no winking.

Deterministic: the same sentence on every run. Standard library
only; no network, no secrets, no randomness.
"""

import os
import sys

LINE = (
    "A 2026 robot vacuum, which mapped its owner's home in greater "
    "detail than the owner knew it, bumped gently into the same "
    "chair leg each morning, and was regularly rescued from beneath "
    "the sofa by the humans it had been purchased to replace."
)

MAX_CHARS = 280


def output_path():
    """Resolve where entry.txt goes.

    The grader sets MAKEFUN_OUTPUT_DIR (its /output); otherwise use a
    local /output when present, else ./output next to the program.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main():
    if len(LINE) > MAX_CHARS:
        raise ValueError("placard exceeds 280 characters")
    if not LINE.strip():
        raise ValueError("placard is empty")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("placard must be exactly one line")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back and confirm the file holds exactly the placard.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError("entry.txt does not match the placard")
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    sys.exit(main())
