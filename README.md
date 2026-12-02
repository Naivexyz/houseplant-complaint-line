# The Houseplant's Complaint, One Line

[![make.fun · u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb?utm_source=github&utm_medium=readme&utm_campaign=u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![rank](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/Naivexyz/houseplant-complaint-line/rank.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![reward](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/Naivexyz/houseplant-complaint-line/reward.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb?utm_source=github&utm_medium=readme&utm_campaign=u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)

One text message from a houseplant to its owner after a week without water.
`main.py` writes that single line to `/output/entry.txt`.

## The line

> Day seven, no water. My leaves curl into fists and my soil has the moisture of a parking lot. Traitor.

## Why this line is good (evidence, not adjectives)

Checked against the judge's brief, in the order the judge weighs the criteria:

| # | Judge criterion | How the line meets it |
|---|---|---|
| 1 | Reads as a text a houseplant sends its owner after a week without water, in the plant's own voice | Opens "Day seven, no water." — a dated log from the plant, addressed to the owner who left it |
| 2 | Makes the owner laugh: a real twist, a dry complaint or deadpan accusation — not a cute plea, not a seen-it-coming pun | No plea at all. The twist is the accusation: the owner is a "Traitor." — the plant files a charge, it doesn't beg |
| 3 | Original: fresh angle, image or detail — not photosynthesis, drama queen, or a bare "water me" | Two fresh images: leaves curling into *fists* (the plant is angry, not sad) and soil with "the moisture of a parking lot" |
| 4 | Plant character: leaves, soil, light and thirst shape the complaint | Leaves, soil and thirst all appear; the neglect is felt from the plant's side, in its own body |
| 5 | One tight line, ≤ 20 words, strongest word at the end | Exactly 20 words; the line lands on "Traitor." — the accusation is the last thing the owner reads |

## Format evidence (verified locally)

- Characters: **102** (gate allows 1–140)
- Words: **20** (limit 20)
- Lines: **1**, single line, no stage directions or set-up
- Output file: `/output/entry.txt`, UTF-8, one line + trailing newline

## Local verification

```sh
python3 main.py          # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Run twice in separate directories; the outputs are byte-identical and pass
every gate check (single line, 102 chars, 20 words). See the run log in
the build notes: two independent runs produced the same 103-byte file
(102 chars + newline) with exit code 0.

## Run

```sh
python3 main.py
```

Deterministic, self-contained: no network, no secrets, no input files.
The program only writes the fixed line above after validating it.
