"""Render both weights at matched sizes plus individual fleet and character sheets."""

from pathlib import Path
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, features
from fontTools.ttLib import TTFont
from metadata import package_version

if not features.check("raqm"):
    raise SystemExit("Pillow cannot load Raqm, so kerning would differ. See CONTRIBUTING.md.")
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "specimens"


def select(style):
    global PATH, STYLE
    STYLE = style
    PATH = ROOT / f"fonts/Asanova-{style}.ttf"
    font.cache_clear()


PAPER = "#f7f4e9"
RED = "#ef3d21"
INK = "#101d29"
GRAY = "#a5a9a5"
S = 2


@lru_cache(None)
def font(size):
    return ImageFont.truetype(PATH, round(size * S))


def render(w, h, c=PAPER):
    global page, draw
    page = Image.new("RGB", (S * w, S * h), c)
    draw = ImageDraw.Draw(page)


def rule(x, y, w, h, c):
    draw.rectangle((x * S, y * S, (x + w) * S - 1, (y + h) * S - 1), fill=c)


def text(x, y, t, size=None, c=INK, anchor="l", fit=None):
    if fit:
        size = round(fit * S * 100 / font(100).getlength(t))
    draw.text((x * S, y * S), t, anchor=anchor + "s", font=font(size), fill=c)


def save(file):
    page.resize((page.width // S, page.height // S), Image.Resampling.LANCZOS).save(
        OUT / file
    )


def broadside():
    render(2400, 1740)
    rule(108, 76, 85, 22, RED)
    text(224, 98, "DISPLAY TYPEFACE", 31)
    text(1220, 98, "LATIN   +   KANA", 31, anchor="m")
    text(2292, 98, STYLE.upper() + "   /   " + package_version(), 31, anchor="r")
    text(88, 430, "ASANOVA", c=RED, fit=2220)
    rule(108, 487, 2184, 4, INK)
    for i, (name, kana, code) in enumerate(
        [
            ("KAMINARI", "カミナリ", "207"),
            ("MIYAMOTO", "ミヤモト", "452"),
            ("ARIAKE", "アリアケ", "186"),
        ]
    ):
        y = 659 + i * 221
        text(102, y, "ISV " + name, 131)
        text(1330, y, kana, 131)
        text(2290, y, "SPX-" + code, 79, RED, "r")
        rule(108, y + 61, 2184, 2, GRAY)
    rule(0, 1224, 2400, 516, INK)
    text(103, 1365, "アサノヴァ", 116, PAPER)
    text(103, 1459, "あさのゔぁ", 94, PAPER)
    text(108, 1638, "OFL   /   1.1", 32, RED)
    text(760, 1357, "ABCDEFGHIJKLMNOPQRSTUVWXYZ", fit=1530, c=PAPER)
    text(
        760,
        1455,
        "0123456789  .  ,  :  !  ?  /  +  =  #  &  %  @  *",
        fit=1530,
        c=PAPER,
    )
    text(760, 1553, "アイウエオ  カキクケコ  サシスセソ  タチツテト", fit=1530, c=PAPER)
    text(760, 1651, "あいうえお  かきくけこ  さしすせそ  たちつてと", fit=1530, c=PAPER)
    save("Asanova-" + STYLE + "-Fleet.png")


def chart(title, rows):
    render(1950, 270 + 176 * len(rows))
    text(73, 161, "ASANOVA", 125, RED)
    text(1877, 161, STYLE + "   /   " + title, 47, anchor="r")
    # One size for the whole sheet, so a wide letter does not look short.
    widest = max(font(100).getlength(ch) for row in rows for ch in row)
    size = min(128, int(152 * S * 100 / widest))
    for i, row in enumerate(rows):
        y = 228 + i * 176
        rule(78, y, 1794, 2, GRAY)
        for j, ch in enumerate(row):
            text(166 + 179 * j, y + 136, ch, size, INK, "m")
    save("Asanova-" + STYLE + "-" + title.title() + ".png")


def sheets():
    import unicodedata as ud

    OUT.mkdir(exist_ok=True)
    broadside()
    cmap = TTFont(PATH).getBestCmap()
    for title, start, end in [
        ("Latin", 33, 126),
        ("Hiragana", 0x3041, 0x309F),
        ("Katakana", 0x30A1, 0x30FF),
    ]:
        items = "".join(
            chr(cp)
            for cp in range(start, end + 1)
            if cp in cmap and cp not in (0x3099, 0x309A)
        )
        chart(title, [items[i : i + 10] for i in range(0, len(items), 10)])
    shown = set()
    extra = []
    for cp, n in sorted(cmap.items()):
        if n in shown:
            continue
        shown.add(n)
        if (
            32 <= cp <= 126
            or 0x3040 <= cp <= 0x30FF
            or ud.combining(chr(cp))
            or chr(cp).isspace()
        ):
            continue
        extra.append(chr(cp))
    for index in range(0, len(extra), 100):
        group = extra[index : index + 100]
        chart(
            "Extras " + str(1 + index // 100),
            [group[i : i + 10] for i in range(0, len(group), 10)],
        )


def weights():
    render(2400, 1840)
    select("Regular")
    rule(108, 75, 90, 24, RED)
    text(230, 99, "ASANOVA  /  アサノヴァ", 37)
    text(2288, 99, "LATIN   +   KANA      " + package_version(), 34, anchor="r")
    for i, style in enumerate(("Regular", "Bold")):
        y = 159 + i * 716
        select("Regular")
        rule(108, y, 2184, 4, INK)
        text(108, y + 83, style, 43)
        text(2292, y + 83, ("400", "700")[i], 43, anchor="r")
        select(style)
        text(100, y + 300, "ASANOVA", 215, RED)
        text(2295, y + 300, "アサノヴァ", 180, INK, "r")
        for j, (name, kana, code) in enumerate(
            [
                ("KAMINARI", "カミナリ", "207"),
                ("MIYAMOTO", "ミヤモト", "452"),
                ("ARIAKE", "アリアケ", "186"),
            ]
        ):
            base = y + 438 + 99 * j
            text(109, base, "ISV " + name, 89)
            text(1210, base, kana, 89)
            text(2291, base, "SPX-" + code, 74, INK, "r")
    rule(0, 1594, 2400, 246, INK)
    select("Regular")
    text(108, 1695, "ABCDEFGHIJKLMNOPQRSTUVWXYZ   0123456789", fit=2184, c=PAPER)
    select("Bold")
    text(
        108,
        1780,
        "あいうえお  かきくけこ  さしすせそ  アイウエオ  カキクケコ  サシスセソ",
        fit=2184,
        c=PAPER,
    )
    save("Asanova-Weights.png")


def thumbnails():
    for name, paper, ink, red in (
        ("thumbnail", "#f8f5eb", "#0d1b2a", "#d13714"),
        ("thumbnail-dark", "#0d1b27", "#f8f5eb", "#ff805c"),
    ):
        render(1200, 306, paper)
        select("Regular")
        text(54, 50, "SPX  /  TYPE", 24, red)
        text(955, 50, "REGULAR  400", 24, ink, "r")
        select("Bold")
        text(1140, 50, "BOLD  700", 24, ink, "r")
        rule(55, 78, 1087, 2, ink)
        text(50, 236, "ASANOVA", 116, red)
        text(1142, 230, "アサノヴァ", 76, ink, "r")
        page.resize((1200, 306), Image.Resampling.LANCZOS).save(ROOT / "docs/images" / f"{name}.png")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    thumbnails()
    weights()
    for style in ("Regular", "Bold"):
        select(style)
        sheets()
