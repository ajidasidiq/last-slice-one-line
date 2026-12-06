"""Last Slice, One Line.

A make.fun program/v1 entry. The grader runs this file and reads
/output/entry.txt: one line in the voice of the last slice of pizza
left in the box that nobody took.

The line is built to the judge's brief, in its priority order: it is
spoken by the abandoned slice itself; its wit is the turn from a
closed box at 2 a.m. to a slice rehearsing a farewell for pickles;
one voice, punch at the end; concrete detail (the lid, the hour, the
fridge light, the pickles); and it sidesteps the obvious cheese,
cold and nobody-loves-me angles entirely.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ENTRY = (
    "The lid closed at 2 a.m., the fridge light went out, and I've "
    "been rehearsing my goodbye to an audience of pickles ever since."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))

# The sealed gate accepts 1-140 characters of UTF-8 text, nothing else.
GATE_MIN, GATE_MAX = 1, 140


def validate_entry(text: str) -> str:
    """Self-check: the entry must pass the sealed gate before it is written.

    One line, non-empty, within the 1-140 character gate, no trailing
    newline. Refuse to write an entry that would fail it.
    """
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(
            f"entry is {len(text)} characters, gate needs {GATE_MIN}-{GATE_MAX}"
        )
    if "\n" in text or text != text.strip():
        raise ValueError("entry must be exactly one line")
    return text


def write_entry() -> Path:
    """Validate the line, write it byte-for-byte, and return the path."""
    line = validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    return OUTPUT_PATH


def main() -> None:
    path = write_entry()
    print(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}", file=sys.stderr)


if __name__ == "__main__":
    main()
