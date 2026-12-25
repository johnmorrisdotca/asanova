"""Generate the public package metadata from both desktop and web fonts."""
import argparse
from itertools import groupby
import json
import unicodedata as ud

from fontTools.ttLib import TTFont

from pathlib import Path

FAMILY = "Asanova"
ROOT = Path(__file__).resolve().parents[1]

def package_version():
    return json.loads((ROOT / "package.json").read_text())["version"]


def unicode_ranges(points):
    """Consecutive values have the same difference from their index."""
    spans = []
    for _, group in groupby(enumerate(sorted(points)), key=lambda pair: pair[1] - pair[0]):
        values = [point for _, point in group]
        spans.append(f"U+{values[0]:04X}" + (f"-{values[-1]:04X}" if len(values) > 1 else ""))
    return ",".join(spans)


def generate():
    files = {}
    reference = None
    for weight, style in ((400, "Regular"), (700, "Bold")):
        files[weight] = {}
        for fmt in ("woff2", "ttf"):
            path = ROOT / "fonts" / f"Asanova-{style}.{fmt}"
            with TTFont(path) as font:
                assert font["OS/2"].usWeightClass == weight
                assert font["name"].getDebugName(1) == FAMILY
                points = set(font.getBestCmap())
                glyphs = len(font.getGlyphOrder())
            if reference is None:
                reference = (points, glyphs)
            assert reference == (points, glyphs), path
            files[weight][fmt] = {"path": path.relative_to(ROOT).as_posix(), "bytes": path.stat().st_size}

    yield "metadata.json", {
        "family": FAMILY, "version": package_version(), "category": "display",
        "license": "OFL-1.1", "weights": list(files), "styles": ["normal"],
        "variable": False, "characters": len(points), "glyphs": glyphs, "files": files,
    }
    yield "unicode.json", {"all": unicode_ranges(points)}
    # The page's search reads these: "a", "small tsu" and "arrow" find their characters by name.
    yield "demo/names.json", {f"{point:04X}": ud.name(chr(point)).lower() for point in sorted(points)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for name, data in generate():
        path = ROOT / name
        expected = json.dumps(data, indent=2) + "\n"
        if args.check:
            if path.read_text(encoding="utf-8") != expected:
                raise SystemExit(f"Regenerate {name} with python sources/metadata.py")
        else:
            path.write_text(expected, encoding="utf-8")
