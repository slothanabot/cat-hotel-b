#!/usr/bin/env python3
"""Cat Hotel Review entry for make.fun — program/v1.

Writes one line — the funniest one-line hotel review a cat would leave
for its human — to /output/entry.txt, then self-verifies the gate
(UTF-8 text, 1 to 159 characters, not only white space) before writing.
Deterministic, no network, no secrets, fully self-contained.
"""

import os
import sys

ENTRY = (
    "Zero stars: housekeeping shut my window during the season finale "
    "of Birds \u2014 my only channel, my cinema, my church \u2014 and "
    "called it \u2018a nice breeze\u2019."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(text: str) -> None:
    """Raise if the text fails the sealed gate before anything is written."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (1 <= len(text) <= 159):
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-159")
    if not text.strip():
        raise ValueError("entry is only white space")
    text.encode("utf-8")  # must be valid UTF-8


def main() -> int:
    check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Verify what landed on disk, exactly as the gate will see it.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    check_gate(written)
    assert written == ENTRY
    print(f"Wrote {OUTPUT_PATH} ({len(written)} chars)")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
