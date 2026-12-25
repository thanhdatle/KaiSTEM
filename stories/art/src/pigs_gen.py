#!/usr/bin/env python3
"""Generates the 13 flip-book SVGs for "The Three Little Pigs".

Usage: python3 pigs_gen.py <output-dir>

The cast is fixed: first pig = red scarf (straw), second pig = yellow scarf (sticks),
third pig = blue scarf (bricks), Mama pig = purple dress, and one grey wolf in a green waistcoat.
"""
import sys
from functools import partial

from paper import CHEEK, INK, LIP, cloud, craft, ell, group, path, stroke, sun, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "pigs")
PINK, PINK_D, PINK_L = "#F4AFA6", "#D98880", "#FBD3CB"
RED, YELLOW, BLUE = "#D4453A", "#F0B72F", "#2F6FB0"
STRAW, STRAW_D = "#EDC65A", "#B98A28"
WOOD, WOOD_D = "#A8754A", "#6E4729"
BRICK, BRICK_D, MORTAR = "#C0563F", "#8E3B2B", "#EBCDB4"
FUR, FUR_D, FUR_L = "#8D93A3", "#5F6577", "#E7E9EF"
DAY = [(0, "#8CCBEA"), (1, "#F2F5DC")]
DUSK = [(0, "#F2A65E"), (1, "#FBE3B0")]
NIGHT = [(0, "#1F2B58"), (1, "#5A6299")]
DOWN, UP, OUT = ((-46, -58), (46, -58)), ((-56, -146), (56, -146)), ((-66, -90), (66, -90))


# ---------------------------------------------------------------- pigs
def pig_head(mood: str = "happy") -> str:
    out = path("M-38 -22 Q-56 -62 -30 -60 Q-14 -52 -10 -36Z M38 -22 Q56 -62 30 -60 Q14 -52 10 -36Z", PINK_D)
    out += ell(0, 0, 45, 41, PINK) + ell(-28, 14, 9, 7, CHEEK, .45) + ell(28, 14, 9, 7, CHEEK, .45)
    if mood == "happy":
        out += stroke("M-26 -9 q7 -9 14 0 M12 -9 q7 -9 14 0", INK, 3.6)
    else:
        r = 10 if mood == "oh" else 7
        out += "".join(ell(a, -9, r, r, "#fff") + ell(a, -9, r * .62, r * .62, INK) + ell(a + 1.6, -11, 1.7, 1.7, "#fff") for a in (-18, 18))
    if mood == "oh":
        out += stroke("M-28 -26 L-12 -30 M28 -26 L12 -30", PINK_D, 3.4)
    out += ell(0, 8, 18, 13, PINK_L) + ell(-6, 8, 3, 4.6, "#A85A55") + ell(6, 8, 3, 4.6, "#A85A55")
    if mood == "oh":
        return out + ell(0, 29, 6, 7, LIP)
    return out + path("M-11 24 Q0 27 11 24 Q8 36 0 36 Q-8 36 -11 24Z", LIP)


def pig(x: float, y: float, s: float, scarf: str, mood: str = "happy", arms: tuple = DOWN, front: str = "", flip: bool = False, rot: float = 0) -> str:
    """A pig standing up and facing us, about 190 units tall."""
    out = stroke("M46 -40 q20 -4 14 -16 q-12 -6 -8 8 q8 10 22 -2", PINK_D, 5)
    out += stroke("M-19 -24 V-8 M19 -24 V-8", PINK, 24) + stroke("M-24 -3 h10 M14 -3 h10", "#8A5A50", 9)
    out += ell(0, -60, 50, 47, PINK) + ell(0, -52, 32, 32, PINK_L)
    for sgn, (hx, hy) in zip((-1, 1), arms):
        d = f"M{sgn * 34} -88 Q{(sgn * 34 + hx) / 2 + sgn * 8:g} {(-88 + hy) / 2 + 8:g} {hx} {hy}"
        out += stroke(d, PINK_D, 19) + stroke(d, PINK, 15)
    out += path("M-38 -104 Q0 -82 38 -104 L34 -88 Q0 -68 -34 -88Z M18 -90 L36 -88 L42 -48 L22 -50Z", scarf)
    out += front + "".join(ell(hx, hy, 9.5, 9.5, "#8A5A50") for hx, hy in arms)
    return group(x, y, s, out + f'<g transform="translate(0 -142)">{pig_head(mood)}</g>', flip, rot=rot)


def pig_run(x: float, y: float, s: float, scarf: str, flip: bool = False) -> str:
    """A pig running to the right (flip: left), scarf flying behind."""
    out = stroke("M-54 -66 q-22 0 -16 -16 q12 -6 10 8", PINK_D, 5)
    out += stroke("M-26 -36 L-58 -14 M30 -36 L62 -20", PINK_D, 21) + stroke("M-14 -32 L-30 -4 M22 -32 L44 -4", PINK, 21)
    out += ell(0, -62, 60, 38, PINK) + ell(4, -48, 38, 20, PINK_L)
    out += path("M34 -98 Q-10 -122 -48 -104 L-40 -92 L-54 -84 Q-10 -96 30 -72Z", scarf)
    return group(x, y, s, out + f'<g transform="translate(56 -98) scale(.92)">{pig_head("oh")}</g>', flip)


def mama(x: float, y: float, s: float) -> str:
    dress = path("M-36 -100 Q-66 -40 -62 -12 Q0 2 62 -12 Q66 -40 36 -100Z", "#7C5AA0") + path("M-24 -76 H24 L34 -10 Q0 -2 -34 -10Z", "#FFF4DF")
    hanky = path("M56 -146 l30 -22 l8 30 l-26 8Z", "#fff")
    return pig(x, y, s, "#F2D7E8", "happy", ((-46, -58), (56, -146)), front=dress + hanky)


# ---------------------------------------------------------------- the wolf
def wolf(x: float, y: float, s: float, mood: str = "sly", flip: bool = False, arm: str = "down", rot: float = 0) -> str:
    """The wolf standing up, in profile, facing right. mood: sly, puff (cheeks full, blowing), tired, oh."""
    out = stroke("M-34 -70 Q-96 -70 -104 -20", FUR_D, 26) + stroke("M-103 -32 L-105 -16", FUR_L, 20)
    out += stroke("M-16 -76 L-20 -10 M20 -76 L22 -10", FUR_D, 25) + ell(-10, -6, 24, 10, FUR_D) + ell(33, -6, 24, 10, FUR_D)
    belly = 62 if mood == "puff" else 48
    out += path(f"M-34 -176 Q-58 -110 -44 -62 Q0 -46 38 -62 Q{belly + 8} -110 30 -176Z", FUR)
    out += path(f"M-35 -170 Q-56 -116 -45 -76 Q0 -62 39 -76 Q{belly + 6} -116 31 -170 L8 -128Z", "#3F7A52") + ell(26, -106, 4, 4, "#F2C14A") + ell(27, -88, 4, 4, "#F2C14A")
    hand = {"down": "M-8 -152 Q6 -116 32 -98", "knock": "M-4 -152 Q40 -128 72 -146", "belly": "M-8 -152 Q-20 -110 22 -92", "up": "M-4 -154 Q30 -190 42 -232"}[arm]
    hx, hy = {"down": (34, -96), "knock": (76, -148), "belly": (26, -92), "up": (43, -236)}[arm]
    head = path("M-34 -26 L-40 -84 L-8 -48Z", FUR_D) + path("M-10 -40 L2 -92 L24 -38Z", FUR) + path("M-2 -46 L4 -76 L16 -42Z", "#C9A6A6")
    head += ell(0, -8, 46, 42, FUR)
    if mood == "puff":
        head += path("M10 -24 Q56 -34 84 -16 Q92 -6 84 4 Q56 26 8 22Z", FUR) + ell(42, 8, 30, 26, FUR_L) + ell(46, 8, 14, 11, CHEEK, .5) + ell(86, -16, 10, 8, INK) + ell(84, 4, 6, 7, LIP)
    else:
        head += path("M6 -28 Q60 -30 100 -12 Q108 -4 98 4 Q50 24 4 26Z", FUR) + path("M2 8 Q50 14 98 2 Q70 32 4 30Z", FUR_L) + ell(100, -12, 11, 9, INK)
        if mood == "sly":
            head += stroke("M34 16 Q66 20 90 4", INK, 3.4) + path("M54 17 l5 10 l6 -11Z M72 13 l5 9 l5 -11Z", "#fff")
        elif mood == "oh":
            head += path("M44 14 Q66 14 86 6 Q80 38 58 38 Q44 34 44 14Z", "#7A2630")
        else:
            head += path("M50 16 Q68 16 80 8 Q82 46 66 46 Q56 42 58 18Z", "#E87A86")
    if mood in ("sly", "oh"):
        r = 11 if mood == "sly" else 14
        head += ell(18, -20, r, r, "#fff") + ell(22, -19, 5.4, 5.4, INK) + stroke("M4 -40 L30 -31" if mood == "sly" else "M6 -44 L28 -46", INK, 4.4)
    else:
        head += stroke("M8 -20 q10 -9 20 0" if mood == "puff" else "M8 -20 q10 7 20 0", INK, 4)
    out += f'<g transform="translate(8 -200)">{head}</g>' + stroke(hand, FUR_D, 24) + stroke(hand, FUR, 19) + ell(hx, hy, 13, 12, FUR_L)
    return group(x, y, s, out, flip, rot=rot)


def wind(x: float, y: float, s: float = 1, flip: bool = False) -> str:
    d = "M0 0 Q70 -26 140 -4 T280 -10 q30 -8 26 -30 q-14 -18 -26 0 M10 30 Q90 14 170 32 T300 24 M0 60 Q70 56 130 72 T260 66 q28 6 22 28 q-14 14 -24 0"
    return group(x, y, s, stroke(d, "#FFFFFF", 9, .9), flip, shadow=False)


# ---------------------------------------------------------------- houses
def straw_house(x: float, y: float, s: float = 1, inside: str = "") -> str:
    out = path("M-108 0 V-124 H108 V0Z", STRAW) + stroke(" ".join(f"M{a} -6 l{(a % 3) * 3 - 3} -112" for a in range(-98, 104, 14)), STRAW_D, 3)
    out += path("M-146 -110 Q-60 -236 0 -240 Q60 -236 146 -110 L128 -98 L108 -112 L84 -96 L58 -112 L30 -96 L0 -112 L-30 -96 L-58 -112 L-84 -96 L-108 -112 L-128 -98Z", "#F5D672")
    out += stroke("M-6 -232 Q-70 -180 -112 -118 M0 -232 Q-26 -170 -44 -112 M6 -232 Q26 -170 44 -112 M10 -232 Q72 -180 112 -118", STRAW_D, 4)
    out += path("M-28 0 V-70 Q0 -104 28 -70 V0Z", "#6B4A22") + inside
    return group(x, y, s, out)


def stick_house(x: float, y: float, s: float = 1, inside: str = "") -> str:
    out = '<rect x="-108" y="-128" width="216" height="128" fill="#8A5C38"/>' + stroke(" ".join(f"M-116 {-10 - i * 20} L116 {-14 - i * 20 + (i % 2) * 6}" for i in range(6)), "#BC8656", 14)
    out += path("M-144 -118 L0 -240 L144 -118Z", WOOD_D) + stroke("M-140 -120 L-4 -238 M-100 -124 L-10 -222 M-60 -124 L-6 -200 M140 -120 L4 -238 M100 -124 L10 -222 M60 -124 L6 -200 M0 -238 V-126", "#BC8656", 11)
    out += '<rect x="-34" y="-94" width="68" height="94" fill="#3B271A"/>' + stroke("M-36 0 V-96 H36 V0", WOOD_D, 11) + inside
    return group(x, y, s, out)


def bricks(x0: int, y0: int, w: int, h: int) -> str:
    out = f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="{BRICK}"/>'
    rows = "".join(f"M{x0} {y} H{x0 + w} " for y in range(y0 + 22, y0 + h, 22))
    joints = "".join(f"M{x} {y} V{min(y + 22, y0 + h)} " for i, y in enumerate(range(y0, y0 + h, 22)) for x in range(x0 + (44 if i % 2 else 22), x0 + w - 4, 44))
    return out + stroke(rows + joints, MORTAR, 3.4)


def brick_house(x: float, y: float, s: float = 1, door: str = WOOD, lit: bool = False, inside: str = "", smoke: bool = True) -> str:
    glass = "#FFD970" if lit else "#BFE0EC"
    out = bricks(66, -278, 48, 90) + f'<rect x="58" y="-290" width="64" height="16" rx="3" fill="{BRICK_D}"/>'
    if smoke:
        out += ell(96, -312, 14, 11, "#fff", .8) + ell(114, -338, 19, 14, "#fff", .7) + ell(140, -366, 24, 17, "#fff", .55)
    out += bricks(-132, -154, 264, 154) + path("M-166 -144 L-84 -250 H84 L166 -144Z", "#4F5D77") + stroke("M-136 -172 H136 M-112 -202 H112 M-94 -230 H94", "#38445B", 4)
    out += f'<path d="M-100 0 V-88 Q-66 -120 -32 -88 V0Z" fill="{door}" stroke="#4C3220" stroke-width="7"/>' + ell(-44, -46, 5, 5, "#F2C14A")
    out += f'<rect x="4" y="-118" width="104" height="80" rx="5" fill="{glass}"/>' + inside + stroke("M4 -118 H108 V-38 H4Z" + ("" if inside else " M56 -118 V-38"), "#FFF4DF", 7) + stroke("M-2 -34 H114", "#FFF4DF", 10)
    return group(x, y, s, out)


# ---------------------------------------------------------------- scenery
def tree(x: float, y: float, s: float = 1, col: str = "#5E9A54") -> str:
    return group(x, y, s, stroke("M0 0 V-90", WOOD_D, 20) + ell(-34, -108, 44, 40, col) + ell(34, -112, 46, 42, col) + ell(0, -148, 50, 46, col) + ell(-14, -154, 26, 20, "#fff", .12))


def fields(col: str = "#9CC766", far: str = "#7FB37A", lane: bool = True) -> list:
    out = [torn("M-20 372 Q150 300 320 352 Q520 296 820 360 V640 H-20Z", far), torn("M-20 420 Q220 384 430 414 Q640 440 820 404 V640 H-20Z", col)]
    return out + ([path("M0 540 Q220 500 420 528 Q620 552 800 520 V566 Q620 596 420 572 Q220 546 0 586Z", "#E8D09A")] if lane else [])


def flowers(pts: list) -> str:
    return "".join(stroke(f"M{x} {y} v-14", "#4F7F3B", 3) + ell(x, y - 18, 6, 6, c) + ell(x, y - 18, 2.4, 2.4, "#fff") for x, y, c in pts)


def stars(pts: list) -> str:
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in pts)


def bits(pts: list, col: str, w: float, ln: float = 34) -> str:
    """Flying straws or sticks; each point is (x, y, slope)."""
    return stroke(" ".join(f"M{a} {b} l{ln} {ln * k:g}" for a, b, k in pts), col, w)


def word(x: float, y: float, text: str, size: int = 44, col: str = "#7A2F1C", rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


def peek(x: float, y: float, s: float, mood: str = "oh") -> str:
    return group(x, y, s, pig_head(mood), shadow=False)


def brick(x: float, y: float) -> str:
    return f'<rect x="{x}" y="{y}" width="44" height="24" rx="3" fill="{BRICK}" stroke="{BRICK_D}" stroke-width="3"/>'


def kitchen(night: bool = False) -> list:
    """Inside the brick house: a wide hearth in the middle, a window on the left."""
    glass = "#2C3B70" if night else "#BFE0EC"
    out = [bricks(0, 0, 800, 470), '<rect width="800" height="470" fill="#F4D9B0" opacity=".72"/>', '<rect y="462" width="800" height="138" fill="#B98455"/>',
           stroke("M0 510 H800 M0 556 H800", "#8D5F39", 4), f'<rect x="60" y="110" width="150" height="130" rx="6" fill="{glass}"/>',
           (stars([(90, 140), (180, 150), (110, 210)]) + ell(168, 200, 14, 14, "#FFF3C4")) if night else cloud(140, 180, .6), stroke("M60 110 H210 V240 H60Z M135 110 V240", WOOD_D, 9)]
    out += [bricks(280, 0, 264, 180), path("M250 180 H574 V204 H250Z", WOOD_D, True), bricks(270, 204, 284, 262), path("M304 466 V286 Q412 214 520 286 V466Z", "#3A2620")]
    out += [path("M330 464 Q336 404 362 426 Q374 368 404 412 Q424 356 448 414 Q474 390 494 464Z", "#F08A34"), path("M364 464 Q376 424 396 440 Q412 402 430 440 Q452 430 462 464Z", "#FFD766"), stroke("M330 462 L490 452 M336 450 L494 464", WOOD_D, 13)]
    return out


def cauldron(x: float, y: float, s: float = 1) -> str:
    out = stroke("M-60 -76 Q0 -150 60 -76", "#33303A", 7) + path("M-72 -78 H72 Q94 -8 40 0 H-40 Q-94 -8 -72 -78Z", "#4A4652") + ell(0, -78, 74, 15, "#33303A") + ell(0, -77, 62, 10, "#F2D58C")
    return group(x, y, s, out + ell(-26, -78, 11, 7, "#FBF3E4") + ell(16, -77, 12, 7, "#FBF3E4") + ell(38, -79, 6, 4, "#E98A3A"))


def bowl(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M-36 -28 H36 Q32 0 0 0 Q-32 0 -36 -28Z", BLUE) + ell(0, -28, 36, 9, "#F2D58C") + ell(-8, -29, 9, 4, "#FBF3E4") + stroke("M-10 -44 q-8 -10 0 -20 M10 -44 q-8 -10 0 -20", "#fff", 4, .8))


# ---------------------------------------------------------------- pages
svg(1, "The Three Little Pigs",
    "A grey wolf in a green waistcoat, his cheeks puffed full of air, blows hard at a little red brick house. Three little pigs in a red scarf, a yellow scarf and a blue scarf stand safe in front of it, cheering.", DAY,
    [sun(90, 84, 40), cloud(300, 90, .9), cloud(690, 70, .7)] + fields(lane=False) + [tree(770, 440, 1.1), brick_house(536, 470, 1.42), wind(262, 236, .62),
     wolf(150, 566, 1.35, "puff", arm="belly"), pig(410, 574, .86, RED, "happy", UP), pig(550, 586, .92, YELLOW, "happy", OUT), pig(690, 576, .92, BLUE, "happy", UP), flowers([(30, 590, RED), (296, 592, YELLOW), (776, 590, "#fff")])])

svg(2, "Goodbye, Mama!",
    "Outside a cottage on a green hill, Mama pig in a purple dress waves a white hanky. Three little pigs walk off along the lane with bundles on sticks: one in a red scarf, one in a yellow scarf and one in a blue scarf.", DAY,
    [sun(700, 84, 42), cloud(420, 80, .9)] + fields() + [tree(44, 420, .9), group(170, 440, 1.15, '<rect x="-90" y="-110" width="180" height="110" fill="#F6E3C0"/>' + path("M-116 -100 L0 -196 L116 -100Z", "#B5603F") + f'<rect x="-22" y="-72" width="44" height="72" rx="20" fill="{WOOD_D}"/>' + '<rect x="38" y="-78" width="34" height="32" fill="#BFE0EC"/><rect x="-72" y="-78" width="34" height="32" fill="#BFE0EC"/>'),
     mama(214, 548, 1.12),
     *[pig(x, y, .92, c, "happy", ((-46, -58), (48, -112)), front=stroke("M52 -84 L40 -176", WOOD_D, 6) + ell(38, -184, 22, 19, k)) for x, y, c, k in ((414, 572, RED, "#F7E7C4"), (548, 584, YELLOW, "#CBE3D0"), (690, 574, BLUE, "#F3C9BD"))],
     flowers([(320, 470, "#fff"), (620, 456, RED), (470, 452, YELLOW)])])

svg(3, "A house of straw",
    "The first little pig, in a red scarf, holds up a big bundle of golden straw beside a round little straw house. More straw lies on the grass.", DAY,
    [sun(96, 90, 42), cloud(620, 90, .9)] + fields() + [tree(740, 416, .9), straw_house(300, 512, 1.4),
     pig(596, 566, 1.35, RED, "happy", ((-42, -140), (48, -140)), front=group(0, -200, 1, stroke("M-60 0 L60 -12 M-64 10 L62 0 M-58 20 L64 12 M-62 -10 L58 -22 M-56 28 L58 24", STRAW, 9) + stroke("M0 -20 V30", RED, 9), shadow=False)),
     bits([(80, 560, .1), (104, 574, -.2), (150, 566, .3), (430, 584, .1), (464, 570, -.3), (690, 584, .2)], STRAW, 7)])

svg(4, "A house of sticks",
    "In a wood, the second little pig, in a yellow scarf, carries an armful of brown sticks to a little house made of sticks.", DAY,
    [cloud(180, 80, .8)] + fields("#A9C06A") + [tree(56, 440, 1.25, "#4F8A55"), tree(420, 400, 1.0, "#6FA85A"), tree(764, 430, 1.3, "#4F8A55"), stick_house(560, 516, 1.35),
     pig(234, 572, 1.35, YELLOW, "happy", ((-40, -76), (44, -76)), front=stroke("M-74 -84 L70 -96 M-70 -70 L76 -78 M-78 -96 L64 -82 M-66 -58 L70 -64", WOOD_D, 10) + stroke("M-72 -78 L72 -88 M-68 -64 L74 -70", "#BC8656", 8)),
     bits([(400, 580, .1), (440, 566, -.2), (60, 580, .1), (700, 584, -.15)], WOOD_D, 9, 44)])

svg(5, "A house of bricks",
    "The third little pig, in a blue scarf, lays bricks one on top of another to make a wall, with a pile of bricks behind. On the hill the first two pigs, in red and yellow scarves, dance and play.", DAY,
    [sun(700, 80, 40), cloud(340, 80, .8)] + fields() + [pig(82, 420, .58, RED, "happy", UP, rot=-7), pig(206, 418, .58, YELLOW, "happy", UP, rot=7), word(168, 258, "Come and play!", 34),
     group(0, 0, 1, bricks(480, 396, 286, 154) + "".join(brick(a, 372) for a in (480, 526, 572))),
     pig(370, 586, 1.35, BLUE, "smile", ((-48, -62), (74, -128)), front='<g transform="translate(66 -166)">' + brick(-18, 4) + "</g>"),
     group(0, 0, 1, "".join(brick(a, b) for a, b in ((60, 566), (108, 566), (156, 566), (84, 540), (132, 540), (108, 514))))])

svg(6, "Knock, knock, knock",
    "The big grey wolf in his green waistcoat knocks at the straw house with a sly smile. The first little pig, in a red scarf, peeps out of the doorway with wide eyes.", DAY,
    [cloud(140, 90, .9), cloud(640, 70, .8)] + fields() + [tree(50, 420, 1.0), straw_house(556, 530, 1.6, inside=peek(0, -46, .58) + path("M-24 -20 Q0 -10 24 -20 L22 -8 Q0 2 -22 -8Z", RED)), wolf(236, 574, 1.55, "sly", arm="knock"), word(420, 166, "Knock! Knock!", 42, rot=-5)])

svg(7, "Down came the straw",
    "The wolf puffs out his cheeks and blows. The straw house bursts apart, straw flying everywhere, and the first little pig in the red scarf runs away as fast as he can.", DAY,
    [cloud(560, 70, .8)] + fields() + [wolf(140, 574, 1.5, "puff", arm="belly"), wind(290, 250, 1.0), path("M330 536 Q440 470 560 536Z", STRAW, True), stroke("M350 530 l30 -34 M400 526 l14 -40 M450 526 l-4 -44 M500 528 l-18 -36", STRAW_D, 5),
     group(560, 150, 1.0, path("M-100 40 Q-40 -44 10 -44 Q60 -40 104 34 L70 24 L40 42 L6 26 L-30 44 L-64 28Z", "#F5D672") + stroke("M4 -40 L-56 26 M8 -40 L10 26 M12 -40 L66 24", STRAW_D, 4), rot=18),
     bits([(360, 160, .6), (420, 90, -.5), (460, 210, .2), (640, 260, -.4), (700, 150, .7), (730, 230, .1), (600, 300, .5), (380, 420, -.6), (480, 440, .4), (560, 420, -.3), (720, 350, -.6), (430, 370, .9)], STRAW, 8, 40), pig_run(660, 568, 1.15, RED)])

svg(8, "Down came the sticks",
    "The wolf blows again and the stick house flies to pieces, with sticks tumbling through the air. Two little pigs, in a red scarf and a yellow scarf, run away together.", DAY,
    [cloud(600, 60, .8)] + fields("#A9C06A") + [tree(780, 410, 1.2, "#4F8A55"), wolf(134, 574, 1.5, "puff", arm="belly"), wind(284, 250, .95),
     stroke("M320 540 L440 506 M340 512 L460 540 M380 548 L420 478 M330 526 L470 520", WOOD_D, 13), stroke("M334 536 L446 516 M350 508 L444 542", "#BC8656", 10),
     bits([(350, 120, .5), (430, 70, -.4), (520, 130, .8), (600, 190, -.6), (680, 110, .3), (380, 400, -.7), (470, 420, .5), (640, 290, .5), (560, 260, -.2), (400, 190, -.9)], WOOD_D, 13, 62),
     bits([(480, 200, .4), (560, 90, .1), (700, 220, -.6), (330, 440, .3), (520, 350, -.5)], "#BC8656", 11, 56), pig_run(540, 574, .98, YELLOW), pig_run(686, 552, .98, RED)])

svg(9, "Safe with the bricks",
    "The third little pig, in a blue scarf, holds open the wooden door of the strong brick house while the pigs in red and yellow scarves run in. Far behind on the hill comes the wolf.", DUSK,
    [sun(110, 120, 44), cloud(330, 80, .8, "#FFF1D8")] + fields("#A8BE62", "#8CA868") + [wolf(92, 414, .52, "sly"), tree(228, 408, .8), brick_house(588, 500, 1.65, door="#3B271A"),
     pig(480, 520, .98, BLUE, "oh", ((-60, -112), (52, -104))), pig_run(330, 580, 1.0, YELLOW), pig_run(166, 574, 1.0, RED), word(330, 236, "Quick! Come in!", 42)])

svg(10, "He huffed and he puffed",
    "The wolf droops beside the house, worn out, with his eyes shut and his tongue hanging down. The brick house stands just as before, and three little pigs smile out of its window.", DUSK,
    [sun(110, 110, 40), cloud(420, 70, .8, "#FFF1D8")] + fields("#A8BE62", "#8CA868", False) + [brick_house(556, 530, 1.75, inside=peek(26, -70, .36, "happy") + peek(86, -70, .36, "happy") + peek(56, -58, .36, "happy")),
     wolf(168, 594, 1.4, "tired", arm="belly", rot=-9), stroke("M316 300 q14 -12 28 0 M326 322 q16 -10 30 4", "#fff", 7), stroke("M96 220 l-14 -18 M120 206 l-6 -24 M76 246 l-22 -8", "#7FC4E8", 7)])

svg(11, "Up on the roof",
    "In the moonlight the wolf stands on the roof of the brick house and reaches for the chimney. Below him, warm light glows in the window.", NIGHT,
    [stars([(60, 70), (150, 40), (240, 120), (640, 50), (740, 130), (700, 220), (40, 200)]), ell(130, 150, 44, 44, "#FFF3C4"), torn("M-20 500 Q200 470 420 500 Q640 520 820 490 V640 H-20Z", "#3F5A56"),
     tree(70, 520, 1.3, "#2F5B50"), brick_house(400, 584, 1.55, lit=True, smoke=False), wolf(400, 200, .68, "sly", arm="knock"), tree(770, 540, 1.3, "#2F5B50")])

svg(12, "Splash!",
    "Inside the brick house, the wolf lands bottom-first in the big black soup pot with a splash, arms in the air and mouth wide open. The three little pigs, in red, yellow and blue scarves, jump back in surprise.", DUSK,
    kitchen(True) + [group(412, 408, 1.0, '<g transform="scale(.95)">' + path("M-52 20 Q-58 -60 -34 -96 H34 Q60 -60 52 20Z", "#3F7A52") + stroke("M-34 -80 Q-84 -100 -90 -150 M34 -80 Q84 -100 90 -150", FUR, 22) + ell(-91, -156, 14, 13, FUR_L) + ell(91, -156, 14, 13, FUR_L)
      + '<g transform="translate(0 -124)">' + path("M-44 -20 L-46 -76 L-10 -42Z M44 -20 L46 -76 L10 -42Z", FUR_D) + ell(0, 0, 50, 43, FUR) + path("M-49 6 Q-24 2 0 14 Q24 2 49 6 Q40 44 0 44 Q-40 44 -49 6Z", FUR_L) + ell(-19, -10, 13, 13, "#fff") + ell(19, -10, 13, 13, "#fff") + ell(-19, -10, 5, 5, INK) + ell(19, -10, 5, 5, INK) + ell(0, 10, 10, 7, INK) + ell(0, 32, 12, 13, "#7A2630") + "</g></g>"),
     cauldron(412, 498, 1.45), path("M300 372 Q282 330 256 330 Q286 346 288 386Z M526 372 Q544 330 570 330 Q540 346 538 386Z", "#F2D58C"), *[ell(a, b, 7, 9, "#F2D58C") for a, b in ((250, 300), (580, 296), (286, 288), (548, 280), (232, 350), (598, 350))],
     word(412, 128, "SPLASH!", 66), pig(120, 580, 1.05, RED, "oh", UP), pig(236, 594, 1.0, YELLOW, "oh", OUT), pig(668, 588, 1.15, BLUE, "oh", UP)])

svg(13, "Turnip soup for three",
    "By the warm fire, with stars at the window, the three little pigs in red, yellow and blue scarves sit side by side at a table and smile over three steaming bowls of soup.", NIGHT,
    kitchen(True) + [pig(180, 588, 1.35, RED, "happy", ((-40, -72), (40, -72))), pig(400, 588, 1.35, YELLOW, "happy", ((-40, -72), (40, -72))), pig(620, 588, 1.35, BLUE, "happy", ((-40, -72), (40, -72))),
     f'<rect x="40" y="520" width="720" height="26" rx="8" fill="{WOOD}" filter="url(#p)"/>', f'<rect x="70" y="546" width="26" height="54" fill="{WOOD_D}"/><rect x="704" y="546" width="26" height="54" fill="{WOOD_D}"/>',
     bowl(180, 524, 1.2), bowl(400, 524, 1.2), bowl(620, 524, 1.2)])
