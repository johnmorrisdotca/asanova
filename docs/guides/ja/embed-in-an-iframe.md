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

## アドレスで指定できること

| パラメーター | 指定する内容 |
|---|---|
| `text` | 表示する文字 |
| `weight` | 標準は `400`、太字は `700` |
| `size` | 文字の大きさ（ピクセル） |
| `color` | 文字の色 |
| `background` | 背景の色 |

値は、ふつうの URL と同じようにエンコードします。空白は `%20`、`#` は `%23` です。

画面読み上げソフトが内容を伝えられるように、iframe には文字の内容を表す `title` を付けてください。`width` と `height` は、1 行が収まる大きさにします。
