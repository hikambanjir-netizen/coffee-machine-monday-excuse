#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Coffee Machine Gave for Being Slow on Monday.

Writes a single deadpan excuse, in the coffee machine's own voice, to
/output/entry.txt (or $ENTRY_OUTPUT when set).
"""

import os

ENTRY = (
    "Pressing brew eleven times at 8:59 on a Monday does not add "
    "pressure; it adds witnesses. I am taking statements, drip by drip."
)

MAX_CHARS = 160


def validate(text):
    """Return text if it satisfies the entry gate, else raise ValueError."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-%d characters" % MAX_CHARS)
    # Must round-trip as UTF-8.
    text.encode("utf-8")
    return text


def main():
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    text = validate(ENTRY)
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
