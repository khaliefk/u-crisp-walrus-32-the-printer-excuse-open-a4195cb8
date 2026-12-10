#!/usr/bin/env python3
"""The Printer Excuse Open entry, written to a text file.

Eight candidates were drafted against the judge brief. The winner
puts a useless print job next to a contract that is due at nine, so
the failure lands at the worst moment in one spoken breath. The
punchline sits in the last word: the printer unionized. No
paper jam, no toner, no error code. Runner-up: "It says 'ready'
the way I say 'five minutes away' when I'm still in the shower."
That line is fresh, but it never names the deadline, so it loses
on the brief's first criterion.
"""

import os
import sys

ENTRY = (
    "It printed my boss's golf scorecard in color, then took one "
    "look at my contract due at nine and unionized."
)

STOCK = ("paper jam", "toner", "error code", "pc load letter")


def check(text):
    """Reject anything outside the gate: 1-160 chars, one line."""
    if text != text.strip() or not text:
        raise ValueError("entry is empty or padded with whitespace")
    if len(text) > 160:
        raise ValueError("entry is %d chars; the limit is 160" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry has to fit on a single line")
    lowered = text.lower()
    for phrase in STOCK:
        if phrase in lowered:
            raise ValueError("entry leans on a stock printer line: %s" % phrase)
    if "unionized" not in lowered:
        raise ValueError("entry lost its punchline")
    text.encode("utf-8")
    return text


def save(text):
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        target = os.path.join(folder, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    return target


def run():
    entry = check(ENTRY)
    path = save(entry)
    print("entry ready: %d chars at %s" % (len(entry), path))
    return 0


if __name__ == "__main__":
    sys.exit(run())
