import "@johnmorrisdotca/kazoku-ui/embed-panel/define";
import { embedCode, embedQuery, START } from "./embed-code.mjs";
import { CREDITS, SAMPLES, WORDS } from "./words.mjs";

const version = __VERSION__;
const byId = (id) => document.getElementById(id);
const characters = JSON.parse(byId("characters-data").textContent);
const known = new Set(characters.map(([point]) => String.fromCodePoint(point)));

const element = (tag, properties = {}) => Object.assign(document.createElement(tag), properties);
const pressed = (group, value) => {
  for (const button of group.querySelectorAll("button")) button.setAttribute("aria-pressed", String(button.dataset.value === value));
};
const choice = (name, chosen) => {
  const group = document.querySelector(`[data-choice="${name}"]`);
  group.addEventListener("click", (event) => {
    const button = event.target.closest("button");
    if (button === null) return;
    pressed(group, button.dataset.value);
    chosen(button.dataset.value);
  });
  return group;
};

// The first screen: two editable lines of big type that hold the same words.
const boxes = [byId("type-bold"), byId("type-regular")];
const size = byId("size");
const spacing = byId("spacing");
const startSize = window.matchMedia("(max-width: 640px)").matches ? 40 : 80;
let touched = false;

function settings() {
  byId("size-out").textContent = `${size.value} px`;
  byId("spacing-out").textContent = `${spacing.value}/1000 em`;
  byId("type").style.setProperty("--size", `${size.value}px`);
  byId("type").style.setProperty("--spacing", `${spacing.value / 1000}em`);
  byId("reset").disabled = !touched;
  for (const status of document.querySelectorAll(".saved")) status.textContent = "";
}
function write(text, from) {
  for (const box of boxes) if (box !== from) box.value = text;
  const missing = [...new Set(text.normalize("NFC"))].filter((c) => !known.has(c) && !/\s/.test(c));
  byId("missing").textContent = missing.length === 0 ? "" : `${language.word("missing")} ${missing.join(" ")}`;
  const empty = ![...text.normalize("NFC")].some((c) => known.has(c) && !/\s/.test(c));
  for (const button of document.querySelectorAll("[data-save]")) button.disabled = empty;
}
for (const box of boxes) box.addEventListener("input", () => { touched = true; write(box.value, box); settings(); });
for (const range of [size, spacing]) range.addEventListener("input", () => { touched = true; settings(); });
const show = choice("show", (value) => {
  touched = true;
  for (const box of boxes) box.parentElement.hidden = value !== "both" && box.dataset.weight !== value;
  settings();
});

const dark = window.matchMedia("(prefers-color-scheme: dark)");
const themeIsDark = () => (document.documentElement.dataset.theme ? document.documentElement.dataset.theme === "dark" : dark.matches);
let paper = "";
const paperGroup = choice("paper", (value) => { paper = value; touched = true; drawPaper(); settings(); });
function drawPaper() {
  byId("type").dataset.paper = paper || (themeIsDark() ? "dark" : "light");
  pressed(paperGroup, byId("type").dataset.paper);
}
dark.addEventListener("change", drawPaper);
new MutationObserver(drawPaper).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });

for (const [key, text] of Object.entries(SAMPLES)) {
  const button = element("button", { type: "button", className: "fam-button" });
  button.dataset.say = key;
  button.addEventListener("click", () => { touched = true; write(text); settings(); });
  byId("samples").append(button);
}
function reset() {
  size.value = String(startSize);
  spacing.value = "0";
  paper = "";
  touched = false;
  pressed(show, "both");
  for (const box of boxes) box.parentElement.hidden = false;
  write(SAMPLES.sampleSpace);
  drawPaper();
  settings();
}
byId("reset").addEventListener("click", reset);

// Saving a line: the words as the box breaks them, in its weight, size, spacing and colours.
function screenLines(box) {
  const style = getComputedStyle(box);
  const mirror = element("div", { textContent: box.value });
  for (const name of ["font", "letterSpacing", "fontKerning", "textRendering"]) mirror.style[name] = style[name];
  Object.assign(mirror.style, { position: "absolute", visibility: "hidden", whiteSpace: "pre-wrap", overflowWrap: "break-word", width: `${box.clientWidth - Number.parseFloat(style.paddingLeft) - Number.parseFloat(style.paddingRight)}px` });
  box.after(mirror);
  const range = document.createRange();
  let lines = "";
  let at = 0;
  let top;
  for (const c of box.value) {
    range.setStart(mirror.firstChild, at);
    at += c.length;
    range.setEnd(mirror.firstChild, at);
    const rect = c === "\n" ? undefined : [...range.getClientRects()].at(-1);
    if (rect && top !== undefined && rect.top > top + rect.height / 2) lines += "\n";
    top = c === "\n" ? undefined : (rect?.top ?? top);
    lines += c;
  }
  mirror.remove();
  return lines;
}
// The outlines are large, so they are fetched at the first save and kept.
let outlines;
const fetchOutlines = () =>
  (outlines ??= new Promise((done, fail) => {
    const script = element("script", { src: "builder-data.js" });
    script.onload = done;
    script.onerror = () => {
      script.remove();
      outlines = undefined;
      fail();
    };
    document.head.append(script);
  }));
async function saveLine(box, kind, status) {
  const words = box.value;
  const paperNow = byId("type").dataset.paper;
  const look = {
    text: screenLines(box),
    weight: box.dataset.weight,
    size: Number(size.value),
    letter: Number(spacing.value),
    word: 0,
    line: 1.2,
    kern: "on",
    align: "left",
    ink: paperNow === "dark" ? "fffdf5" : "101d29",
    paper: { light: "fffdf5", dark: "101d29", none: "none" }[paperNow],
  };
  status.textContent = "";
  write(boxes[0].value);
  try {
    await fetchOutlines();
  } catch {
    byId("missing").textContent = language.word("saveFailed");
    return;
  }
  const art = compose(look);
  const blob = kind === "svg" ? new Blob([markup(art, words)], { type: "image/svg+xml" }) : kind === "pdf" ? pdf(art, words) : await picture(art, 2);
  if (blob === null) {
    byId("missing").textContent = language.word("tooLarge");
    return;
  }
  save(blob, `${saveName(look.weight, words)}.${kind}`);
  status.textContent = language.word("saved");
}
for (const button of document.querySelectorAll("[data-save]")) {
  button.addEventListener("click", () => {
    const line = button.closest(".type-line");
    saveLine(line.querySelector("textarea"), button.dataset.save, line.querySelector(".saved"));
  });
}

// The characters: a grid with a search, and the chosen one large in both weights.
const grid = byId("grid");
const search = byId("search");
const code = (point) => `U+${point.toString(16).toUpperCase().padStart(4, "0")}`;
const shown = (point) => {
  const text = String.fromCodePoint(point);
  // A combining mark stands on a blank of its own script: the font has no dotted circle.
  return /\p{M}/u.test(text) ? `${point === 0x3099 || point === 0x309a ? "\u3000" : "\u00a0"}${text}` : /\s/u.test(text) ? "␣" : text;
};
let group = "all";
let chosen = 65;
const cells = characters.map(([point, kind]) => {
  const button = element("button", { type: "button", textContent: shown(point), tabIndex: -1 });
  button.dataset.point = String(point);
  button.dataset.group = kind;
  button.setAttribute("aria-label", `${shown(point)} ${code(point)}`);
  return button;
});
grid.append(...cells);

function choose(point) {
  chosen = point;
  for (const weight of [400, 700]) byId(`chosen-${weight}`).textContent = shown(point);
  byId("chosen-char").textContent = shown(point);
  byId("chosen-code").textContent = code(point);
  byId("copied").textContent = "";
  for (const cell of cells) cell.setAttribute("aria-pressed", String(Number(cell.dataset.point) === point));
  roving();
}
function roving() {
  const open = cells.filter((cell) => !cell.hidden);
  const stop = open.find((cell) => Number(cell.dataset.point) === chosen) ?? open[0];
  for (const cell of cells) cell.tabIndex = cell === stop ? 0 : -1;
}
function filter() {
  const query = search.value.trim().normalize("NFC");
  const hex = /^(?:u\+)?([0-9a-f]{4,5})$/i.exec(query)?.[1];
  let count = 0;
  for (const cell of cells) {
    const point = Number(cell.dataset.point);
    const match = query === "" || (hex ? point === Number.parseInt(hex, 16) : [...query].includes(String.fromCodePoint(point)));
    cell.hidden = !(match && (group === "all" || cell.dataset.group === group));
    if (!cell.hidden) count += 1;
  }
  byId("count").textContent = `${count} / ${cells.length}`;
  byId("none").hidden = count > 0;
  const first = cells.find((cell) => !cell.hidden);
  if (query !== "" && first) choose(Number(first.dataset.point));
  else roving();
}
search.addEventListener("input", filter);
choice("group", (value) => { group = value; filter(); });
grid.addEventListener("click", (event) => {
  const cell = event.target.closest("button");
  if (cell) choose(Number(cell.dataset.point));
});
grid.addEventListener("keydown", (event) => {
  const open = cells.filter((cell) => !cell.hidden);
  const at = open.indexOf(event.target);
  if (at < 0) return;
  const across = getComputedStyle(grid).gridTemplateColumns.split(" ").length;
  const step = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -across, ArrowDown: across }[event.key];
  if (step === undefined) return;
  event.preventDefault();
  const next = open[Math.min(open.length - 1, Math.max(0, at + step))];
  choose(Number(next.dataset.point));
  next.focus();
});
byId("copy").addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(String.fromCodePoint(chosen));
    byId("copied").textContent = language.word("copied");
  } catch {
    getSelection().selectAllChildren(byId("chosen-char"));
  }
});

// "Put it in your page": the family's embed panel, filled with the font's own code.
const panel = byId("panel");
const embed = { ...START, ink: "101d29" };
const options = element("div", { className: "embed-options" });
options.slot = "options";
const words = element("textarea", { className: "fam-field", rows: 2, value: embed.text, id: "embed-text" });
words.addEventListener("input", () => { embed.text = words.value; draw(); });
const row = (say, node) => {
  const holder = element("div", { className: "fam-row" });
  const label = element("span", { className: "fam-label" });
  label.dataset.say = say;
  node.setAttribute("data-say-label", say);
  holder.append(label, node);
  return holder;
};
const seg = (key, values) => {
  const node = element("div", { className: "fam-seg" });
  node.setAttribute("role", "group");
  for (const [value, say] of values) {
    const button = element("button", { type: "button" });
    button.dataset.value = value;
    button.dataset.say = say;
    button.addEventListener("click", () => {
      embed[key] = value;
      pressed(node, value);
      // Navy ink cannot be read on a navy background, nor white on cream.
      if (key === "paper" && value === "101d29" && embed.ink === "101d29") setInk("ffffff");
      if (key === "paper" && value === "fffdf5" && embed.ink === "ffffff") setInk("101d29");
      draw();
    });
    node.append(button);
  }
  pressed(node, embed[key]);
  return node;
};
const inks = seg("ink", [["101d29", "inkNavy"], ["e6361a", "inkRed"], ["ffffff", "inkWhite"]]);
function setInk(value) {
  embed.ink = value;
  pressed(inks, value);
}
options.append(
  row("embedText", words),
  row("weight", seg("weight", [["400", "regular"], ["700", "bold"]])),
  row("embedInk", inks),
  row("embedPaper", seg("paper", [["", "paperNone"], ["fffdf5", "paperCream"], ["101d29", "paperNavy"]])),
);
panel.append(options);
const now = () => ({ ...embed, size: panel.size });
panel.generate = ({ kind, preview }) => embedCode(kind, now(), version, preview);
panel.preview = ({ kind }) => {
  if (kind === "iframe") return undefined;
  const picture = element("div", { textContent: embed.text });
  const current = now();
  Object.assign(picture.style, {
    font: `${current.weight} ${current.size}px/1.25 Asanova, sans-serif`,
    color: `#${current.ink}`,
    background: `#${current.paper || "fffdf5"}`,
    whiteSpace: "pre",
    textAlign: "center",
    padding: "16px",
  });
  // With no background of its own, white words are shown on navy so they can be seen.
  if (current.paper === "" && current.ink === "ffffff") picture.style.background = "#101d29";
  return picture;
};
function draw() {
  panel.openHref = `embed.html?${embedQuery(now())}`;
  panel.note = ({ kind }) => (kind === "iframe" ? language.word("embedNote") : "");
  panel.update();
}
panel.addEventListener("kazoku-embedchange", ({ detail }) => {
  if (detail.reason === "size") panel.openHref = `embed.html?${embedQuery(now())}`;
});

function translate(lang) {
  panel.setAttribute("lang", lang);
  const lede = panel.querySelector('[slot="lede"]') ?? panel.appendChild(Object.assign(element("p"), { slot: "lede" }));
  lede.textContent = WORDS[lang].embedLede;
  panel.credits = CREDITS[lang];
  draw();
  write(boxes[0].value);
  settings();
}
const language = window.familyLanguage({ id: "asanova", words: WORDS, onChange: translate });
reset();
translate(language.lang);
filter();
choose(chosen);
