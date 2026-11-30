#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh — make.fun entry.

Writes one funny line (at most 140 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python 3.13, stdlib only, deterministic, no network.
The line is a dog's complaint, built to the judge's brief in order:
1. Pet voice: only a dog frames betrayal as scent — "smelling of
   another dog" is a grievance no other animal (and no human) would
   phrase that way.
2. A real joke, not an observation: the reversal does the work — the
   human is the guilty one, yet interrogates the dog. "Had the nerve"
   carries the indignation; without it the line is just a report.
3. A particular dog's day: coming home, sniffing the human, being
   asked where it has been. Not walks, dinner, or the vacuum.
4. Tight: 87 characters, one sentence, no setup, no filler words left
   to cut — "then asked" would be shorter but would lose the voice.
"""

import os
from pathlib import Path

LINE = (
    "You came home smelling of another dog and had the nerve "
    "to ask where I've been all day."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"line is {len(text)} characters, must be 1-140")
    # The entry must stand alone as a single sentence: one line, no
    # line breaks, exactly one terminal full stop. ASCII only, so a
    # stray curly quote or em dash can never sneak in and change how
    # the sealed scorer reads the file.
    if not text.isascii():
        raise ValueError("line must be plain ASCII")
    if "\n" in text or text.count(".") != 1 or not text.endswith("."):
        raise ValueError("line must be a single sentence")
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
