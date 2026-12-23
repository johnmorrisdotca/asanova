---
title: In Space Program X
section: how-to
order: 10
description: Opt-in labels for planets, stars, rockets and mission pages.
---

[Try the five labels locally](../../examples/labels.html). Use Asanova for the title or primary name and keep Microma JP for mixed-case captions, short codes and the rest of the interface. These examples are opt-in. No site or package changes its defaults when this font is installed.

The snippets for other packages below use those packages' own settings. Asanova's test does not run them against those packages.

## Load the type first

Link `index.css` in the page head or use `400.css` or `700.css` alone. Wait for the actual weight before measuring a label, drawing to canvas or building a map texture. Load the element from its own package as usual.

```js no-check
await document.fonts.load('400 32px "Asanova"', 'MARS カセイ');
await document.fonts.load('700 32px "Asanova"', 'KAMINARI カミナリ');
```

Use a Japanese system face or Noto Sans JP for kanji. Asanova covers Latin and kana. It renders lowercase Latin as capitals.

## Wakusei Planets

Use Regular for the [painted equatorial label](https://github.com/johnmorrisdotca/wakusei-planets/blob/main/docs/guides/name-on-the-body.md). Choose the body, then set the label font before the first texture is drawn.

```html
<wakusei-body body="mars" look="realistic" body-label="painted"
  body-label-font="Asanova" body-label-fallback-font="Noto Sans JP"></wakusei-body>
```

## Chikyu Earth

Use the same [body label](https://github.com/johnmorrisdotca/chikyu-earth/blob/main/docs/guides/body-label.md) on the Earth. Keep map names and controls in their existing typeface.

```html
<chikyu-earth-realistic body-label="painted" body-label-font="Asanova"
  body-label-fallback-font="Noto Sans JP"></chikyu-earth-realistic>
```

## Hoshi Stars

Set the [label style](https://github.com/johnmorrisdotca/hoshi-stars/blob/main/src/label-style.ts) on the chart that reads the label properties. Keep the smaller designation line in its original monospace face. Recompute label placement after changing font metrics.

```css
.star-names {
  --hoshi-label-font: "Asanova", "Noto Sans JP", system-ui, sans-serif;
  --hoshi-label-weight: 400;
  --hoshi-label-case: upper;
}
```

## Uchusen Rockets

The 3D hull uses triangulated outlines. CSS alone only changes the surrounding HTML. Use the [face exporter](https://github.com/johnmorrisdotca/uchusen-rockets/blob/4a199a3a1908e0ecd648f4ba72e12168a4ac89cb/scripts/make-glyphs.ts) from the rocket repository with Node 24. These commands write separate candidate data files in that working directory.

```sh
node scripts/make-glyphs.ts --face ../asanova/fonts/Asanova-Regular.ttf ASANOVA > asanova-regular.ts
node scripts/make-glyphs.ts --face ../asanova/fonts/Asanova-Bold.ttf ASANOVA_BOLD > asanova-bold.ts
```

The exporter's single-face mode emits Latin, figures and signs. For kana use its `kanaFace(path, cap)` helper with the same face's cap height. Combine the two sets in the new face's glyph map before the shared kana fallback. Retain the existing kanji fallback. Register the new faces in `FACES` as optional choices and set synthetic weight gain to zero. Compare SPX-207, ISV KAMINARI and カミナリ between the two cradle rings. Include `OFL.txt` with redistributed outlines.

## Space Program X website

Use Bold for the short mission name. The default page needs no extra font download until the title is shown.

```css
.mission-title {
  font: 700 clamp(2rem, 6vw, 6rem)/1.14 "Asanova", "Noto Sans JP", sans-serif;
  font-synthesis: none;
}
.mission-registry {
  font: 400 1rem/1.5 "Microma JP", system-ui, sans-serif;
}
```
