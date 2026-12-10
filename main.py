#!/usr/bin/env python3
"""The Printer Excuse Open — Roy's entry.

A single spoken line for the moment a printer picks the worst time to
misbehave. The machine is patient all week, then — three minutes
before the deadline — it delivers exactly what nobody asked for: page
one, printed as raw PostScript code. The page is there, the ink is
there, and nothing on it is readable, because the printer answered in
its own native tongue instead of plain print. That is the whole gag:
the deadline gives the three minutes a reason to matter, and the raw
code lets the reader picture the useless page, with none of the usual
complaints about jams, toner, or error codes anywhere in sight.
Writes the line to /output/entry.txt (gate: 1-160 chars, UTF-8).
"""
import os

LINE = "My printer waited until three minutes before my deadline, then printed page one as raw PostScript code."


def main() -> None:
    assert 1 <= len(LINE) <= 160, "gate: line must be 1-160 chars"
    assert "\n" not in LINE and "\r" not in LINE, "gate: line must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
