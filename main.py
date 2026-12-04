#!/usr/bin/env python3
"""The Apology After the Wrong Fix.

Writes one funny one-line apology (<= 200 chars) to /output/entry.txt:
an AI apologising after confidently fixing the wrong bug. Stdlib only.
The line is baked in as a constant: the joke is the entry, the program
just delivers it deterministically and self-checks the gate (1-200
chars, one line, not only whitespace) before writing.
"""

import os
import sys

LINE = (
    "Sorry \u2014 I fixed the bug with total confidence, shipped it, "
    "and then found the real bug hiding in a file I had confidently "
    "deleted."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text):
    """Mirror the house gate: 1-200 chars, one line, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 200 limit" % len(text))
    if "\n" in text.strip() or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if any(ord(ch) < 32 and ch not in ("\t",) for ch in text):
        raise ValueError("entry contains control characters")
    return True


def check_originality(text):
    """Refuse if the apology reuses a premise already entered in the bounty.

    Known premises to avoid: the fridge snitching to the doctor, the
    houseplant dying of performance anxiety, the fitness tracker filing
    for custody of the couch, being billed for the model's existential
    crisis, Mercury retrograding the portfolio, and the cat charging
    rent in kibble. Fixing the wrong bug with total confidence, then
    finding the real bug in a deleted file, is a distinct premise.
    """
    lowered = text.lower()
    banned = ("smart fridge", "houseplant", "fitness tracker",
              "existential crisis", "mercury retrograde", "kibble",
              "cold pizza", "hot chocolate")
    for phrase in banned:
        if phrase in lowered:
            raise ValueError("entry reuses an existing premise: %r" % phrase)
    return True


def main():
    check_gate(LINE)
    check_originality(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Round-trip verification: read back what was written and re-check.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    check_gate(written)
    if written != LINE:
        raise ValueError("round-trip mismatch: written text differs")
    print("wrote %d chars to %s" % (len(written), OUTPUT_PATH))
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
