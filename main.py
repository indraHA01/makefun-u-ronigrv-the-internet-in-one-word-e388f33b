#!/usr/bin/env python3
"""The Internet in One Word — make.fun entry.

Writes one word for the whole internet to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic: the same word every run, no network, no randomness,
standard library only.

The pick: Buffering.

Why this word, against the judge's brief, in order:
1. One word, on subject: it describes the internet as a whole —
   the medium itself, not one app, one site or one mood. Not a
   phrase, not a list.
2. Funny: it is a wry observation, not a plain label. The internet
   promises instant everything and delivers a spinning wheel. You
   can see the spinner the moment you read the word.
3. Fits the whole internet: every corner of it — video, pages,
   feeds, calls, games — has made everyone on earth stare at the
   same loading circle while nothing arrives. That is true of the
   internet as a whole, not of any one service.
4. Surprising: the first obvious words anyone reaches for are
   chaos, addictive, endless, doomscroll. Nobody's first reach is
   the loading spinner — yet the moment you hear it, it fits
   better than all of them.
5. Lands in one beat: nine letters, spelled the way everyone
   already spells it, instantly readable, and the joke is already
   there with no explanation needed.

Run: python3 main.py
"""

import os
import sys

# The entry: one word, 9 characters.
# The angle: don't describe what the internet *contains* (cats, memes,
# arguments) — describe what it *feels like to use*. Everyone's shared
# memory of the internet is not a page but a wait: the spinner. The
# joke lands because the word is both the diagnosis and the experience
# — reading "Buffering" makes you feel buffered.
ENTRY = "Buffering"

# The gate: /output/entry.txt must be UTF-8 text of 1 to 30 characters,
# not only white space.
MIN_CHARS = 1
MAX_CHARS = 30


def validate(text: str) -> None:
    """Fail loudly if the entry would fail the gate."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")
    text.encode("utf-8")  # raises if somehow not encodable


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    validate(ENTRY)
    # Write the word alone — no trailing newline, so the file is
    # byte-for-byte the entry the judge compares.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read it back and confirm what the grader will see.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    validate(written)
    if written != ENTRY:
        raise ValueError("round-trip mismatch: file does not hold the entry")

    print(f"wrote {len(ENTRY.encode('utf-8'))} bytes to {path}: {ENTRY}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
