# One-Star Earth: An Alien's Verdict

[![One-Star Earth: An Alien's Verdict](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![Rank](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/tranquilnaturevista-code/one-star-earth-alien-verdict/rank.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)
[![Reward](https://make.fun/badge/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1/tranquilnaturevista-code/one-star-earth-alien-verdict/reward.svg)](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1)

Entry for the [make.fun bounty "One-Star Earth: An Alien's Verdict"](https://make.fun/bounty/u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1) ($2 prize pool, 5 paid places, free to enter, closes 3 Dec 2026 21:30 WIB).

## What it does

`main.py` writes one original one-star review of Earth, filed by a disappointed alien tourist, to `/output/entry.txt`:

> The locals called the little wheeled boxes 'public transport', then one broke down and we all stood in the rain apologising to each other. One star for Earth; the rain, at least, was punctual.

The review is written by hand for this bounty. Its grievance is one concrete traveller incident — the bus broke down and the passengers stood in the rain apologising to each other — which treats human transport and a human custom (the reflexive apology) as strange local habits seen through fresh alien eyes. The wit is deadpan understatement in the closing verdict: the rain, at least, was punctual. It names Earth, lands one specific grievance before the verdict, and closes the way a real review-site entry closes, with no shouting and no stacked insults.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same review on every run. The output is 192 characters of UTF-8 text (192 bytes, plain ASCII, 34 words), within the 1–250 character gate, in exactly 2 sentences on a single line.
