import AxeBuilder from "@axe-core/playwright";
import { expect, test } from "@playwright/test";
import { SAMPLE } from "../demo/words.mjs";

const PAGES = { home: "./", builder: "builder.html", embed: `embed.html?text=${encodeURIComponent(SAMPLE.latin)}&paper=fffdf5&ink=101d29` };

const watch = (page) => {
  const problems = [];
  page.on("console", (message) => { if (message.type() === "error" || message.type() === "warning") problems.push(message.text()); });
  page.on("pageerror", (error) => problems.push(String(error)));
  page.on("response", (response) => { if (response.status() >= 400) problems.push(`${response.status()} ${response.url()}`); });
  return problems;
};
const open = async (page, path, lang) => {
  await page.goto(`${path}${path.includes("?") ? "&" : "?"}lang=${lang}`);
  await page.evaluate(() => document.fonts.ready);
  await expect(page.locator("html")).toHaveAttribute("lang", lang);
};

for (const [name, path] of Object.entries(PAGES)) {
  for (const lang of ["en", "ja"]) {
    for (const scheme of ["light", "dark"]) {
      test(`${name}, ${lang}, ${scheme}: no errors, no sideways scroll, axe clean`, async ({ page }) => {
        await page.emulateMedia({ colorScheme: scheme });
        const problems = watch(page);
        await open(page, path, lang);
        await page.waitForLoadState("networkidle");
        expect(await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth)).toBe(0);
        const axe = await new AxeBuilder({ page }).analyze();
        expect(axe.violations.map((one) => `${one.id}: ${one.nodes.map((node) => node.target.join(" ")).slice(0, 4).join(", ")}`)).toEqual([]);
        expect(problems).toEqual([]);
      });
    }
  }
}

test("the first screen has the download button and type a visitor can edit", async ({ page }) => {
  await open(page, "./", "en");
  const download = page.getByTestId("download");
  await expect(download).toBeInViewport();
  await expect(download).toHaveAttribute("href", /releases\/download\/v[\d.]+\/Asanova-[\d.]+\.zip$/);
  await expect(page.getByTestId("type-bold")).toBeInViewport();
  await page.getByTestId("type-bold").fill("HELLO 漢");
  await expect(page.getByTestId("type-regular")).toHaveValue("HELLO 漢");
  await expect(page.getByTestId("missing")).toContainText("漢");
});

test("a character is found by its code and shown large", async ({ page }) => {
  await open(page, "./", "en");
  await page.locator('[data-family-tabs] a[href="#letters"]').click();
  await page.locator("#search").fill("U+30E8");
  await expect(page.getByTestId("chosen-code")).toHaveText("U+30E8");
  await expect(page.getByTestId("chosen-char")).toHaveText("ヨ");
  await expect(page.getByTestId("count")).toHaveText(/^1 \/ \d+$/);
});

test("the downloads and the builder's files are served", async ({ page, request }) => {
  await open(page, "./", "en");
  for (const file of ["fonts/Asanova-Regular.ttf", "fonts/Asanova-Regular.woff2", "fonts/Asanova-Bold.ttf", "fonts/Asanova-Bold.woff2", "OFL.txt", "400.css", "700.css"]) {
    expect((await request.get(file)).status(), file).toBe(200);
  }
});

test("the builder draws the words, in one language at a time, and keeps the language in its address", async ({ page }) => {
  await open(page, "builder.html", "ja");
  await expect(page.locator("#box svg path").first()).toBeVisible();
  await expect(page.locator(".asa-builder [data-l=en]").first()).toBeHidden();
  await page.locator("#text").fill("MARS");
  await expect(page).toHaveURL(/lang=ja/);
  await expect(page).toHaveURL(/text=MARS/);
});

test("the embed page draws what its address says", async ({ page }) => {
  await page.goto(`embed.html?text=${encodeURIComponent(SAMPLE.latin)}&weight=400&size=64&ink=e6361a&paper=101d29`);
  const words = page.getByTestId("words");
  await expect(words).toHaveText(SAMPLE.latin);
  await expect(words).toHaveCSS("font-size", "64px");
  await expect(words).toHaveCSS("font-weight", "400");
  await expect(words).toHaveCSS("color", "rgb(230, 54, 26)");
  await expect(page.locator("body")).toHaveCSS("background-color", "rgb(16, 29, 41)");
});

test("the embed panel writes the font's code for every way a page is made", async ({ page }) => {
  await open(page, "./", "en");
  await page.locator('[data-family-tabs] a[href="#download"]').click();
  const panel = page.locator("kazoku-embed-panel");
  for (const tab of ["HTML", "ES module", "React", "Vue", "Angular", "Svelte", "iframe"]) {
    await panel.getByRole("tab", { name: tab }).click();
    await expect(panel.locator("[part=code]")).toContainText(tab === "iframe" ? "embed.html?text=" : "asanova");
  }
});

test("each line of type is labelled, and choosing a weight moves nothing below", async ({ page }) => {
  await open(page, "./", "en");
  await expect(page.locator("label[for=type-bold]")).toHaveText("Bold 700");
  await expect(page.locator("label[for=type-regular]")).toHaveText("Regular 400");
  const top = () => page.locator("#characters").evaluate((node) => node.offsetTop);
  const before = await top();
  for (const name of ["Regular", "Bold", "Both"]) {
    await page.locator("[data-choice=show]").getByRole("button", { name }).click();
    expect(await top(), name).toBe(before);
  }
});
