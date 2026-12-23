"""Draw the guides' pictures of Asanova, in docs/images/, from the built fonts."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, features

if not features.check("raqm"):
    raise SystemExit("Pillow cannot load Raqm, so kerning would differ. See CONTRIBUTING.md.")
ROOT = Path(__file__).resolve().parents[1]
PAPER, INK, RED = "#f7f4e9", "#101d29", "#ef3d21"
S = 2


def picture(name, height, lines):
    """Each line is (x, baseline, text, size, style, colour) on a 1200-wide sheet."""
    page = Image.new("RGB", (1200 * S, height * S), PAPER)
    draw = ImageDraw.Draw(page)
    for x, y, text, size, style, colour in lines:
        font = ImageFont.truetype(ROOT / f"fonts/Asanova-{style}.ttf", size * S)
        draw.text((x * S, y * S), text, anchor="ls", font=font, fill=colour)
    page.resize((1200, height), Image.Resampling.LANCZOS).save(ROOT / "docs/images" / name)


picture("story-alphabet.png", 500, [
    (50, 105, "ABCDEFGHIJKLM", 82, "Bold", RED),
    (50, 205, "NOPQRSTUVWXYZ", 82, "Bold", RED),
    (50, 290, "0123456789  & @ # ?", 60, "Regular", INK),
    (50, 375, "あいうえお かきくけこ さしすせそ", 60, "Regular", INK),
    (50, 455, "アイウエオ カキクケコ サシスセソ", 60, "Regular", INK),
])

pairs = [(50, "BPR"), (370, "JL"), (590, "69"), (810, "EF"), (1030, "OQ")]
picture("story-pairs.png", 460, [
    *[(x, 130, text, 76, "Regular", INK) for x, text in pairs],
    *[(x, 260, text, 76, "Bold", INK) for x, text in pairs],
    (50, 400, "&  R&D", 90, "Regular", RED),
    (640, 400, "&  R&D", 90, "Bold", RED),
])
