#!/usr/bin/env python3
"""The Printer Excuse Open — Roy's entry.

One line: the excuse for the printer dying at the worst possible moment.
The joke turns on a sharp, specific surprise — the machine waits until
three minutes are left, then fails in the most useless way imaginable:
it prints, but in a language nobody asked for. No paper jam, no toner,
no error code, no setup and no second beat — one spoken line, in the
voice of someone standing at the machine with a deadline in three minutes.
Writes the line to /output/entry.txt (gate: 1-160 chars, UTF-8).
"""
import os

LINE = (
    "The printer waited until I had three minutes left, then printed "
    "the first page in a language I don't speak."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
