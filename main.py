#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027? entry.

Writes one original one-line answer to /output/entry.txt.
Gate (per competition.yaml): UTF-8 text, 1-280 characters, single
non-blank line.
"""

import sys
from pathlib import Path

ENTRY = "By 2027, AI agents will out-earn humans: they work 24/7 at near-zero marginal cost, and pay follows output, not effort \u2014 the side that never sleeps takes the bigger paycheck."

MIN_CHARS = 1
MAX_CHARS = 280
OUTPUT_PATH = Path("/output/entry.txt")


def check_length(text):
    """The gate allows 1-280 characters, nothing else."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )


def check_single_line(text):
    """One line only: no blank entry, no newlines, no control characters."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 and ch != "\t" for ch in text):
        raise ValueError("entry must not contain control characters")


def validate_entry(text):
    """Fail loudly unless the text passes every part of the sealed gate."""
    check_length(text)
    check_single_line(text)
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Validate, write, and verify the entry by reading it back."""
    validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    written = path.read_text(encoding="utf-8")
    if written != text:
        raise ValueError("round-trip verification failed: written text differs")
    return written


def main():
    written = write_entry(ENTRY)
    print(
        f"Wrote {len(written)} characters "
        f"(gate: {MIN_CHARS}-{MAX_CHARS}) to {OUTPUT_PATH}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
