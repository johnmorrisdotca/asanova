---
title: HTML と CDN
section: how-to
order: 3
description: jsDelivr の link タグで Asanova を読み込むか、自分のサーバーに置きます。
---

## jsDelivr の link タグ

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

`@1` を指定すると、1.x の新しいバージョンが自動で使われます。バージョンを固定するには `@1.1.0` と書きます。

## 自分のサーバーから配る

`fonts/` フォルダー、`index.css`、`OFL.txt` を同じ場所に置きます。CSS は、隣の `fonts/` にあるフォントを読み込みます。`preload` の行はなくてもかまいません。指定すると、ページの上のほうにある見出し用の太字を早めに読み込みます。

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Asanova from your own server</title>
    <link rel="preload" href="./fonts/Asanova-Bold.woff2" as="font" type="font/woff2" crossorigin>
    <link rel="stylesheet" href="./index.css">
  </head>
  <body>
    <h1 style="font: 700 3rem Asanova, sans-serif">ASANOVA アサノヴァ</h1>
    <p style="font: 400 1.5rem Asanova, sans-serif">KAMINARI かみなり SPX-207</p>
  </body>
</html>
```

ブラウザーは、ページで使う太さだけをダウンロードします。CSS に `font-display: swap` を指定しているので、Asanova が届くまでは代わりのフォントで表示します。

ページと別のオリジン（別のドメインなど）にフォントを置く場合、そのサーバーは `Access-Control-Allow-Origin` ヘッダーを返す必要があります。
