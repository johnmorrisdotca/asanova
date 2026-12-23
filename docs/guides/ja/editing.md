---
title: 文字を編集する
section: how-to
order: 9
description: Asanova を Moji Editor で開き、中心線を動かして、ビルド用のコードに反映します。
---

[Moji Editor](https://github.com/johnmorrisdotca/moji-editor) は、自分のパソコンで動く、小さなオープンソースのグリフエディターです。フォントを選ぶと文字が一覧で表示されます。文字をクリックして、大きな方眼の上で線や曲線をドラッグします。標準と太字を表示し、ほかの文字を薄く重ねて見比べ、形を名前付きのバージョンとして保存できます。

このエディターはまだ開発の初期段階です。コードはまだ main ブランチになく、`feat/first-editor` ブランチにあります。

## Asanova の準備

Asanova には、中心線をエディターに渡す小さなプログラム `moji-editor/export.py` が入っています。実行には Python 3.12 が必要です。ビルドに必要なパッケージは、クローンしたフォルダー内の `.venv` に入れます。

```sh
git clone https://github.com/johnmorrisdotca/asanova.git
cd asanova
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

## エディターを起動する

Node 24 以上と pnpm が必要です。

```sh
git clone --branch feat/first-editor https://github.com/johnmorrisdotca/moji-editor.git
cd moji-editor
pnpm install
pnpm start
```

次に `http://localhost:9375` を開きます。

## Asanova を読み込む

1. エディターで **Add font…**（フォントを追加）を押します。
2. **One folder**（フォルダー 1 つ）の欄にクローンしたフォルダーを入力し、**Check**（確認）、**Add this font**（このフォントを追加）の順に押します。

この方法で追加すると、文字は輪郭（アウトライン）、つまり形のふちとして開きます。中心線を編集するには、エディターに Asanova のプログラムの実行を許可します。エディターのフォント一覧を開き、Asanova の項目に `"runAdapter": true` を追加して、エディターを起動し直します。一覧は、エディターのフォルダーに `fonts.local.json` があればそのファイル、なければ `~/.config/moji-editor/fonts.json` です。項目は次のように書きます。

```json
{
  "fonts": [
    { "id": "asanova", "path": "~/asanova", "runAdapter": true }
  ]
}
```

そのフォルダーのプログラムが実行されるので、信頼できるフォントだけを許可してください。

Asanova の `font.json` は、このプログラム用に Mac のライブラリーの場所（`/opt/homebrew/lib`）を指定しています。Windows では試していません。

## 保存される場所

Asanova のリポジトリの `moji-editor/` に、JSON で保存されます。編集した文字ごとのファイルは `moji-editor/glyphs/` に入ります。エディターはそこで git を実行しません。エディターで変更しても、フォントファイルは変わりません。

## フォントに反映する

フォントの元は `sources/build.py` です。残したい形は、手でそこに反映します。

1. エディターで、採用するバージョンの **Confirm**（確定）を押します。
2. エディターのフォルダーで、確定したバージョンと、置き換えられる線を一覧表示します。

```sh
pnpm confirmed asanova
```

3. `sources/build.py` の古いパスを、新しいパスに置き換えます。輪郭を編集したバージョンはそのまま貼れないので、参考にして中心線を描き直します。
4. [作り方](how-it-is-made.md)のとおりに、ビルドして確認します。

字形を変えるのは、両方の太さと関連する文字を並べた画像を見て、人が選んでからです。この決まりは[開発ガイド](../../../CONTRIBUTING.md)にあります。
