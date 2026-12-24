---
title: Asanova ができるまで
section: explanation
order: 1
description: ヒントにしたものと、文字を描くときの決まり。
---

## ヒントにしたもの

Asanova は、NASA の 1975 年のロゴタイプ、通称[「ワーム」（the worm、細長い虫）](https://www.nasa.gov/general/the-worm-is-back/)をヒントにしました。デザインは Richard Danne と Bruce Blackburn によるもので、[1975 年に作られました](https://www.nasa.gov/nasa-brand-center/brand-guidelines/)。NASA の [1976 年のデザインマニュアル](https://www.nasa.gov/wp-content/uploads/2015/01/nasa_graphics_manual_nhb_1430-2_jan_1976.pdf)には、線の太さがすべて同じで、2 つの A に横棒がないと書かれています。NASA は [1992 年にこのロゴの使用をやめ](https://www.nasa.gov/history/symbols-of-nasa/)、[2020 年 5 月](https://www.nasa.gov/podcasts/houston-we-have-a-podcast/the-nasa-worm/)の SpaceX Demo-2 ミッションで復活させました。

そのロゴは N、A、S、A の 4 文字です。Asanova は、太さのそろった線、丸みのある曲がり、横棒のない A という考え方をもとに、書体全体を作っています。欧文、数字、記号、ひらがな、カタカナがあり、太さは 2 種類です。

![Asanova の大文字、数字、かな](../../images/story-alphabet.png)

## すべて独自の形

Asanova の字形はすべて独自のものです。どの文字もソースコードに書いた中心線から始まり、プログラムで太さを付けています。なぞったものはなく、ほかのフォントから取った形もありません。

**Asanova は NASA とは関係がなく、NASA の公認も受けていません。** NASA のロゴタイプは保護されています。また、NASA の[ブランドの指針](https://www.nasa.gov/nasa-brand-center/brand-guidelines/)には、このロゴに似たフォントで組んだ文字は「認められない」とも書かれています。ただし、だれの文字を指すのかは書かれていません。NASA が作ったもののように見せるために、Asanova を使わないでください。

## 形を共有する文字

アルファベットがひとまとまりに見えるように、いくつかの文字は形を共有しています。

![形を共有する文字と数字（標準と太字）](../../images/story-pairs.png)

- **B、P、R** は、左上の、ほかとつながらない端から始まる 1 本の線で描きます。
- **J** は L を左右反転した形です。
- **9** は 6 を半回転した形です。
- **F** の上の部分は E と同じです。
- **Q** は、O に、輪から伸びる尾を付けた形です。
- **&** は、交差しない 1 本の線です。

組になる文字の片方を変えるときは、両方の太さで、もう片方も変えます。J と L、6 と 9、E と F の関係は、ビルド時のチェックで確認しています。
