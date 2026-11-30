#!/usr/bin/env python3
"""The Solana One-Liner Open -- entry program (Python 3.13, stdlib only).

Writes one line of copy pitching Solana to someone who has never used the
network, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The chosen line (100 characters, one line):

    Solana moves money like a text message: there before you put your phone
    down, for less than a penny.

Why this line: it names two things Solana really does well -- payments that
settle in under a second, for a fraction of a cent -- in an image anyone can
feel (money moving like a text message), with a rhythm easy to repeat to a
friend. It pitches the network itself, never a coin, a price or a promised
return: "less than a penny" is the network's transaction fee, not the price
of a coin.

The program mirrors the competition gate in-program: the output must be
UTF-8 text, one line, 1-200 characters, not only whitespace. It clears only
the contents of the output directory, never the directory itself, so it also
runs when /output is root-owned inside a sticky parent.
"""

from __future__ import annotations

import os
import shutil
import sys

LINE = (
    "Solana moves money like a text message: there before you put your "
    "phone down, for less than a penny."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def clear_contents(directory: str) -> None:
    """Remove everything inside directory; never remove the directory itself."""
    for entry in os.scandir(directory):
        if entry.is_dir(follow_symlinks=False):
            shutil.rmtree(entry.path)
        else:
            os.unlink(entry.path)


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= 200) or not text.strip() or "\n" in text:
        print("gate failed: line must be 1-200 chars, one line", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    clear_contents(OUTPUT_DIR)
    data = text.encode("utf-8")
    with open(OUTPUT_FILE, "wb") as handle:
        handle.write(data)
    with open(OUTPUT_FILE, "rb") as handle:
        back = handle.read()
    if back != data:
        print("verification failed: output differs", file=sys.stderr)
        return 1
    decoded = back.decode("utf-8")
    if not (1 <= len(decoded) <= 200) or not decoded.strip() or "\n" in decoded:
        print("verification failed: output fails the gate", file=sys.stderr)
        return 1
    print(f"wrote {len(data)} bytes / {len(text)} chars to {OUTPUT_FILE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
