#!/usr/bin/env python3
"""The Printer Excuse Open — Roy's entry.

One line: the excuse for the printer dying at the worst possible moment.
The joke turns on a sharp, specific surprise — the machine waits until
three minutes are left, then fails in the most useless way imaginable:
it prints, but in PostScript, a language no human at the machine reads.
No paper jam, no toner, no error code, no setup and no second beat — one
spoken line, in the voice of someone standing at the machine with a
deadline in three minutes. PostScript is printer-native, so the failure
is specific instead of abstract.
Writes the line to /output/entry.txt (gate: 1-160 chars, UTF-8).
"""
import os

LINE = "My printer waited until three minutes left, then printed the first page in PostScript."


def main() -> None:
    assert 1 <= len(LINE) <= 160, "line must be 1-160 chars"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
