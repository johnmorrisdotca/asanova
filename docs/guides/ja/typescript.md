---
title: TypeScript
section: how-to
order: 8
description: パッケージに付属する型定義。
---

パッケージには CSS 用の型定義があるので、`import "@johnmorrisdotca/asanova"` は型チェックを通ります。`noUncheckedSideEffectImports` を有効にしていても問題ありません。CSS からは何もエクスポートされません。

`resolveJsonModule` を有効にすると、`metadata.json` を読み込めます。

```ts no-check
import "@johnmorrisdotca/asanova";
import metadata from "@johnmorrisdotca/asanova/metadata.json" with { type: "json" };

export type Weight = 400 | 700;

/** The canvas or CSS `font` shorthand for Asanova at a size in pixels. */
export const asanova = (size: number, weight: Weight = 400): string => `${weight} ${size}px "${metadata.family}"`;
```

テストでは、`moduleResolution: "bundler"` で型チェックしています。
