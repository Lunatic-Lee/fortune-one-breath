#!/usr/bin/env python3
"""Fortune in One Breath - make.fun entry.

Writes the one-line fortune to /output/entry.txt (UTF-8).

The fortune: your battery dies at 1%, but your best idea arrives
at 3 a.m.
"""

import sys
from pathlib import Path

ENTRY = "Your battery dies at 1%, but your best idea arrives at 3 a.m."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 80


def validate_entry(text):
    """Competition gate: the entry must be 1-80 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-80 chars, got %d" % len(text))
    # A fortune lands as one complete sentence with a turn in it.
    if not text.endswith("."):
        raise ValueError("fortune must end with a full stop")
    if len(text.split()) < 5:
        raise ValueError("fortune must be at least 5 words")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry to path, creating folders as needed."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry.
    if path.read_text(encoding="utf-8") != checked:
        raise IOError("entry on disk does not match validated text")
    return path


def main():
    write_entry(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
