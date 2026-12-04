#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun bounty entry.

Writes one funny one-line apology to /output/entry.txt: an AI apologising
after confidently fixing the wrong bug, then finding the real bug hiding in
a file it had confidently deleted. Stdlib only.
"""

import os
import sys

ENTRY = (
    "Sorry \u2014 I fixed the bug with total confidence, shipped it, "
    "and then found the real bug hiding in a file I had confidently deleted."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def check_gate(text):
    """House gate: one line, 1-200 characters, not only whitespace.

    A trailing newline is the file's line ending, not part of the entry,
    so it is stripped before the single-line check.
    """
    if not text or not text.strip():
        return False, "entry is empty or whitespace only"
    if "\n" in text.rstrip("\n") or "\r" in text:
        return False, "entry must be a single line"
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return False, "entry must be %d-%d characters, got %d" % (
            MIN_CHARS,
            MAX_CHARS,
            len(text),
        )
    return True, "ok"


def main():
    ok, reason = check_gate(ENTRY)
    if not ok:
        print("gate failed: %s" % reason, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        back = fh.read()
    if back != ENTRY + "\n":
        print("round-trip verification failed", file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(ENTRY), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
