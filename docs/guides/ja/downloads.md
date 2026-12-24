---
title: ダウンロード
section: how-to
order: 1
description: ZIP、4 つのフォントファイル、文字一覧の PDF、npm パッケージ、CDN のアドレス。
---

すべて無料です。現在のバージョンは 1.1.0 です。[最新リリースのページ](https://github.com/johnmorrisdotca/asanova/releases/latest)に、すべてのファイルがあります。

## ZIP

[Asanova-1.1.0.zip](https://github.com/johnmorrisdotca/asanova/releases/download/v1.1.0/Asanova-1.1.0.zip) には、両方の太さの TTF と WOFF2、CSS、ライセンス、そしてオフラインで使える 2 つのページが入っています。`demo.html` では好きな言葉を試せます。`builder.html` では文字を組んで、SVG、PNG、PDF で保存できます。

## 4 つのフォントファイル

| ファイル | 使う場面 |
|---|---|
| [Asanova-Regular.ttf](https://github.com/johnmorrisdotca/asanova/releases/latest/download/Asanova-Regular.ttf) | パソコン用の標準 |
| [Asanova-Bold.ttf](https://github.com/johnmorrisdotca/asanova/releases/latest/download/Asanova-Bold.ttf) | パソコン用の太字 |
| [Asanova-Regular.woff2](https://github.com/johnmorrisdotca/asanova/releases/latest/download/Asanova-Regular.woff2) | ウェブサイト用の標準 |
| [Asanova-Bold.woff2](https://github.com/johnmorrisdotca/asanova/releases/latest/download/Asanova-Bold.woff2) | ウェブサイト用の太字 |

フォントを配るときは、[OFL.txt](https://github.com/johnmorrisdotca/asanova/releases/latest/download/OFL.txt) を一緒に入れてください。

## 文字の一覧

[Asanova-1.1.0-characters.pdf](https://github.com/johnmorrisdotca/asanova/releases/download/v1.1.0/Asanova-1.1.0-characters.pdf) で、文字の形を確認できます。

## npm

パッケージ名は [@johnmorrisdotca/asanova](https://www.npmjs.com/package/@johnmorrisdotca/asanova) です。

```sh
npm install @johnmorrisdotca/asanova
```

## CDN

jsDelivr は、npm のパッケージをそのまま配信します。次の CSS のアドレスで、両方の太さを読み込めます。

`https://cdn.jsdelivr.net/npm/@johnmorrisdotca/asanova@1/index.css`

片方の太さだけでよいときは、`index.css` の代わりに `400.css` か `700.css` を指定します。[HTML と CDN](html-and-cdn.md) をご覧ください。
