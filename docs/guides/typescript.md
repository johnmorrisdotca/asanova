---
title: TypeScript
section: how-to
order: 8
description: The types that come with the package.
---

The package has a type declaration for its stylesheets, so `import "@johnmorrisdotca/asanova"` type-checks, also with `noUncheckedSideEffectImports`. The stylesheets export nothing.

`metadata.json` can be imported with `resolveJsonModule`:

```ts no-check
import "@johnmorrisdotca/asanova";
import metadata from "@johnmorrisdotca/asanova/metadata.json" with { type: "json" };

export type Weight = 400 | 700;

/** The canvas or CSS `font` shorthand for Asanova at a size in pixels. */
export const asanova = (size: number, weight: Weight = 400): string => `${weight} ${size}px "${metadata.family}"`;
```

The test type-checks this with `moduleResolution: "bundler"`.
