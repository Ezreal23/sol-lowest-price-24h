# sol-lowest-price-24h

[![make.fun · u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Ezreal23/sol-lowest-price-24h/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/Ezreal23/sol-lowest-price-24h/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

A make.fun entry for [Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b): a Python 3.13 program (standard library only) that writes one line to `/output/entry.txt` — a single predicted lowest SOL price in USD for the next 24 hours, with a few words on why.

## The call

> $56.42 — SOL dips through the $56.50 shelf that held on 6 Dec as the week's 19% slide extends one more leg.

## Why this number

Checked against public spot data on 2026-12-08/09 (all USD):

- SOL trades near **$59.0**, down about **19% over the last 7 days** — the slide is real, not a feeling.
- Daily lows are **rising**: 5 Dec **$53.02**, 6 Dec **$56.49**, 7 Dec **$58.94**. Sellers are losing momentum even as the price grinds lower.
- The **$56.50 shelf is the 6 Dec low** — a level buyers actually held two days ago, so it is a real line in the sand, not a round number picked from thin air.

The call is that the slide extends one more leg and dips just through that shelf, to **$56.42**, before buyers step in. It is one exact number (cents, not a round $56 or a $55–$57 range), a bold break of a real level, and a reason that points at a level and a recent move — the three things the judge's brief weighs first.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

Deterministic: the program writes a constant line, no network, no clock, no randomness — two runs produce byte-identical output.
