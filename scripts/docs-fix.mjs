// What kazoku-docs-site writes for a package that is not in the family's list and has no JavaScript: an "MIT" licence line (these fonts are
// under the OFL), and an empty reference of entry points. Both are put right in the built pages.
import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

for (const file of readdirSync("site/docs", { recursive: true }).filter((name) => name.endsWith(".html"))) {
  const path = join("site/docs", file);
  const html = readFileSync(path, "utf8")
    .replace("MIT © John Morris", "SIL OFL 1.1 © The Asanova Project Authors")
    .replace(/<h2>[^<]*<\/h2>\s*<ul>\s*<\/ul>/, "")
    .replace(/<h2 id="reference">[^<]*<\/h2>\s*<div class="fam-table-box">.*?<tbody><\/tbody><\/table><\/div>/, "")
    .replace(/<li><a href="[./]*api\.html">.*?<\/li>/, "");
  writeFileSync(path, html);
}
