#!/usr/bin/env python3
"""The Printer Excuse Open — Roy's entry.

One spoken line, and the clock is the first thing in it: three
minutes to the deadline, and the printer chooses that exact moment
to hand over page one as raw PostScript code. Nothing is jammed,
nothing is out of toner, nothing flashes an error — the machine did
its job, only in a tongue no human standing at it can read. The
page exists, the ink exists, and the excuse is right there on paper
in a form that helps nobody. The deadline up front gives the three
minutes their weight; the raw code gives the reader the page itself.
Writes the line to /output/entry.txt (gate: 1-160 chars, UTF-8).
"""
import os

LINE = "Three minutes before my deadline, my printer printed page one as raw PostScript code."


def main() -> None:
    assert 1 <= len(LINE) <= 160, "gate: single line, 1-160 chars"
    assert LINE.count("\n") == 0 and LINE.count("\r") == 0, "gate: no line breaks in the entry"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
