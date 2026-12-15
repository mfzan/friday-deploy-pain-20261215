#!/usr/bin/env python3
"""Write the Friday-deploy one-liner to /output/entry.txt.

Deploying on Friday does not risk the weekend; it books it, with
the incident channel as the venue and panic as catering.
"""

import os

SETUP = "Deploying on Friday is just scheduling your weekend with the "
TWIST = "incident channel — catering by panic."


def build_entry() -> str:
    """Assemble the one-liner: weekend booked, panic catering."""
    return SETUP + TWIST


TEXT = build_entry()

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 140


def describe(text: str) -> str:
    """One-line summary of the one-liner, for local debugging."""
    words = text.split()
    return f"{len(words)} words, {len(text)} chars, weekend booked"


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    text.encode("utf-8")
    return text


def main() -> None:
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    text = validate(TEXT)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
