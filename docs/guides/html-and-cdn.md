---
title: HTML and a CDN
section: how-to
order: 3
description: Load Asanova with a link tag from jsDelivr, or serve the files yourself.
---

## A link tag from jsDelivr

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

`@1` follows every 1.x release. Write `@1.0.0` to stay on one version.

## From your own server

Copy the `fonts/` folder, `index.css` and `OFL.txt` to the same place. The stylesheet finds the fonts in `fonts/` beside it. The `preload` line is optional: it starts the Bold download early for a title near the top of the page.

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

A browser downloads a weight only when the page uses it. The stylesheet sets `font-display: swap`, so your fallback font shows until Asanova arrives.

If the fonts are on a different address from the page, that server must send the `Access-Control-Allow-Origin` header.
