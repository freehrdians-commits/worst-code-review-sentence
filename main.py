#!/usr/bin/env python3
"""The worst sentence in a code review, in one line, to /output/entry.txt.

Pure Python standard library only. The line is a single sentence a
reviewer could really say across a desk, specific about the thing
being reviewed, and funny because it is recognizable: approval given
not from understanding the change, but from trusting that the size of
the diff means someone smarter already checked the important parts.

Run:  python3 main.py        (writes /output/entry.txt)
"""

import os

ENTRY = (
    "I approved it, but only because the diff was so large I assumed "
    "someone smarter than me had already checked the important parts."
)


def main():
    assert 1 <= len(ENTRY) <= 280, "the entry must be 1-280 characters"
    assert ENTRY.strip() == ENTRY, "the entry must not be only whitespace"
    assert "\n" not in ENTRY, "the entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
