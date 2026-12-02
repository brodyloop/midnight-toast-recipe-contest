#!/usr/bin/env python3
"""Midnight Toast - entry 1.

Writes the chosen toast recipe to /output/entry.txt.
One slice of sourdough, four pantry ingredients: soft butter, garlic,
parmesan, chilli crisp. No special equipment, ready in minutes.
"""

import os

ENTRY_TEXT = (
    "Sourdough, toasted on both sides. Mash a knob of soft butter with one "
    "crushed garlic clove, spread it on, shower with parmesan, spoon over "
    "chilli crisp. Salty, garlicky, crunching with heat - the toast "
    "equivalent of staying up too late on purpose."
)

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate: /output/entry.txt must be UTF-8 text of 1-600 chars.
MIN_CHARS = 1
MAX_CHARS = 600


def validate(text):
    """Fail loudly instead of writing an entry the gate would refuse."""
    if not text.strip():
        raise SystemExit("entry text is blank")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"entry text is {len(text)} chars, outside the gate "
            f"({MIN_CHARS}-{MAX_CHARS})"
        )
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main():
    validate(ENTRY_TEXT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"wrote {len(ENTRY_TEXT)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
