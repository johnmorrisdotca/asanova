"""Write builder-data.js, the outlines, advances and pairs that builder.html draws with."""
import argparse
import json
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

from metadata import package_version

ROOT = Path(__file__).resolve().parents[1]


def read(style):
    with TTFont(ROOT / "fonts" / f"Asanova-{style}.ttf") as font:
        order = font.getGlyphOrder()
        number = {name: i for i, name in enumerate(order)}
        glyph_set = font.getGlyphSet()
        glyphs = []
        for name in order:
            pen = SVGPathPen(glyph_set, ntos=lambda v: f"{v:g}")
            # SVG counts y downward.
            glyph_set[name].draw(TransformPen(pen, (1, 0, 0, -1, 0, 0)))
            glyph = font["glyf"][name]
            box = (glyph.xMin, glyph.xMax) if glyph.numberOfContours else (0, 0)
            glyphs.append([font["hmtx"][name][0], *box, pen.getCommands()])
        kern = {
            f"{number[a]} {number[b]}": k
            for (a, b), k in sorted(font["kern"].kernTables[0].kernTable.items(), key=lambda p: (number[p[0][0]], number[p[0][1]]))
        }
        joins = {}
        for lookup in font["GSUB"].table.LookupList.Lookup:
            for table in lookup.SubTable:
                for first, ligatures in table.ligatures.items():
                    for ligature in ligatures:
                        second, = ligature.Component
                        joins[f"{number[first]} {number[second]}"] = number[ligature.LigGlyph]
        anchors = {}
        for lookup in font["GPOS"].table.LookupList.Lookup:
            if lookup.LookupType == 4:
                for table in lookup.SubTable:
                    for name, record in zip(table.BaseCoverage.glyphs, table.BaseArray.BaseRecord):
                        anchors[number[name]] = record.BaseAnchor[0].XCoordinate
        cmap = {cp: number[name] for cp, name in sorted(font.getBestCmap().items())}
        return cmap, {"glyphs": glyphs, "kern": kern, "joins": joins, "anchors": anchors}


def generate():
    weights = {}
    for weight, style in ((400, "Regular"), (700, "Bold")):
        cmap, weights[weight] = read(style)
    with TTFont(ROOT / "fonts/Asanova-Regular.ttf") as font:
        data = {
            "copyright": font["name"].getDebugName(0),
            "license": "OFL-1.1",
            "version": package_version(),
            "unitsPerEm": font["head"].unitsPerEm,
            "ascent": font["hhea"].ascent,
            "descent": -font["hhea"].descent,
            "cmap": cmap,
            "weights": weights,
        }
    return "const ASANOVA = " + json.dumps(data, separators=(",", ":")).replace("],[", "],\n[") + ";\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = ROOT / "builder-data.js"
    if args.check:
        if path.read_text(encoding="utf-8") != generate():
            raise SystemExit("Regenerate builder-data.js with python sources/builder_data.py")
    else:
        path.write_text(generate(), encoding="utf-8")
