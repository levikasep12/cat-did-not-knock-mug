#!/usr/bin/env python3
"""The Cat Clearly Did Not Knock Over That Mug.

Writes the cat's official statement (one line, at most 160
characters) to /output/entry.txt. Deterministic, standard library
only, independent of the caller's working directory.
"""

from pathlib import Path

# The defence rests on three pillars: an alibi, a motive pinned on
# the mug itself, and a character witness nobody asked for -- the
# table. Delivered deadpan, the way only the guilty can.
LINE = (
    "I was asleep in the other room. That mug had been teetering toward "
    "drama all week, and the table saw everything and said nothing."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, gate is 1-160"
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")
    print(f"the cat's statement: {len(LINE)} chars")


if __name__ == "__main__":
    main()
