---
title: Embed it with an iframe
section: how-to
order: 6
description: Show a line set in Asanova on any page with one iframe and no script.
---

The demo site has a page made to be framed, `embed.html`. It draws the text in its address, so your own page needs no font files and no script.

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Asanova in an iframe</title>
  </head>
  <body>
    <iframe
      src="https://johnmorrisdotca.github.io/asanova/embed.html?text=KAMINARI%20%E3%82%AB%E3%83%9F%E3%83%8A%E3%83%AA&weight=700&size=64&color=%23ef3d21&background=%23f7f4e9"
      title="KAMINARI, set in Asanova"
      width="640"
      height="160"
      loading="lazy"
      style="border: 0"
    ></iframe>
  </body>
</html>
```

## What the address can say

| Parameter | What it sets |
|---|---|
| `text` | The words to show |
| `weight` | `400` for Regular or `700` for Bold |
| `size` | The size of the letters in pixels |
| `color` | The colour of the letters |
| `background` | The colour behind them |

Encode the values as in any address: a space is `%20` and `#` is `%23`.

Give the iframe a `title` that says what the words are, so that a screen reader can announce it, and a `width` and `height` that fit the line.
