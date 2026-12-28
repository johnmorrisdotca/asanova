"""Asanova • Original display outlines. Run from any location."""

from pathlib import Path
import unicodedata as ud
from fontTools.fontBuilder import FontBuilder
from fontTools.svgLib.path import parse_path
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.ttLib import newTable
from fontTools.ttLib.tables._k_e_r_n import KernTable_format_0
import pathops as sk
from metadata import package_version

ROOT = Path(__file__).resolve().parents[1]
FAMILY = "Asanova"
COPYRIGHT = "Copyright 2026 The Asanova Project Authors"
LICENSE = "This Font Software is licensed under the SIL Open Font License, Version 1.1. This license is available with a FAQ at https://openfontlicense.org"
CAP = 700
WEIGHT = 150
KANA = 150, 176
BOLD = False
regular_extents = {}
# Wider bowls and longer returns retain the apertures in the heavier master.
# The stems of M and N run past the cap height and baseline, because register()
# scales their taller curves back to the height of the regular master.
heavy_paths = {
    "2": "M36 75 H402 C598 75 640 262 470 312 L195 382 Q75 412 75 530 V625 H655",
    "5": "M597 75 H92 V344 H382 C659 344 659 625 382 625 H10",
    "6": "M577 75 H374 C190 75 75 160 75 330 V414 Q75 625 303 625 H377 C639 625 639 344 377 344 H86",
    "B": "M-22 75 H408 C630 75 630 350 408 350 H75 V625 H438 C676 625 676 350 438 350",
    "D": "M75 723 V75 H312 C716 75 716 625 312 625 H75",
    "F": "M624 75 H228 C130 75 75 128 75 223 V723 M76 362 H571",
    "M": "M75 726 V182 C75 28 259 21 307 153 L459 570 C494 665 543 665 578 570 L730 153 C778 21 962 28 962 182 V726",
    "N": "M75 725 V175 C75 48 215 19 276 137 L480 557 C541 675 681 646 681 519 V-31",
    "P": "M-22 75 H447 C669 75 669 350 447 350 H75 V723",
    "S": "M633 75 H230 C46 75 8 249 171 300 L482 397 C675 457 642 625 442 625 H10",
    "Z": "M26 75 H523 C666 75 692 181 568 247 L138 454 C13 516 41 625 184 625 H767",
    "『": "M413 -57 H61 V427 M413 77 H195 V427",
    "』": "M17 757 H369 V273 M17 623 H235 V273",
    "た": "M36 167 Q230 167 400 135 M270 -2 Q218 359 66 635 M462 358 Q574 329 704 347 M398 490 Q300 665 712 609",
    "す": "M20 142 Q360 134 737 136 M463 -11 V459 C463 520 409 569 342 569 C275 569 221 520 221 459 C221 398 275 349 342 349 C409 349 463 398 463 459 C463 600 325 708 88 730",
}



# Each drawing is an SVG centre line in a y-down space. The Latin baseline
# is y=700. Shapes are stroked before trimming and removing overlaps.
def stroke(d, weight=WEIGHT, gain=None):
    line = sk.Path()
    parse_path(d, line.getPen())
    if weight:
        if BOLD:
            if gain is None:
                gain=1.30 if weight>=138 else 1.235 if weight>=104 else 1.17
            weight=round(weight*gain)
        line.stroke(weight, sk.LineCap.BUTT_CAP, sk.LineJoin.ROUND_JOIN, 4)
    line.convertConicsToQuads(0.15)
    return line


def merge(*paths):
    p = sk.Path()
    for part in paths:
        p.addPath(part)
    return sk.simplify(p)


def trim(path, top=0, bottom=700):
    clip = stroke(f"M-500 {top}H1800V{bottom}H-500Z", 0)
    return sk.op(path, clip, sk.PathOp.INTERSECTION)


def ellipse(x, y, r, weight=0):
    c = 0.55228475 * r
    return stroke(
        f"M{x-r} {y} c0 {-c} {r-c} {-r} {r} {-r} s{r} {r-c} {r} {r} s{c-r} {r} {-r} {r} s{-r} {c-r} {-r} {-r}Z",
        weight,
    )


drawings = {}
chars = {}


def register(ch, path, sides=44, advance=None):
    if isinstance(path, str):
        path = stroke(heavy_paths.get(ch,path) if BOLD else path)
    left, right = (sides, sides) if isinstance(sides, int) else sides
    x0, y0, x1, y1 = path.bounds
    # Hold each drawing on the same baseline and overshoot through the
    # weight change. Composite letters inherit the metrics of their base.
    if not BOLD:
        regular_extents[ch]=(y0,y1)
    elif advance is None and y1>y0 and ch in regular_extents:
        y_min,y_max=regular_extents[ch]
        if y1-y0>350:
            scale=(y_max-y_min)/(y1-y0)
            path=path.transform(1,0,0,scale,0,y_min-y0*scale)
        x0,y0,x1,y1=path.bounds
    width = advance if advance is not None else round(x1 - x0 + left + right)
    name = ch if ch == ".notdef" else "space" if ch == " " else ("uni%04X" % ord(ch))
    drawings[name] = (path.transform(1, 0, 0, -1, left - x0, CAP), width)
    if ch != ".notdef":
        chars[ch] = name


def alias(ch, src):
    chars[ch] = chars[src]


def latin():
    arch = trim(stroke("M68 766 L284 151 C326 30 463 30 505 151 L721 766" if BOLD else "M86 758 L298 151 C336 38 453 38 491 151 L703 758"), -70, 700)
    register("A", arch, 22)
    # B, P and R are one stroke: the top bar starts free at the left, rounds
    # the loop, comes back and turns down into the stem.
    loop = "M0 75 H426 C637 75 637 350 426 350 H75"
    register("B", "M0 75 H387 C598 75 598 350 387 350 H75 V625 H417 C646 625 646 350 417 350", (53, 36))
    register("C", "M623 75 H352 C-21 75 -21 625 352 625 H623", (32, 32))
    register("D", "M75 700 V75 H294 C681 75 681 625 294 625 H75", (53, 32))
    register(
        "E",
        "M624 75 H228 C130 75 75 128 75 223 V477 C75 572 130 625 228 625 H624 M79 350 H571",
        (43, 34),
    )
    register("F", "M624 75 H228 C130 75 75 128 75 223 V700 M76 362 H571", (49, 23))
    register("G", "M655 75 H353 C-21 75 -21 625 353 625 H604 V363 H344", (32, 44))
    register("H", "M75 0 V700 M75 350 H594 M594 0 V700", 53)
    register("I", "M75 0 V700", 60)
    register("J", "M488 0 V470 Q488 625 327 625 H0", (21, 50))
    # K's leg is R's leg and its arm the mirror of it. They meet in a
    # curve as round as the tip of A, bedded in the stem.
    register(
        "K",
        trim(
            merge(
                stroke("M75 0 V700"),
                stroke("M679 -116 L314 209 Q156 350 314 491 L679 816" if BOLD else "M657 -109 L268 229 Q128 350 268 471 L657 809", 138),
            )
        ),
        (53, 21),
    )
    register("L", "M75 0 V470 Q75 625 236 625 H563", (50, 21))
    register(
        "M",
        "M75 700 V170 C75 47 224 33 265 151 L415 592 C435 652 481 652 501 592 L651 151 C692 33 841 47 841 170 V700",
        53,
    )
    register(
        "N",
        "M75 700 V157 C75 58 183 39 234 133 L461 567 C512 661 620 642 620 543 V0",
        53,
    )
    oval = stroke("M352 68 C-21 68 -21 632 352 632 C725 632 725 68 352 68 Z")
    register("O", oval, 32)
    register("P", loop + " V700", (53, 24))
    register("Q", merge(oval, stroke("M573 500 L697 658", 138)), 32)
    # R's leg leaves from the stem, where the loop turns down.
    register(
        "R",
        trim(
            merge(
                stroke(heavy_paths["P"] if BOLD else loop + " V700"),
                stroke("M172 350 L775 905" if BOLD else "M150 350 L790 905", 138),
            ),
            -50,
            723 if BOLD else 700,
        ),
        (53, 21),
    )
    register(
        "S",
        "M579 75 H220 C65 75 25 242 160 284 L465 386 C625 439 587 625 418 625 H23",
        33,
    )
    register("T", "M0 75 H658 M329 75 V700", 25)
    register("U", "M75 0 V362 C75 720 616 720 616 362 V0", 49)
    register("V", arch.transform(1, 0, 0, -1, 0, 700), 22)
    register(
        "W",
        trim(
            stroke(
                "M63 -57 L195 541 C223 667 382 667 423 541 L562 150 C586 75 658 75 682 150 L821 541 C862 667 1021 667 1049 541 L1181 -57" if BOLD else "M63 -57 L195 557 C218 662 345 655 373 557 L500 125 C521 52 574 52 595 125 L722 557 C750 655 877 662 900 557 L1032 -57"
            ),
            0,
            780,
        ),
        22,
    )
    register("X", trim(stroke("M24 -61 L656 761 M656 -61 L24 761", 146)), 22)
    register("Y", trim(stroke("M34 -56 L344 374 L654 -56 M344 374 V700")), 22)
    register(
        "Z",
        "M26 75 H482 C589 75 613 177 528 244 L119 461 C36 517 55 625 166 625 H676",
        32,
    )
    for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        alias(c.lower(), c)
    register(
        "0",
        stroke(
            "M319 68 C-8 68 -8 632 319 632 C646 632 646 68 319 68 Z"
        ),
        39,
    )
    register("1", "M0 75 H100 Q201 75 201 176 V700", (36, 65))
    register(
        "2", "M36 75 H382 C578 75 611 275 450 340 L181 433 Q75 472 75 573 V625 H632", 34
    )
    register(
        "3",
        "M18 75 H391 C607 75 607 344 391 344 H259 M391 344 H416 C647 344 647 625 416 625 H11",
        36,
    )
    register(
        "4",
        trim(stroke("M262 -52 L97 342 C42 454 94 491 175 491 H515 M515 0 V700" if BOLD else "M284 -52 L97 342 C42 454 94 491 175 491 H473 M473 0 V700")),
        (32, 50),
    )
    register("5", "M575 75 H92 V322 H382 C659 322 659 625 382 625 H10", 36)
    register(
        "6",
        "M555 75 H374 C190 75 75 160 75 330 V414 Q75 625 303 625 H377 C639 625 639 307 377 307 H86",
        37,
    )
    register("7", trim(stroke("M0 75 H437 Q590 75 521 217 L190 769"),-50,700), 35)
    register(
        "8",
        "M233 344 C27 344 27 75 233 75 H365 C571 75 571 344 365 344 Z M233 344 H365 C603 344 603 625 365 625 H233 C-5 625 -5 344 233 344Z",
        38,
    )
    register(
        "9",
        stroke(
            heavy_paths["6"]
            if BOLD
            else "M555 75 H374 C190 75 75 160 75 330 V414 Q75 625 303 625 H377 C639 625 639 307 377 307 H86"
        ).transform(-1, 0, 0, -1, 650, 700),
        37,
    )
    register("-", "M0 350 H364", 55)
    for c in "  　":
        register(c, sk.Path(), 0, {" ": 320, " ": 175, "　": 1000}[c])
    alias("\u00a0", " ")
    register(".notdef", stroke("M50 50 H520 V650 H50Z M50 50 L520 650", 56), 54)


def kana():
    outlines = kata()
    outlines.update(hira())
    wider = 1.055 if BOLD else 1
    for ch, d in outlines.items():
        if BOLD:
            d = outlines[ch] = heavy_paths.get(ch, d)
        path = stroke(d, THIN.get(ch, KANA)[BOLD], 1)
        register(ch, path.transform(wider, 0, 0, 1) if BOLD else path, 53)
    for small, base in zip(
        "ァィゥェォッャュョヮヵヶぁぃぅぇぉっゃゅょゎゕゖ",
        "アイウエオツヤユヨワカケあいうえおつやゆよわかけ",
    ):
        path = stroke(outlines[base], SMALL.get(small, (170, 199))[BOLD], 1)
        register(small, path.transform(0.76 * wider, 0, 0, 0.76, 0, 165), 57)
    voiced()


# Where the voicing mark of each kana sits, in the Regular and in the Bold: how
# far its right edge passes the right edge of the letter, and its top below the
# cap line. Each is as low and as near as its letter lets it be.
VOICING = {
    "か": ((176, -45), (202, -45)), "き": ((216, -15), (232, -25)), "く": ((262, -40), (284, -40)), "け": ((176, -110), (200, -130)), "こ": ((232, -55), (256, -55)),
    "さ": ((-30, -145), (-12, -155)), "し": ((-24, 0), (-24, 0)), "す": ((60, -160), (92, -160)), "せ": ((160, -128), (186, -143)), "そ": ((218, -40), (252, -40)),
    "た": ((-24, 0), (-24, 0)), "ち": ((230, -16), (238, -16)), "つ": ((40, -85), (44, -90)), "て": ((266, -65), (288, -65)), "と": ((-24, -115), (-24, -135)),
    "は": ((232, -30), (240, -30)), "ひ": ((136, -62), (153, -63)), "ふ": ((32, -5), (38, -5)), "へ": ((-12, 0), (0, -5)), "ほ": ((232, 0), (246, 0)),
    "う": ((144, -35), (144, -35)), "ゝ": ((44, -35), (54, -45)),
    "カ": ((-24, -110), (-24, -120)), "キ": ((-24, -105), (-24, -120)), "ク": ((200, -115), (210, -130)), "ケ": ((-24, -120), (-24, -135)), "コ": ((184, -100), (194, -110)),
    "サ": ((184, -100), (206, -115)), "シ": ((-24, -45), (-24, -45)), "ス": ((156, -25), (174, -25)), "セ": ((-24, -125), (-24, -140)), "ソ": ((266, -110), (290, -110)),
    "タ": ((204, -115), (218, -130)), "チ": ((188, -20), (206, -20)), "ツ": ((258, -100), (280, -100)), "テ": ((236, -56), (258, -56)), "ト": ((-24, 0), (-24, 0)),
    "ハ": ((95, -20), (113, -20)), "ヒ": ((200, -60), (216, -60)), "フ": ((248, -65), (268, -65)), "ヘ": ((-4, 0), (8, 0)), "ホ": ((216, -15), (232, -13)),
    "ウ": ((92, -122), (92, -142)), "ワ": ((176, -120), (182, -130)), "ヰ": ((224, -75), (252, -75)), "ヱ": ((212, -95), (224, -115)), "ヲ": ((227, -80), (249, -80)), "ヽ": ((36, -30), (44, -50)),
}


def voiced():
    # Both marks are drawn with their right edge at 0 and their top at 0.
    second = 148 if BOLD else 134
    daku = stroke(f"M0 0 L46 140 M{second} 0 L{second + 46} 140", 82 if BOLD else 84)
    handa = ellipse(0, 0, 84 if BOLD else 80, 65 if BOLD else 68)
    daku, handa = [m.transform(1, 0, 0, 1, -m.bounds[2], -m.bounds[1]) for m in (daku, handa)]
    for cp in range(0x3041, 0x3100):
        c = chr(cp)
        dec = ud.normalize("NFD", c)
        if len(dec) == 2 and dec[0] in chars and dec[1] in "゙゚":
            base, width = drawings[chars[dec[0]]]
            base = base.transform(1, 0, 0, -1, 0, CAP)
            left, _, right, _ = base.bounds
            past, top = VOICING[dec[0]][BOLD]
            mark = (daku if dec[1] == "゙" else handa).transform(1, 0, 0, 1, right + past, top)
            register(c, merge(base, mark), round(left), max(width, round(right + past + 36)))
    # A mark on its own stands at the cap line. The combining forms wait above
    # it, clear of any letter that has no drawing of its own with the mark.
    for ch, mark in [("゙", daku), ("゚", handa), ("゛", daku), ("゜", handa)]:
        if ud.combining(ch):
            mark = mark.transform(1, 0, 0, 1, -5, -42 - mark.bounds[3])
            register(ch, mark, round(mark.bounds[0]), 0)
        else:
            register(ch, mark, 44)


# The kana that are drawn thinner than the others of their weight, to keep
# their counters open: the stroke in the Regular and in the Bold.
THIN = {
    "セ": (150, 172), "チ": (150, 170), "テ": (150, 174), "ホ": (150, 166), "ラ": (150, 166), "ル": (150, 170), "あ": (132, 146),
    "え": (150, 164), "お": (150, 164), "か": (150, 168), "き": (150, 170), "す": (144, 162), "せ": (150, 167), "た": (150, 170),
    "な": (150, 162), "ぬ": (130, 148), "ね": (142, 158), "は": (150, 170), "ふ": (150, 168), "ほ": (128, 138), "ま": (128, 134),
    "み": (150, 164), "む": (150, 170), "め": (140, 154), "も": (150, 172), "よ": (150, 170), "る": (128, 138), "ゐ": (130, 144),
    "ゑ": (94, 104), "を": (136, 149),
}
# Small kana are drawn at 0.76 of full size. Their stroke before the scaling is
# 170 in the Regular and 199 in the Bold; these take less.
SMALL = {
    "ォ": (170, 185), "ッ": (170, 188), "ぁ": (134, 144), "ぅ": (170, 179), "ぇ": (158, 164), "ぉ": (148, 158), "ゃ": (164, 181),
    "ゅ": (156, 170), "ょ": (158, 167), "ゕ": (158, 168), "ㇱ": (168, 179), "ㇴ": (168, 176), "ㇵ": (170, 192), "ㇹ": (154, 166),
    "ㇻ": (154, 165), "ㇽ": (160, 169), "ァ": (170, 193), "ョ": (170, 193), "ゖ": (170, 193), "ゎ": (170, 193),
}


def kata():
    return {
        "ア": "M44 94 H596 C756 94 700 330 478 372 M306 254 V344 Q306 573 85 639",
        "イ": "M684 42 C547 222 329 344 36 392 M440 242 V699",
        "カ": "M39 180 H559 Q675 180 655 305 L619 544 Q604 631 511 631 H418 M320 0 C317 325 248 512 52 637",
        "ケ": "M253 13 Q212 269 47 371 M199 167 H730 M514 168 Q507 559 188 644",
        "ト": "M152 0 V700 M151 244 Q395 275 658 426",
        "ナ": "M37 214 H732 M438 0 V229 Q438 568 111 643",
        "ミ": "M105 72 Q353 72 624 140 M134 320 Q335 320 575 380 M67 560 Q345 560 668 654",
        "モ": "M80 95 H682 M31 343 H739 M293 98 V505 Q293 622 418 622 H681",
        "ヤ": "M22 277 L580 158 C730 126 680 270 566 396 M180 26 L328 691",
        "リ": "M138 17 V385 M611 11 V283 Q611 590 222 645",
        "ウ": "M385 -10 V142 M87 356 V153 H536 Q715 153 649 333 Q555 611 205 637",
        "エ": "M73 105 H677 M375 105 V595 M31 595 H719",
        "オ": "M38 182 H725 M535 0 V549 Q535 648 440 648 H372 M474 190 Q333 445 43 556",
        "キ": "M56 178 H675 M24 448 H721 M299 0 L455 703",
        "ク": "M302 9 C246 138 161 249 45 313 M244 113 H565 Q714 113 646 280 Q520 588 128 641",
        "コ": "M60 100 H488 Q662 100 662 266 V602 H60",
        "サ": "M19 189 H732 M198 10 V414 M558 9 V281 Q558 586 206 643",
        "シ": "M103 47 L340 132 M45 284 L278 366 M77 630 Q542 616 676 185",
        "ス": "M76 99 H502 Q647 99 566 249 Q414 519 47 628 M433 411 Q574 462 716 640",
        "セ": "M21 241 L604 161 C745 142 655 275 545 400 M203 0 V464 Q203 618 376 618 H693",
        "ソ": "M91 48 L237 304 M662 30 Q626 519 185 640",
        "タ": "M308 9 Q210 221 43 314 M251 109 H578 Q718 109 648 270 Q516 578 124 637 M366 336 L504 500",
        "チ": "M608 50 Q433 120 85 120 M29 354 H724 M421 90 V340 Q421 570 112 642",
        "ツ": "M70 75 L165 309 M324 29 L410 261 M694 67 Q666 539 192 640",
        "テ": "M87 74 H667 M24 312 H725 M434 312 Q434 590 104 642",
        "ニ": "M80 124 H671 M30 576 H721",
        "ヌ": "M86 88 H543 Q699 88 610 252 Q445 539 68 636 M156 325 Q456 416 678 629",
        "ネ": "M367 -4 V151 M64 155 H519 Q662 155 542 276 Q347 459 33 521 M384 394 V704 M440 370 L718 518",
        "ノ": "M611 15 Q453 381 118 644",
        "ハ": "M249 36 Q171 357 48 637 M485 52 Q613 336 703 640",
        "ヒ": "M117 0 V455 Q117 613 291 613 H671 M114 298 Q470 255 642 149",
        "フ": "M53 98 H535 Q730 98 602 276 Q416 505 143 639",
        "ヘ": "M44 387 L234 153 Q307 65 395 161 L718 549",
        "ホ": "M40 187 H708 M380 0 V702 M154 358 Q140 512 44 615 M606 358 Q630 512 716 611",
        "マ": "M28 113 H574 C826 113 572 413 369 489 M180 336 L516 658",
        "ム": "M342 35 L109 503 Q46 622 202 622 H675 L506 297",
        "メ": "M615 24 Q389 380 71 637 M115 227 L691 595",
        "ユ": "M99 141 H460 Q620 141 592 301 L537 585 M28 590 H725",
        "ヨ": "M73 90 H497 Q661 90 661 247 V453 Q661 610 497 610 H73 M91 350 H660",
        "ラ": "M96 59 H657 M41 290 H554 Q737 290 612 449 Q467 630 151 640",
        "ル": "M224 43 V241 Q224 514 51 633 M455 0 V539 Q455 705 596 578 Q699 487 717 318",
        "レ": "M120 17 V517 Q120 691 294 619 Q558 517 678 219",
        "ロ": "M101 103 H484 Q654 103 654 264 V595 H270 Q101 595 101 434 Z",
        "ワ": "M87 353 V106 H516 Q700 106 649 300 Q568 596 198 640",
        "ヰ": "M61 157 H688 M197 156 V432 M26 438 H724 M496 0 V700",
        "ヱ": "M64 118 H544 Q693 118 579 262 Q552 297 508 323 M316 270 V584 M29 589 H720",
        "ヲ": "M52 90 H523 Q683 90 646 259 Q568 590 174 638 M81 329 H618",
        "ン": "M74 82 Q210 108 343 199 M66 627 Q559 607 691 157",
    }


def hira():
    return {
        "あ": "M62 106 Q340 110 650 72 M283 -21 C283 40 280 95 273 149 Q234 444 322 611 M582 319 C444 611 72 782 72 516 C72 386 240 305 455 305 C784 305 780 603 585 646",
        "い": "M94 58 Q74 313 145 471 C211 619 278 636 363 455 M505 97 Q652 227 676 505",
        "う": "M208 55 L532 83 M82 358 C330 306 640 274 626 453 Q608 618 222 650",
        "え": "M200 53 L532 80 M71 333 L500 307 Q600 301 520 361 L69 644 M312 492 Q446 407 462 531 Q474 626 579 626 H740",
        "お": "M40 125 Q180 126 290 117 M290 -1 V497 C290 680 30 652 54 504 C76 390 290 328 480 328 C620 328 702 395 702 479 C702 592 590 636 425 623 M596 54 L724 161",
        "か": "M30 236 L335 190 Q476 172 444 401 L424 514 Q396 687 252 606 M292 -4 Q230 375 54 624 M612 98 Q708 188 740 371",
        "き": "M100 86 Q345 88 610 54 M40 326 Q385 326 680 278 M325 50 Q390 226 500 474 M150 492 C150 588 218 655 330 661 Q460 667 600 651",
        "く": "M562 48 L212 292 Q126 350 211 411 L562 653",
        "け": "M111 22 Q45 353 116 646 M260 204 Q470 204 716 169 M548 -4 V349 Q548 572 332 642",
        "こ": "M119 131 Q340 96 617 130 M168 352 Q-59 641 663 568",
        "さ": "M48 196 Q348 196 696 128 M338 8 Q386 173 562 405 M169 395 Q-9 688 590 632",
        "し": "M177 1 V382 C177 715 526 668 665 358",
        "す": "M20 126 Q360 118 737 120 M463 -11 V427 C463 488 409 537 344 537 C279 537 225 488 225 427 C225 366 279 317 344 317 C409 317 463 366 463 427 C463 570 320 672 85 692",
        "せ": "M25 224 L720 150 M204 32 V473 Q204 648 390 648 H651 M540 -2 V318 Q540 420 392 414",
        "そ": "M127 70 L526 54 Q594 53 523 100 L91 361 Q48 384 106 376 L694 334 M616 341 C295 396 136 642 586 650",
        "た": "M36 167 Q230 167 400 135 M270 -2 Q218 359 66 635 M462 358 Q574 329 704 347 M390 504 Q306 664 712 609",
        "ち": "M41 160 Q337 160 670 94 M283 -21 C283 30 271 88 255 142 Q213 290 148 439 C332 355 652 301 652 476 C652 628 424 681 233 642",
        "つ": "M29 234 Q236 175 410 175 C820 175 756 579 186 583",
        "て": "M39 174 L699 105 M585 117 C244 187 47 591 570 625",
        "と": "M173 27 Q191 208 274 313 M638 160 C108 275 -213 686 692 594",
        "な": "M36 169 Q200 171 400 140 M262 0 Q204 266 94 365 M566 92 L712 189 M520 286 V523 C520 674 264 678 278 538 C288 388 480 330 726 582",
        "に": "M137 31 Q59 344 127 660 M305 139 Q470 106 676 133 M360 395 Q250 661 700 588",
        "ぬ": "M100 44 Q190 334 338 563 M510 -6 C480 256 225 745 95 575 C-22 423 130 127 410 127 C650 127 745 255 745 400 C745 566 650 650 530 650 C430 650 398 604 398 548 C398 474 448 428 520 428 Q609 428 697 519",
        "ね": "M28 204 L209 172 M199 -3 V701 M28 566 C240 120 652 10 652 340 C652 574 612 644 522 644 C446 644 415 598 415 532 C415 436 470 380 540 380 Q658 380 748 577",
        "の": "M409 132 C388 400 222 737 92 480 C16 326 150 114 392 114 C760 114 800 559 460 620",
        "は": "M94 26 Q26 351 81 652 M240 172 L740 142 M540 0 V500 C540 686 296 690 296 536 C296 346 520 346 740 590",
        "ひ": "M32 155 L263 121 C-209 817 793 816 561 112 Q636 240 722 328",
        "ふ": "M215 66 Q400 80 520 175 M330 104 C502 366 420 739 245 600 M172 372 Q122 501 36 578 M627 341 Q712 419 750 553",
        "へ": "M38 393 L227 163 Q308 63 401 174 Q592 405 733 514",
        "ほ": "M92 21 Q26 334 88 651 M236 60 L716 44 M216 261 L740 247 M530 48 V525 C530 686 271 692 271 556 C271 417 520 408 745 606",
        "ま": "M52 88 L690 66 M72 283 L668 263 M420 -18 V542 C420 702 108 702 108 568 C108 432 410 432 700 616",
        "み": "M80 95 L380 74 C345 320 280 648 118 590 C-25 536 45 310 262 310 Q480 310 745 488 M622 217 Q614 556 436 645",
        "む": "M36 113 Q160 114 300 104 M300 -15 V470 C300 630 55 630 55 470 C55 310 300 310 300 470 C300 610 320 648 480 648 Q726 648 646 400 M178 590 C252 590 312 648 480 648 M560 55 L712 186",
        "め": "M100 44 Q172 286 290 480 M510 -6 C480 256 225 745 95 575 C-22 423 130 127 410 127 C760 127 800 551 480 632",
        "も": "M51 131 Q252 172 560 152 M34 379 Q229 417 520 388 M321 -5 C276 327 90 640 440 640 Q740 640 672 330",
        "や": "M22 321 Q345 172 520 161 C800 141 750 500 484 430 M141 85 L362 687 M372 21 L440 154",
        "ゆ": "M70 79 Q46 280 105 472 C209 225 410 110 512 110 C626 110 700 190 700 300 C700 425 620 500 512 500 L410 496 M456 -7 Q502 480 270 645",
        "よ": "M395 -4 V490 C395 672 90 676 90 522 C90 322 420 322 705 566 M397 177 L655 148",
        "ら": "M210 55 L492 96 M148 221 L110 435 C290 322 660 282 660 466 Q660 650 217 636",
        "り": "M172 32 Q140 221 182 376 L276 247 M543 12 Q662 565 219 640",
        "る": "M105 60 L505 44 Q605 40 520 94 L82 345 M82 345 C300 205 700 150 700 430 C700 600 610 658 480 658 C330 658 250 640 250 566 C250 480 325 446 395 446 C465 446 500 520 505 626",
        "れ": "M27 213 L228 171 M229 -4 V701 M37 562 C345 15 632 56 574 330 L539 502 C511 657 611 647 734 544",
        "ろ": "M116 105 L511 83 Q603 78 520 132 L68 453 C344 279 661 206 661 436 Q661 664 205 638",
        "わ": "M36 198 L234 169 M234 -4 V679 M43 555 C398 -57 693 110 693 334 Q693 600 405 624",
        "ゐ": "M95 70 L362 52 C332 310 235 688 105 558 C-36 418 122 238 400 228 C630 218 742 300 742 438 C742 584 655 660 545 660 C490 660 462 618 462 562 C462 496 500 450 562 450 Q650 450 722 482",
        "ゑ": "M150 45 L505 29 L118 295 C350 138 672 108 668 267 C664 450 250 492 242 362 C238 235 425 205 460 401 L464 606 M38 690 Q150 536 262 662 Q300 694 345 664 Q455 556 565 648 Q625 694 715 660",
        "を": "M50 109 Q346 111 620 70 M306 -20 C306 40 285 92 259 146 Q190 278 62 400 C270 278 440 278 440 420 M712 275 C190 419 50 746 702 632",
        "ん": "M349 29 L62 673 M158 457 Q399 171 424 481 C441 707 666 670 715 349",
    }


def punctuation():
    # Roman punctuation and common signs
    for ch, d in {
        "!": "M0 0 V455 M0 549 V700",
        '"': "M0 0 V251 M216 0 V251",
        "#": "M266 0 L132 700 M568 0 L434 700 M62 211 H676 M5 485 H619",
        "$": "M554 117 H205 C36 117 39 311 205 330 L395 355 C560 376 553 583 394 583 H16 M295 -85 V780",
        "%": "M628 -32 L92 732",
        "'": "M0 0 V251",
        "(": "M316 -53 C-12 54 -12 647 316 753",
        ")": "M58 -53 C386 54 386 647 58 753",
        "*": "M221 -9 V425 M25 104 L415 328 M25 328 L415 104",
        "+": "M26 350 H547 M286 89 V611",
        ",": "M144 531 V597 Q144 730 49 789",
        "/": "M480 -55 L91 755",
        ":": "M76 161 V314 M76 547 V700",
        ";": "M145 161 V314 M145 531 V597 Q145 730 50 789",
        "<": "M507 87 L59 350 L507 613",
        "=": "M13 220 H564 M13 480 H564",
        ">": "M47 87 L495 350 L47 613",
        "?": "M45 77 H344 C537 77 549 301 376 337 Q246 363 246 465 M246 552 V702",
        "@": "M650 276 L620 434 C595 569 831 524 831 303 C831 -91 71 -44 71 377 Q71 711 603 667 M641 299 C561 137 359 192 359 378 C359 530 535 558 624 406",
        "[": "M268 -28 H71 V727 H268",
        "]": "M41 -28 H238 V727 H41",
        "\\": "M91 -55 L480 755",
        "^": "M49 316 L246 28 L443 316",
        "_": "M0 792 H595",
        "`": "M48 -49 L201 111",
        "{": "M361 -40 Q165 -40 165 105 V204 Q165 350 26 350 Q165 350 165 496 V595 Q165 740 361 740",
        "|": "M78 -61 V760",
        "}": "M26 -40 Q222 -40 222 105 V204 Q222 350 361 350 Q222 350 222 496 V595 Q222 740 26 740",
        "~": "M22 412 C178 143 418 560 575 286",
        "–": "M0 350 H597",
        "—": "M0 350 H886",
        "×": "M81 146 L489 554 M81 554 L489 146",
        "¥": "M43 35 L319 370 L595 35 M319 370 V700 M67 350 H571 M67 536 H571",
        "€": "M624 52 H437 C36 52 36 648 437 648 H624 M48 244 H529 M48 447 H529",
        "‘": "M164 -46 Q69 12 69 146 V210",
        "’": "M144 -7 V57 Q144 190 49 249",
        "“": "M164 -46 Q69 12 69 146 V210 M384 -46 Q289 12 289 146 V210",
        "”": "M144 -7 V57 Q144 190 49 249 M364 -7 V57 Q364 190 269 249",
        "、": "M11 535 L190 678",
        "ー": "M26 350 H712",
        "「": "M322 -22 H61 V448",
        "」": "M17 721 H278 V251",
        "『": "M413 -57 H61 V427 M413 64 H182 V427",
        "』": "M17 757 H369 V273 M17 636 H248 V273",
        "【": "M312 -56 Q42 350 312 756 M213 -56 Q-57 350 213 756",
        "】": "M74 -56 Q344 350 74 756 M173 -56 Q443 350 173 756",
        "〈": "M281 -60 L70 350 L281 760",
        "〉": "M48 -60 L259 350 L48 760",
        "《": "M281 -60 L70 350 L281 760 M487 -60 L276 350 L487 760",
        "》": "M48 -60 L259 350 L48 760 M254 -60 L465 350 L254 760",
        "〜": "M29 429 C259 93 507 608 739 273",
        "゠": "M11 235 H586 M11 465 H586",
        "ヽ": "M94 138 Q271 236 437 383",
        "ゝ": "M68 91 Q181 241 378 312 Q89 306 132 562",
        "々": "M286 16 Q240 186 54 371 M219 150 H542 Q701 150 598 286 Q503 423 366 517 M209 424 L531 658",
        "〆": "M170 135 Q276 193 290 290 M675 48 C415 411 126 780 92 508 C49 188 589 43 671 258 Q739 450 473 652",
        "→": "M30 350 H727 M446 78 L728 350 L446 622",
        "←": "M728 350 H31 M312 78 L30 350 L312 622",
        "↓": "M379 7 V693 M107 411 L379 693 L651 411",
        "↑": "M379 693 V7 M107 289 L379 7 L651 289",
    }.items():
        w = 135
        if ch in "#$€¥*<>~〈〉《》→←↑↓":
            w = 105
        if ch in "@%『』":
            w = 79
        gain = None
        if ch in "、ー゠々〆ゝヽ":
            w, gain = KANA[BOLD], 1
        if ch in "!?;:,":
            w = 148
        p = stroke(heavy_paths.get(ch, d) if BOLD else d, w, gain)
        if ch == "%":
            p = merge(p, ellipse(147, 152, 110, w), ellipse(570, 553, 110, w))
        register(ch, p, 62)
    # The ampersand is one continuous line at letter weight. Only its leg is
    # cut at the baseline; the bowls keep their round bottom.
    leg, bowls = (
        ("M670 860 C610 792 259 363 167 291", "M167 291 C56 173 147 49 260 48 C382 47 460 199 351 292 C316 311 277 333 162 392 C-1 508 125 654 260 654 C391 654 433 570 483 521")
        if BOLD
        else ("M607 765 C580 736 218 334 148 264", "M148 264 C57 173 132 77 224 76 C324 75 388 193 299 265 C270 288 238 317 144 391 C10 497 114 629 224 629 C332 629 366 553 407 508")
    )
    bowls = stroke(bowls)
    foot = 700
    if BOLD:
        r0, r1 = regular_extents["&"]
        y0, y1 = bowls.bounds[1], bowls.bounds[3]
        foot = y0 + (700 - r0) * (y1 - y0) / (r1 - r0)
    register("&", merge(bowls, trim(stroke(leg), -50, foot)), (40, 30))
    register(".", stroke("M70 548 V700", 153), 63)
    register("。", ellipse(126, 586, 92, 76), 54)
    register("・", ellipse(80, 350, 91), 107)
    register("•", ellipse(110, 350, 121), 82)
    register("°", ellipse(99, 108, 98, 73), 55)
    register("…", stroke("M0 548 V700 M262 548 V700 M524 548 V700", 153), 63)
    for c, src in zip("‐‑−·　～", "---・ 〜"):
        if c not in chars:
            alias(c, src)
    for cp in range(0xFF01, 0xFF5F):
        alias(chr(cp), chr(cp - 0xFEE0))


def extra_kana():
    for cp in range(0xFF61, 0xFFA0):
        c = chr(cp)
        target = ud.normalize("NFKC", c)
        if c in "ﾞﾟ":
            target = "゛゜"["ﾞﾟ".index(c)]
        if target in chars:
            alias(c, target)
    for ch, base in zip(
        "ㇰㇱㇲㇳㇴㇵㇶㇷㇸㇹㇺㇻㇼㇽㇾㇿ", "クシストヌハヒフヘホムラリルレロ"
    ):
        path = stroke(heavy_paths.get(base, kata()[base]) if BOLD else kata()[base], SMALL.get(ch, (170, 199))[BOLD], 1)
        register(ch, path.transform(0.76 * (1.055 if BOLD else 1), 0, 0, 0.76, 0, 167), 50)
    # The historic digraphs pair two narrow forms in one em.
    for c, seq, across, left in [("ヿ", "コト", 501 if BOLD else 480, 41 if BOLD else 49), ("ゟ", "より", 491 if BOLD else 473, 49)]:
        p, q = [drawings[chars[ch]][0] for ch in seq]
        register(
            c,
            merge(
                p.transform(0.62, 0, 0, -1, 0, 700),
                q.transform(0.62, 0, 0, -1, across, 700),
            ),
            left,
            1000,
        )


def source(c):
    """Return the unscaled em-space outline and advance of a drawn glyph."""
    p,w=drawings[chars[c]]
    return p.transform(1,0,0,-1,0,CAP),w

def join_letters(c,seq,ratio=0.90,spacing=12):
    parts=[]
    x=0
    for letter in seq:
        path,width=source(letter)
        parts.append(path.transform(ratio,0,0,1,x,0))
        x+=width*ratio+spacing
    register(c,merge(*parts),45,round(x-spacing)+25)

def extensions():
    for c,d in {
        "Æ":"M14 767 L322 170 Q371 75 463 75 H1095 M592 75 V625 H1095 M241 355 H1023",
        "Œ":"M1124 75 H377 C-33 75 -33 625 377 625 H1124 M608 622 V79 M613 350 H1051",
        "Þ":"M75 0 V700 M75 172 H397 C640 172 640 517 397 517 H75",
        "ẞ":"M75 700 V236 Q75 75 254 75 H396 Q577 75 518 184 L405 325 C723 377 663 625 398 625 H250",
        "Ŋ":"M75 700 V157 C75 58 183 39 234 133 L461 567 C512 661 620 642 620 543 V0 M620 532 Q620 853 339 799",
        "ƒ":"M553 75 H482 Q317 75 281 280 L243 506 Q210 698 56 698 H0 M95 325 H465",
        "Δ":"M43 645 L300 150 C353 52 449 52 502 150 L759 645 Z",
        "Ω":"M21 629 H221 C-64 222 178 69 379 69 C580 69 822 222 537 629 H737",
        "μ":"M105 101 V766 M105 383 C105 732 563 732 563 383 V101 M563 365 Q563 619 681 619",
    }.items():
        weight=125 if c in 'ΔΩμ' else 145
        p=stroke(d,weight,1.225)
        if c=="Æ":
            p=trim(p,-60,700)
        register(c,p,44)
        if c.lower()!=c and c not in 'ΔΩ':
            alias(c.lower(),c)
    for c,base,d in [
        ('Ð','D','M-27 350 H355'),('Đ','D','M-27 350 H355'),
        ('Ħ','H','M-41 155 H812'),('Ŧ','T','M97 354 H606'),
        ('Ł','L','M-34 444 L410 214'),('Ø','O','M94 720 L729 -20'),
        ('Ŀ','L','M414 233 V386')
    ]:
        p,width=source(base)
        if c=='Ø':
            d=f'M94 720 L{width-94} -20'
        if c=='Ħ':
            d=f'M-41 155 H{width+41}'
        register(c,merge(p,stroke(d,142 if c=='Ŀ' else 100,1.125)),42)
        alias(c.lower(),c)
    for c,b in zip('ıȷĸƉǀµ∆','IJKĐ|μΔ'):
        alias(c,b)
    for ch,seq in [('Ĳ','IJ'),('Ǉ','LJ'),('Ǌ','NJ'),('Ǳ','DZ'),('ﬁ','FI'),('ﬂ','FL'),('ŉ','’N')]:
        join_letters(ch,seq)
    for c,b in zip("ĳǈǉǋǌǲǳ","ĲǇǇǊǊǱǱ"):
        alias(c,b)

def latin_marks():
    # Accent modules are also exposed as combining forms for Latin text.
    accent={
        "\u0304":stroke("M-183 -142 H183",91),
        "\u0301":stroke("M-87 -77 L100 -207",90),
        "\u0300":stroke("M-100 -207 L87 -77",90),
        "\u0302":stroke("M-173 -89 L0 -198 L173 -89",84),
        "\u0303":stroke("M-194 -87 C-68 -254 64 -15 194 -182",82),
        "\u0306":stroke("M-149 -209 C-149 -40 149 -40 149 -209",84),
        "\u0307":stroke("M0 -197 V-70",127),
        "\u0308":stroke("M-116 -195 V-68 M116 -195 V-68",119),
        "\u030a":ellipse(0,-144,78,56),
        "\u030b":stroke("M-175 -80 L-51 -207 M25 -80 L149 -207",83),
        "\u030c":stroke("M-173 -197 L0 -87 L173 -197",84),
        "\u030f":stroke("M-149 -207 L-25 -80 M51 -207 L175 -80",83),
        "\u0311":stroke("M-149 -77 C-149 -246 149 -246 149 -77",84),
        "\u0312":stroke("M64 -211 Q-30 -171 -21 -64",80),
        "\u0326":stroke("M22 39 Q39 128 -48 162",77),
        "\u0327":stroke("M0 -20 L39 59 Q71 134 -93 131",75),
        "\u0328":stroke("M0 -15 Q-136 125 51 137",77),
    }
    for mark,path in accent.items():
        register(mark,path.transform(1,0,0,1,0,700 if ud.combining(mark)<=220 else 0),round(path.bounds[0]),0)
    for c,m in zip('¨¯´¸ˆˇ˘˙˚˛˜˝','\u0308\u0304\u0301\u0327\u0302\u030c\u0306\u0307\u030a\u0328\u0303\u030b'):
        path=accent[m]
        register(c,path.transform(1,0,0,1,0,621 if c in '¸˛' else 235),52)
    # Capitals share the same advance as the underlying letter unless
    # the mark overhang would interfere with adjacent capitals.
    for letter in "ÀÁÂÃÄÅÇÈÉÊËÌÍÎÏÑÒÓÔÕÖÙÚÛÜÝĀĂĄĆĈĊČĎĒĔĖĘĚĜĞĠĢĤĨĪĬĮİĴĶĹĻĽŃŅŇŌŎŐŔŖŘŚŜŞŠŤŨŪŬŮŰŲŴŶŸŹŻŽǍǏǑǓǢǦǨǪǴǸǺǼǾȀȂȄȆȈȊȌȎȐȒȔȖȘȚȞȦȨȮȲḂḊḞṀṖṠṪẀẂẄẼỲỸǰ":
        base,*marks=ud.normalize("NFD",letter)
        p,w=source(base)
        x,y=w/2,0
        mark=marks[0]
        part=accent[mark]
        if ud.combining(mark)<=220:
            y=700
        if mark=='\u0328':
            x=w-(117 if BOLD else 93)
            if base in "OŌU":
                x=w*.65
        elif mark=='\u0327' and base in 'GKLNR':
            # Latvian capitals conventionally use a detached comma below.
            part=accent['\u0326']
        elif letter=='Ǻ':
            part=merge(ellipse(0,-106,59,45),stroke("M-45 -214 L95 -289",59))
        elif base in 'JL' or base=='j':
            x=w*.70 if base!='L' else w*.28
        if letter=='Ľ':
            part=stroke("M53 26 Q84 123 -21 178",90)
            x=w*.60
        shape=merge(p,part.transform(1,0,0,1,x,y))
        left=min(0,round(shape.bounds[0])-23)
        right=max(w,round(shape.bounds[2])+23)
        register(letter,shape,round(shape.bounds[0]-left),right-left)
        if letter not in 'İǰ':
            alias(letter.lower(),letter)
    join_letters('Ǆ','DŽ')
    for letter in 'ǅǆ':
        alias(letter,'Ǆ')

def symbols():
    signs={
        '¢':'M548 141 H342 C27 141 27 554 342 554 H548 M354 15 V685',
        '£':'M584 106 Q153 1 194 265 Q245 549 84 625 H609 M46 351 H467',
        '¦':'M103 0 V274 M103 423 V700',
        '§':'M473 83 C158 -39 24 174 230 262 L371 321 C603 432 369 601 183 454 C-3 315 232 136 420 279 C636 443 425 550 228 472 M228 472 C526 600 405 796 86 664',
        '«':'M317 129 L100 351 L317 573 M591 129 L374 351 L591 573',
        '»':'M73 129 L290 351 L73 573 M347 129 L564 351 L347 573',
        '‹':'M317 129 L100 351 L317 573',
        '›':'M73 129 L290 351 L73 573',
        '¬':'M56 237 H558 V493',
        '±':'M36 287 H565 M300 43 V525 M36 645 H565',
        '¶':'M380 58 H231 C-23 58 -23 365 231 365 H260 V700 M478 58 V700 M260 365 V58 M348 58 H573',
        '÷':'M28 350 H589 M308 61 V184 M308 518 V641',
        'ǁ':'M78 0 V700 M340 0 V700',
        '„':'M144 483 V547 Q144 680 49 729 M364 483 V547 Q364 680 269 729',
        '†':'M293 0 V711 M43 209 H543',
        '‡':'M293 0 V711 M43 209 H543 M43 481 H543',
        '⁄':'M462 -57 L51 757',
        '∂':'M217 59 C664 59 642 640 285 640 C-12 640 20 239 315 292 Q438 307 483 387',
        '∏':'M30 55 H692 M141 55 V700 M581 55 V700',
        '∑':'M591 62 H101 L377 350 L101 638 H591',
        '√':'M8 401 H144 L300 670 L549 47 H747',
        '∞':'M427 350 C674 -69 938 555 659 555 C479 555 340 145 191 145 C-102 145 177 769 427 350 Z',
        '∫':'M457 -19 Q275 -19 275 155 V540 Q275 718 88 718',
        '≈':'M34 278 C215 29 387 408 578 153 M34 547 C215 298 387 677 578 422',
        '≠':'M52 225 H591 M52 475 H591 M491 54 L148 646',
        '≤':'M526 70 L61 263 L526 456 M48 644 H549',
        '≥':'M73 70 L538 263 L73 456 M60 644 H561',
        '◊':'M331 32 L588 350 L331 668 L74 350 Z',
        '〔':'M338 -54 Q77 31 77 207 V493 Q77 669 338 754',
        '〕':'M59 -54 Q320 31 320 207 V493 Q320 669 59 754',
        '〖':'M414 -57 H71 V757 H414 M416 77 H205 V623 H416',
        '〗':'M27 -57 H370 V757 H27 M25 77 H236 V623 H25',
        '〘':'M380 -54 Q77 31 77 207 V493 Q77 669 380 754 M380 85 Q206 145 206 282 V418 Q206 555 380 615',
        '〙':'M59 -54 Q362 31 362 207 V493 Q362 669 59 754 M59 85 Q233 145 233 282 V418 Q233 555 59 615',
        '〚':'M370 -43 H66 V743 H370 M217 -43 V743',
        '〛':'M26 -43 H330 V743 H26 M179 -43 V743',
        '〝':'M64 -12 L162 222 M276 -12 L374 222',
        '〟':'M64 478 L162 712 M276 478 L374 712',
    }
    for c,d in signs.items():
        weight=108
        if c in '〖〗〘〙〚〛§':
            weight=74
        if c in '¦ǁ„':
            weight=136
        register(c,stroke(d,weight,1.17),55)
    for c,base in zip('¡¿','!?'):
        p,w=source(base)
        register(c,p.transform(-1,0,0,-1,w,700),62)
    alias('‚',',')
    for c,base in zip('©®','CR'):
        p,w=source(base)
        register(c,merge(ellipse(350,350,322,77),p.transform(.435,0,0,.445,350-.2175*w,193)),46)
    register('¤',merge(ellipse(352,347,194,98),stroke("M74 70 L224 220 M630 70 L480 220 M74 626 L224 476 M630 626 L480 476",91)),45)
    register('‰',merge(stroke("M558 -32 L64 732",73),ellipse(115,152,110,77),ellipse(502,553,110,77),ellipse(848,553,110,77)),49)
    for c,base in zip('ªº¹²³⁴','AO1234'):
        p,w=source(base)
        register(c,p.transform(.565,0,0,.56,0,0),39)
    for c,digits in [('¼','14'),('½','12'),('¾','34')]:
        (a,w),(b,v)=[source(ch) for ch in digits]
        register(c,merge(a.transform(.49,0,0,.48,0,0),stroke(f"M{w*.48+218} -24 L{w*.48-181} 724",76),b.transform(.49,0,0,.48,w*.48+90,364)),46)
    t,tw=source('T')
    m,mw=source('M')
    register('™',merge(t.transform(.46,0,0,.49,0,0),m.transform(.46,0,0,.49,tw*.46+14,0)),42)


def features(font):
    kerning = {}

    def pair(first, second, k):
        for a in first:
            for b in second:
                kerning[chars[a], chars[b]] = round(k*.83) if BOLD and k<0 else k

    pair("A", "V", -90)
    pair("A", "Y", -103)
    pair("A", "W", -69)
    pair("A", "T", -65)
    pair("A", "CGOQ", -32)
    pair("A", "U", -11)
    pair("A", "AJ", 14)
    pair("TWY", "-", -41)
    pair("AV", "-", -28)
    pair("B", "TY", -28)
    pair("B", "V", -22)
    pair("C", "OQ", -12)
    pair("DO", "A", -32)
    pair("DO", "V", -33)
    pair("DO", "W", -44)
    pair("D", "TY", -54)
    pair("O", "T", -51)
    pair("O", "Y", -50)
    pair("DO", "X", -30)
    pair("F", "A", -68)
    pair("F", "J", -98)
    pair("F", "CGOQ", -25)
    pair("K", "CGOQ", -63)
    pair("K", "A", 12)
    pair("K", "TYV", 12)
    pair("L", "TY", -136)
    pair("L", "V", -107)
    pair("L", "W", -80)
    pair("L", "CGOQ", -38)
    pair("L", "A", 18)
    pair("P", "A", -69)
    pair("P", "J", -121)
    pair("P", "XY", -22)
    pair("P", "V", -15)
    pair("R", "A", 20)
    pair("R", "TWY", 32)
    pair("R", "V", 37)
    pair("S", "A", -11)
    pair("S", "VYW", -12)
    pair("T", "A", -65)
    pair("T", "J", -121)
    pair("T", "CG", -52)
    pair("T", "OQ", -49)
    pair("T", "S", -8)
    pair("T", "TVWY", 21)
    pair("U", "A", -14)
    pair("V", "A", -90)
    pair("V", "CGOQ", -33)
    pair("V", "J", -87)
    pair("W", "A", -69)
    pair("W", "CGOQ", -28)
    pair("W", "J", -70)
    pair("VWY", "TVWY", 21)
    pair("X", "CGOQ", -28)
    pair("Y", "A", -103)
    pair("Y", "CGOQ", -68)
    pair("Y", "J", -139)
    pair("FWYTP", ".,", -95)
    pair("V", ".,", -68)
    pair(".,", "TWY", -96)
    pair(".,", "V", -68)
    pair("4", "5", 16)
    pair("7", "4", -56)
    pair("0", "7", -20)
    pair("1", "8", -10)
    pair("X", "-", -31)
    pair("-", "1", -22)
    pair("-", "4", -11)
    pair("アァ", "イィ", -63)
    pair("ア", "カガケゲタダリラロヤモ", -18)
    pair("イィ", "ウウカガスズセゼツッテデルモン", -39)
    pair("オォ", "カガ", -19)
    pair("トド", "アァイィウゥカガケゲセゼツッテデナハバパミモヤャリロ", -50)
    pair("ナテデ", "リトド", -47)
    pair("ミ", "ナネマヤャ", -31)
    pair("ヤャ", "モロセゼカガ", -24)
    pair("リ", "アァイィウゥエェオォ", -25)
    pair("ヲフブプ", "アァウゥ", -30)
    pair("ラ", "リ", -13)
    pair("シジ", "ャュョ", -26)
    pair("カガ", "ミ", -12)
    pair("モ", "トド", -8)
    # Inherit the kerning of unaccented Latin capitals.
    by_base = {}
    for ch in chars:
        base = ud.normalize("NFD", ch)
        if len(base) == 2 and base[0] in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            by_base.setdefault(chars[base[0]], set()).add(chars[ch])
    for (a, b), k in list(kerning.items()):
        for left in sorted(by_base.get(a, set()) | {a}):
            for right in sorted(by_base.get(b, set()) | {b}):
                kerning[left, right] = k
    for a,b in list(kerning):
        if a==chars['Ľ'] and kerning[a,b]<-80:
            kerning[a,b]=-80
    lines = [
        "languagesystem DFLT dflt;",
        "languagesystem latn dflt;",
        "languagesystem kana dflt;",
        "feature kern {",
    ]
    for (a, b), k in sorted(kerning.items()):
        lines.append(f"  pos {a} {b} {k};")
    lines.append("} kern;")
    # Compose voiced kana in compatibility-width strings too.
    lines.append("feature ccmp {")
    for cp in range(0x3041, 0x3100):
        c = chr(cp)
        dec = ud.normalize("NFD", c)
        if len(dec) == 2 and dec[0] in chars and dec[1] in "゙゚":
            for m in (dec[1], "゛゜"["゙゚".index(dec[1])]):
                lines.append(f"  sub {chars[dec[0]]} {chars[m]} by {chars[c]};")
    lines.append("} ccmp;")
    # The combining forms are centered on the origin and already sit at
    # their final vertical positions. Attach to the middle of each base.
    for m,n in chars.items():
        if 0x300<=ord(m)<=0x36f:
            lines.append(f"markClass {n} <anchor 0 0> @latinMarks;")
    lines.append("feature mark {")
    for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZÆØŒÐÞẞŁ":
        name=chars[c]
        width=drawings[name][1]
        anchor=round(width*(.70 if c=='J' else .50))
        lines.append(f" pos base {name} <anchor {anchor} 0> mark @latinMarks;")
    lines.append("} mark;")
    addOpenTypeFeaturesFromString(font, "\n".join(lines))
    # Legacy pair table for desktop applications that lack GPOS.
    font["kern"] = newTable("kern")
    font["kern"].version = 0
    table = KernTable_format_0()
    table.version = 0
    table.coverage = 1
    table.kernTable = kerning
    font["kern"].kernTables = [table]


def clean_nodes(glyph):
    """Collapse sub-unit bends that round to the same point in TrueType."""
    kept = []
    ends = []
    start = 0
    for end in glyph.endPtsOfContours:
        for i in range(start, end + 1):
            if i > start and glyph.coordinates[i] == glyph.coordinates[kept[-1]]:
                glyph.flags[kept[-1]] = 1
            else:
                kept.append(i)
        ends.append(len(kept) - 1)
        start = end + 1
    glyph.coordinates = type(glyph.coordinates)([glyph.coordinates[i] for i in kept])
    glyph.flags = bytearray(glyph.flags[i] for i in kept)
    glyph.endPtsOfContours = ends


def build(style):
    global BOLD
    BOLD=style=="Bold"
    drawings.clear()
    chars.clear()
    latin()
    punctuation()
    kana()
    extra_kana()
    extensions()
    latin_marks()
    symbols()
    font = FontBuilder(1000, isTTF=True)
    font.setupGlyphOrder([".notdef"] + [n for n in drawings if n != ".notdef"])
    font.setupCharacterMap({ord(k): v for k, v in chars.items()})
    glyphs, metrics = {}, {}
    for name, (outline, width) in drawings.items():
        pen = TTGlyphPen(None)
        if len(outline):
            path = sk.simplify(outline, clockwise=True)
            path.draw(Cu2QuPen(pen, max_err=0.55))
        glyphs[name] = pen.glyph(dropImpliedOnCurves=True)
        clean_nodes(glyphs[name])
        glyphs[name].recalcBounds(glyphs)
        metrics[name] = (width, glyphs[name].xMin)
    font.setupGlyf(glyphs)
    font.setupHorizontalMetrics(metrics)
    font.setupHorizontalHeader(ascent=1040, descent=-220, lineGap=0)
    font.setupNameTable(
        dict(
            familyName=FAMILY,
            styleName=style,
            uniqueFontIdentifier=f"{package_version()};NONE;Asanova-{style}",
            fullName=f"Asanova {style}",
            psName=f"Asanova-{style}",
            version=f"Version {package_version()}",
            licenseDescription=LICENSE,
            licenseInfoURL="https://openfontlicense.org",
            copyright=COPYRIGHT,
        )
    )
    font.setupOS2(
        sTypoAscender=1040,
        sTypoDescender=-220,
        sTypoLineGap=0,
        usWinAscent=1040,
        usWinDescent=220,
        fsSelection=0xA0 if BOLD else 0xC0,
        version=4,
        fsType=0,
        achVendID="NONE",
        ulCodePageRange1=0x20000093,
        sCapHeight=700,
        sxHeight=700,
        usWeightClass=700 if BOLD else 400,
    )
    font.setupPost()
    font.setupMaxp()
    features(font.font)
    font.font["head"].macStyle=int(BOLD)
    font.font["head"].fontRevision = float(package_version().rpartition(".")[0])
    font.font.recalcTimestamp = False
    font.font["head"].created = font.font["head"].modified = 3850070400
    filename = ROOT / "fonts" / f"Asanova-{style}"
    font.save(filename.with_suffix(".ttf"))
    font.font.flavor = "woff2"
    font.save(filename.with_suffix(".woff2"))
    print(len(glyphs), "glyphs,", len(chars), "codepoints")


if __name__ == "__main__":
    for style in ("Regular","Bold"):
        build(style)
