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

# Sealed gate for this bounty: UTF-8 text, 1 to 159 characters,
# not only white space. Kept as named constants so the gate is
# stated once and every check below enforces the same limits.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 159


def check_gate(text: str) -> None:
    """Raise if the text fails the sealed gate before anything is written."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} characters, "
            f"gate needs {GATE_MIN_CHARS}-{GATE_MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    text.encode("utf-8")  # must be valid UTF-8


def write_entry(text: str) -> None:
    """Write the entry to disk exactly as given, no trailing newline."""
    check_gate(text)
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def verify_entry(text: str) -> str:
    """Read back what landed on disk and confirm it matches the entry.

    newline="" disables newline translation so the read-back is compared
    byte-for-byte against what was written, exactly as the gate sees it.
    Returns the text read back from disk.
    """
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    check_gate(written)
    if written != text:
        raise ValueError("entry on disk does not match the entry in code")
    return written


def main() -> int:
    write_entry(ENTRY)
    written = verify_entry(ENTRY)
    print(f"Wrote {OUTPUT_PATH} ({len(written)} chars)")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
