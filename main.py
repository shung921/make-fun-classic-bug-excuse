#!/usr/bin/env python3
"""The Classic Bug Excuse One-Liner Sprint.

Writes one line -- the classic excuse a developer gives when a bug
turns up in their own code -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Deterministic: the same line, byte for
byte, every run.
"""

import os

LINE = "That bug has been there since the first commit, so at this point it's load-bearing."

# Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters, not
# only white space. The line is written with no trailing newline: on an
# exact tie the smaller text (fewer bytes) places first, so every byte
# counts. Fail loudly here rather than shipping an invalid entry.
assert 1 <= len(LINE) <= 120 and LINE.strip(), "entry line fails the gate"

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
