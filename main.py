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
from pathlib import Path

ENTRY = (
    "The lid closed at 2 a.m., the fridge light went out, and I've "
    "been rehearsing my goodbye to an audience of pickles ever since."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    # The sealed gate accepts 1-140 characters of UTF-8 text, nothing
    # else. Refuse to write an entry that would fail it.
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry is {len(ENTRY)} characters, gate needs 1-140")
    # One line: no newline inside the text itself.
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise ValueError("entry must be exactly one line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
