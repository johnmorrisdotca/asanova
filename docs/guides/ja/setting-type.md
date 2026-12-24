---
title: 文字の組み方
section: how-to
order: 7
description: 太さ、大きさ、間隔、カーニング、漢字フォントとの組み合わせ、代わりのフォント。
---

Asanova は、見出し、名前、ラベルのような短い行に向いています。長い文章には、本文用の書体を使ってください。

```html
<!doctype html>
<html lang="ja">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Setting type in Asanova</title>
<link rel="stylesheet" href="../index.css">
<style>
  .title {
    font-family: Asanova, "Noto Sans JP", "Hiragino Sans", "Yu Gothic", sans-serif;
    font-weight: 700;
    font-size: clamp(2rem, 6vw, 6rem);
    line-height: 1.2;
    letter-spacing: 0.02em;
    font-synthesis: none;
    font-kerning: normal;
  }

  .label {
    font-family: Asanova, "Noto Sans JP", "Hiragino Sans", "Yu Gothic", sans-serif;
    font-weight: 400;
    font-size: 1.25rem;
    line-height: 1.5;
    letter-spacing: 0.08em;
    font-synthesis: none;
  }
</style>
<h1 class="title">AVATAR 火星 カセイ</h1>
<p class="label">SPX-207 KAMINARI かみなり</p>
```

## 太さと大きさ

ラベルや名前には `400`、見出しには `700` を使います。ほかの太さと斜体はありません。`font-synthesis: none` を指定すると、ブラウザーが太字や斜体を自動で作るのを防げます。ヒンティング（小さい文字を画面で整える情報）は入っていないので、小さく使うときは実際の画面で確認してください。

大文字の高さは、文字サイズの 0.7 倍です。フォントの行ボックスの高さは、文字サイズの 1.26 倍です。

## 間隔とカーニング

欧文、数字、記号、カタカナ用のカーニングが 4,184 組入っています。ブラウザーは標準でこれを適用します。小さいラベルは `letter-spacing` を少し広げると読みやすくなります。大きい見出しでは控えめにします。

数字の幅はそろっていないので、変化する数字を並べると位置が動きます。

## 漢字のフォント

Asanova に漢字はありません。後ろに日本語フォントを指定すると、Asanova にない文字はそのフォントで表示されます。`"Noto Sans JP"` はページで読み込めば使えます。`"Hiragino Sans"` は macOS、`"Yu Gothic"` は Windows に入っています。

かな、`、` `。`、日本語のかっこは Asanova の形で表示します。

## 濁点と半角カナ

濁音のかなは、1 文字でも、かなと濁点の 2 文字でも正しく表示します。半角カタカナと全角の欧文は、通常の文字と同じ形と幅で表示します。
