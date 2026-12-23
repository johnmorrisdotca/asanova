---
title: Upgrading
section: upgrading
order: 1
description: What a version number tells you, and how to move to a new one.
---

The first release is 1.0.0, so there is nothing to move from yet. Each later change is listed in the [changelog](../../CHANGELOG.md).

## What the number means

- **Patch** (1.0.x): packaging, metadata or documentation.
- **Minor** (1.x.0): new characters or features, or changed drawings or spacing. Text may set a little differently.
- **Major** (x.0.0): a file path or the family name changes, or characters are removed.

## Moving to a new version

- **CDN:** `@1` follows new 1.x releases by itself. Write the full version if your layout must not move.
- **npm:** update the package.
- **Your own server or computer:** replace the font files, the stylesheets and `OFL.txt` together, and install both weights.
