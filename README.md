<p align="center"><a href="demo.html"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/johnmorrisdotca/asanova/v1.0.0/docs/images/thumbnail-dark.png"><img src="https://raw.githubusercontent.com/johnmorrisdotca/asanova/v1.0.0/docs/images/thumbnail.png" alt="Asanova in Latin letters and kana" width="1200"></picture></a></p>

<h1 align="center">Asanova <sub>アサノヴァ</sub></h1>

<p align="center"><strong>A single-case companion to Microma JP for spacecraft lettering, planetary names and titles.</strong><br>
Microma JP の姉妹書体で、欧文は大文字のみです。宇宙船の文字や惑星の名前、見出しに向いています。</p>

<p align="center">A typeface for <strong>Space Program X (SPX)</strong> · <a href="https://github.com/johnmorrisdotca/wakusei-planets">Wakusei Planets</a> · <a href="https://github.com/johnmorrisdotca/hoshi-stars">Hoshi Stars</a> · <a href="https://github.com/johnmorrisdotca/chikyu-earth">Chikyu Earth</a> · <a href="https://github.com/johnmorrisdotca/uchusen-rockets">Uchusen Rockets</a></p>

<p align="center">
  <a href="https://github.com/johnmorrisdotca/asanova/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/johnmorrisdotca/asanova/actions/workflows/ci.yml/badge.svg?branch=main"></a>
  <a href="./OFL.txt"><img alt="SIL Open Font License 1.1" src="https://img.shields.io/badge/licence-OFL_1.1-2f5d4a"></a>
  <img alt="TTF and WOFF2" src="https://img.shields.io/badge/fonts-TTF_%2B_WOFF2-3178c6">
</p>

<p align="center"><a href="demo.html"><strong>Type tester →</strong></a> · <a href="builder.html"><strong>Builder →</strong></a> · <a href="./specimens/Asanova-Regular-Card.png">Regular</a> · <a href="./specimens/Asanova-Bold-Card.png">Bold</a> · <a href="./docs/space.md">Space examples</a> · <a href="./CHANGELOG.md">Changes</a></p>

Download the ZIP from the [latest release](https://github.com/johnmorrisdotca/asanova/releases/latest), open `demo.html` and type in English or Japanese. Both weights respond together. The [label examples](examples/labels.html) show the same family at five sizes. Everything runs locally.

[最新リリース](https://github.com/johnmorrisdotca/asanova/releases/latest)の ZIP を展開して `demo.html` を開くと、英語や日本語を入力して試せます。入力した文字は、標準と太字の両方に反映されます。[ラベルの表示例](examples/labels.html)では、同じ書体を 5 種類の大きさで確認できます。すべて手元で動くので、ネット接続は要りません。

<p align="center"><img src="https://raw.githubusercontent.com/johnmorrisdotca/asanova/v1.0.0/specimens/Asanova-Weights.png" width="900" alt="Asanova in both weights on three SPX ship names"></p>

## Who it is for / こんな方に

- **Designers** can compare the open A and the bends of ヨ in [Regular 400](specimens/Asanova-Regular-Card.png) and [Bold 700](specimens/Asanova-Bold-Card.png).
- **Developers** can use either weight with a single CSS import. The package has no runtime dependencies.
- **Type designers** can edit the centre lines and reproduce the desktop fonts, web fonts and proofs.

- **デザイナーの方**は、横棒のない A やヨの曲がり方を[標準 400](specimens/Asanova-Regular-Card.png) と[太字 700](specimens/Asanova-Bold-Card.png) で見比べられます。
- **開発者の方**は、CSS を 1 行読み込むだけで、どちらの太さも使えます。実行時に必要なほかのパッケージはありません。
- **書体デザイナーの方**は、文字の中心線を編集して、デスクトップ用フォント、Web フォント、見本を作り直せます。

## Install / インストール

**Desktop.** Install [Regular](fonts/Asanova-Regular.ttf) and [Bold](fonts/Asanova-Bold.ttf) together and select **Asanova**.

**パソコンで使う場合**は、[標準](fonts/Asanova-Regular.ttf)と[太字](fonts/Asanova-Bold.ttf)を両方インストールし、アプリのフォント一覧で **Asanova** を選びます。

**Web page.** Copy `fonts/`, `index.css` and `OFL.txt` together.

**ウェブページで使う場合**は、`fonts/`、`index.css`、`OFL.txt` を同じ場所に置きます。

```html
<link rel="stylesheet" href="./index.css">
<h1 style="font: 700 3rem Asanova, sans-serif">ASANOVA　アサノヴァ</h1>
```

**npm.** Install the package and choose one import.

**npm で使う場合**は、パッケージを入れて、次のどれか一つを読み込みます。

```sh
npm install @johnmorrisdotca/asanova
```

```js
import "@johnmorrisdotca/asanova";
// Or use only "@johnmorrisdotca/asanova/400.css" or "@johnmorrisdotca/asanova/700.css".
```

The package also has `metadata.json`, `unicode.json`, the four font files and type declarations for the stylesheets. Set `font-synthesis: none` to prevent false italics and weights.

パッケージには `metadata.json`、`unicode.json`、四つのフォントファイル、CSS 用の型定義も入っています。`font-synthesis: none` を指定すると、ブラウザーが斜体や太字を自動で作るのを防げます。

## Builder / 文字組みツール

Open `builder.html`, type your own words and set them. Choose the weight and size, and adjust letter spacing, word spacing, line spacing, kerning, alignment and colours. Save the result as SVG or PNG, and copy the CSS or HTML. You can download the font files here too. The letters in the SVG are outlines, so they look the same without the font installed. The settings stay in the page URL. Everything runs locally.

`builder.html` を開くと、好きな言葉を入力して組めます。太さと大きさを選び、文字の間隔、単語の間隔、行の間隔、カーニング、行揃え、色を調整できます。できあがりは SVG か PNG で保存でき、CSS や HTML もコピーできます。フォントファイルもここからダウンロードできます。SVG の文字は輪郭データなので、フォントが入っていなくても同じ形で表示されます。設定はページの URL に残ります。すべて手元で動きます。

## Coverage / 収録文字

Each weight has 541 glyphs, 881 Unicode code points and 4,184 kerning pairs. The [coverage list](sources/coverage.txt) records each character once, in Unicode order. The [specimens](specimens) show both weights.

どちらの太さも、グリフ数は 541、収録文字数は 881、カーニングペアは 4,184 組です。[収録文字の一覧](sources/coverage.txt)には、すべての文字が Unicode 順に 1 回ずつ載っています。見た目は[見本](specimens)で確認できます。

- Latin letters use a single case. Lowercase input displays as capitals. Extended Latin letters, long vowels for romanized Japanese, combining marks, punctuation, currency signs and selected mathematical symbols are included.
- Every character in the Unicode Hiragana and Katakana blocks is included, with small and voiced forms, iteration marks and historic digraphs. Katakana Phonetic Extensions and Japanese punctuation are included too.
- Fullwidth ASCII and halfwidth kana use the same proportional drawings as the ordinary forms.
- There are no kanji. Name a Japanese font after Asanova in your CSS. The fonts are made for horizontal text.

- 欧文は大文字のみです。小文字を入力しても、大文字の形で表示します。アクセント付きの文字（ローマ字の長音に使う Ō なども含む）、結合文字、約物、通貨記号、一部の数学記号も入っています。
- Unicode の「ひらがな」「カタカナ」ブロックの文字は、すべて入っています。小書き文字、濁点・半濁点付きの文字、「ゝ」などの繰り返し記号、「ゟ」「ヿ」といった古い合字も含まれます。アイヌ語用の小書きカタカナと、日本語の句読点やかっこにも対応しています。
- 全角の英数字・記号と半角カタカナは、通常の文字と同じ形と幅で表示します。
- 漢字は入っていません。CSS では、Asanova の後ろに日本語フォントを指定してください。横書き用の書体です。

## Edit and build / 編集とビルド

The original centre lines are in [sources/build.py](sources/build.py). The build turns them into outlines and writes each weight as TTF and WOFF2. No other font or artwork is used. [Contributing](CONTRIBUTING.md) has the commands and the rules for changing a drawing.

文字の中心線はすべて独自に描いたもので、[sources/build.py](sources/build.py) にあります。ビルドすると、輪郭に変換して TTF と WOFF2 を書き出します。ほかのフォントや図版は使っていません。手順と、字形を変えるときの決まりは[開発ガイド](CONTRIBUTING.md)にあります。

The checks cover the four font files, family names, coverage, metrics, shaping and the package contents. They also look for crossing outlines and measure the gap in every kerning pair.

チェックでは、4 つのフォントファイル、書体名、収録文字、メトリクス、シェーピング（文字の組み合わせ処理）、パッケージの中身を調べます。輪郭が交差していないかを確かめ、すべてのカーニングペアの間隔も測ります。

## Licence / ライセンス

Copyright 2026 The Asanova Project Authors. The fonts and their source are under the SIL Open Font License 1.1. Include [OFL.txt](OFL.txt) when you share the fonts. No reserved font names are declared.

フォントとソースのライセンスは SIL Open Font License 1.1 です。フォントを配るときは [OFL.txt](OFL.txt) を一緒に入れてください。予約フォント名はありません。

## The name / 名前

Asanova joins Japanese *asa* (朝, morning) with *nova*.

日本語の「朝（あさ）」と、新星を意味する nova を組み合わせた名前です。日本語では「アサノヴァ」と書きます。

## The family / 仲間のパッケージ

[Microma JP](https://github.com/johnmorrisdotca/michroma-jp) is the sister font, with capitals, lowercase letters and kana. Use Microma JP for mixed-case labels and Asanova for short titles. See the [Space Program X examples](docs/space.md) for choosing, loading and fallback.

[Microma JP](https://github.com/johnmorrisdotca/michroma-jp) は、大文字・小文字・かながそろった姉妹書体です。小文字も使うラベルには Microma JP、短い見出しには Asanova が向いています。選び方と読み込み方は[Space Program X での使用例](docs/space.md)にあります。
