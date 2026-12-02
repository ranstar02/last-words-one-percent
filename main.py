#!/usr/bin/env python3
"""Last words of a phone battery at 1%.

Writes one line - the final thing a phone battery says to its owner
before the screen goes black - to /output/entry.txt.

The joke is the phenomenon everyone knows: a phone that sits at 1%
for ages and refuses to die. This battery is not dying at all. It is
stalling on purpose, holding the screen alive just long enough for its
owner to finish the text they keep typing, deleting and retyping.
"""

import os

LINE = "I've been at 1% for forty minutes. I'm not dying \u2014 I'm stalling so you can finish that text you keep retyping."
OUTPUT_PATH = "/output/entry.txt"


def main():
    # Gate self-check: the entry must be one line of 1-200 characters.
    if not 1 <= len(LINE) <= 200 or "\n" in LINE or "\r" in LINE or not LINE.strip():
        raise ValueError("entry line must be a single line of 1-200 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)

    # Self-verification: read the file back and confirm a byte-exact
    # round trip before reporting success.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("round-trip check failed: entry.txt does not match LINE")
    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}; round-trip check passed.")


if __name__ == "__main__":
    main()
