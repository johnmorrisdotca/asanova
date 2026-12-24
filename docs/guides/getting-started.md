---
title: Getting started
section: tutorial
order: 1
description: Put Asanova on a web page in a few minutes, in both weights.
---

Asanova is a display typeface for titles, names and labels, in Regular 400 and Bold 700. It draws Latin letters in a single case, hiragana, katakana, figures and symbols. It has no kanji. It is open source and free for commercial work ([licence](licence.md)).

## A page with a title

Save this as `asanova.html` and open it. The `link` tag loads both weights from the jsDelivr CDN. Nothing is installed.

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

Lowercase letters appear as capitals, so `KAMINARI` and `kaminari` look the same.

## Where to go next

- Try your own words in the [demo](https://johnmorrisdotca.github.io/asanova/).
- [Download the fonts](downloads.md) to use them [on your computer](desktop.md).
- Use them from [your own server or a CDN](html-and-cdn.md), a [bundler](bundlers.md) or a [framework](frameworks.md).
- Read [setting type](setting-type.md) for spacing, sizes and fallback fonts.
- Read [the story of Asanova](design-story.md).
