#!/usr/bin/env python3
"""Predict Solana's lowest price in USD over the next 24 hours.

Writes one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
a single exact lowest price, followed by a few words on why.

Grounding, checked 2026-12-08/09 against public spot data (all USD):
- SOL trades near $59.0, down about 19% over the last 7 days.
- Recent daily lows are rising: 5 Dec $53.02, 6 Dec $56.49, 7 Dec $58.94.
- The $56.50 shelf is the 6 Dec low: the level buyers held two days ago.

The call: the week's slide extends one more leg and dips just through that
shelf, to $56.42, before buyers step in. It is a specific, checkable number
anchored to a real level, not a range and not a hedge.
"""

import os

LOW_USD = "56.42"
SHELF_USD = "56.50"
SHELF_DATE = "6 Dec"
WEEK_DROP_PCT = 19

LINE = (
    f"${LOW_USD} \u2014 SOL dips through the ${SHELF_USD} shelf that held on "
    f"{SHELF_DATE} as the week's {WEEK_DROP_PCT}% slide extends one more leg."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if not 1 <= len(LINE) <= 180:
        raise SystemExit(f"entry line is {len(LINE)} chars, must be 1..180")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
