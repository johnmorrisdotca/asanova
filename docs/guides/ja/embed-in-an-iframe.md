---
title: iframe で埋め込む
section: how-to
order: 6
description: iframe 1 つで、スクリプトなしで、どのページにも Asanova の文字を表示します。
---

デモサイトには、埋め込み用のページ `embed.html` があります。アドレスに書いた文字を表示するので、自分のページにはフォントファイルもスクリプトも要りません。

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
      src="https://johnmorrisdotca.github.io/asanova/embed.html?text=KAMINARI%20%E3%82%AB%E3%83%9F%E3%83%8A%E3%83%AA&weight=700&size=64&spacing=40&ink=ef3d21&paper=f7f4e9"
      title="KAMINARI, set in Asanova"
      width="640"
      height="160"
      loading="lazy"
      style="border: 0"
    ></iframe>
  </body>
</html>
```

## アドレスで指定できること

| パラメーター | 指定する内容 |
|---|---|
| `text` | 表示する文字 |
| `weight` | 標準は `400`、太字は `700` |
| `size` | 文字の大きさ（ピクセル） |
| `spacing` | 文字の間隔の追加分。文字の大きさの 1000 分の 1 単位で、`-200` から `500` まで |
| `ink` | 文字の色。`#` を付けない 6 桁の 16 進数 |
| `paper` | 背景の色。書き方は同じで、指定しないと透明です |
| `lang` | 文字の下に出るクレジットの言語。`en` か `ja` |

文字は、ふつうの URL と同じようにエンコードします。空白は `%20` です。文字は 500 字まで、大きさは 8 から 400 までです。

画面読み上げソフトが内容を伝えられるように、iframe には文字の内容を表す `title` を付けてください。`width` と `height` は、1 行が収まる大きさにします。
