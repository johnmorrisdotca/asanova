"""Rebuild one-page alphabet and kana proofs for the two static weights."""
from PIL import Image, ImageDraw, ImageFont, features
from pathlib import Path
from fontTools.ttLib import TTFont
from functools import lru_cache

if not features.check("raqm"):
    raise SystemExit("Pillow cannot load Raqm, so kerning would differ. See CONTRIBUTING.md.")
root = Path(__file__).resolve().parents[1]
for style in ("Regular","Bold"):
    path = root / "fonts" / f"Asanova-{style}.ttf"
    cmap = TTFont(path).getBestCmap()
    paper, ink, red = "#f7f4e9", "#101d29", "#dd3719"
    im = Image.new("RGB", (2400, 2760), paper)
    pen = ImageDraw.Draw(im)
    @lru_cache(None)
    def font(size):
        return ImageFont.truetype(path, size)

    def line(x,y,t,size,c=ink,a="ls"):
        pen.text((x,y), t, font=font(size), fill=c, anchor=a)

    line(88,211,"ASANOVA",190,red)
    line(2300,155,"アサノヴァ",107,ink,"rs")
    line(2295,223,style+"   /   "+("400" if style=="Regular" else "700"),44,ink,"rs")
    pen.rectangle((0,300,2400,863),fill=ink)
    for i,row in enumerate(("ABCDEFGHIJKLM","NOPQRSTUVWXYZ","0123456789&!?")):
        for j,ch in enumerate(row):
            line(171+171*j,475+i*160,ch,137 if ch not in "WM" else 121,paper,"ms")
    for j,(name,lo,hi) in enumerate((("Katakana",0x30A1,0x30FF),("Hiragana",0x3041,0x309F))):
        x = 93+1144*j
        line(x,981,name,60,red)
        items = [chr(cp) for cp in range(lo,hi+1) if cp in cmap and cp not in (0x3099,0x309A)]
        for row in range(10):
            y=1041+146*row
            pen.line((x,y,x+1071,y), fill="#babbb3", width=2)
            for k,ch in enumerate(items[row*10:row*10+10]):
                line(x+52+k*107,y+110,ch,min(104,int(9600/font(100).getlength(ch))),ink,"ms")
    pen.line((92,2520,2305,2520),fill=ink,width=4)
    for j,word in enumerate(("ヨコハマ", "ハヤブサ", "めぐみ", "ぱぴぷぺぽ")):
        line(357+560*j,2671,word,96,ink,"ms")
    im.save(root/"specimens"/f"Asanova-{style}-Card.png")
