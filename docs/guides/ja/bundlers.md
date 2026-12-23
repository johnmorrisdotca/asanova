---
title: バンドラー
section: how-to
order: 4
description: Vite、webpack、esbuild で CSS を読み込みます。
---

先にパッケージをインストールします。

```sh
npm install @johnmorrisdotca/asanova
```

パッケージの中身は CSS とフォントファイルです。JavaScript はなく、ほかのパッケージにも依存しません。読み込むと、2 つの太さのフォントが登録されます。どこに使うかは、自分の CSS で指定します。

## Vite

Vite では設定は要りません。スクリプトでパッケージを読み込みます。

```js no-check
import "@johnmorrisdotca/asanova";
import "./style.css";
```

```css
h1,
p {
  font-family: Asanova, sans-serif;
  font-synthesis: none;
}

h1 {
  font-weight: 700;
}
```

## webpack

webpack では、CSS 用の `style-loader` と `css-loader`、フォント用のアセットルールが必要です。

```js no-check
import { fileURLToPath } from "node:url";

const here = (path) => fileURLToPath(new URL(path, import.meta.url));

export default {
  mode: "production",
  entry: here("./src/index.js"),
  output: { path: here("./dist"), filename: "main.js", publicPath: "dist/" },
  module: {
    rules: [
      { test: /\.css$/, use: ["style-loader", "css-loader"] },
      { test: /\.woff2$/, type: "asset/resource" },
    ],
  },
};
```

```js no-check
import "@johnmorrisdotca/asanova";

document.body.innerHTML = `
  <h1 style="font: 700 3rem Asanova, sans-serif">ASANOVA アサノヴァ</h1>
  <p style="font: 400 1.5rem Asanova, sans-serif">KAMINARI かみなり SPX-207</p>
`;
```

## canvas に描く ES モジュール

canvas はフォントの読み込みを待ちません。文字の幅を測ったり描いたりする前に、使う太さを読み込みます。この例は esbuild でまとめています。`.woff2` には `file` ローダーを指定し、書き出された CSS をページからリンクしています。

```js no-check
import "@johnmorrisdotca/asanova";

// Wait for the font before measuring text or drawing on a canvas.
await document.fonts.load('400 32px "Asanova"', "MARS カセイ");
await document.fonts.load('700 32px "Asanova"', "KAMINARI カミナリ");

const canvas = document.querySelector("canvas");
const context = canvas.getContext("2d");
context.font = '700 48px "Asanova"';
context.fillText("KAMINARI カミナリ", 0, 56);
context.font = '400 32px "Asanova"';
context.fillText("MARS カセイ", 0, 104);
```

## JavaScript で情報を読む

`metadata.json` と `unicode.json` もパッケージに入っています。次の例は Node で動きます。

```js no-check
import metadata from "@johnmorrisdotca/asanova/metadata.json" with { type: "json" };
import unicode from "@johnmorrisdotca/asanova/unicode.json" with { type: "json" };

console.log(metadata.family, metadata.weights.join("/"), metadata.characters);
console.log(metadata.files[700].woff2.path);
console.log(unicode.all.split(",")[0]);
```
