"""Sample quadratic contours and test outline validity and pair spacing."""

from pathlib import Path
import unicodedata as ud
from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont
from shapely import LineString, MultiPolygon, Polygon, box
from shapely.affinity import rotate, scale, translate

ROOT = Path(__file__).resolve().parents[1]


class SamplePen(BasePen):
    def __init__(self):
        super().__init__(None)
        self.paths = []

    def _moveTo(self, pt):
        self.points = [pt]

    def _lineTo(self, pt):
        self.points.append(pt)

    def _qCurveToOne(self, pt1, pt2):
        start = self.points[-1]
        for i in range(1, 25):
            t = i / 24
            self.points.append(
                tuple(
                    (1 - t) ** 2 * p + 2 * (1 - t) * t * q + t * t * r
                    for p, q, r in zip(start, pt1, pt2)
                )
            )

    def _closePath(self):
        self.paths.append(Polygon(self.points))


def check(path):
    font = TTFont(path)
    contours = {}
    holes = {}
    for name, glyph in font.getGlyphSet().items():
        pen = SamplePen()
        glyph.draw(pen)
        if not pen.paths:
            continue
        for i, p in enumerate(pen.paths):
            assert p.area > 12 and p.is_valid, (name, p.area)
            for q in pen.paths[:i]:
                assert not p.boundary.intersects(q.boundary), (
                    name,
                    "crossing contours",
                )
        holes[name] = [p for p in pen.paths if any(q.contains(p) for q in pen.paths if p != q)]
        # Contact between letters is tested with the outer contours filled.
        contours[name] = MultiPolygon(
            [
                p
                for p in pen.paths
                if not any(q.contains(p) for q in pen.paths if p != q)
            ]
        )
    min_gap = 1000
    kern = font["kern"].kernTables[0].kernTable
    for (a, b), k in kern.items():
        advance = font["hmtx"][a][0] + k
        gap = contours[a].distance(translate(contours[b], xoff=advance))
        assert gap >= 35, (a, b, gap)
        min_gap = min(min_gap, gap)
    cmap = font.getBestCmap()
    six, nine = contours[cmap[0x36]], contours[cmap[0x39]]
    turned = rotate(six, 180, origin=six.envelope.centroid)
    assert turned.symmetric_difference(nine).area < six.area / 200, "9 is not 6 turned half a turn"
    ell, jay = contours[cmap[0x4C]], contours[cmap[0x4A]]
    mirrored = scale(ell, xfact=-1, origin=ell.envelope.centroid)
    mirrored = translate(mirrored, xoff=jay.bounds[0] - mirrored.bounds[0])
    assert mirrored.symmetric_difference(jay).area < ell.area / 200, "J is not L mirrored"
    tops = []
    for code in (0x45, 0x46):
        x0, y0, x1, y1 = contours[cmap[code]].bounds
        tops.append(translate(contours[cmap[code]].intersection(box(x0, y1 - 250, x1, y1)), xoff=-x0))
    assert tops[0].symmetric_difference(tops[1]).area < tops[0].area / 200, "E and F do not share their top"
    # A voicing mark stands clear of its letter, and close to the cap line.
    for code, name in cmap.items():
        parts = ud.normalize("NFD", chr(code))
        if 0x3041 <= code < 0x3100 and len(parts) == 2:
            base = contours[cmap[ord(parts[0])]]
            mark = contours[name].difference(base.buffer(1))
            assert mark.distance(base) >= 26, (chr(code), "mark too near", mark.distance(base))
            assert mark.bounds[1] < 700 and mark.bounds[3] <= 860, (chr(code), "mark too high", mark.bounds)
    # A digit's openings are read down its middle; none may close to a slit.
    for ch in "235689":
        shape = contours[cmap[ord(ch)]]
        for hole in holes[cmap[ord(ch)]]:
            shape = shape.difference(hole)
        x0, y0, x1, y1 = shape.bounds
        ink = LineString([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)]).intersection(shape)
        strokes = sorted((part.bounds[1], part.bounds[3]) for part in ink.geoms)
        openings = [upper[0] - lower[1] for lower, upper in zip(strokes, strokes[1:])]
        assert len(openings) == 2 and min(openings) >= 60, (ch, openings)
    print(
        f"{path.name} • {len(contours)} outline glyphs, {len(kern)} kerning pairs, minimum kerned gap {min_gap:.1f} units"
    )


if __name__ == "__main__":
    for style in ("Regular", "Bold"):
        check(ROOT / f"fonts/Asanova-{style}.ttf")
