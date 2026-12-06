#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027? entry.

Writes one original one-line answer to /output/entry.txt.
Gate (per competition.yaml): UTF-8 text, 1-280 characters, single
non-blank line.
"""

import os
import sys

ENTRY = "By 2027, AI agents will out-earn humans: they work 24/7 at near-zero marginal cost, and pay follows output, not effort \u2014 the side that never sleeps takes the bigger paycheck."

MIN_CHARS = 1
MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Fail loudly unless the text passes the sealed gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in text):
        raise ValueError("entry must not contain control characters")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Validate, write, and verify the entry by reading it back."""
    validate_entry(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != text:
        raise ValueError("round-trip verification failed: written text differs")
    return written


def main():
    written = write_entry(ENTRY)
    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
