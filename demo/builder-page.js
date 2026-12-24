// The builder is builder.html's own page inside the family's frame. This fills the frame's words and keeps the builder's labels in the page's language.
import { WORDS } from "./words.mjs";

const labelled = [...document.querySelectorAll(".asa-builder [aria-label], .asa-builder [title]")].map((node) => ({ node, label: node.getAttribute("aria-label"), title: node.getAttribute("title") }));
function translate(lang) {
  for (const { node, label, title } of labelled) {
    for (const [name, value] of [["aria-label", label], ["title", title]]) {
      const parts = value?.split(" / ");
      if (parts?.length === 2) node.setAttribute(name, parts[lang === "ja" ? 1 : 0]);
    }
  }
}
translate(window.familyLanguage({ id: "asanova", words: WORDS, onChange: translate }).lang);
