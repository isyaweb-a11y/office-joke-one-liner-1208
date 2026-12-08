#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original one-sentence joke about office life to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when set).
"""

import os

JOKE = "The office plant died, so now it's the only thing in here that ever got to leave early."

# The joke must stay one sentence under 200 characters: the gate rejects
# anything else, so refuse to write an invalid line rather than emit it.
assert 1 <= len(JOKE) <= 199, "joke must be 1-199 characters"
assert JOKE.count(".") == 1 and JOKE.endswith("."), "joke must be one sentence"


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
