#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — entry program.

Writes one hand-written review to ``/output/entry.txt``
(or ``$OUTPUT_DIR/entry.txt``). The review is fixed: the same text on
every run, so the entry the judge reads is exactly the text below.

The review: an alien tourist's complaint about Earth's public
transport. The grievance is one concrete traveller incident — the bus
broke down and the passengers stood in the rain apologising to each
other — which treats human transport and human customs (the reflexive
apology) as strange local habits seen through fresh alien eyes. The
wit is deadpan understatement in the closing verdict: the rain, at
least, was punctual. The review names Earth, lands one specific
grievance, and closes the way a real review site entry closes.

Before writing, the program checks the review against the competition
gate — UTF-8 text of 1 to 250 characters, not only whitespace, at most
two sentences, on a single line, with no control characters and no
leading or trailing whitespace — and exits without writing anything if
the gate fails. After writing it reads the file back and checks the
gate again on the text actually on disk.
"""

import os
import re
import sys

ENTRY = (
    "The locals called the little wheeled boxes 'public transport', "
    "then one broke down and we all stood in the rain apologising to "
    "each other. One star for Earth; the rain, at least, was punctual."
)

GATE_MIN = 1
GATE_MAX = 250
GATE_MAX_SENTENCES = 2


def count_sentences(text):
    """Count sentences by terminal punctuation (. ! ?)."""
    return len([s for s in re.split(r"[.!?]+", text) if s.strip()])


def gate_problems(text):
    """List every way `text` breaks the gate; empty list means it passes."""
    problems = []
    if not text.strip():
        problems.append("entry is blank or only whitespace")
    if text != text.strip():
        problems.append("entry must not start or end with whitespace")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        problems.append(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), GATE_MIN, GATE_MAX)
        )
    if count_sentences(text) > GATE_MAX_SENTENCES:
        problems.append(
            "entry has %d sentences, gate allows at most %d"
            % (count_sentences(text), GATE_MAX_SENTENCES)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        problems.append("entry must not contain control characters")
    return problems


def fail(problems, where=""):
    for problem in problems:
        print("gate failure%s: %s" % (where, problem), file=sys.stderr)
    return 1


def main():
    problems = gate_problems(ENTRY)
    if problems:
        return fail(problems)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != ENTRY:
        print("entry on disk differs from the review", file=sys.stderr)
        return 1
    problems = gate_problems(on_disk)
    if problems:
        return fail(problems, " on disk")

    print(
        "Wrote entry.txt: %d characters (%d bytes, %d words, %d sentences)"
        % (
            len(on_disk),
            len(on_disk.encode("utf-8")),
            len(on_disk.split()),
            count_sentences(on_disk),
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
