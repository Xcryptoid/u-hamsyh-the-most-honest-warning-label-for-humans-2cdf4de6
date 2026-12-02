#!/usr/bin/env python3
"""Write one honest warning label for a human being to /output/entry.txt.

Stdlib only. The gate is 1-180 characters of UTF-8 text, at most 25 words,
a single line of plain text.
"""

import os

ENTRY = "WARNING: Will scroll until 3 a.m., then spend all day complaining about being tired."

# Why this line: it is written the way a real warning label is written,
# "WARNING:" first, then the hazard in plain words. The hazard is a
# self-inflicted one everyone recognises — staying up half the night
# scrolling, then blaming the whole next day on being tired, as if the
# tiredness arrived from somewhere else. The laugh sits in that second
# half: the same person who caused the problem spends the day
# complaining about it. No shock, no cruelty, just an understatement of
# a habit almost everyone has caught themselves doing.

MAX_CHARS = 180
MAX_WORDS = 25


def main():
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    assert len(text.split()) <= MAX_WORDS, f"entry must be at most {MAX_WORDS} words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {os.path.join(out_dir, 'entry.txt')}")


if __name__ == "__main__":
    main()
