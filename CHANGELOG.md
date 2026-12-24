# Changelog / 変更履歴

## [Unreleased]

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
