---
title: How it is drawn and built
section: explanation
order: 3
description: Centre lines in code, stroked into outlines and written as TTF and WOFF2.
---

## Centre lines

Each drawing starts as a short SVG path in [sources/build.py](../../sources/build.py): the line down the middle of a stroke. The builder gives it a width, with flat ends and round joins, cuts some where they meet the cap line or baseline, and merges the overlaps. A line has the same width from end to end. Widths differ between groups of characters: in Regular, kana are as thick as the Roman letters, the crowded ones a little thinner so that their holes stay open, and some punctuation is lighter. Some characters are put together from others that are already drawn.

Bold is made from the same lines with heavier widths. A few letters have their own Bold line, so that their openings stay open.

The font has 1000 units to the em and a cap height of 700. Kerning, the joining of a kana with a voicing mark, and the placing of accents are added as OpenType features.

## Build it

You need Python 3.12, Node 24 and pnpm. On a Mac, the proofs also need FriBidi (`brew install fribidi`).

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
pnpm build
pnpm proofs
pnpm check
```

`pnpm build` writes the four files in `fonts/`. Never edit them by hand. `pnpm check` looks at names, coverage, metrics, shaping, crossing outlines, the gap in every kerning pair and the package contents. The [contributing guide](../../CONTRIBUTING.md) has the rules for changing a drawing.
