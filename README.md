<p align="center"><a href="demo.html"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/thumbnail-dark.png"><img src="docs/images/thumbnail.png" alt="Asanova in Latin letters and kana" width="1200"></picture></a></p>

<h1 align="center">Asanova <sub>アサノヴァ</sub></h1>

<p align="center"><strong>A single-case companion to Microma JP for spacecraft lettering, planetary names and titles.</strong><br>
宇宙船や惑星の名前、見出しに使える欧文・かな書体です。欧文の小文字も大文字の字形で表示します。</p>

<p align="center">A typeface for <strong>Space Program X (SPX)</strong> · <a href="https://github.com/johnmorrisdotca/wakusei-planets">Wakusei Planets</a> · <a href="https://github.com/johnmorrisdotca/hoshi-stars">Hoshi Stars</a> · <a href="https://github.com/johnmorrisdotca/chikyu-earth">Chikyu Earth</a> · <a href="https://github.com/johnmorrisdotca/uchusen-rockets">Uchusen Rockets</a></p>

<p align="center">

  <a href="./OFL.txt"><img alt="SIL Open Font License 1.1" src="https://img.shields.io/badge/licence-OFL_1.1-2f5d4a"></a>
  <img alt="TTF and WOFF2" src="https://img.shields.io/badge/fonts-TTF_%2B_WOFF2-3178c6">
</p>

<p align="center"><a href="demo.html"><strong>Type tester →</strong></a> · <a href="./specimens/Asanova-Regular-Card.png">Regular</a> · <a href="./specimens/Asanova-Bold-Card.png">Bold</a> · <a href="./docs/space.md">Space examples</a> · <a href="./CHANGELOG.md">Changes</a></p>

Open [demo.html](demo.html) locally and type in English or Japanese. Both weights respond together. The [label examples](examples/labels.html) show the same family at five different sizes.

`demo.html` をブラウザーで開き、文字を入力してください。標準と太字を並べて確認できます。

<p align="center"><img src="specimens/Asanova-Weights.png" width="900" alt="Asanova in both weights on three SPX ship names"></p>

## Who it is for

- **Designers** can compare the open A and the bends of ヨ in [Regular 400](specimens/Asanova-Regular-Card.png) and [Bold 700](specimens/Asanova-Bold-Card.png).
- **Developers** can use either weight with a single CSS import. The package has no runtime dependencies.
- **Type designers** can edit the centre lines and reproduce the desktop fonts, web fonts and proofs.

## Install

Install [Regular](fonts/Asanova-Regular.ttf) and [Bold](fonts/Asanova-Bold.ttf) together and select **Asanova**. For a static site, copy `fonts/`, `index.css` and `OFL.txt` together.

```html
<link rel="stylesheet" href="./index.css">
<h1 style="font: 700 3rem Asanova, sans-serif">ASANOVA　アサノヴァ</h1>
```

For a bundler, install the packed archive locally and choose one import.

```sh
npm install ./johnmorrisdotca-asanova-1.0.0.tgz
```

```js
import "@johnmorrisdotca/asanova";
// Or use only "@johnmorrisdotca/asanova/400.css" or "@johnmorrisdotca/asanova/700.css".
```

The package exposes `metadata.json`, `unicode.json`, four individual font files and stylesheet declarations for TypeScript. Use `font-synthesis: none` to prevent synthetic styles. Keep a system font for kanji.

## Coverage

Each weight has 541 glyphs, 881 Unicode code points and 4,184 kerning pairs. The [coverage list](sources/coverage.txt) records each mapped character once, in Unicode order. See the [specimens](specimens) for proofs of both cuts.

- Latin letters use a single case. Lowercase input displays as capitals. The design includes extended Latin letters, romanized long vowels, combining marks, punctuation, currency signs and selected mathematical symbols.
- All assigned characters in the Unicode Hiragana and Katakana blocks are included, with small and voiced forms, iteration marks and historic digraphs. The family also includes Katakana Phonetic Extensions and Japanese punctuation.
- Fullwidth ASCII and halfwidth kana input use the corresponding proportional drawings.
- Use a Japanese fallback for kanji. These fonts are designed for horizontal composition.

## Edit and build

The original SVG centerlines in [sources/build.py](sources/build.py) use a 1,000-unit em with positive y downward and a baseline at 700. Weight-specific paths, stroke adjustments and sidebearings are editable in the source. The build expands strokes, unites contours, converts curves to quadratic outlines, and writes each style as TTF and WOFF2. No base font or external artwork is required.

With Python 3.12 in a virtual environment, run the following in the project directory.

```sh
python -m pip install -r requirements.txt
python sources/build.py
python sources/check.py
python sources/geometry.py
python sources/specimen.py
python sources/cards.py
python sources/metadata.py
```

The checks cover the four binaries, style linking, coverage, normalized text, measurements and representative shaped strings. The geometry check samples each curve, looks for self-intersections and crossing contours, and checks spacing for every listed kerning pair. The specimen script renders the comparison, fleet panels and character sheets.

## Licence

Copyright 2026 The Asanova Project Authors

This font software and its source are available under the SIL Open Font License 1.1. See [OFL.txt](OFL.txt). No reserved font names are declared.

## The name

Asanova joins Japanese *asa* (朝, morning) with *nova*. Its Japanese spelling is アサノヴァ.

## The family

[Microma JP](https://github.com/johnmorrisdotca/michroma-jp) pairs wide Latin capitals and lowercase letters with kana. Use Microma JP for mixed-case labels and Asanova for short titles. Both cover the same core Latin and Japanese characters. See [Space Program X examples](docs/space.md) for font selection, loading and fallback.
