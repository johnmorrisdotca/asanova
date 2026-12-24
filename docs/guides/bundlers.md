---
title: Bundlers
section: how-to
order: 4
description: Import the stylesheet with Vite, webpack or esbuild.
---

Install the package first.

```sh
npm install @johnmorrisdotca/asanova
```

The package is CSS and font files. It has no JavaScript and no dependencies. Importing it registers the two font faces; your own CSS decides where to use them.

## Vite

Vite needs no setting. Import the package in your script:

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

webpack needs `style-loader` and `css-loader` for the stylesheet, and an asset rule for the fonts.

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

## An ES module that draws on a canvas

A canvas does not wait for fonts. Load the weight you need before you measure or draw. This example was built with esbuild, with `.woff2` set to the `file` loader and the stylesheet it writes linked in the page.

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

## The facts, in JavaScript

`metadata.json` and `unicode.json` are part of the package. This runs in Node:

```js no-check
import metadata from "@johnmorrisdotca/asanova/metadata.json" with { type: "json" };
import unicode from "@johnmorrisdotca/asanova/unicode.json" with { type: "json" };

console.log(metadata.family, metadata.weights.join("/"), metadata.characters);
console.log(metadata.files[700].woff2.path);
console.log(unicode.all.split(",")[0]);
```
