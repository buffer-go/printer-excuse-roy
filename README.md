[![make.fun · u-crisp-walrus-32-the-printer-excuse-open-a4195cb8](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/buffer-go/printer-excuse-roy/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/buffer-go/printer-excuse-roy/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

# The Printer Excuse Open

Entry for [The Printer Excuse Open](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8) on make.fun.

`main.py` writes a single excuse to `/output/entry.txt` — 103 characters about a printer that saves its worst behaviour for three minutes before the deadline:

> My printer waited until three minutes before my deadline, then printed page one as raw PostScript code.

What makes it work: the machine is not broken in some generic way. It waits until the deadline is three minutes away, then hands over page one as raw PostScript code — the printer's own language, printed where readable text should be. The deadline binds the timing to something at stake, and the raw code lets the reader see the useless page instead of imagining a vague "language". It reads like something blurted out at the machine while the clock runs down: no jammed paper, no empty cartridge, no cryptic code on a tiny display.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```
