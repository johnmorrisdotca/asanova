---
title: Space Program X で使う
section: how-to
order: 10
description: 惑星、恒星、ロケット、ミッションのページ向けの、使いたいところだけに使うラベル。
---

[5 種類のラベルを手元で試せます](../../../examples/labels.html)。見出しや主な名前には Asanova を使い、小文字を含む説明、短いコード、画面のそのほかの部分には Microma JP を使います。どの例も、使いたい場合にだけ取り入れるものです。このフォントを入れても、どのサイトやパッケージの初期設定も変わりません。

以下の、ほかのパッケージ向けのコードは、それぞれのパッケージの設定を使っています。Asanova のテストでは、これらのコードを各パッケージで実行していません。

## 先にフォントを読み込む

ページの head で `index.css` を読み込むか、`400.css` か `700.css` だけを使います。ラベルの幅を測る、canvas に描く、地図のテクスチャーを作る前に、使う太さの読み込みを待ちます。要素はいつもどおり、それぞれのパッケージから読み込みます。

```js no-check
await document.fonts.load('400 32px "Asanova"', 'MARS カセイ');
await document.fonts.load('700 32px "Asanova"', 'KAMINARI カミナリ');
```

漢字には、システムの日本語フォントか Noto Sans JP を使います。Asanova の対象は欧文とかなです。欧文の小文字は大文字で表示します。

## Wakusei Planets

[赤道に沿って描くラベル](https://github.com/johnmorrisdotca/wakusei-planets/blob/main/docs/guides/name-on-the-body.md)には標準を使います。天体を選び、最初のテクスチャーを描く前にラベルのフォントを指定します。

```html
<wakusei-body body="mars" look="realistic" body-label="painted"
  body-label-font="Asanova" body-label-fallback-font="Noto Sans JP"></wakusei-body>
```

## Chikyu Earth

地球にも同じ[天体のラベル](https://github.com/johnmorrisdotca/chikyu-earth/blob/main/docs/guides/body-label.md)を使います。地図の地名や操作部分の書体は変えません。

```html
<chikyu-earth-realistic body-label="painted" body-label-font="Asanova"
  body-label-fallback-font="Noto Sans JP"></chikyu-earth-realistic>
```

## Hoshi Stars

ラベル用のプロパティを読み取る星図に、[ラベルのスタイル](https://github.com/johnmorrisdotca/hoshi-stars/blob/main/src/label-style.ts)を指定します。小さい符号の行は、元の等幅フォントのままにします。フォントの寸法が変わるので、ラベルの位置は計算し直します。

```css
.star-names {
  --hoshi-label-font: "Asanova", "Noto Sans JP", system-ui, sans-serif;
  --hoshi-label-weight: 400;
  --hoshi-label-case: upper;
}
```

## Uchusen Rockets

3D の船体の文字は輪郭データを三角形に分けたものです。CSS を変えても、まわりの HTML が変わるだけです。Node 24 で、ロケットのリポジトリにある[書き出しプログラム](https://github.com/johnmorrisdotca/uchusen-rockets/blob/4a199a3a1908e0ecd648f4ba72e12168a4ac89cb/scripts/make-glyphs.ts)を使います。次のコマンドは、作業フォルダーに候補のデータファイルを別々に書き出します。

```sh
node scripts/make-glyphs.ts --face ../asanova/fonts/Asanova-Regular.ttf ASANOVA > asanova-regular.ts
node scripts/make-glyphs.ts --face ../asanova/fonts/Asanova-Bold.ttf ASANOVA_BOLD > asanova-bold.ts
```

書体を 1 つ指定するモードでは、欧文、数字、記号が出力されます。かなには、このプログラムの補助関数 `kanaFace(path, cap)` に、同じ書体の大文字の高さを指定して使います。2 つを新しい書体のグリフマップにまとめ、共通の代替かなより優先します。漢字の代替フォントはそのままにします。新しい書体は `FACES` に任意の選択肢として登録し、疑似的に太くする量は 0 にします。2 つの受け台リングの間で SPX-207、ISV KAMINARI、カミナリを見比べます。輪郭データを再配布するときは `OFL.txt` を入れてください。

## Space Program X のウェブサイト

短いミッション名には太字を使います。見出しが表示されるまで、ページは追加のフォントを読み込みません。

```css
.mission-title {
  font: 700 clamp(2rem, 6vw, 6rem)/1.14 "Asanova", "Noto Sans JP", sans-serif;
  font-synthesis: none;
}
.mission-registry {
  font: 400 1rem/1.5 "Microma JP", system-ui, sans-serif;
}
```
