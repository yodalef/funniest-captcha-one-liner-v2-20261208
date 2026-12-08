#!/usr/bin/env python3
"""Writes the funniest CAPTCHA one-liner to /output/entry.txt.

The joke is the CAPTCHA itself talking: polite, suspicious, and sure
that the human is about to fail the grid.
"""

import os

# The line the challenge says to the human, in the machine's own voice.
# A smug machine is funniest when it stays polite while doubting you.
CHALLENGE_LINE = (
    "Select all the traffic lights. Take your time. "
    "I already know which one you are going to miss, and so do you."
)

CHAR_LIMIT = 200


def check_length(text, limit):
    """Make sure the line fits inside the competition's gate."""
    if not 1 <= len(text) <= limit:
        raise ValueError(
            f"entry is {len(text)} characters, outside the 1-{limit} range"
        )
    return text


def main():
    line = check_length(CHALLENGE_LINE, CHAR_LIMIT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"wrote {len(line)} characters to entry.txt")


if __name__ == "__main__":
    main()
