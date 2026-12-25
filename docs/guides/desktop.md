---
title: Use it on your computer
section: how-to
order: 2
description: Install Asanova on macOS, Windows or Linux and pick it in a design program.
---

Download `Asanova-Regular.ttf` and `Asanova-Bold.ttf` from [Downloads](downloads.md). Install both, so that the Bold button in your programs finds the real Bold.

## macOS

1. Select both files in Finder and open them. Font Book opens.
2. Press **Install**.

## Windows

1. Select both files in File Explorer.
2. Right-click them and choose **Install**. On Windows 11 it may be under **Show more options**.

## Linux

Open a terminal in the folder with the two files and run:

```sh
mkdir -p ~/.local/share/fonts
cp Asanova-*.ttf ~/.local/share/fonts/
fc-cache -f
```

`fc-list | grep Asanova` lists both files when they are installed.

## In a design program

Close the program and open it again, then choose **Asanova** in the font list, with the style **Regular** or **Bold**.

- Leave kerning on. In programs that offer a choice, the font's own ("metrics" or "auto") kerning is the one to use.
- Do not use a program's fake bold or fake italic. Asanova has two weights and no italic.
- Choose another font for kanji. Many programs substitute one by themselves, so check the result.
- Before you send artwork to someone without the font, turn the text into outlines or export a PDF with the font embedded. The licence allows both.

The font files follow the usual TrueType format. Installation has not been tested in every program.
