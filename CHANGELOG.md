# Changelog / 変更履歴

## [Unreleased]

## [1.2.0] - 2026-12-24

- Redrew the kana of the Regular at the thickness of the Roman letters. Until now they were thinner (126 units against 150) and looked light beside them. Small kana, the voicing marks ゛ and ゜, ー and the other kana signs are thicker too. Ten crowded hiragana (あ ぬ ね ほ ま め る ゐ ゑ を) stay a little thinner, so that their holes stay open.
- 標準のかなを、欧文と同じ太さに描き直しました。これまでは欧文より細く（150 に対して 126 ユニット）、並べると軽く見えていました。小さいかな、濁点（゛）と半濁点（゜）、「ー」などの記号も太くしました。線の込み入ったひらがな 10 文字（あ ぬ ね ほ ま め る ゐ ゑ を）は、穴がつぶれないように少し細くしてあります。
- Made the Bold kana heavier too. Every Bold kana is now heavier than the Regular one, by about 17 per cent where there is room and by less in the crowded ones.
- 太字のかなも太くしました。どのかなも標準より太く、余裕のある文字では約 17% 太くなっています。線の込み入った文字は、それより控えめです。
- Opened the holes and gaps that were nearly shut, such as the dot of か, the loops of ね, る and ゑ and the inner stroke of タ. Every gap in a kana is now 50 units or more in Regular and 40 or more in Bold (38 and 30 in small and voiced kana). In 1.1.0 the smallest gap was 2 units in Regular and 4 in Bold. A new check in the build keeps them open.
- つぶれかけていた穴やすき間を広げました。たとえば「か」の点、「ね」「る」「ゑ」の輪、「タ」の内側の線です。かなのすき間は、標準で 50 ユニット以上、太字で 40 ユニット以上になりました（小さいかなと濁点・半濁点付きのかなは 38 と 30）。1.1.0 では、いちばん狭いすき間が標準で 2 ユニット、太字で 4 ユニットでした。ビルド時のチェックを追加して、今後もつぶれないようにしています。
- A few forms changed with this. The inner stroke of タ now joins both of its neighbours, the top stroke of ふ joins the middle one, ゑ is one continuous stroke, and the short stroke of 〆 ends inside the loop instead of crossing it. ヱ and ゆ are now built the same way in both weights.
- これに合わせて、いくつかの字形が変わりました。「タ」の内側の線は両側の線につながり、「ふ」のいちばん上の線は中央の線につながりました。「ゑ」はひと続きの線になり、「〆」の短い線は、輪を横切らずに輪の中で止まるようになりました。「ヱ」と「ゆ」は、標準と太字で同じ作りになりました。
- Opened the gap between the two lines of 『 』 and 〘 〙 to 40 units or more in both weights.
- 『 』と〘 〙の 2 本の線のあいだを、標準と太字の両方で 40 ユニット以上に広げました。
- Most kana are wider than in 1.1.0, by about 22 units in 1000 on average and by up to 93, so check the line breaks of text you have already set. Roman letters, figures and all kerning are unchanged.
- 多くのかなは 1.1.0 より幅が広くなりました。平均で 1000 ユニット中およそ 22 ユニット、最大で 93 ユニットです。すでに組んだ文章は、改行の位置を確かめてください。欧文、数字、カーニングはすべて変わっていません。

## [1.1.0] - 2026-12-24

- Moved the voicing marks ゛ and ゜ of every kana, in Regular and Bold. Each one now sits close to the upper right of its own letter instead of floating above the line, and is a little larger. Many voiced kana are wider than in 1.0.0, so check the line breaks of text you have already set.
- 標準と太字の両方で、すべてのかなの濁点（゛）と半濁点（゜）の位置を直しました。これまで行より上に浮いていた濁点と半濁点は、それぞれの文字の右上近くに付くようになり、少し大きくもなりました。濁点・半濁点付きのかなは、1.0.0 より幅が広くなったものが多いので、すでに組んだ文章は改行の位置を確かめてください。
- Added a demo site with large editable type, every character with a search, downloads, the builder and an embed page. The builder now starts with MARS ORBITER.
- デモサイトを追加しました。好きな言葉を大きな文字で打って試せるほか、すべての収録文字の一覧と検索、ダウンロード、文字組みツール、埋め込みページがあります。文字組みツールに最初から入っている文字は、MARS ORBITER にしました。
- The demo's two lines of type can be saved as PNG, SVG or PDF, with a transparent paper choice, and the builder saves PDF too.
- デモの大きな2行の文字を PNG、SVG、PDF で保存できるようになりました。背景を透明にすることもできます。文字組みツールでも PDF で保存できます。
- The character grid shows combining marks on a blank, not on a dotted circle the font does not have.
- 収録文字の一覧では、結合文字を空白の上に表示します。この書体にない点線の丸は使いません。
- Added guides in English and Japanese: the story of Asanova, downloads, desktop use, setting type, editing the letters and licence questions. Examples for HTML, Vite, webpack, React, Vue, Svelte, Angular, TypeScript and iframes are tested against the package.
- 英語と日本語のガイドを追加しました。Asanova ができるまで、ダウンロード、パソコンでの使い方、文字の組み方、文字の編集、ライセンスの質問を説明しています。HTML、Vite、webpack、React、Vue、Svelte、Angular、TypeScript、iframe の使用例は、実際のパッケージで動作を確認しています。

## [1.0.0] - 2026-12-23

- Prepared Asanova Regular and Bold for desktop and web use. Both weights cover Latin, kana and 881 Unicode code points in total. The package includes a local type tester and individual weight stylesheets.
- Asanova の標準と太字を、デスクトップと Web で使える形で用意しました。どちらの太さも、欧文とかなを含む全 881 文字に対応しています。手元で開ける試し打ちページと、太さごとの CSS も同梱しています。
- Added a builder page that sets your own words with adjustable letter, word and line spacing, saves them as SVG or PNG, and shows the CSS and HTML.
- 文字組みツールを追加しました。文字・単語・行の間隔を調整して、SVG や PNG で保存したり、CSS と HTML を確認したりできます。
