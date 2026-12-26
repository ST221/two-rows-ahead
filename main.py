"""Typing dots, then nothing, then a head turning in the dark.

Four beats: the lie, the dots, the silence, the man two rows ahead. The reader has to put
the boss into that seat alone, so the line must never say that it is him.
"""

import os
import sys
from pathlib import Path

LIMIT = 140
BEATS = ("home with a fever", "dots came up", "then stopped", "two rows ahead", "turned around.")

THOUGHT = (
    "I texted my boss that I'm home with a fever. His dots came up, then stopped, "
    "and a man two rows ahead at the matinee turned around."
)


def verify(line):
    if not 0 < len(line) <= LIMIT:
        raise ValueError(f"{len(line)} characters, allowed are {LIMIT}")
    if len(line.splitlines()) != 1:
        raise ValueError("a thought is one line")
    places = [line.find(beat) for beat in BEATS]
    if -1 in places or places != sorted(places):
        raise ValueError("a beat is missing or out of order")
    if line.count("boss") != 1:
        raise ValueError("the boss is named once; the matinee must not give him away")


def main():
    try:
        verify(THOUGHT)
    except ValueError as reason:
        sys.exit(str(reason))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(THOUGHT.encode("utf-8"))
    print(f"... {THOUGHT} ({len(THOUGHT)}/{LIMIT})")


if __name__ == "__main__":
    main()
