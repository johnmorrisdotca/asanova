---
title: フレームワーク
section: how-to
order: 5
description: React、Vue、Svelte、Angular で Asanova を使います。
---

専用のコンポーネントはありません。CSS を一度読み込み、スタイルで書体名を指定します。先にパッケージをインストールします。

```sh
npm install @johnmorrisdotca/asanova
```

## React

```jsx
import "@johnmorrisdotca/asanova";
import { createRoot } from "react-dom/client";

function Title({ children, kana }) {
  return (
    <>
      <h1 style={{ fontFamily: "Asanova, sans-serif", fontWeight: 700 }}>{children}</h1>
      <p style={{ fontFamily: "Asanova, sans-serif", fontWeight: 400 }}>{kana}</p>
    </>
  );
}

createRoot(document.getElementById("app")).render(<Title kana="かみなり">KAMINARI</Title>);
```

## Vue

```vue
<script setup>
import "@johnmorrisdotca/asanova";

defineProps({ title: String, kana: String });
</script>

<template>
  <h1>{{ title }}</h1>
  <p>{{ kana }}</p>
</template>

<style scoped>
h1,
p {
  font-family: Asanova, sans-serif;
  font-synthesis: none;
}

h1 {
  font-weight: 700;
}
</style>
```

```js no-check
import { createApp } from "vue";
import AsanovaTitle from "./AsanovaTitle.vue";

createApp(AsanovaTitle, { title: "KAMINARI", kana: "かみなり" }).mount("#app");
```

## Svelte

```svelte
<script>
  import "@johnmorrisdotca/asanova";

  let { title, kana } = $props();
</script>

<h1>{title}</h1>
<p>{kana}</p>

<style>
  h1,
  p {
    font-family: Asanova, sans-serif;
    font-synthesis: none;
  }

  h1 {
    font-weight: 700;
  }
</style>
```

```js no-check
import { mount } from "svelte";
import AsanovaTitle from "./AsanovaTitle.svelte";

mount(AsanovaTitle, { target: document.getElementById("app"), props: { title: "KAMINARI", kana: "かみなり" } });
```

## Angular

グローバルスタイルに CSS を追加します。

```css
@import "@johnmorrisdotca/asanova/index.css";
```

次に、コンポーネントで書体名を指定します。

```ts no-check
import "@angular/compiler";
import { Component } from "@angular/core";
import { bootstrapApplication } from "@angular/platform-browser";

@Component({
  selector: "app-title",
  template: `<h1>KAMINARI</h1><p>かみなり</p>`,
  styles: `
    h1, p { font-family: Asanova, sans-serif; font-synthesis: none; }
    h1 { font-weight: 700; }
  `,
})
class TitleComponent {}

bootstrapApplication(TitleComponent);
```

テストでは、この Angular の例を Angular CLI ではなく、esbuild と Angular のブラウザー内コンパイラーでビルドしています。
