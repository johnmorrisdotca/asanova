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

// A word typed as it sounds, cut into the sounds of its kana: "hah" gives ha, "kyatto" gives ki, small ya, small tsu, to.
function soundsIn(word, known) {
  const found = [];
  let whole = true;
  for (let at = 0; at < word.length; ) {
    const rest = word.slice(at);
    const joined = /^(?:([kgnhbpmr])y|(sh|ch|j)y?)([auo])/.exec(rest);
    if (joined) {
      found.push({ sound: joined[1] ? `${joined[1]}i` : `${joined[2]}i` }, { sound: `y${joined[3]}`, small: true });
      at += joined[0].length;
    } else if (/^([kstcpgzdbfhjmrwy])\1/.test(rest) || rest.startsWith("tch")) {
      found.push({ sound: "tsu", small: true });
      at += 1;
    } else {
      const sound = [3, 2, 1].map((length) => rest.slice(0, length)).find((one) => one !== "nn" && known.has(one));
      if (sound) found.push({ sound });
      else whole = false;
      at += sound?.length ?? 1;
    }
  }
  // A lone vowel in a word that is not Japanese is only a letter.
  return whole ? found : found.filter(({ sound, small }) => !small && sound.length > 1);
}

/** characters: [codepoint, group, name][]. Gives a function from what was typed to the matching codepoints, each with its rank (0 is closest: the character itself, a full-size kana, a small one, then the rest). */
export function finder(characters) {
  const all = characters.map(([point, , name]) => ({ point, text: String.fromCodePoint(point), ...tagsOf(name) }));
  const known = new Set(all.flatMap(({ sounds }) => sounds));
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
    // Nothing has the whole word: the kana it sounds like, in their order, then its own characters.
    const heard = soundsIn(query.toLowerCase(), known);
    for (const [order, { sound, small = false }] of heard.entries()) {
      for (const one of all) if (one.small === small && one.sounds.includes(sound) && !found.has(one.point)) found.set(one.point, order);
    }
    for (const { point, text } of all) if (query.includes(text) && !found.has(point)) found.set(point, heard.length);
    return found;
  };
}
