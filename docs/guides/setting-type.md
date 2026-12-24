---
title: Setting type
section: how-to
order: 7
description: Weights, sizes, spacing, kerning, pairing with a kanji font and fallbacks.
---

Asanova is for short lines: titles, names, labels. For paragraphs, use a text typeface.

```html
<!doctype html>
<html lang="ja">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Setting type in Asanova</title>
<link rel="stylesheet" href="../index.css">
<style>
  .title {
    font-family: Asanova, "Noto Sans JP", "Hiragino Sans", "Yu Gothic", sans-serif;
    font-weight: 700;
    font-size: clamp(2rem, 6vw, 6rem);
    line-height: 1.2;
    letter-spacing: 0.02em;
    font-synthesis: none;
    font-kerning: normal;
  }

  .label {
    font-family: Asanova, "Noto Sans JP", "Hiragino Sans", "Yu Gothic", sans-serif;
    font-weight: 400;
    font-size: 1.25rem;
    line-height: 1.5;
    letter-spacing: 0.08em;
    font-synthesis: none;
  }
</style>
<h1 class="title">AVATAR 火星 カセイ</h1>
<p class="label">SPX-207 KAMINARI かみなり</p>
```

## Weights and sizes

Use `400` for labels and names and `700` for titles. There is no other weight and no italic. `font-synthesis: none` stops the browser from faking either. The fonts have no hinting, so look at small sizes on the screens you care about.

The cap height is 0.7 of the font size. The font's line box is 1.26 of the font size.

## Spacing and kerning

The fonts include 4,184 kerning pairs, for Latin letters, figures, punctuation and katakana. Browsers apply them by default. A little `letter-spacing` helps small labels; big titles need less.

Figures are not all the same width, so a column of changing numbers will move.

## A kanji font

Asanova has no kanji. Name a Japanese font after it, and the browser uses it for the characters Asanova lacks. `"Noto Sans JP"` works if the page loads it; `"Hiragino Sans"` comes with macOS and `"Yu Gothic"` with Windows.

Kana, `、` `。` and the Japanese brackets come from Asanova.

## Voiced and halfwidth kana

Voiced kana work both as one character and as a kana followed by a voicing mark. Halfwidth kana and fullwidth Latin letters show the same drawings, at the same widths, as the ordinary forms.
