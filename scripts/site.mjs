// Builds the demo for GitHub Pages into ./site: the pages inside the family's header and footer, the fonts as they are in fonts/,
// and the builder from builder.html, so the offline builder and the one on the site are the same page.
import { cpSync, mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { runInNewContext } from "node:vm";
import { build } from "esbuild";
import { buildFamilyParts } from "@johnmorrisdotca/kazoku-ui/family-style";
import { FAMILY_SCRIPT, familyFooter, familyHead, familyHeader, familyUnreviewed } from "@johnmorrisdotca/kazoku-ui/family-template";
import { pageCreditsHtml, pageHeaderHtml } from "@johnmorrisdotca/kazoku-ui/page-frame";

import { CREDITS, EDITOR, NASA_DESIGN, NASA_HISTORY, PAGES, REPO, SITE, WORDS } from "../demo/words.mjs";

const root = resolve(import.meta.dirname, "..");
const at = (...parts) => join(root, ...parts);
const read = (path) => readFileSync(at(path), "utf8");
const pkg = JSON.parse(read("package.json"));
const id = "asanova";

rmSync(at("site"), { recursive: true, force: true });
mkdirSync(at("site"), { recursive: true });
for (const file of ["fonts", "400.css", "700.css", "OFL.txt", "builder-data.js"]) cpSync(at(file), at("site", file), { recursive: true });
for (const file of ["demo.css", "embed.css"]) cpSync(at("demo", file), at("site", file));
cpSync(at("docs/images/thumbnail.png"), at("site/thumbnail.png"));

// The characters are the built font's own, read from the builder's data.
const data = runInNewContext(`${read("builder-data.js")};ASANOVA`);
const kind = (point) => {
  if (point >= 0x3040 && point <= 0x309f) return "hiragana";
  if ((point >= 0x30a0 && point <= 0x31ff) || (point >= 0xff65 && point <= 0xff9f)) return "katakana";
  return /\p{Script=Latin}/u.test(String.fromCodePoint(point)) ? "latin" : "signs";
};
const characters = Object.keys(data.cmap).map(Number).sort((a, b) => a - b).map((point) => [point, kind(point)]);

const release = `${REPO}/releases/download/v${pkg.version}`;
const values = { ZIP: `${release}/Asanova-${pkg.version}.zip`, PDF: `${release}/Asanova-${pkg.version}-characters.pdf`, RELEASE: `${REPO}/releases/latest`, CHARACTERS: JSON.stringify(characters), NASA_DESIGN, NASA_HISTORY, EDITOR };

const LINKS = [
  { href: "./", say: "pageDemo", also: ["index"] },
  { href: "builder.html", say: "pageBuilder", also: ["builder"] },
  { href: "embed.html?text=NASA%20MARS&paper=fffdf5", say: "pageEmbed", group: "resources" },
  { href: "docs/", say: "pageDocs", group: "resources" },
  { href: EDITOR, say: "pageEditor", group: "resources" },
];

// The English is written into the built page, so it reads before any script runs.
const withWords = (html) => html.replace(/(<(\w+)\b[^>]*\bdata-say="(\w+)"[^>]*>)(<\/\2>)/g, (whole, open, tag, key, close) => (WORDS.en[key] === undefined ? whole : `${open}${WORDS.en[key].replace(/&/g, "&amp;").replace(/</g, "&lt;")}${close}`));

function page(name, source) {
  const texts = PAGES[name];
  const head = familyHead({ id, title: `${texts.en.name}: ${texts.en.what}`, description: texts.en.description });
  const social = `<meta property="og:image" content="${SITE}thumbnail.png" />`;
  return withWords(
    source
      .replace("<!--family:head-->", () => `${head}\n    ${social}`)
      .replace("<!--family:header-->", () => familyHeader({ id, links: LINKS, current: name }))
      .replace("<!--frame:header-->", () => pageHeaderHtml(texts, { meta: true }))
      .replace("<!--frame:credits-->", () => pageCreditsHtml(CREDITS, { href: "OFL.txt" }))
      .replace("<!--family:unreviewed-->", () => familyUnreviewed({ id }))
      .replace("<!--family:footer-->", () => familyFooter({ id }))
      .replace("<!--family:script-->", () => `<script>${FAMILY_SCRIPT}</script>`),
  ).replace(/\{\{(\w+)\}\}/g, (_, key) => values[key]);
}

// The builder: builder.html's own styles, held to its own box, and its own words split so one language shows at a time.
const offline = read("builder.html");
const between = (start, end) => {
  const from = offline.indexOf(start);
  const to = offline.indexOf(end, from + start.length);
  if (from < 0 || to < 0) throw new Error(`builder.html has no ${start} … ${end}`);
  return offline.slice(from + start.length, to);
};
const oneLanguage = (text) =>
  text
    .replace(/([^<>'"/\n]+?) \/ <span(?: class="ui")? lang="ja">([^<]*)<\/span>/g, '<span data-l="en">$1</span><span data-l="ja" lang="ja">$2</span>')
    .replace(/>([^<>\n]+)<br><span lang="ja">([^<]*)<\/span>/g, '><span data-l="en">$1</span><span data-l="ja" lang="ja">$2</span>');
const scope = (css) =>
  css.replace(/(^|\}|\{)([^{}@]+)\{/g, (whole, before, selectors) => {
    const kept = selectors
      .split(",")
      .map((one) => one.trim())
      .filter((one) => !/^(\*|body|header|footer|h1)(?![\w-])/.test(one))
      .map((one) => `.asa-builder ${one.replace(/^main(?![\w-])/, ".asa-main")}`);
    return `${before}${kept.length > 0 ? kept.join(",") : ".asa-dropped"}{`;
  });
const style = scope(between("<style>", "</style>").replace(/@font-face \{[^}]*\}\n/g, ""));
const faces = between("<style>", "</style>").match(/@font-face \{[^}]*\}/g).join("\n");
const bare = 'const query = new URLSearchParams();';
if (!offline.includes(bare)) throw new Error("builder.html no longer builds its address the way the site expects");
const script = oneLanguage(between('<script src="builder-data.js"></script>\n<script>', "</script>")).replace(
  bare,
  'const query = new URLSearchParams([...new URLSearchParams(location.search)].filter(([key]) => ["lang", "theme", "cloth", "help"].includes(key)));',
);
const builder = page("builder", read("demo/builder.html"))
  .replace("<!--builder:style-->", () => `<style>\n${faces}\n${style}\n</style>`)
  .replace("<!--builder:main-->", () => `<div class="asa-builder"><div class="asa-main">${oneLanguage(between("<main>", "</main>"))}</div><p class="fam-fine">Asanova <span id="version"></span></p></div>`)
  .replace("<!--builder:script-->", () => `<script src="builder-data.js"></script>\n    <script>${script}</script>`);

writeFileSync(at("site/index.html"), page("index", read("demo/index.html")));
writeFileSync(at("site/builder.html"), builder);
writeFileSync(at("site/embed.html"), read("demo/embed.html").replace("<!--frame:credits-->", () => pageCreditsHtml(CREDITS, { embed: true, href: REPO })));

await build({
  entryPoints: [at("demo/demo.js"), at("demo/builder-page.js"), at("demo/embed.js")],
  bundle: true,
  format: "esm",
  minify: true,
  outdir: at("site"),
  define: { __VERSION__: JSON.stringify(pkg.version) },
  logLevel: "silent",
});
await buildFamilyParts(at("site"), root);
console.log(`site built: ${characters.length} characters`);
