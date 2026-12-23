---
title: Edit the letters
section: how-to
order: 9
description: Open Asanova in Moji Editor, move its centre lines, and carry a drawing into the build script.
---

[Moji Editor](https://github.com/johnmorrisdotca/moji-editor) is a small open-source glyph editor that runs on your own computer. You pick a font, see its characters, click one and drag its lines and curves on a large grid. It draws Regular and Bold, shows other glyphs as ghosts for comparison, and keeps named versions of a drawing.

The editor is young. Its code is on the branch `feat/first-editor`, not yet on the main branch.

## Get Asanova ready

Asanova carries a small program, `moji-editor/export.py`, that hands its centre lines to the editor. It needs Python 3.12 and the builder's requirements in a `.venv` inside your clone.

```sh
git clone https://github.com/johnmorrisdotca/asanova.git
cd asanova
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

## Start the editor

You need Node 24 or later and pnpm.

```sh
git clone --branch feat/first-editor https://github.com/johnmorrisdotca/moji-editor.git
cd moji-editor
pnpm install
pnpm start
```

Then open `http://localhost:9375`.

## Load Asanova

1. In the editor, press **Add font…**.
2. Under **One folder**, type the folder of your Asanova clone, press **Check**, then **Add this font**.

Added this way, the glyphs open as outlines, the edge of each shape. To edit the centre lines, allow the editor to run Asanova's program. Open the editor's font list, add `"runAdapter": true` to Asanova's entry, and start the editor again. The list is `fonts.local.json` in the editor's folder if there is one, and otherwise `~/.config/moji-editor/fonts.json`. An entry looks like this:

```json
{
  "fonts": [
    { "id": "asanova", "path": "~/asanova", "runAdapter": true }
  ]
}
```

Allow this only for a font you trust, since it runs that folder's code.

Asanova's `font.json` names a Mac library folder (`/opt/homebrew/lib`) for the program. These steps have not been tried on Windows.

## Where your work is saved

In the Asanova repository, in `moji-editor/`, as plain JSON: one file per edited glyph under `moji-editor/glyphs/`. The editor never runs git there. Changes in the editor do not change the font files.

## Into the font

`sources/build.py` is the source of the font, so a drawing you keep has to go in there, by hand.

1. In the editor, press **Confirm** on the version you want.
2. In the editor's folder, list what is confirmed, with the lines each version replaces:

```sh
pnpm confirmed asanova
```

3. Put the new path in `sources/build.py` in place of the old one. If you edited an outline, it cannot be pasted in: redraw the centre line with it as a guide.
4. Build and check, as in [how it is made](how-it-is-made.md).

A drawing changes only after someone has chosen it from a picture of both weights beside related letters. The [contributing guide](../../CONTRIBUTING.md) has that rule.
