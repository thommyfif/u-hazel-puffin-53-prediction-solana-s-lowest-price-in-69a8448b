#!/usr/bin/env python3
"""Solana's Lowest Price in the Next 24 Hours — make.fun bounty entry.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why.
Gate: UTF-8 text, 1-180 characters, a single line.

The call, built 9 Dec 2026 ~11:50 WIB from live market data: SOL ~$59.50
(Binance SOL/USDT), down 17% in 7 days and 31% in 30 days, with the last
three daily lows at $56.49 / $58.94 / $58.68 — the $58.50 shelf has cracked
twice already, so the call is deliberately bold: it sits below the whole
recent low cluster, not a timid restatement of it. The FOMC decision lands
today, and a hawkish surprise is the natural trigger for one more flush.
"""

import os
import sys

LINE = (
    "Lowest $57.85. SOL is down 17% in a week and $58.50 support has "
    "cracked twice into today's FOMC decision; a hawkish surprise flushes "
    "it to the $57.50-$58.50 band. Confidence 60%."
)
MAX_CHARS = 180


def main():
    if "\n" in LINE or "\r" in LINE:
        sys.exit("entry must be a single line")
    if not 1 <= len(LINE) <= MAX_CHARS:
        sys.exit("entry must be 1-%d characters, got %d" % (MAX_CHARS, len(LINE)))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        sys.exit("entry.txt does not match the guarded line")


if __name__ == "__main__":
    main()
