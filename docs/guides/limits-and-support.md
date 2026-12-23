---
title: Limits and support
section: troubleshooting
order: 1
description: What Asanova does not do, common problems and where to ask.
---

## Limits

- **No kanji.** Name a Japanese font after Asanova.
- **Single case.** Lowercase Latin shows as capitals. The text itself stays as typed.
- **Two weights**, Regular and Bold. No italic and no variable font.
- **Horizontal text only.** The font is not made for vertical writing.
- **Display use.** It is made for short lines, not for paragraphs, and it has no hinting.
- **Proportional widths.** Figures differ in width, and halfwidth kana are as wide as ordinary kana.

## It shows another font

- Check that the stylesheet address opens, and that the `fonts/` folder is beside `index.css`.
- Write the family as `Asanova`.
- Fonts from another address need the `Access-Control-Allow-Origin` header.
- A canvas needs the font [loaded first](bundlers.md).

## One character looks different

It may not be in Asanova, so another font drew it. See [the characters covered](characters.md).

## Bold looks smeared

The Bold file is not loaded and the program is faking it. Install both files, or use `index.css` or `700.css`.

## Ask or report

Open an [issue on GitHub](https://github.com/johnmorrisdotca/asanova/issues). Say the character, the weight, the program or browser, and add a picture. For security reports see [SECURITY.md](../../SECURITY.md).
