---
title: はじめに
section: tutorial
order: 1
description: 数分で、標準と太字の Asanova をウェブページに表示します。
---

Asanova（アサノヴァ）は、見出し、名前、ラベル向けの書体です。標準（400）と太字（700）があります。欧文（大文字のみ）、ひらがな、カタカナ、数字、記号が入っています。漢字は入っていません。オープンソースで、商用でも無料で使えます（[ライセンス](licence.md)）。

## 見出しのあるページ

次の内容を `asanova.html` という名前で保存して、開いてください。`link` タグが、jsDelivr という CDN から両方の太さを読み込みます。インストールは不要です。

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Asanova from a CDN</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@johnmorrisdotca/asanova@1/index.css">
  </head>
  <body>
    <h1 style="font: 700 3rem Asanova, sans-serif">ASANOVA アサノヴァ</h1>
    <p style="font: 400 1.5rem Asanova, sans-serif">KAMINARI かみなり SPX-207</p>
  </body>
</html>
```

欧文の小文字は大文字の形で表示するので、`KAMINARI` と `kaminari` は同じ見た目になります。

## 次に読むもの

- [デモ](https://johnmorrisdotca.github.io/asanova/)で、好きな言葉を試せます。
- [フォントをダウンロード](downloads.md)して、[パソコンで使えます](desktop.md)。
- [自分のサーバーや CDN](html-and-cdn.md)、[バンドラー](bundlers.md)、[フレームワーク](frameworks.md)から使えます。
- 文字の間隔、大きさ、代わりのフォントは[文字の組み方](setting-type.md)をご覧ください。
- [Asanova ができるまで](design-story.md)もご覧ください。
