// Finds characters by themselves, by code, by sound ("ka", "shi" or "si") or by name ("arrow", "small tsu").

// Unicode spells some kana by the older system; people type them these ways.
const SOUNDS = { si: "shi", ti: "chi", tu: "tsu", hu: "fu", zi: "ji", di: "ji", du: "zu", n: "nn", sya: "sha" };
const ALSO = [
  ["solidus", "slash"],
  ["reverse solidus", "backslash"],
  ["full stop", "period dot"],
  ["number sign", "hash"],
  ["commercial at", "at"],
  ["low line", "underscore"],
  ["hyphen-minus", "hyphen minus dash"],
  ["quotation mark", "quote"],
  ["asterisk", "star"],
  ["ampersand", "and"],
  ["prolonged sound mark", "long vowel"],
  ["voiced sound mark", "dakuten"],
  ["semi-voiced sound mark", "handakuten"],
];

const tagsOf = (name) => {
  const words = name.split(/[\s-]+/);
  const sound = /(?:hiragana|katakana) letter (?:small )?(\w+)$/.exec(name)?.[1];
  const own = ALSO.filter(([phrase]) => name.endsWith(phrase)).flatMap(([, more]) => more.split(" "));
  return { small: name.includes(" small "), sounds: sound ? [sound, SOUNDS[sound]].filter(Boolean) : [], words: [...words, ...own] };
};

/** characters: [codepoint, group, name][]. Gives a function from what was typed to the matching codepoints, each with its rank (0 is closest: the character itself, a full-size kana, a small one, then the rest). */
export function finder(characters) {
  const all = characters.map(([point, , name]) => ({ point, text: String.fromCodePoint(point), ...tagsOf(name) }));
  return (typed) => {
    const query = typed.trim().normalize("NFC");
    if (query === "") return new Map(all.map(({ point }) => [point, 0]));
    const hex = /^(?:u\+)?([0-9a-f]{4,5})$/i.exec(query)?.[1];
    const coded = hex && all.find(({ point }) => point === Number.parseInt(hex, 16));
    if (coded) return new Map([[coded.point, 0]]);
    const asked = query.toLowerCase().split(/\s+/);
    const found = new Map();
    for (const { point, text, small, sounds, words } of all) {
      const is = (word) => sounds.includes(word) || words.some((one) => one === word || (word.length > 2 && one.startsWith(word)));
      if (text === query || text.toLowerCase() === query.toLowerCase()) found.set(point, 0);
      else if (asked.length === 1 && sounds.includes(asked[0])) found.set(point, small ? 2 : 1);
      else if (asked.every(is)) found.set(point, 3);
    }
    if (found.size > 0) return found;
    // Several characters typed together: each of them.
    return new Map(all.filter(({ text }) => query.includes(text)).map(({ point }) => [point, 0]));
  };
}
