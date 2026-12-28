import AxeBuilder from "@axe-core/playwright";
import { expect, test } from "@playwright/test";
import { readFile } from "node:fs/promises";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

// AVATAR has kerned pairs, and ヴ is a kana with a voicing mark: 11 letters to draw.
const WORDS = "AVATAR\nアサノヴァ";
const LETTERS = 11;

const open = async (page, lang = "en") => {
  await page.goto(`./?lang=${lang}`);
  await page.evaluate(() => document.fonts.ready);
  await expect(page.locator("html")).toHaveAttribute("lang", lang);
};
const saved = async (page, button) => {
  const [download] = await Promise.all([page.waitForEvent("download"), button.click()]);
  return { name: download.suggestedFilename(), bytes: await readFile(await download.path()) };
};
const buttonOf = (page, weight, kind) => page.locator(`.type-line[data-weight="${weight}"] [data-save="${kind}"]`);
const pngSize = (bytes) => [bytes.readUInt32BE(16), bytes.readUInt32BE(20)];
const pixels = (page, bytes) =>
  page.evaluate(async (base64) => {
    const bitmap = await createImageBitmap(await (await fetch(`data:image/png;base64,${base64}`)).blob());
    const context = new OffscreenCanvas(bitmap.width, bitmap.height).getContext("2d");
    context.drawImage(bitmap, 0, 0);
    const data = context.getImageData(0, 0, bitmap.width, bitmap.height).data;
    const colours = new Set();
    for (let i = 0; i < data.length; i += 4) colours.add(data[i + 3] === 0 ? "clear" : data[i + 3] === 255 ? [data[i], data[i + 1], data[i + 2]].join(",") : "edge");
    return { corner: [...data.slice(0, 4)], colours: [...colours] };
  }, bytes.toString("base64"));
const svgSize = (svg) => [...svg.matchAll(/<svg[^>]*? width="([\d.]+)" height="([\d.]+)"/g)][0].slice(1).map(Number);

test("a line is saved as SVG, PNG and PDF in its own weight, and again without the network", async ({ page }) => {
  await open(page);
  const requests = [];
  page.on("request", (request) => requests.push(request.url()));
  await page.getByTestId("type-bold").fill(WORDS);
  expect(requests.filter((url) => url.endsWith("builder-data.js"))).toEqual([]);

  const svg = await saved(page, buttonOf(page, 700, "svg"));
  expect(svg.name).toBe("asanova-bold-avatar.svg");
  const source = svg.bytes.toString("utf8");
  expect(source).toContain(`<title>${WORDS}</title>`);
  expect(source.match(/<path /g)).toHaveLength(LETTERS);
  expect(source).not.toContain("<text");
  await expect(page.getByTestId("saved-bold")).toHaveText("Saved");
  await expect(page.getByTestId("saved-regular")).toHaveText("");

  await page.context().setOffline(true);
  const png = await saved(page, buttonOf(page, 700, "png"));
  expect(png.name).toBe("asanova-bold-avatar.png");
  expect(pngSize(png.bytes)).toEqual(svgSize(source).map((side) => Math.ceil(side * 2)));
  const drawn = await pixels(page, png.bytes);
  expect(drawn.corner).toEqual([255, 253, 245, 255]);
  expect(drawn.colours).toContain("16,29,41");

  const pdf = await saved(page, buttonOf(page, 700, "pdf"));
  expect(pdf.name).toBe("asanova-bold-avatar.pdf");
  const file = pdf.bytes.toString("latin1");
  expect(file.startsWith("%PDF-1.7\n")).toBe(true);
  const box = /\/MediaBox \[0 0 ([\d.]+) ([\d.]+)\]/.exec(file).slice(1).map(Number);
  box.forEach((side, i) => expect(side).toBeCloseTo(svgSize(source)[i] * 0.75, 4));
  expect(file.match(/\nf Q/g)).toHaveLength(LETTERS);
  expect(file).not.toMatch(/\/(Font|Image|XObject)\b/);
  const title = Buffer.from(/\/Title <(FEFF[0-9a-f]+)>/.exec(file)[1], "hex").swap16().toString("utf16le");
  expect(title.slice(1)).toBe(WORDS);
  const start = Number(/startxref\n(\d+)/.exec(file)[1]);
  expect(file.slice(start, start + 4)).toBe("xref");
  [...file.slice(start).matchAll(/(\d{10}) 00000 n /g)].forEach(([, at], i) => expect(file.slice(Number(at), Number(at) + 7)).toBe(`${i + 1} 0 obj`));

  const regular = await saved(page, buttonOf(page, 400, "svg"));
  expect(regular.name).toBe("asanova-regular-avatar.svg");
  expect(regular.bytes.toString("utf8")).not.toBe(source);
  expect(requests.filter((url) => url.endsWith("builder-data.js"))).toHaveLength(1);
});

test("the file breaks its lines where the box does", async ({ page }) => {
  await open(page);
  await page.getByTestId("type-bold").fill("MARS ORBITER MARS ORBITER MARS ORBITER MARS ORBITER");
  const lines = await page.getByTestId("type-bold").evaluate((node) => {
    const style = getComputedStyle(node);
    return Math.round((node.scrollHeight - Number.parseFloat(style.paddingTop) - Number.parseFloat(style.paddingBottom)) / Number.parseFloat(style.lineHeight));
  });
  expect(lines).toBeGreaterThan(1);
  const svg = (await saved(page, buttonOf(page, 700, "svg"))).bytes.toString("utf8");
  expect(new Set([...svg.matchAll(/translate\([\d.]+ ([\d.]+)\)/g)].map((match) => match[1])).size).toBeGreaterThanOrEqual(lines);
});

test("dark paper and no paper reach the file, in Japanese, and nothing moves", async ({ page }) => {
  await open(page, "ja");
  await page.getByTestId("type-bold").fill(WORDS);
  const places = () => page.evaluate(() => {
    const positions = ["#type-bold", "#type-regular", "[data-choice=paper]"].map((one) => {
      const box = document.querySelector(one).getBoundingClientRect();
      return [box.x, box.y + scrollY, box.width, box.height].map(Math.round).join(" ");
    });
    return [...positions, document.querySelector("#characters").offsetTop];
  });
  const before = await places();
  const paper = (name) => page.locator("[data-choice=paper]").getByRole("button", { name, exact: true }).click();

  await paper("暗い");
  const dark = await pixels(page, (await saved(page, buttonOf(page, 700, "png"))).bytes);
  expect(dark.corner).toEqual([16, 29, 41, 255]);
  expect(dark.colours).toContain("255,253,245");
  await expect(page.getByTestId("saved-bold")).toHaveText("保存しました");
  expect(await places()).toEqual(before);
  const fits = await page.getByTestId("saved-bold").evaluate((status) => {
    const head = status.closest(".type-head");
    const box = (node) => node.getBoundingClientRect();
    return box(status).left >= box(head.querySelector("label")).right && box(status).right <= box(head.querySelector("[data-save]")).left && getComputedStyle(status.nextElementSibling).visibility === "hidden";
  });
  expect(fits).toBe(true);

  await paper("なし");
  await expect(page.getByTestId("saved-bold")).toHaveText("");
  const clear = await pixels(page, (await saved(page, buttonOf(page, 700, "png"))).bytes);
  expect(clear.corner[3]).toBe(0);
  expect(clear.colours).toContain("16,29,41");
  expect((await saved(page, buttonOf(page, 700, "svg"))).bytes.toString("utf8")).not.toContain("<rect");
  expect((await saved(page, buttonOf(page, 700, "pdf"))).bytes.toString("latin1")).not.toContain(" re f");
  expect(await places()).toEqual(before);

  expect(await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth)).toBe(0);
  const axe = await new AxeBuilder({ page }).analyze();
  expect(axe.violations.map((one) => `${one.id}: ${one.nodes.map((node) => node.target.join(" ")).join(", ")}`)).toEqual([]);
});

test("the save buttons fit, are off for an empty box, and a missing character is left out", async ({ page, isMobile }) => {
  await open(page);
  for (const button of await page.locator("[data-save]").all()) {
    await expect(button).toBeInViewport();
    if (isMobile) expect((await button.boundingBox()).height).toBeGreaterThanOrEqual(44);
  }
  await page.getByTestId("type-bold").fill("  ");
  await expect(buttonOf(page, 700, "png")).toBeDisabled();
  await page.getByTestId("type-bold").fill("漢");
  await expect(buttonOf(page, 400, "pdf")).toBeDisabled();
  await page.getByTestId("type-bold").fill("A漢");
  await expect(page.getByTestId("missing")).toContainText("saved files leave it out: 漢");
  expect((await saved(page, buttonOf(page, 700, "svg"))).bytes.toString("utf8").match(/<path /g)).toHaveLength(1);
});

test("a combining mark is shown on a blank", async ({ page }) => {
  await open(page);
  await page.locator('[data-family-tabs] a[href="#letters"]').click();
  for (const [code, text] of [["U+3099", "\u3000\u3099"], ["U+309A", "\u3000\u309a"], ["U+0301", "\u00a0\u0301"]]) {
    await page.locator("#search").fill(code);
    expect(await page.getByTestId("chosen-char").textContent()).toBe(text);
  }
  expect(await page.getByTestId("grid").textContent()).not.toContain("◌");
});

test("the builder saves a PDF from a folder, with no server", async ({ page }) => {
  await page.goto(pathToFileURL(resolve(import.meta.dirname, "../builder.html")).href);
  const pdf = await saved(page, page.locator("#pdf"));
  expect(pdf.name).toBe("asanova-regular-mars-orbiter.pdf");
  expect(pdf.bytes.toString("latin1").startsWith("%PDF-1.7")).toBe(true);
  expect((await saved(page, page.locator("#svg"))).name).toBe("asanova-regular-mars-orbiter.svg");
  expect((await saved(page, page.locator("#png"))).name).toBe("asanova-regular-mars-orbiter-2x.png");
});
