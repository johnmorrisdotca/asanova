"""Validate the linked family, character coverage, metrics and text shaping."""

from io import BytesIO
from pathlib import Path
import subprocess
import sys
import unicodedata as ud
from fontTools.ttLib import TTFont
import uharfbuzz as hb
from metadata import package_version

ROOT = Path(__file__).resolve().parents[1]
coverage = set(
    ord(c)
    for c in (ROOT / "sources/coverage.txt").read_text(encoding="utf8").rstrip("\n")
)


def check(path, weight, style):
    subprocess.run([sys.executable, "-m", "ots", str(path)], check=True)
    font = TTFont(path, recalcTimestamp=False)
    cmap = font.getBestCmap()
    assert len(font.getGlyphOrder()) == 541 and len(cmap) == 881
    assert set(cmap) == coverage
    assert font["name"].getDebugName(1) == "Asanova"
    assert font["name"].getDebugName(2) == style
    assert font["name"].getDebugName(6) == "Asanova-" + style
    assert font["name"].getDebugName(5) == "Version " + package_version()
    assert abs(font["head"].fontRevision - float(package_version().rpartition(".")[0])) < 1 / 65536
    assert font["OS/2"].usWeightClass == weight
    assert font["OS/2"].fsType == 0, "the licence allows embedding"
    assert font["OS/2"].achVendID == "NONE"
    for bit, page in ((0, "cp1252"), (1, "cp1250"), (4, "cp1254"), (7, "cp1257"), (29, "mac_roman")):
        assert font["OS/2"].ulCodePageRange1 >> bit & 1, page
    assert font["OS/2"].fsSelection == (0xA0 if weight == 700 else 0xC0)
    assert font["head"].macStyle == int(weight == 700)
    assert all(i in cmap for i in range(32, 127))
    assert all(i in cmap for i in range(0x3041, 0x3100) if ud.name(chr(i), None))
    assert all(i in cmap for i in range(0xFF61, 0xFFA0))
    assert all(cmap[i] == cmap[i + 32] for i in range(65, 91))
    for key in font.getGlyphOrder():
        g = font["glyf"][key]
        if g.numberOfContours:
            assert g.yMax <= font["hhea"].ascent and g.yMin >= font["hhea"].descent, key
            assert g.xMin == font["hmtx"][key][1], key
    for c in "HIMN":
        ys = [y for _, y in font["glyf"][cmap[ord(c)]].coordinates]
        assert 0 in ys and (c == "M" or 700 in ys), (c, "stems off the baseline or cap height")
    font.flavor = None
    bits = BytesIO()
    font.save(bits)
    face = hb.Font(hb.Face(bits.getvalue()))

    def shape(text):
        b = hb.Buffer()
        b.add_str(text)
        b.guess_segment_properties()
        hb.shape(face, b)
        assert all(i.codepoint for i in b.glyph_infos), text
        return [
            (i.codepoint, p.x_advance, p.x_offset, p.y_offset)
            for i, p in zip(b.glyph_infos, b.glyph_positions)
        ]

    for cp in cmap:
        c = chr(cp)
        if c != ud.normalize("NFD", c):
            assert shape(c) == shape(ud.normalize("NFD", c)), c
    assert shape("ｳﾞｶﾞﾊﾟ") == shape("ヴガパ")
    assert shape("kamiNari") == shape("KAMINARI")
    assert (
        shape("B\u0301")[1][1:3] == (0, -shape("B")[0][1] // 2)
        or abs(shape("B\u0301")[1][2] + shape("B")[0][1] / 2) <= 1
    )
    assert shape("AV")[0][1] < shape("A")[0][1]
    actual = [
        shape(t)
        for t in (
            "ISV KAMINARI SPX-207",
            "ISV MIYAMOTO SPX-452",
            "ISV ARIAKE SPX-186",
            "カミナリ ミヤモト アリアケ",
            "あさのゔぁ アサノヴァ",
            "Ā Ă Ą Œ Æ ẞ Č Ż Ő Ș Ţ Ǻ Ȕ Í Ò",
        )
    ]
    print(path.name, "passed coverage, metrics and shaping checks.")
    return actual, cmap


if __name__ == "__main__":
    family = {}
    for style, weight in [("Regular", 400), ("Bold", 700)]:
        desktop, web = [
            check(ROOT / f"fonts/Asanova-{style}.{suffix}", weight, style)
            for suffix in ("ttf", "woff2")
        ]
        assert desktop == web
        family[style] = desktop
    assert family["Regular"][1] == family["Bold"][1]
    assert family["Regular"][0] != family["Bold"][0]
