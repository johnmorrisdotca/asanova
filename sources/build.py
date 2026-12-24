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
KANA = 126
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
    "Z": "M26 75 H523 C666 75 692 181 568 247 L138 454 C13 516 41 625 184 625 H679",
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
        "M26 75 H482 C589 75 613 177 528 244 L119 461 C36 517 55 625 166 625 H618",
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
    outlines = {
        "ア": "M44 82 H596 C752 82 696 310 452 354 M318 229 V343 Q318 582 85 651",
        "イ": "M684 37 C547 219 329 341 36 390 M440 239 V699",
        "カ": "M39 184 H559 Q675 184 655 311 L619 554 Q604 643 511 643 H418 M320 0 C317 331 248 522 52 649",
        "ケ": "M253 11 Q212 272 47 377 M199 168 H730 M514 169 Q507 569 188 655",
        "ト": "M152 0 V700 M151 244 Q395 275 658 426",
        "ナ": "M37 216 H732 M438 0 V232 Q438 574 111 650",
        "ミ": "M105 72 Q353 72 624 141 M134 322 Q335 322 575 390 M67 565 Q345 565 668 661",
        "モ": "M80 80 H682 M31 342 H739 M293 83 V513 Q293 637 418 637 H681",
        "ヤ": "M22 276 L569 158 C744 120 715 326 515 418 M180 23 L328 694",
        "リ": "M138 17 V390 M611 11 V286 Q611 597 222 653",
        "ウ": "M385 -10 V145 M87 363 V156 H536 Q715 156 649 339 Q555 622 205 649",
        "エ": "M73 93 H677 M375 93 V607 M31 607 H719",
        "オ": "M38 185 H725 M535 0 V559 Q535 653 434 653 H334 M474 193 Q333 453 43 566",
        "キ": "M56 177 H675 M24 449 H721 M299 -3 L455 706",
        "ク": "M295 0 Q219 218 45 316 M244 111 H565 Q714 111 646 282 Q520 598 128 653",
        "コ": "M60 88 H488 Q662 88 662 262 V614 H60",
        "サ": "M19 192 H732 M198 10 V422 M558 9 V286 Q558 597 206 655",
        "シ": "M103 53 L340 141 M45 275 L278 361 M77 642 Q542 627 676 179",
        "ス": "M76 87 H502 Q647 87 566 244 Q414 526 47 640 M433 413 Q574 467 716 652",
        "セ": "M21 246 L592 166 C770 141 664 364 475 414 M203 0 V473 Q203 630 376 630 H693",
        "ソ": "M91 44 L237 305 M662 26 Q626 524 185 647",
        "タ": "M308 2 Q210 221 43 318 M251 106 H578 Q718 106 648 272 Q516 591 124 652 M240 301 Q380 340 506 440",
        "チ": "M608 38 Q433 130 85 130 M29 339 H724 M421 94 V324 Q421 573 112 654",
        "ツ": "M74 72 L169 312 M316 25 L394 263 M694 64 Q666 548 192 652",
        "テ": "M87 78 H667 M24 307 H725 M434 307 Q434 600 104 654",
        "ニ": "M80 116 H671 M30 584 H721",
        "ヌ": "M86 82 H543 Q699 82 610 251 Q445 548 68 650 M166 281 Q456 396 678 643",
        "ネ": "M367 -4 V151 M64 155 H519 Q662 155 542 276 Q347 459 33 521 M384 394 V704 M491 397 L718 518",
        "ノ": "M611 12 Q453 383 118 650",
        "ハ": "M260 34 Q180 358 48 641 M474 50 Q607 337 703 644",
        "ヒ": "M117 0 V464 Q117 625 291 625 H671 M114 304 Q470 260 642 152",
        "フ": "M53 86 H535 Q730 86 602 272 Q416 510 143 650",
        "ヘ": "M44 388 L234 147 Q307 56 395 155 L718 555",
        "ホ": "M40 187 H708 M380 0 V702 M182 322 Q161 502 48 615 M567 322 Q603 501 710 611",
        "マ": "M28 101 H574 C826 101 572 413 369 492 M164 317 L516 668",
        "ム": "M342 29 L109 511 Q46 634 202 634 H675 L506 299",
        "メ": "M615 17 Q389 383 71 647 M115 225 L691 604",
        "ユ": "M99 129 H460 Q620 129 592 297 L537 597 M28 602 H725",
        "ヨ": "M73 83 H497 Q661 83 661 247 V454 Q661 618 497 618 H73 M91 346 H660",
        "ラ": "M96 69 H657 M41 287 H554 Q737 287 612 453 Q467 642 151 652",
        "ル": "M242 44 V246 Q242 524 51 645 M445 0 V549 Q445 719 592 589 Q697 496 717 324",
        "レ": "M120 17 V523 Q120 699 294 626 Q558 523 678 221",
        "ロ": "M101 91 H484 Q654 91 654 260 V607 H270 Q101 607 101 438 Z",
        "ワ": "M87 352 V94 H516 Q700 94 649 297 Q568 606 198 652",
        "ヰ": "M61 157 H688 M197 156 V432 M26 438 H724 M496 0 V700",
        "ヱ": "M64 103 H544 Q693 103 579 256 Q541 309 433 351 M334 258 V598 M29 604 H720",
        "ヲ": "M52 78 H523 Q683 78 646 254 Q568 599 174 650 M81 327 H618",
        "ン": "M74 74 Q210 101 343 195 M66 634 Q559 613 691 151",
    }
    outlines.update(hira())
    for ch, d in outlines.items():
        weight = KANA
        if ord(ch) < 0x30A0:
            weight = 112
            if ch in "あおぬねほまみむめもゆよるゐゑを":
                weight = 101
        if ch == "ゑ":
            weight = 83
        if ch in "ヱヌホモネヨキタ":
            weight = 120
        if ch in "ンノハリイミナトヘソニレ":
            weight = 135
        gain=1.275 if ch>="ァ" else 1.225
        if ch in "あぬねめまみるゐゑを":
            gain=1.155
        if ch in "ヌアヤキチセツホタネ":
            gain=1.21
        if ch=="ネ" and BOLD:
            gain=1.175
        if ch=="ゑ" and BOLD:
            gain=1.105
        path=stroke(d,weight,gain)
        if BOLD:
            path=path.transform(1.055,0,0,1)
        register(ch, path, 53)
    for small, base in zip(
        "ァィゥェォッャュョヮヵヶぁぃぅぇぉっゃゅょゎゕゖ",
        "アイウエオツヤユヨワカケあいうえおつやゆよわかけ",
    ):
        if base in outlines:
            path = stroke(outlines[base], 135 if base > "ゟ" else 115,1.21 if base>"ゟ" else 1.16)
            if BOLD:
                path=path.transform(1.055,0,0,1)
            register(small, path.transform(0.76, 0, 0, 0.76, 0, 165), 57)
    voiced()


# Where the voicing mark of each kana sits, the same in both weights: how far
# its right edge passes the right edge of the letter, and its top below the
# cap line. Each is as low and as near as its letter lets it be.
VOICING = {
    "か": (168, -45), "き": (204, -15), "く": (262, -40), "け": (168, -105), "こ": (232, -55),
    "さ": (-30, -145), "し": (-24, 0), "す": (52, -155), "せ": (156, -115), "そ": (200, -40),
    "た": (-24, 0), "ち": (220, -40), "つ": (40, -85), "て": (262, -65), "と": (-24, -115),
    "は": (232, -30), "ひ": (132, -60), "ふ": (12, -5), "へ": (-20, 0), "ほ": (232, 0),
    "う": (144, -35), "ゝ": (44, -35),
    "カ": (-24, -110), "キ": (-24, -105), "ク": (200, -115), "ケ": (-24, -120), "コ": (184, -100),
    "サ": (184, -100), "シ": (-24, -45), "ス": (152, -25), "セ": (-24, -125), "ソ": (266, -110),
    "タ": (200, -115), "チ": (188, -20), "ツ": (258, -100), "テ": (236, -40), "ト": (-24, 0),
    "ハ": (84, -20), "ヒ": (200, -60), "フ": (248, -65), "ヘ": (-8, 0), "ホ": (216, -25),
    "ウ": (92, -122), "ワ": (176, -120), "ヰ": (216, -75), "ヱ": (212, -95), "ヲ": (215, -80), "ヽ": (36, -30),
}


def voiced():
    # Both marks are drawn with their right edge at 0 and their top at 0.
    second = 136 if BOLD else 128
    daku = stroke(f"M0 0 L46 140 M{second} 0 L{second + 46} 140", 74)
    handa = ellipse(0, 0, 82 if BOLD else 76, 60 if BOLD else 58)
    daku, handa = [m.transform(1, 0, 0, 1, -m.bounds[2], -m.bounds[1]) for m in (daku, handa)]
    for cp in range(0x3041, 0x3100):
        c = chr(cp)
        dec = ud.normalize("NFD", c)
        if len(dec) == 2 and dec[0] in chars and dec[1] in "゙゚":
            base, width = drawings[chars[dec[0]]]
            base = base.transform(1, 0, 0, -1, 0, CAP)
            left, _, right, _ = base.bounds
            past, top = VOICING[dec[0]]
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


def hira():
    return {
        "あ": "M70 147 Q339 147 646 101 M310 -10 Q218 428 370 636 M561 211 C462 566 78 811 78 524 C78 395 232 288 443 288 C759 288 760 608 463 672",
        "い": "M94 45 Q74 315 145 483 C211 640 278 658 363 466 M505 87 Q652 224 676 519",
        "う": "M202 45 L542 100 M82 299 C332 242 642 185 622 392 Q604 616 222 661",
        "え": "M194 42 L537 101 M71 265 L496 218 Q595 213 517 277 L69 652 M312 449 Q440 374 458 522 Q472 641 579 641 H733",
        "お": "M36 161 Q282 161 444 126 M262 -1 V535 C262 771 -35 590 101 461 C219 349 347 301 484 301 C750 301 762 673 407 640 M545 55 L712 202",
        "か": "M38 233 L377 184 Q553 162 493 432 L469 533 Q432 710 278 621 M316 -6 Q248 384 63 641 M559 79 Q669 184 710 376",
        "き": "M104 120 Q345 120 612 72 M37 333 Q385 333 681 259 M309 -3 Q376 230 539 453 M158 445 Q28 690 591 641",
        "く": "M562 31 L212 289 Q126 350 211 414 L562 669",
        "け": "M119 23 Q53 363 124 664 M246 210 Q466 210 716 174 M548 -4 V359 Q548 588 332 660",
        "こ": "M119 113 Q340 76 617 112 M168 352 Q-59 665 663 586",
        "さ": "M48 198 Q348 198 696 127 M338 2 Q386 174 562 415 M169 388 Q-9 693 590 635",
        "し": "M177 1 V394 C177 737 526 688 665 369",
        "す": "M20 158 Q360 124 737 124 M463 -11 V387 C463 572 201 530 225 374 C248 232 483 252 463 422 Q445 598 201 672",
        "せ": "M25 243 L720 167 M204 33 V466 Q204 644 390 644 H651 M540 -2 V335 Q540 453 384 415",
        "そ": "M127 78 L526 61 Q594 60 523 110 L91 353 Q48 377 106 369 L694 283 M571 295 C276 365 147 642 586 655",
        "た": "M38 189 Q249 189 426 149 M271 -5 Q218 372 69 656 M360 322 Q516 283 691 312 M366 453 Q246 682 710 630",
        "ち": "M41 180 Q337 180 670 112 M286 -2 Q241 230 148 437 C332 333 652 273 652 467 C652 633 424 688 199 642",
        "つ": "M29 221 Q236 156 410 156 C820 156 756 597 186 602",
        "て": "M39 160 L699 86 M585 99 C244 174 47 607 570 644",
        "と": "M173 25 Q191 213 274 321 M638 163 C108 282 -213 707 692 612",
        "な": "M42 173 Q228 173 427 136 M265 -3 Q193 318 43 482 M509 118 L698 228 M499 254 V526 C499 694 209 704 219 547 C229 398 485 419 705 583",
        "に": "M147 26 Q69 345 137 667 M293 142 Q463 104 666 134 M338 367 Q180 664 692 591",
        "ぬ": "M131 39 Q205 420 344 552 M467 -4 C426 294 208 701 111 556 C2 391 171 174 406 174 C751 174 716 652 490 652 C344 652 349 457 498 462 Q601 462 730 582",
        "ね": "M30 203 L235 172 M236 -3 V702 M39 571 C300 77 655 -2 655 366 C655 641 389 746 374 559 C364 434 543 415 738 591",
        "の": "M409 115 C388 397 227 758 98 486 C23 322 158 95 390 95 C744 95 807 563 405 643",
        "は": "M121 29 Q45 362 117 668 M244 195 L722 160 M534 0 V506 C534 701 248 686 248 547 C248 407 509 424 716 596",
        "ひ": "M32 139 L263 103 C-209 849 793 848 561 93 Q631 235 734 314",
        "ふ": "M209 47 Q383 60 507 158 M324 227 C666 530 454 761 237 591 M185 363 Q127 512 29 592 M571 317 Q687 408 735 569",
        "へ": "M38 398 L227 148 Q308 39 401 160 Q592 411 733 530",
        "ほ": "M111 27 Q44 340 110 657 M247 81 L693 53 M223 294 L714 254 M535 63 V513 C535 692 253 680 253 549 C253 410 534 442 722 594",
        "ま": "M58 153 L676 105 M79 343 L649 293 M432 -5 V532 C432 703 117 692 117 548 C117 427 415 428 682 605",
        "み": "M82 107 L355 82 C287 331 227 625 108 554 C-1 490 84 316 262 316 Q461 316 727 492 M602 201 Q576 576 348 665",
        "む": "M40 166 Q258 166 442 130 M273 -7 V406 C273 568 50 538 66 394 C81 260 279 253 249 427 C200 659 267 655 457 655 Q708 655 625 407 M548 60 L708 197",
        "め": "M149 37 Q193 350 359 565 M498 -5 C431 377 192 718 97 542 C-1 360 196 161 421 161 C735 161 778 583 439 650",
        "も": "M51 152 Q252 195 599 170 M34 392 Q229 432 555 398 M321 -9 C276 338 103 665 451 665 Q722 665 628 345",
        "や": "M22 318 Q345 165 508 153 C784 133 734 498 434 421 M141 75 L362 694 M343 10 L437 146",
        "ゆ": "M85 79 Q54 281 105 490 C153 123 628 -59 674 297 C708 581 326 616 269 345 M426 0 Q491 560 250 666",
        "よ": "M389 -4 V497 C389 688 86 682 86 528 C86 378 416 399 693 583 M391 185 L645 155",
        "ら": "M198 35 L553 120 M144 197 L106 419 C284 285 655 230 655 451 Q655 678 201 651",
        "り": "M172 28 Q140 224 182 385 L276 251 M543 8 Q662 581 219 659",
        "る": "M109 89 L507 63 Q601 57 517 116 L74 429 C356 242 667 199 667 424 C667 677 187 749 187 562 C187 433 422 449 452 636",
        "れ": "M27 213 L228 171 M229 -4 V701 M37 562 C345 15 632 56 574 330 L539 502 C511 657 611 647 734 544",
        "ろ": "M116 88 L511 64 Q603 59 520 117 L68 460 C344 274 661 196 661 436 Q661 672 180 642",
        "わ": "M36 204 L234 174 M234 -4 V699 M43 571 C398 -59 693 113 693 344 Q693 618 392 644",
        "ゐ": "M103 93 L373 66 C348 317 211 708 98 542 C-17 362 177 220 389 220 C730 220 734 652 489 652 C328 652 337 463 491 467 Q603 467 727 607",
        "ゑ": "M150 72 L513 53 L121 335 C361 174 652 121 641 292 C630 483 196 511 249 357 C282 267 442 332 460 475 M37 629 Q191 416 306 616 Q340 655 376 620 Q475 485 560 589 Q618 663 718 614",
        "を": "M52 152 Q346 152 618 105 M318 -6 Q242 242 61 421 C300 173 427 250 427 496 M699 247 C129 414 32 747 689 628",
        "ん": "M349 20 L62 682 M158 460 Q399 166 424 484 C441 716 666 678 715 349",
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
        "、": "M11 520 L190 693",
        "ー": "M26 350 H712",
        "「": "M322 -22 H61 V448",
        "」": "M17 721 H278 V251",
        "『": "M413 -57 H61 V427 M413 57 H175 V427",
        "』": "M17 757 H369 V273 M17 643 H255 V273",
        "【": "M312 -56 Q42 350 312 756 M213 -56 Q-57 350 213 756",
        "】": "M74 -56 Q344 350 74 756 M173 -56 Q443 350 173 756",
        "〈": "M281 -60 L70 350 L281 760",
        "〉": "M48 -60 L259 350 L48 760",
        "《": "M281 -60 L70 350 L281 760 M487 -60 L276 350 L487 760",
        "》": "M48 -60 L259 350 L48 760 M254 -60 L465 350 L254 760",
        "〜": "M29 429 C259 93 507 608 739 273",
        "゠": "M11 244 H586 M11 456 H586",
        "ヽ": "M94 123 Q271 232 437 396",
        "ゝ": "M68 81 Q181 235 378 308 Q89 302 132 565",
        "々": "M286 11 Q240 186 54 376 M219 149 H542 Q701 149 598 289 Q503 429 366 526 M209 430 L531 670",
        "〆": "M202 198 Q355 279 374 415 M682 36 C423 444 131 720 94 492 C46 199 573 69 660 268 Q724 433 400 663",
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
        if ch in "、ー゠々〆ゝヽ":
            w = 120
        if ch in "!?;:,":
            w = 148
        p = stroke(d, w)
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
        path, _ = drawings[chars[base]]
        register(ch, path.transform(0.76, 0, 0, -0.76, 0, 699), 50)
    # The historic digraphs pair two narrow forms in one em.
    for c, seq in [("ヿ", "コト"), ("ゟ", "より")]:
        p, q = [drawings[chars[ch]][0] for ch in seq]
        register(
            c,
            merge(
                p.transform(0.62, 0, 0, -1, 0, 700),
                q.transform(0.62, 0, 0, -1, 473, 700),
            ),
            49,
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
        '〘':'M380 -54 Q77 31 77 207 V493 Q77 669 380 754 M380 85 Q203 145 203 282 V418 Q203 555 380 615',
        '〙':'M59 -54 Q362 31 362 207 V493 Q362 669 59 754 M59 85 Q236 145 236 282 V418 Q236 555 59 615',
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
