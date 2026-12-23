// Every example in examples/, run against the package as npm packs it from this checkout, and every code block of the guides held to those
// files. Pages are served to one headless browser from memory, so no port is opened. `pnpm test:usage`.
import { execFileSync } from "node:child_process";
import { cpSync, existsSync, mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { extname, join, relative } from "node:path";
import { fileURLToPath } from "node:url";
import { svelte } from "@sveltejs/vite-plugin-svelte";
import { acquireBrowserLock } from "@johnmorrisdotca/kazoku-ui/testing";
import { chromium } from "@playwright/test";
import vue from "@vitejs/plugin-vue";
import { build as esbuild } from "esbuild";
import { build as vite } from "vite";
import webpack from "webpack";

const root = fileURLToPath(new URL("..", import.meta.url));
const usage = join(root, ".usage");
const examples = join(usage, "examples");
const installed = join(usage, "node_modules", "@johnmorrisdotca", "asanova");
const require = createRequire(import.meta.url);
const read = (path) => readFileSync(path, "utf8").replace(/\r\n/g, "\n");
const filesUnder = (folder) => readdirSync(folder, { recursive: true, withFileTypes: true }).filter((one) => one.isFile()).map((one) => join(one.parentPath, one.name));
const must = (ok, say) => {
  if (!ok) throw new Error(say);
};

const failures = [];
const step = async (name, run) => {
  try {
    const note = await run();
    console.log(`ok   ${name}${note ? `: ${note}` : ""}`);
  } catch (error) {
    failures.push(`${name}: ${error.stack ?? error}`);
    console.log(`FAIL ${name}`);
  }
};

// The package, packed from this checkout and unpacked beside a copy of the examples.
rmSync(usage, { recursive: true, force: true });
mkdirSync(installed, { recursive: true });
const [packed] = JSON.parse(execFileSync("npm", ["pack", "--ignore-scripts", "--json", "--pack-destination", usage], { cwd: root, encoding: "utf8", shell: process.platform === "win32" }));
execFileSync("tar", ["-xzf", join(usage, packed.filename), "-C", installed, "--strip-components=1"]);
cpSync(join(root, "examples"), examples, { recursive: true });
const { version } = JSON.parse(read(join(installed, "package.json")));

const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".woff2": "font/woff2", ".json": "application/json" };
const answer = (folder) => (route) => {
  const path = decodeURIComponent(new URL(route.request().url()).pathname);
  const file = join(folder, path.endsWith("/") ? `${path}index.html` : path);
  if (!existsSync(file)) return route.fulfill({ status: 404, body: "" });
  return route.fulfill({ body: readFileSync(file), contentType: TYPES[extname(file)] ?? "application/octet-stream", headers: { "access-control-allow-origin": "*" } });
};

await acquireBrowserLock();
const browser = await chromium.launch();

/** Open a page from `folder`, run `look` on it, and fail on any page error or failed request. */
const opened = async (folder, path, look, routes = []) => {
  const page = await browser.newPage();
  const errors = [];
  page.on("pageerror", (error) => errors.push(String(error)));
  page.on("console", (message) => message.type() === "error" && errors.push(message.text()));
  try {
    await page.route("http://example.test/**", answer(folder));
    for (const [pattern, handler] of routes) await page.route(pattern, handler);
    await page.goto(`http://example.test/${path}`);
    await look(page);
    must(errors.length === 0, `the page reported errors:\n${errors.join("\n")}`);
  } finally {
    await page.close();
  }
};

/** Both weights were fetched because the page uses them, and they are what draws the text. */
const bothWeights = async (page) => {
  await page.waitForFunction(
    () => {
      const loaded = [...document.fonts].filter((face) => face.family.replaceAll('"', "") === "Asanova" && face.status === "loaded").map((face) => face.weight);
      return loaded.includes("400") && loaded.includes("700");
    },
    undefined,
    { timeout: 15_000 },
  );
  const widths = await page.evaluate(() =>
    ["400", "700"].map((weight) => {
      const context = document.createElement("canvas").getContext("2d");
      return ["Asanova, monospace", "monospace"].map((family) => {
        context.font = `${weight} 100px ${family}`;
        return context.measureText("ASANOVA アサノヴァ").width;
      });
    }),
  );
  must(widths.every(([ours, fallback]) => Math.abs(ours - fallback) > 1), `the text is drawn by the fallback: ${JSON.stringify(widths)}`);
};

const viteBuild = async (name, plugins = []) => {
  const folder = join(examples, name);
  await vite({ root: folder, base: "./", configFile: false, logLevel: "error", plugins, define: { "process.env.NODE_ENV": '"production"' } });
  await opened(join(folder, "dist"), "index.html", bothWeights);
};

const esbuildBuild = async (name, entries) => {
  const folder = join(examples, name);
  writeFileSync(join(folder, "tsconfig.json"), JSON.stringify({ compilerOptions: { experimentalDecorators: true } }));
  for (const [out, entry] of Object.entries(entries)) {
    await esbuild({ entryPoints: [join(folder, entry)], outfile: join(folder, out), bundle: true, format: "esm", loader: { ".woff2": "file" }, tsconfig: join(folder, "tsconfig.json"), logLevel: "silent" });
  }
  await opened(folder, "index.html", bothWeights);
};

const tsc = (files, options = {}) => {
  const config = join(examples, "tsconfig.json");
  writeFileSync(config, JSON.stringify({ compilerOptions: { target: "ES2022", lib: ["es2023", "dom"], module: "esnext", moduleResolution: "bundler", strict: true, noEmit: true, types: [], resolveJsonModule: true, noUncheckedSideEffectImports: true, ...options }, files }));
  try {
    execFileSync(process.execPath, [require.resolve("typescript/bin/tsc"), "-p", config], { cwd: usage, encoding: "utf8" });
  } catch (error) {
    throw new Error(error.stdout);
  }
};

await step("a link tag from a CDN", () => {
  const address = `https://cdn.jsdelivr.net/npm/@johnmorrisdotca/asanova@${version.split(".")[0]}/`;
  must(read(join(examples, "cdn", "index.html")).includes(`${address}index.css`), `the CDN example does not load ${address}index.css`);
  const cdn = (route) => {
    const file = join(installed, route.request().url().slice(address.length));
    return route.fulfill({ body: readFileSync(file), contentType: TYPES[extname(file)], headers: { "access-control-allow-origin": "*" } });
  };
  return opened(join(examples, "cdn"), "index.html", bothWeights, [[`${address}**`, cdn]]);
});

await step("files on your own server", () => {
  const folder = join(examples, "self-host");
  for (const name of ["fonts", "index.css", "OFL.txt"]) cpSync(join(installed, name), join(folder, name), { recursive: true });
  return opened(folder, "index.html", bothWeights);
});

await step("ES module on a canvas, bundled with esbuild", () => esbuildBuild("esm", { "bundle.js": "main.js" }));

await step("ES module in Node: metadata.json and unicode.json", () => {
  const out = execFileSync(process.execPath, [join(examples, "esm", "metadata.mjs")], { cwd: usage, encoding: "utf8" }).trim().split("\n");
  must(out.join("|") === "Asanova 400/700 881|fonts/Asanova-Bold.woff2|U+0020-007E", `unexpected output: ${out.join("|")}`);
});

await step("Vite", () => viteBuild("vite"));
await step("React", () => viteBuild("react"));
await step("Vue", () => viteBuild("vue", [vue()]));
await step("Svelte", () => viteBuild("svelte", [svelte({ configFile: false })]));
await step("Angular", async () => {
  tsc([join(examples, "angular", "main.ts")], { experimentalDecorators: true, skipLibCheck: true });
  await esbuildBuild("angular", { "bundle.js": "main.ts", "bundle.css": "styles.css" });
});

await step("webpack", async () => {
  const folder = join(examples, "webpack");
  const config = (await import(new URL(`file://${join(folder, "webpack.config.mjs")}`).href)).default;
  await new Promise((done, fail) => webpack({ ...config, context: folder }, (error, stats) => (error ? fail(error) : stats.hasErrors() ? fail(new Error(stats.toString("errors-only"))) : done())));
  await opened(folder, "index.html", bothWeights);
});

await step("TypeScript", () => tsc([join(examples, "typescript", "index.ts")]));

await step("setting type", () => {
  const folder = join(examples, "setting-type");
  cpSync(join(installed, "fonts"), join(examples, "fonts"), { recursive: true });
  cpSync(join(installed, "index.css"), join(examples, "index.css"));
  must(existsSync(join(folder, "index.html")), "no page");
  return opened(examples, "setting-type/index.html", bothWeights);
});

await step("space labels: the loading lines and the two stylesheets", async () => {
  const space = join(examples, "space");
  writeFileSync(
    join(space, "index.html"),
    `<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="../index.css"><link rel="stylesheet" href="./mission.css"><link rel="stylesheet" href="./stars.css">
<h1 class="mission-title">KAMINARI</h1><p class="star-names" style="font-family: var(--hoshi-label-font); font-weight: var(--hoshi-label-weight)">VEGA ベガ</p><script type="module" src="./load.js"></script>`,
  );
  await opened(examples, "space/index.html", bothWeights);
});

await step("shell commands parse", () => {
  const scripts = filesUnder(examples).filter((file) => file.endsWith(".sh"));
  for (const file of scripts) execFileSync("bash", ["-n", file]);
  return `${scripts.length} files, not run`;
});

await step("iframe", async () => {
  const [, source] = /src="([^"]+)"/.exec(read(join(examples, "iframe", "index.html")));
  const address = new URL(source);
  must(address.origin + address.pathname === "https://johnmorrisdotca.github.io/asanova/embed.html", `wrong address: ${source}`);
  must([...address.searchParams.keys()].join() === "text,weight,size,spacing,ink,paper", `wrong parameters: ${[...address.searchParams.keys()]}`);
  const site = join(root, "site");
  if (!existsSync(join(site, "embed.html"))) return "address checked only: site/embed.html is not built in this checkout";
  const embed = (route) => {
    const path = new URL(route.request().url()).pathname.slice("/asanova/".length);
    return route.fulfill({ body: readFileSync(join(site, path)), contentType: TYPES[extname(path)] ?? "application/octet-stream" });
  };
  await opened(join(examples, "iframe"), "index.html", async (page) => {
    const frame = page.frameLocator("iframe");
    await frame.locator("body").waitFor();
    await page.waitForFunction(() => true);
    const inner = page.frames().find((one) => one.url().includes("/embed.html"));
    await inner.waitForFunction(() => [...document.fonts].some((face) => face.family.replaceAll('"', "") === "Asanova" && face.weight === "700" && face.status === "loaded"));
  }, [["https://johnmorrisdotca.github.io/asanova/**", embed]]);
});

await browser.close();

// The guides: each fenced block is the text of an example (or of CONTRIBUTING.md), and each Japanese twin carries the same blocks.
await step("every code block in the guides", () => {
  const sources = [...filesUnder(join(root, "examples")), join(root, "CONTRIBUTING.md")].map((file) => ({ file, text: `\n${read(file)}` }));
  const used = new Set();
  const blocksOf = (file) => [...read(file).matchAll(/^```[^\n]*\n([\s\S]*?)^```$/gm)].map((match) => match[1]);
  const guides = join(root, "docs", "guides");
  const names = readdirSync(guides).filter((name) => name.endsWith(".md"));
  let count = 0;
  for (const name of names) {
    const english = blocksOf(join(guides, name));
    must(JSON.stringify(english) === JSON.stringify(blocksOf(join(guides, "ja", name))), `docs/guides/ja/${name} does not carry the same code blocks as the English`);
    for (const block of english) {
      const found = sources.filter((source) => source.text.includes(`\n${block}`));
      must(found.length > 0, `docs/guides/${name} has a block that is in no example:\n${block}`);
      for (const source of found) used.add(source.file);
      count += 1;
    }
  }
  // The plain pages that only host an example's script need no place in a guide.
  const unused = sources.map((source) => relative(root, source.file)).filter((file) => file.startsWith("examples") && !used.has(join(root, file)) && !/labels\.html$|(esm|vite|webpack|react|vue|svelte|angular)[\\/]index\.html$/.test(file));
  must(unused.length === 0, `no guide shows ${unused.join(", ")}`);
  return `${count} blocks in ${names.length} guides`;
});

if (failures.length > 0) {
  console.error(`\n${failures.join("\n\n")}`);
  process.exit(1);
}
