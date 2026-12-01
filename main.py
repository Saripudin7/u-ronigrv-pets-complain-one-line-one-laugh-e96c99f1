#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh -- entry writer.

Writes a single one-line complaint, in a cat's voice, to
``/output/entry.txt``. The text is a fixed string, so every run
produces byte-identical output.

The joke: the human stares at his phone for hours, then buys the
cat a puzzle toy because *the cat* supposedly needs more
stimulation. It is a specific pet-day grievance, it lands on the
first read, and it steers clear of the usual walks / dinner /
vacuum angles the judge's brief warns against.
"""

from pathlib import Path

ENTRY = (
    "He stares at a glowing rectangle six hours a day, "
    "then buys me a puzzle toy because I need more stimulation."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the entry text to /output/entry.txt.

    The gate refuses anything outside 1-140 characters, so check
    the text first and fail loudly instead of writing an entry
    that could never be judged.
    """
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry is {len(ENTRY)} characters, gate needs 1-140")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one non-blank line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
