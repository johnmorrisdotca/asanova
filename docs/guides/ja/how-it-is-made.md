---
title: 描き方とビルド
section: explanation
order: 3
description: コードで書いた中心線に太さを付けて、TTF と WOFF2 を書き出します。
---

## 中心線

形は、[sources/build.py](../../../sources/build.py) にある短い SVG パスから始まります。このパスは線の真ん中を表します。ビルドプログラムが太さを付けます。線の端は平らで、角は丸くつなぎます。一部の線は大文字の上端やベースラインで切りそろえ、重なりをまとめます。1 本の線は、端から端まで同じ太さです。線の込み入ったかなや約物がまわりと同じ濃さに見えるように、文字の種類によって太さを変えています。ほかの文字の形を組み合わせて作る文字もあります。

太字は、同じ中心線を太くして作ります。いくつかの文字は、すき間がつぶれないように、太字用の中心線を持っています。

1 em は 1000 ユニットで、大文字の高さは 700 です。カーニング、かなと濁点の組み合わせ、アクセントの位置は、OpenType の機能として追加しています。

## ビルドする

Python 3.12、Node 24、pnpm が必要です。Mac で確認用の見本を作るには FriBidi も必要です（`brew install fribidi`）。

```sh
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
pnpm build
pnpm proofs
pnpm check
```

`pnpm build` は、`fonts/` の 4 つのファイルを書き出します。このファイルは手で編集しないでください。`pnpm check` は、書体名、収録文字、メトリクス、シェーピング、輪郭の交差、すべてのカーニングペアのすき間、パッケージの中身を確認します。字形を変えるときの決まりは[開発ガイド](../../../CONTRIBUTING.md)にあります。
