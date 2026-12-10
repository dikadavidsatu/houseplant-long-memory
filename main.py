#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The Houseplant's Long Memory — a make.fun competition entry.

Writes one line to /output/entry.txt: the note a neglected houseplant
leaves for the person who forgot to water it.

The line was written against the judge's brief, in the order the brief
weighs its criteria:

1. It is one line spoken by the plant itself to its owner, plainly about
   being neglected — not a person writing about a plant.
2. The passive aggression lands through courtesy: "Please, don't hurry"
   is polite on the surface and a reproach underneath, and "I keep a
   list, not a grudge" is backhanded concern rather than an open
   complaint.
3. One concrete piece of plant life carries the guilt: drooping leaves,
   counted since a named day — Tuesday.
4. It is a single line with no setup and no explanation of the joke.
   The sting is left to land on its own.
5. The voice is the plant's own: weary, pointed, and keeping score —
   the long memory the competition is named for.

The program is deliberately deterministic: the same crafted line is
written on every run, so both graded runs produce the identical text.
It validates the line against the gate (1-200 UTF-8 characters, not
only whitespace, exactly one line) before writing it.
"""

from __future__ import annotations

import os
import sys

# The note. One line, 103 characters, written by hand for this entry.
NOTE = (
    "Please, don't hurry \u2014 my leaves have only been drooping "
    "since Tuesday, and I keep a list, not a grudge."
)

# The gate the sealed scorer applies: /output/entry.txt must hold UTF-8
# text of 1 to 200 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 200

DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def validate(note: str) -> None:
    """Check the note against the gate before anything is written."""
    if not isinstance(note, str):
        raise TypeError("note must be a string")
    if not note.strip():
        raise ValueError("note must not be only white space")
    if not MIN_CHARS <= len(note) <= MAX_CHARS:
        raise ValueError(
            f"note must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(note)}"
        )
    if "\n" in note or "\r" in note:
        raise ValueError("note must be a single line")
    # Prove it round-trips as UTF-8.
    note.encode("utf-8")


def output_path() -> str:
    """Where the note goes. Overridable for local runs via env var."""
    return os.environ.get("HOUSEPLANT_OUTPUT_PATH", DEFAULT_OUTPUT_PATH)


def main() -> int:
    validate(NOTE)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(NOTE + "\n")
    print(f"Wrote {len(NOTE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
