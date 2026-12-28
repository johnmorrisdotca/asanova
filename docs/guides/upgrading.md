---
title: Upgrading
section: upgrading
order: 1
description: What a version number tells you, and how to move to a new one.
---

From 1.2.0 to 1.3.0, the widths of Z and about 75 kana changed, so check the line breaks of text you have already set. From 1.1.0 to 1.2.0, the kana are heavier (in Regular, as thick as the Roman letters) and most are wider, so check the line breaks of text you have already set. From 1.0.0 to 1.1.0, the voicing marks ゛ and ゜ moved and many voiced kana became wider. Nothing else needs changing. Every change is listed in the [changelog](../../CHANGELOG.md).

## What the number means

- **Patch** (1.0.x): packaging, metadata or documentation.
- **Minor** (1.x.0): new characters or features, or changed drawings or spacing. Text may set a little differently.
- **Major** (x.0.0): a file path or the family name changes, or characters are removed.

## Moving to a new version

- **CDN:** `@1` follows new 1.x releases by itself. Write the full version if your layout must not move.
- **npm:** update the package.
- **Your own server or computer:** replace the font files, the stylesheets and `OFL.txt` together, and install both weights.
