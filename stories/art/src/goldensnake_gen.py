#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "The Sailor and the Golden Snake".

Usage: python3 goldensnake_gen.py <output-dir>

The cast is fixed: the sailor = black bobbed hair, turquoise headband, white kilt, red sash; the great snake =
gold with lapis bands, blue brows and a long blue beard; his family = small snakes in many colours, no beards.
"""
import math
import sys
from functools import partial

from paper import CHEEK, INK, LIP, cloud, craft, ell, group, human_face, path, rect, stroke, sun, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "goldensnake")
Hands = tuple[tuple[float, float], tuple[float, float]]
GOLD, GOLD_D, GOLD_L = "#EDB53A", "#B97A1C", "#FBDD8A"
LAPIS, LAPIS_D, TURQ, CORAL = "#24479B", "#182F6B", "#35AFA8", "#D9573B"
LINEN, LINEN_D, WOOD, WOOD_D = "#FFF9EA", "#D9CDB0", "#B0713C", "#734420"
SAND, SAND_D, REED, REED_D = "#F2D79C", "#E0B873", "#4F9A5B", "#2F7350"
SEA, SEA_D, SEA_L = "#2E9DB0", "#1F6F93", "#7CCFCB"
DAY = [(0, "#6CC5D6"), (1, "#FBF0CF")]
DAWN = [(0, "#F7B58C"), (1, "#FDEBC0")]
DUSK = [(0, "#C8628A"), (.6, "#F5A568"), (1, "#FCD98F")]
STORM = [(0, "#22344F"), (1, "#5D8590")]
NIGHT = [(0, "#141F52"), (1, "#4A5BA0")]
DOWN, UP, WIDE = ((-44, -84), (44, -84)), ((-52, -214), (52, -214)), ((-72, -146), (72, -146))
WHO = {  # skin, darker skin, headband, sash
    "hero": ("#A9683E", "#87502D", TURQ, CORAL), "a": ("#8A5232", "#6B3D23", GOLD, LAPIS),
    "b": ("#BC7A4B", "#965C36", CORAL, REED), "c": ("#9A5C36", "#784426", "#F6EBD0", GOLD_D),
}


# ---------------------------------------------------------------- people
def hair(kind: str, band: str) -> tuple[str, str]:
    """The hair behind and in front of a head. kind: bob, long, lock (a child's side lock) or king (striped cloth)."""
    black = "#221C22"
    if kind == "lock":
        return "", path("M-30 -14 Q-26 -36 0 -36 Q26 -36 30 -14 Q0 -30 -30 -14Z", black, flat=True) + stroke("M30 -14 Q44 6 34 30 q-2 8 6 8", black, 9)
    if kind == "king":
        back = path("M-34 -20 Q-60 20 -52 60 H-22 L-20 0 H20 L22 60 H52 Q60 20 34 -20Z", GOLD) + stroke("M-46 16 l22 -4 M-50 32 l26 -4 M-51 47 l28 -3 M46 16 l-22 -4 M50 32 l-26 -4 M51 47 l-28 -3", LAPIS, 6)
        return back, path("M-36 -8 Q-38 -46 0 -46 Q38 -46 36 -8 Q0 -24 -36 -8Z", GOLD) + stroke("M-22 -20 L-20 -38 M-8 -24 V-44 M8 -24 V-44 M22 -20 L20 -38", LAPIS, 6)
    low = 58 if kind == "long" else 24
    back = path(f"M-39 {low} Q-48 -43 0 -43 Q48 -43 39 {low} Q0 {low + 8} -39 {low}Z", black)
    front = path("M-33 0 Q-37 -40 0 -40 Q37 -40 33 0 Q29 -18 0 -19 Q-29 -18 -33 0Z", black) + stroke("M-35 -20 Q0 -31 35 -20", band, 7)
    return back, front


def man(x: float, y: float, s: float, who: str = "hero", mood: str = "smile", arms: Hands = DOWN, *, pose: str = "stand", look: float = 0, nod: float = 0,
        style: str = "bob", dress: bool = False, front: str = "", cover: bool = False, flip: bool = False, rot: float = 0) -> str:
    """A person about 230 units tall. pose: stand, sit (cross-legged) or half (no legs). look and nod slide the face to turn the head.
    cover draws the arms over the face."""
    skin, dark, band, sash = WHO[who]
    lift = 56 if pose == "sit" else 0
    out = ""
    if pose == "stand":
        out += stroke("M-14 -56 V-10 M14 -56 V-10", skin, 16) + ell(-18, -5, 14, 6, dark) + ell(18, -5, 14, 6, dark)
    body = f'<rect x="-9" y="-168" width="18" height="22" fill="{dark}"/>' + path("M-27 -150 Q-35 -112 -24 -84 H24 Q35 -112 27 -150 Q0 -160 -27 -150Z", LINEN if dress else skin)
    hem = -56 if pose == "sit" else -16 if dress else -44
    body += path(f"M-25 -94 H25 L37 {hem} Q0 {hem + 8} -37 {hem}Z", LINEN) + stroke(f"M4 -88 L12 {hem} M-6 -88 L-10 {hem}", LINEN_D, 2.4) + stroke("M-25 -92 Q0 -86 25 -92", sash, 8)
    body += stroke("M-20 -149 Q0 -128 20 -149", GOLD if style == "king" else TURQ, 11 if style == "king" else 6)
    if pose == "sit":
        body += stroke("M-34 -66 Q-8 -50 26 -62", skin, 17) + stroke("M36 -66 Q8 -48 -26 -60", dark, 17)
    limbs = ""
    for sgn, (hx, hy) in zip((-1, 1), arms):
        d = f"M{sgn * 26} -141 Q{(sgn * 26 + hx) / 2 + sgn * 13:g} {(-141 + hy) / 2 + 10:g} {hx} {hy}"
        limbs += stroke(d, dark, 17) + stroke(d, skin, 13.5)
    limbs += front + "".join(ell(hx, hy, 11.5, 11.5, dark) + ell(hx, hy, 9.8, 9.8, skin) for hx, hy in arms)
    back, fringe = hair(style, band)
    head = back + ell(0, 0, 32, 32, skin) + f'<g transform="translate({look * 7:g} {nod * 6:g})">{human_face(mood, INK)}</g>' + fringe
    return group(x, y, s, out + f'<g transform="translate(0 {lift})">{body}{"" if cover else limbs}<g transform="translate(0 -188)">{head}</g>{limbs if cover else ""}</g>', flip, rot=rot)


def bowing(x: float, y: float, s: float) -> str:
    """The sailor flat on his knees, nose in the sand, arms stretched out to the right."""
    skin, dark, band, sash = WHO["hero"]
    out = stroke("M-84 -12 H-30", dark, 18) + stroke("M44 -26 Q84 -4 124 -8", dark, 15) + path("M-86 -20 Q-92 -78 -46 -74 Q-20 -72 -8 -60 L-22 -10 H-74Z", LINEN)
    out += path("M-30 -72 Q26 -70 58 -34 L44 -14 Q0 -22 -22 -24Z", skin) + stroke("M-28 -70 L-20 -22", sash, 8)
    head = ell(0, 0, 32, 30, "#221C22") + path("M2 26 Q26 26 30 4 Q18 6 2 26Z", skin, flat=True) + stroke("M-26 -16 Q8 -8 24 18", band, 7)
    return group(x, y, s, out + f'<g transform="translate(74 -30)">{head}</g>' + stroke("M40 -40 Q92 0 134 -8", skin, 15) + ell(138, -8, 11, 8, skin))


# ---------------------------------------------------------------- snakes
def ribbon(pts: list, w0: float, w1: float, col: str = GOLD, band: str = LAPIS, trim: str = TURQ, step: float = 46) -> str:
    """A banded snake body along a smooth line through pts, w0 wide at the start and w1 at the end."""
    ends = [pts[0], *pts, pts[-1]]
    line = []
    for p0, p1, p2, p3 in zip(ends, ends[1:], ends[2:], ends[3:]):
        for t in (i / 14 for i in range(14)):
            line.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) for a, b, c, d in zip(p0, p1, p2, p3)))
    line.append(pts[-1])
    left, right, bands, trims, run = [], [], "", "", step / 2
    for i, (x, y) in enumerate(line):
        (ax, ay), (bx, by) = line[max(i - 1, 0)], line[min(i + 1, len(line) - 1)]
        ln = math.hypot(bx - ax, by - ay) or 1
        w = (w0 + (w1 - w0) * (i / (len(line) - 1)) ** 1.5) / 2
        nx, ny = -(by - ay) / ln * w, (bx - ax) / ln * w
        left.append(f"{x + nx:.0f} {y + ny:.0f}")
        right.append(f"{x - nx:.0f} {y - ny:.0f}")
        run += math.hypot(x - ax, y - ay)
        if run >= step:
            run = 0
            k, tx, ty = .93, (bx - ax) / ln * w * .3, (by - ay) / ln * w * .3
            arc = f"M{x + nx * k:.0f} {y + ny * k:.0f} Q{x + tx * 2:.0f} {y + ty * 2:.0f} {x - nx * k:.0f} {y - ny * k:.0f} "
            bands += f'<path d="{arc}" stroke="{band}" stroke-width="{max(w * .34, 2):.1f}" fill="none"/>'
            trims += f'<path d="{arc}" transform="translate({tx * 1.5:.1f} {ty * 1.5:.1f})" stroke="{trim}" stroke-width="{max(w * .12, 1):.1f}" fill="none"/>'
    return path("M" + " L".join(left + right[::-1]) + "Z", col) + bands + trims


def beard(ln: float = 120, sway: float = 0) -> str:
    out = path(f"M-20 40 Q-20 {ln * .6:g} {sway - 9:g} {ln} Q{sway:g} {ln + 14} {sway + 12:g} {ln - 2} Q24 {ln * .6:g} 20 40Z", LAPIS)
    return out + stroke(" ".join(f"M{-15 + 5 * t + sway * t * t:.0f} {60 + (ln - 60) * t:.0f} q{15 - 5 * t:.0f} 8 {30 - 10 * t:.0f} 0" for t in ((.05, .35, .65, .92) if ln > 100 else (.5,))), GOLD_L, 4.5)


def great_head(x: float, y: float, s: float, mood: str = "smile", look: float = 0, down: float = 0, rot: float = 0, ln: float = 125, sway: float = 14) -> str:
    """The great snake's face, centred on (x, y), about 150 wide. look and down move the pupils (-1 to 1)."""
    out = beard(ln, sway) + path("M-76 -4 Q-82 -58 -42 -74 Q0 -88 42 -74 Q82 -58 76 -4 Q74 42 36 57 Q0 68 -36 57 Q-74 42 -76 -4Z", GOLD)
    out += path("M-68 14 Q-34 0 0 6 Q34 0 68 14 Q62 42 34 52 Q0 62 -34 52 Q-62 42 -68 14Z", GOLD_L, flat=True)
    out += path("M0 -80 L13 -60 L0 -38 L-13 -60Z", TURQ, flat=True) + path("M-22 -76 L-13 -62 L-24 -50 L-34 -66Z M22 -76 L13 -62 L24 -50 L34 -66Z", LAPIS, flat=True)
    out += ell(-55, 20, 11, 8, CHEEK, .4) + ell(55, 20, 11, 8, CHEEK, .4) + ell(-9, 11, 3, 4.4, GOLD_D) + ell(9, 11, 3, 4.4, GOLD_D)
    if mood in ("laugh", "shut"):
        out += stroke("M-50 -14 q15 -16 30 0 M20 -14 q15 -16 30 0" if mood == "laugh" else "M-50 -18 q15 13 30 0 M20 -18 q15 13 30 0", INK, 5)
    else:
        for a in (-35, 35):
            out += ell(a, -17, 17, 17, "#FFFDF2") + ell(a + look * 6, -17 + down * 6, 10.5, 10.5, LAPIS) + ell(a + look * 7, -17 + down * 7, 6.4, 6.4, INK) + ell(a + look * 6 + 3, -21 + down * 6, 2.6, 2.6, "#fff")
    out += stroke("M-58 -32 Q-42 -46 -17 -44 M58 -32 Q42 -46 17 -44" if mood in ("sad", "shut") else "M-60 -36 Q-40 -54 -17 -40 M60 -36 Q40 -54 17 -40", LAPIS, 10)
    if mood == "laugh":
        out += path("M-38 25 Q0 31 38 25 Q30 56 0 57 Q-30 56 -38 25Z", LIP) + ell(0, 48, 15, 6, "#E98C84")
    elif mood == "talk":
        out += path("M-24 28 Q0 33 24 28 Q18 47 0 47 Q-18 47 -24 28Z", LIP)
    elif mood in ("sad", "shut"):
        out += stroke("M-20 36 Q0 28 20 36", LIP, 4.5)
    else:
        out += stroke("M-38 25 Q-20 40 0 34 Q20 40 38 25", LIP, 4.5)
    return group(x, y, s, out, rot=rot)


def coils(x: float, y: float, s: float, neck: list, tail: int = 1) -> str:
    """Three stacked loops of body on the ground at (x, y), with a neck through the given points (local units) to the head."""
    out = ribbon([(tail * 120, -34), (tail * 190, -18), (tail * 236, -40), (tail * 262, -84)], 50, 4)
    out += ribbon([(0, -130), *neck], 66, 54)
    for w, dy in ((160, -34), (136, -80), (104, -122)):
        out += path(f"M{-w} {dy} Q{-w} {dy - 32} {-w + 40} {dy - 32} H{w - 40} Q{w} {dy - 32} {w} {dy} Q{w} {dy + 34} {w - 50} {dy + 34} H{-w + 50} Q{-w} {dy + 34} {-w} {dy}Z", GOLD)
        for a in range(-w + 34, w - 20, 48):
            out += stroke(f"M{a} {dy - 28} q12 28 0 58", LAPIS, 10) + stroke(f"M{a + 12} {dy - 28} q12 28 0 58", TURQ, 3)
    return group(x, y, s, out)


def little(x: float, y: float, s: float, col: str, band: str, mood: str = "smile", flip: bool = False, look: float = 0) -> str:
    """One of the small snakes, sitting up on its own loop, about 110 units tall."""
    out = ribbon([(-44, -10), (-8, -5), (34, -12), (28, -32), (-10, -34), (-16, -58), (2, -84)][::-1], 22, 7, col, band, GOLD_L, 21)
    face = ell(0, 0, 25, 21, col) + ell(-14, 6, 5, 3.4, CHEEK, .5) + ell(14, 6, 5, 3.4, CHEEK, .5)
    if mood == "happy":
        face += stroke("M-14 -4 q5 -6 10 0 M4 -4 q5 -6 10 0", INK, 3)
    else:
        face += "".join(ell(a, -5, 6.4, 6.4, "#fff") + ell(a + look * 2.4, -5, 3.8, 3.8, INK) for a in (-9, 9))
    face += path("M-7 7 Q0 9 7 7 Q5 15 0 15 Q-5 15 -7 7Z", LIP, flat=True)
    return group(x, y, s, out + f'<g transform="translate(4 -96)">{face}</g>', flip)


# ---------------------------------------------------------------- apes, jars, fruit
def ape(x: float, y: float, s: float, baboon: bool = False, mood: str = "happy", flip: bool = False, held: str = "") -> str:
    """A small ape (brown) or a baboon (grey, with a mane), sitting, about 120 units tall. held: drawn in the right hand at (40, -62)."""
    fur, dark, face = ("#8E8A7A", "#6A6658", "#D99A8B") if baboon else ("#8A5638", "#633A24", "#E8B98C")
    out = stroke("M-26 -12 Q-66 -8 -60 -52 q4 -14 14 -8", dark, 8) + ell(0, -34, 30, 34, fur) + ell(0, -30, 17, 21, face, .7)
    out += ell(-20, -6, 17, 8, dark) + ell(20, -6, 17, 8, dark) + (ell(0, -82, 43, 38, fur) if baboon else ell(-29, -86, 11, 11, face) + ell(29, -86, 11, 11, face))
    out += stroke("M-22 -50 Q-40 -36 -24 -20 M22 -50 Q42 -40 40 -60", dark, 12) + held + ell(0, -86, 28, 26, dark if baboon else fur) + ell(0, -78, 20, 17, face)
    out += stroke("M-14 -90 q5 -6 10 0 M4 -90 q5 -6 10 0", INK, 3) if mood == "happy" else ell(-8, -90, 4, 4, INK) + ell(8, -90, 4, 4, INK)
    return group(x, y, s, out + ell(-3, -80, 1.6, 2, INK) + ell(3, -80, 1.6, 2, INK) + stroke("M-8 -73 q8 8 16 0", LIP, 3), flip)


def jar(x: float, y: float, s: float = 1, col: str = "#F8EBCF", band: str = LAPIS) -> str:
    return group(x, y, s, path("M-15 -70 H15 L12 -56 Q36 -44 28 -14 Q24 0 0 0 Q-24 0 -28 -14 Q-36 -44 -12 -56Z", col) + stroke("M-29 -30 Q0 -22 29 -30", band, 7) + ell(0, -71, 18, 6, GOLD), shadow=False)


def melon(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, ell(0, 0, 34, 27, "#6FAE4C") + stroke("M-18 -20 Q-28 0 -18 20 M0 -25 V25 M18 -20 Q28 0 18 20", REED_D, 5), shadow=False)


def fig(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M0 -24 Q22 -4 16 10 Q0 24 -16 10 Q-22 -4 0 -24Z", "#7A3D78") + stroke("M0 -22 v-8", REED_D, 5) + stroke("M-7 -4 q-3 8 0 12", "#A96AA5", 3), shadow=False)


def grapes(x: float, y: float, s: float = 1) -> str:
    dots = [(-16, 0), (0, 0), (16, 0), (-9, 13), (8, 13), (0, 26)]
    return group(x, y, s, stroke("M0 -8 v-14", REED_D, 5) + "".join(ell(a, b, 10, 10, "#5A4AA0") + ell(a - 3, b - 3, 2.6, 2.6, "#B4A8E0") for a, b in dots), shadow=False)


# ---------------------------------------------------------------- places
def frieze(col: str = LAPIS_D) -> str:
    """A painted border along the top and bottom edges."""
    out = ""
    for y in (0, 576):
        out += f'<rect y="{y}" width="800" height="24" fill="{col}"/>' + "".join(
            f'<rect x="{a}" y="{y + 5}" width="26" height="14" fill="{(GOLD, TURQ, LINEN, CORAL)[i % 4]}"/>' for i, a in enumerate(range(7, 800, 40)))
    return out


def zig(rows: list, col: str = "#D6F1EA", w: float = 4, op: float = .75) -> str:
    """Painted water lines, zigzag as on Egyptian walls. rows: (x, y, number of peaks)."""
    return stroke(" ".join(f"M{x} {y} " + "l12 -9 l12 9 " * n for x, y, n in rows), col, w, op)


def sea(y: float, col: str = SEA, deep: str = SEA_D) -> str:
    return (torn(f"M-20 {y} Q180 {y - 14} 400 {y} Q620 {y + 12} 820 {y - 4} V640 H-20Z", col) + torn(f"M-20 {y + 84} Q200 {y + 62} 420 {y + 86} Q640 {y + 100} 820 {y + 74} V640 H-20Z", deep)
            + zig([(60, y + 46, 5), (330, y + 58, 6), (610, y + 44, 5), (170, y + 128, 5), (480, y + 140, 6)]))


def beach(y: float, col: str = SAND, dark: str = SAND_D) -> str:
    return torn(f"M-20 {y + 10} Q200 {y - 26} 430 {y} Q640 {y + 22} 820 {y - 12} V640 H-20Z", dark) + torn(f"M-20 {y + 66} Q220 {y + 34} 460 {y + 60} Q660 {y + 76} 820 {y + 44} V640 H-20Z", col)


def palm(x: float, y: float, s: float = 1, lean: float = 20, h: float = 240, col: str = REED, dark: str = REED_D, rot: float = 0) -> str:
    out = path(f"M-15 0 Q-10 {-h / 2:g} {lean - 8:g} {-h} H{lean + 8:g} Q14 {-h / 2:g} 17 0Z", WOOD)
    out += stroke(" ".join(f"M{-13 + lean * t * t + 4 * t:.0f} {-h * t:.0f} q13 8 {25 - 8 * t:.0f} 0" for t in (.1, .25, .4, .55, .7, .85)), WOOD_D, 4)
    for r in (200, 240, 285, 325, 0, 165):
        leaf = path("M0 0 Q56 -46 124 14 L98 8 L92 18 L70 4 L60 14 L38 0Z", col) + path("M0 0 Q56 -46 124 14 Q56 -22 0 0Z", dark, flat=True)
        mirror = 90 < r < 270
        out += f'<g transform="translate({lean} {-h}) rotate({r - 180 if mirror else r}) scale({-1 if mirror else 1} 1)">{leaf}</g>'
    return group(x, y, s, out + ell(lean - 9, -h + 12, 9, 11, "#C4552F") + ell(lean + 8, -h + 14, 9, 11, "#C4552F"), rot=rot)


def bush(x: float, y: float, s: float = 1, col: str = REED, fruit: str = "") -> str:
    out = ell(-46, -30, 42, 34, col) + ell(44, -32, 44, 36, col) + ell(0, -58, 48, 44, col) + ell(-4, -24, 60, 28, col)
    return group(x, y, s, out + ("".join(ell(a, b, 7, 8, fruit) for a, b in ((-50, -40), (-14, -72), (20, -48), (54, -42), (-20, -26))) if fruit else ""))


def papyrus(x: float, y: float, s: float = 1) -> str:
    fan = "".join(stroke(f"M0 -100 L{a} {b}", REED, 5) for a, b in ((-34, -122), (-22, -138), (-7, -146), (8, -146), (23, -138), (34, -122)))
    return group(x, y, s, "".join(f'<g transform="rotate({r})">{stroke("M0 0 V-102", REED_D, 6)}{fan}</g>' for r in (-14, 4, 20)))


def ship(x: float, y: float, s: float, crew: list, rot: float = 0, oars: bool = True, sail: bool = True) -> str:
    """The Egyptian ship, prow to the right. crew: figures in ship units, standing at about y = -4."""
    out = stroke("M0 -10 V-330", WOOD_D, 12)
    if sail:
        out += path("M-128 -316 Q0 -326 128 -316 Q144 -236 122 -152 Q0 -136 -122 -152 Q-144 -236 -128 -316Z", LINEN)
        out += path("M-84 -320 L-44 -322 Q-52 -230 -40 -143 L-80 -147 Q-94 -236 -84 -320Z M84 -320 L44 -322 Q52 -230 40 -143 L80 -147 Q94 -236 84 -320Z", CORAL, flat=True)
        out += stroke("M-138 -316 Q0 -328 138 -316 M-130 -152 Q0 -136 130 -152", WOOD_D, 8)
    out += "".join(crew) + path("M-236 -96 Q-214 -104 -204 -78 Q-172 -26 0 -24 Q170 -26 204 -92 Q214 -122 244 -126 Q250 -20 150 18 Q0 46 -150 18 Q-236 -16 -236 -96Z", WOOD)
    out += stroke("M-212 -46 Q-150 -2 0 2 Q150 0 220 -56", GOLD, 9) + stroke("M-192 -18 Q-130 16 0 20 Q130 18 200 -26", TURQ, 5)
    if oars:
        out += "".join(stroke(f"M{a} -14 l-26 66", WOOD_D, 7) + ell(a - 28, 56, 8, 15, WOOD_D) for a in (-120, -70, -20, 30, 80, 130))
    return group(x, y, s, out, rot=rot)


def crew(spots: list, mood: str = "happy") -> list:
    """Small sailors for the ship. spots: (x, who, arms)."""
    return [man(x, 0, .5, w, mood, a, pose="half") for x, w, a in spots]


def stars(pts: list) -> str:
    return "".join(path(f"M{a} {b - 7} L{a + 2} {b - 2} L{a + 7} {b} L{a + 2} {b + 2} L{a} {b + 7} L{a - 2} {b + 2} L{a - 7} {b} L{a - 2} {b - 2}Z", "#FFF3C4") for a, b in pts)


def moon(x: float, y: float, r: float = 36) -> str:
    return ell(x, y, r + 12, r + 12, "#FFF3C4", .25) + ell(x, y, r, r, "#FFF3CF") + ell(x - r * .3, y - r * .2, r * .2, r * .2, "#EBD9A4") + ell(x + r * .3, y + r * .3, r * .15, r * .15, "#EBD9A4")


def word(x: float, y: float, text: str, size: int = 50, rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{LAPIS_D}" stroke="#FFF6E2" stroke-width="8" paint-order="stroke">{text}</text>')


def fire(x: float, y: float, s: float = 1) -> str:
    out = path("M-46 -8 Q-52 -60 -24 -46 Q-14 -120 8 -70 Q30 -96 34 -44 Q52 -44 44 -8Z", "#F0803A") + path("M-24 -8 Q-24 -40 -8 -30 Q2 -66 14 -32 Q28 -34 24 -8Z", "#FFD766")
    return group(x, y, s, out + stroke("M-50 -4 L46 -14 M-46 -14 L50 -4", WOOD_D, 13))


FAMILY = [(TURQ, LAPIS), (CORAL, GOLD_L), ("#8E63B5", GOLD_L), ("#7DB84E", REED_D), ("#F0A23A", CORAL), ("#4F86D0", "#D6F1EA"), ("#E98AA0", "#8E3B6B")]


def family(spots: list, mood: str = "smile") -> list:
    """Little snakes in a cycle of colours. spots: (x, y, scale, look)."""
    return [little(x, y, s, *FAMILY[i % 7], mood if i % 3 else "happy", look < 0, abs(look)) for i, (x, y, s, look) in enumerate(spots)]


# ---------------------------------------------------------------- pages
svg(1, "The Sailor and the Golden Snake",
    "On a sandy island, an enormous golden snake with blue bands, blue brows and a long blue beard bends down to look at a small sailor in a white kilt. The sailor looks up at him with open arms.", DAY,
    [sun(120, 116, 44), cloud(250, 76, .7), sea(330), beach(440), palm(740, 470, 1.25, -30), coils(500, 560, 1.12, [(70, -230), (60, -320), (-40, -350)]),
     great_head(430, 172, 1.25, look=-1, down=1, rot=8, sway=-16), man(172, 556, 1.05, mood="oh", arms=WIDE, look=1.3, nod=-1.4), frieze()])

svg(2, "Goodbye, Sailor",
    "A long wooden ship with a red and white striped sail floats by the shore, and seven sailors stand on deck with their arms up. On the bank a woman in a white dress, a girl and a boy wave to them.", DAWN,
    [sun(690, 116, 42), sea(372), ship(470, 440, 1.12, crew([(-160, "a", UP), (-112, "c", DOWN), (-64, "b", UP), (-14, "hero", ((-40, -90), (52, -214))), (44, "a", DOWN), (96, "c", UP), (146, "b", DOWN)])),
     torn("M-20 500 Q120 470 300 516 Q380 540 420 640 H-20Z", SAND), papyrus(40, 520, 1.3), man(126, 568, .92, "b", "smile", ((-42, -90), (54, -210)), style="long", dress=True, look=1),
     man(214, 572, .58, "hero", "happy", UP, dress=True, look=1), man(280, 574, .52, "b", "happy", ((-44, -90), (52, -214)), style="lock", look=1), frieze()])

svg(3, "Not a puff",
    "Close up on deck, two sailors fold their arms and a third points at the sky. Beside them our sailor puts a hand to his ear and looks round, while a small curl of wind blows past his head. A dark cloud is coming up behind them.", DAY,
    [cloud(410, 190, 1.5, "#6F8597"), sea(400), rect(0, 0, 800, 74, LINEN), "".join(f'<rect x="{a}" width="58" height="70" fill="{CORAL}"/>' for a in range(30, 800, 150)), stroke("M-10 78 H810", WOOD_D, 13),
     man(130, 640, 1.65, "a", "smile", ((26, -112), (-26, -104)), pose="half"), man(322, 650, 1.6, "b", "happy", ((-44, -92), (34, -232)), pose="half", look=-.5),
     man(500, 640, 1.6, "c", "smile", ((28, -104), (-28, -114)), pose="half", look=-.5), man(676, 640, 1.65, "hero", "oh", ((-42, -88), (39, -186)), pose="half", look=1.2),
     stroke("M640 150 Q700 126 750 150 q26 22 4 38 q-20 4 -16 -14 M660 178 Q690 164 716 176", "#fff", 7), rect(-10, 520, 820, 100, WOOD), stroke("M0 536 H800", GOLD, 9), stroke("M0 562 H800", TURQ, 6)])

svg(4, "The wave",
    "Under a dark stormy sky, a gigantic curling wave lifts the sailor, who hugs a plank of wood. Far away on the other side, the ship is blown off with its sailors on board.", STORM,
    [cloud(170, 70, 1.6, "#3B4D66"), cloud(600, 60, 1.9, "#3B4D66"), stroke(" ".join(f"M{a} {b} l-12 34" for a, b in ((330, 130), (400, 190), (470, 120), (540, 180), (700, 170), (760, 120), (90, 150), (440, 260), (640, 130))), "#BFD9E0", 4, .7),
     torn("M-20 380 Q200 340 420 392 Q640 350 820 390 V640 H-20Z", "#3E8496"), ship(640, 372, .55, crew([(-130, "a", DOWN), (-70, "b", UP), (60, "c", UP), (120, "a", DOWN)], "oh"), rot=9, oars=False),
     path("M-20 640 V250 Q90 90 270 140 Q400 180 384 290 Q352 214 280 232 Q210 262 262 370 Q340 500 560 520 L600 640Z", SEA, True), path("M270 140 Q400 180 384 290 Q352 214 280 232 Q220 250 236 310 Q160 220 270 140Z", SEA_L),
     stroke("M10 330 Q90 200 220 176 M30 420 Q90 290 190 246 M90 500 Q110 400 180 330", "#D6F1EA", 7, .7), "".join(ell(a, b, r, r, "#F2FBF6") for a, b, r in ((390, 296, 15), (368, 268, 18), (404, 322, 9), (418, 280, 8), (336, 246, 16))),
     man(150, 448, .92, "hero", "oh", ((-50, -100), (56, -106)), pose="half", look=.6, front=group(0, -92, 1, rect(-92, -13, 184, 26, WOOD), shadow=False), rot=-14),
     torn("M-20 470 Q60 410 150 420 Q260 436 330 510 Q520 470 820 520 V640 H-20Z", SEA_D), zig([(60, 540, 5), (330, 566, 6), (590, 556, 5)])])

svg(5, "All alone",
    "On a wide empty beach at sunrise the sailor sits alone, one hand on his heart. His plank lies on the sand near him, and there is nothing on the sea at all.", DAWN,
    [ell(560, 292, 96, 96, "#FFF0B8", .5), ell(560, 292, 62, 62, "#FFD766"), sea(300, "#6FBFB9", SEA), beach(420), bush(90, 470, 1.3), bush(-10, 540, 1.3, REED_D), palm(196, 470, 1.15, 40),
     man(330, 556, 1.05, "hero", "sad", ((-42, -84), (10, -122)), pose="sit", look=.8), group(560, 540, 1, rect(-92, -13, 184, 26, WOOD) + stroke("M-70 0 H20 M44 2 H76", WOOD_D, 3), rot=-7),
     stroke("M660 566 l16 -4 M700 580 l16 -4 M736 560 l16 -4", SAND_D, 8)])

svg(6, "One more fig",
    "The sailor stretches his arms round a wobbling heap of melons, grapes and figs that reaches up to his chin. One melon is rolling away, and a small blue bird on the ground watches it.", DAY,
    [cloud(560, 90, .9), torn("M-20 330 Q200 270 420 320 Q640 280 820 330 V640 H-20Z", "#8CC27A"), beach(450), bush(110, 420, 1.7, REED_D, "#7A3D78"), bush(700, 420, 1.8, REED, "#7A3D78"), palm(580, 440, 1.1, -30),
     man(340, 580, 1.75, "hero", "oh", ((-56, -88), (56, -88)), look=.6, nod=.5, front=melon(-24, -92, .95) + melon(30, -92, .95) + grapes(-36, -128, .8) + fig(44, -130, .95) + fig(-2, -124, 1) + fig(20, -128, .9)),
     melon(590, 556, 1.4), stroke("M494 526 q20 -26 44 -10 M480 560 q24 -18 46 -6", "#fff", 6), group(712, 560, 1.1, ell(0, -26, 27, 20, "#4F86D0") + path("M-22 -30 L-58 -44 L-46 -20Z", LAPIS) + ell(18, -48, 15, 15, "#4F86D0") + path("M30 -52 L48 -46 L30 -42Z", GOLD)
     + ell(21, -51, 3, 3, INK) + stroke("M-6 -8 V0 M8 -8 V0", GOLD_D, 4), flip=True)])

svg(7, "Rrrrumble!",
    "Beside a small fire the sailor hides his face behind his hands. The palm trees lean and shake, and behind them slides a long golden body with blue bands.", DUSK,
    [torn("M-20 330 Q200 290 420 330 Q640 300 820 330 V640 H-20Z", "#B98A5A"), ribbon([(-60, 330), (90, 250), (250, 350), (420, 262), (590, 350), (730, 262), (870, 320)], 92, 92), palm(120, 474, 1.35, -50, rot=-11), palm(560, 470, 1.3, 50, rot=9), palm(740, 490, 1.35, 60, rot=13),
     bush(330, 460, 1.0, REED_D), beach(450, "#EDC083", "#CF9558"), man(300, 584, 1.25, "hero", "oh", ((-13, -188), (13, -188)), pose="sit", cover=True), fire(520, 580, 1.15),
     stroke("M196 420 l-20 -14 M190 450 h-24 M404 420 l20 -14 M410 450 h24", LAPIS_D, 6), word(345, 84, "RRRRUMBLE!", 54, -4)])

svg(8, "Thirty cubits long",
    "The whole snake is here: gold with blue bands, winding right across the island between the palm trees, with his bearded head high in the air. Down on the sand the sailor, very small, peeps up at him.", DUSK,
    [sun(110, 130, 46), torn("M-20 390 Q200 350 420 380 Q640 350 820 390 V640 H-20Z", "#A9A25C"), palm(90, 430, 1.0, 20), palm(420, 410, .95, -20),
     palm(735, 420, 1.0, 26, 200), beach(440, "#EDC083", "#CF9558"),
     ribbon([(560, 190), (660, 250), (650, 335), (500, 352), (300, 336), (140, 350), (110, 420), (200, 466), (380, 452), (560, 470), (690, 450), (750, 390), (735, 330)], 84, 5),
     great_head(540, 160, 1.2, "smile", -1, 1, 10, 135, -18), man(340, 596, .46, "hero", "oh", ((-19, -178), (32, -168)), look=.8, nod=-1.4, cover=True)])

svg(9, "What brought you here?",
    "The snake lowers his enormous golden face until it fills the sky. Under it the sailor kneels with his nose in the sand and his arms stretched out.", [(0, "#2D3F86"), (1, "#F2A071")],
    [stars([(60, 70), (740, 60), (700, 230), (110, 220), (40, 330)]), torn("M-20 400 Q200 360 420 390 Q640 360 820 400 V640 H-20Z", "#7E6A6A"), ribbon([(880, -60), (740, 90), (600, 190), (430, 230)], 150, 150), beach(470, "#EDC083", "#CF9558"),
     great_head(410, 214, 2.35, "talk", -.4, 1, 0, 108, 26), bowing(250, 580, 1.05)])

svg(10, "Carried like a kitten",
    "The snake glides through the palm trees with the sailor sitting unhurt inside his open mouth, as if in a small boat. The sailor holds on to the bottom lip and looks out with wide eyes.", [(0, "#3C4E94"), (1, "#F0A8A0")],
    [moon(350, 90, 36), torn("M-20 380 Q200 330 420 370 Q640 330 820 380 V640 H-20Z", "#4C7F72"), palm(110, 440, 1.3, 26, col="#3F8662", dark="#27604D"), palm(740, 440, 1.25, -20, col="#3F8662", dark="#27604D"),
     torn("M-20 520 Q220 480 460 510 Q640 530 820 500 V640 H-20Z", "#C79A6B"), ribbon([(380, 300), (280, 330), (300, 440), (200, 520), (70, 510), (-60, 540)], 110, 100),
     group(400, 300, 1.35, path("M-70 -6 Q-30 -92 40 -96 Q140 -70 178 -58 L166 34 Q80 74 -20 34Z", "#8C2F3A") + path("M-76 0 Q-84 -92 -6 -120 Q80 -146 172 -104 Q204 -86 190 -66 Q176 -56 150 -62 Q60 -84 -8 -14Z", GOLD)
           + ell(64, -104, 17, 17, "#FFFDF2") + ell(69, -100, 10, 10, LAPIS) + ell(70, -99, 6, 6, INK) + stroke("M34 -124 Q60 -146 90 -124", LAPIS, 10) + ell(178, -88, 4, 5, GOLD_D) + path("M-30 -108 L-14 -92 L-30 -70 L-48 -86Z", TURQ, flat=True)
           + man(98, 64, .55, "hero", "oh", ((-46, -76), (46, -76)), pose="half", look=.8) + f'<g transform="translate(96 26) rotate(-6)">{beard(130, -30)}</g>'
           + path("M-76 0 Q-60 -22 -8 -14 Q50 34 130 22 Q172 12 184 -6 Q200 2 192 20 Q160 72 70 74 Q-50 74 -76 0Z", GOLD) + path("M10 24 Q70 48 180 14 Q150 58 74 60 Q30 58 10 24Z", GOLD_L, flat=True) + ell(73, 21, 6, 6, WHO["hero"][0]) + ell(123, 20, 6, 6, WHO["hero"][0])),
     stroke("M60 580 h60 M160 592 h40 M560 570 h70 M660 588 h40", "#A87C50", 6), bush(700, 610, 1.1, "#2F6E58")])

svg(11, "The words came",
    "In a leafy hollow at night the sailor throws his arms wide and tells his story. A paper bubble above him shows the ship and the big wave. The snake rests his chin on his own coils and listens.", NIGHT,
    [stars([(420, 60), (480, 120), (740, 70), (40, 300), (770, 200)]), torn("M-20 330 Q200 280 420 340 Q640 280 820 320 V640 H-20Z", "#2C6158"), bush(30, 470, 1.5, "#2F7358"), bush(770, 430, 1.6, "#2F7358"), torn("M-20 490 Q220 450 460 480 Q640 500 820 470 V640 H-20Z", "#8A9A5C"),
     coils(560, 570, 1.1, [(10, -150)]), great_head(560, 378, 1.35, "smile", -1, 0, -4, 112, -12), "".join(group(a, b, 1, path("M-46 0 Q0 -30 46 0 Q0 22 -46 0Z", c) + stroke("M-36 0 H36", REED_D, 3), rot=r) for a, b, c, r in ((60, 580, REED, 10), (140, 592, "#6FAE4C", -8), (300, 586, REED, -14), (230, 594, "#6FAE4C", 12))),
     man(180, 578, 1.1, "hero", "talk", WIDE, look=1), ell(214, 294, 9, 9, LINEN), ell(230, 268, 13, 13, LINEN),
     group(220, 140, 1, path("M-170 0 Q-180 -96 -90 -100 Q0 -126 90 -100 Q184 -94 172 0 Q180 92 80 96 Q0 116 -84 98 Q-180 90 -170 0Z", LINEN) + path("M-140 40 Q-120 -56 -50 -52 Q-14 -44 -20 -10 Q-50 -30 -62 0 Q-54 40 0 36 Q80 24 140 42 Q120 84 0 86 Q-120 84 -140 40Z", SEA)), ship(284, 172, .32, [], 12, False)])

svg(12, "Four moons",
    "Four round moons hang in a row across the night sky above the sea. The sailor sits on the snake's golden coils with one hand up, counting, and the snake looks up at the moons too.", NIGHT,
    [stars([(60, 200), (180, 60), (330, 210), (500, 50), (640, 210), (760, 60), (420, 130)]), moon(110, 126, 38), moon(290, 100, 42), moon(480, 100, 46), moon(676, 124, 50), sea(360, "#2C5C96", "#22407C"), torn("M-20 520 Q220 480 460 510 Q640 530 820 500 V640 H-20Z", "#A79A86"),
     coils(330, 578, 1.15, [(-110, -200), (-150, -190)], tail=1), great_head(150, 366, 1.12, "smile", .8, -1, -8, 120, 12), man(372, 416, .8, "hero", "smile", ((-42, -84), (56, -206)), pose="sit", look=.6, nod=-1.5)])

svg(13, "Meet my family",
    "Little snakes of every colour pop up all round the sailor, turquoise, red, purple, green, orange, blue and pink. He sits laughing in the middle with one in his arms, and the great golden snake smiles behind them.", DAY,
    [cloud(120, 90, .8), torn("M-20 300 Q200 250 420 300 Q640 250 820 300 V640 H-20Z", "#A8CF7E"), palm(80, 420, 1.15, 30), palm(740, 420, 1.15, -30), ribbon([(420, 160), (560, 250), (640, 330), (520, 400), (300, 390)], 100, 100), great_head(400, 150, 1.45, "smile", 0, 1, 0, 110, 14),
     torn("M-20 400 Q220 370 460 396 Q640 410 820 380 V640 H-20Z", "#7DB862"), *family([(60, 470, .9, 1), (180, 446, .85, 1), (610, 446, .85, -1), (730, 470, .9, -1), (520, 420, .7, -1), (270, 420, .7, 1)]),
     man(400, 576, 1.25, "hero", "happy", ((-30, -92), (34, -92)), pose="sit", front=little(2, -70, .56, *FAMILY[2])), *family([(110, 578, 1.15, 1), (236, 590, 1.05, 1), (560, 590, 1.05, -1), (690, 580, 1.2, -1), (30, 590, .9, 1), (776, 590, .9, -1)])])

svg(14, "I miss her",
    "On a purple evening the great snake lies with his chin on the sand and his eyes shut. The sailor sits close and leans his head on the golden cheek. One star falls over the quiet sea.", [(0, "#3B3373"), (.7, "#B77FA6"), (1, "#F3C1A5")],
    [stars([(90, 80), (220, 140), (430, 60), (700, 160), (760, 50)]), stroke("M540 60 L640 130", "#FFF3C4", 5, .7), stars([(646, 134)]), sea(330, "#6C76AE", "#52609C"), beach(460, "#DDB89A", "#BE9184"),
     ribbon([(480, 450), (620, 410), (740, 450), (880, 420)], 110, 104), great_head(420, 460, 1.55, "shut", rot=-3, ln=90, sway=-30), man(246, 586, 1.05, "hero", "asleep", ((-32, -84), (58, -118)), pose="sit", look=.6, rot=13)])


def panel(i: int, sky: str, low: str, inner: str) -> str:
    """One of four tall cards for the four moons, clipped so nothing spills out."""
    x = 24 + i * 192
    card = f'<clipPath id="c{i}"><rect x="{x}" y="42" width="176" height="516" rx="12"/></clipPath>' + rect(x - 5, 37, 186, 526, LINEN, 14, True)
    return card + f'<g clip-path="url(#c{i})"><rect x="{x}" y="42" width="176" height="516" fill="{sky}"/>' + path(f"M{x - 10} 440 Q{x + 88} 410 {x + 190} 440 V570 H{x - 10}Z", low) + f'<g transform="translate({x + 88} 0)">{moon(0, 104, 34)}{inner}</g></g>'


svg(15, "One moon, two moons",
    "Four tall cards, each with a round moon at the top. The sailor slides down the snake's back, then fishes with a rod, then little snakes tie knots in the great snake's beard, and last the sailor stands looking out to sea.", [(0, LAPIS), (1, LAPIS_D)],
    [frieze(),
     panel(0, "#58A9BE", SAND, ribbon([(-100, 190), (-50, 230), (10, 350), (60, 460), (130, 490)], 62, 50) + man(-4, 350, .62, "hero", "happy", UP, pose="sit", rot=24) + little(44, 540, .8, *FAMILY[0], "happy")),
     panel(1, "#F0A46C", SEA, path("M-100 470 Q-20 456 8 492 Q24 530 14 570 H-100Z", SAND_D) + stroke("M-6 462 L62 300", WOOD_D, 6) + stroke("M62 300 V488", LINEN, 2.5) + man(-32, 484, .74, "hero", "smile", ((-34, -76), (52, -106)), pose="sit", look=1) + group(60, 512, 1, ell(0, 0, 25, 14, CORAL) + path("M-20 0 L-42 -14 V14Z", CORAL) + ell(12, -3, 3, 3, INK)) + zig([(24, 548, 2)])),
     panel(2, "#7E78BE", "#7DB862", ribbon([(0, 260), (70, 330), (120, 430)], 60, 60) + great_head(-4, 262, .92, "laugh", ln=230, sway=0) + stroke("M-16 408 q16 16 32 0 q-16 -16 -32 0 M-15 440 q14 14 28 0 q-14 -14 -28 0", GOLD_L, 6) + little(-48, 536, .92, *FAMILY[1]) + little(50, 536, .92, *FAMILY[5], flip=True)),
     panel(3, "#24387E", SAND, f'<rect x="-100" y="330" width="200" height="100" fill="{SEA_D}"/>' + zig([(-70, 372, 5), (-20, 402, 3)]) + path("M-100 440 Q0 408 100 440 V570 H-100Z", SAND) + man(0, 540, .86, "hero", "sad", ((-42, -84), (30, -212)), look=.9))])

svg(16, "A ship!",
    "At the very top of a tall palm tree the sailor stands and points out to sea, where a ship with a red and white sail and waving sailors is coming. The snake's head has risen up right beside him, as high as the tree.", DAY,
    [cloud(110, 80, .8), sea(390), zig([(40, 470, 4)]), ship(180, 420, .62, crew([(-150, "a", UP), (-90, "b", UP), (-30, "c", UP), (40, "a", UP), (110, "b", UP)])), torn("M330 640 Q420 540 560 548 Q700 530 820 520 V640Z", SAND),
     ribbon([(680, 200), (742, 330), (690, 450), (740, 600)], 100, 110), palm(500, 640, 1.45, -20, 262), great_head(664, 158, 1.3, "smile", -1, .4, -6, 125, 10), man(462, 380, .92, "hero", "happy", ((-88, -160), (34, -88)), look=-1.2)])

svg(17, "One small pot",
    "The sailor holds up one small pot. The snake laughs with his mouth wide open, and behind him tower heaps and heaps of perfume jars, big and small.", DAWN,
    [torn("M-20 340 Q200 300 420 340 Q640 300 820 330 V640 H-20Z", "#9CC27A"), palm(10, 440, 1.2, 20, rot=-6), beach(450),
     *[jar(a, b, s, c, d) for a, b, s, c, d in ((350, 300, 1.1, "#F8EBCF", LAPIS), (430, 300, 1.1, TURQ, GOLD), (670, 300, 1.1, "#F8EBCF", CORAL), (750, 300, 1.1, CORAL, GOLD_L), (320, 390, 1.35, CORAL, GOLD_L), (400, 390, 1.35, "#F8EBCF", TURQ), (710, 390, 1.35, TURQ, GOLD), (780, 390, 1.35, "#F8EBCF", LAPIS), (330, 490, 1.5, "#F8EBCF", LAPIS), (770, 490, 1.5, LAPIS, GOLD))],
     coils(560, 574, 1.05, [(30, -220), (10, -300)], tail=1), great_head(560, 220, 1.5, "laugh", rot=-7, ln=120, sway=20), man(160, 576, 1.2, "hero", "smile", ((-44, -84), (62, -186)), look=1.2, nod=-1, front=jar(62, -178, .5)),
     word(305, 96, "Ho, ho, HO!", 48, -6)])

svg(18, "Goodbye, little one",
    "On the shore the sailor hugs the snake's golden nose. Behind them the ship is loaded with jars, two brown apes and one grey baboon, and a sailor on deck throws up his hands. Two little snakes sit on the sand.", DAY,
    [sun(80, 96, 38), sea(330), ship(222, 400, .9, [man(-168, 6, .56, "a", "oh", UP, pose="half", look=1), jar(-112, -20, .95, TURQ, GOLD), ape(-58, -18, .72), jar(-8, -20, .95), ape(46, -18, .8, True), ape(116, -18, .72, flip=True)], oars=False), beach(470),
     ribbon([(560, 450), (690, 390), (740, 280), (690, 190), (770, 110), (860, 130)], 116, 90), great_head(576, 440, 1.5, "laugh", rot=5, ln=90, sway=-30), man(400, 584, 1.12, "hero", "happy", ((84, -94), (96, -126)), look=1.3), *family([(80, 580, .95, 1), (190, 588, .85, 1)])])

svg(19, "Only waves",
    "At sunset the sailor stands at the back of the ship and waves. Where the island was, only the tops of two palm trees and the tip of a golden tail show above the waves.", DUSK,
    [ell(300, 300, 110, 110, "#FFE7A0", .5), ell(300, 300, 74, 74, "#FFDB7A"), torn("M-20 330 Q180 310 400 330 Q620 342 820 326 V640 H-20Z", "#C77E86"), palm(96, 480, .95, -14, 150), palm(196, 500, .8, 20, 140), ribbon([(300, 500), (290, 420), (330, 372), (376, 352)], 48, 5),
     torn("M-20 408 Q120 390 260 412 Q420 400 820 410 V640 H-20Z", "#8A6A98"), stroke("M54 424 q30 -14 60 0 M160 436 q30 -14 60 0 M262 430 q30 -14 60 0", "#FCE3C0", 5),
     ship(588, 470, .86, [man(-176, 4, .66, "hero", "smile", ((-52, -214), (42, -90)), pose="half", look=-1.3), ape(-104, -20, .8, True), jar(-46, -20, 1), man(20, 4, .56, "a", "happy", pose="half"), ape(76, -20, .72), man(140, 4, .56, "b", "happy", pose="half")]),
     torn("M-20 540 Q200 516 420 540 Q640 556 820 530 V640 H-20Z", "#5C5688"), zig([(60, 580, 5), (340, 584, 6), (620, 576, 5)], "#F3C7A8")])


def column(x: float) -> str:
    return rect(x - 26, 96, 52, 420, "#FFF6DF", shadow=True) + path(f"M{x - 26} 150 Q{x - 60} 110 {x - 54} 70 H{x + 54} Q{x + 60} 110 {x + 26} 150Z", TURQ) + stroke(f"M{x} 148 V74 M{x - 14} 148 Q{x - 32} 110 {x - 28} 76 M{x + 14} 148 Q{x + 32} 110 {x + 28} 76", LAPIS, 5) + stroke(f"M{x - 24} 166 h48 M{x - 24} 480 h48", CORAL, 9)


svg(20, "Before the king",
    "In a hall with painted columns, the sailor spreads his arms and tells his story to a king in a gold and blue striped headcloth, who leans forward on his throne. Beside the throne an ape is eating the king's grapes, and perfume jars stand on the floor.", [(0, "#F4D79A"), (1, "#E9B974")],
    [column(80), column(330), column(730), torn("M-20 500 Q220 484 460 500 Q640 510 820 494 V640 H-20Z", "#B9683F"), rect(540, 250, 130, 280, LAPIS, 8, True), stroke("M556 268 H654 V500", GOLD, 8), rect(500, 420, 160, 120, GOLD, 6, True), stroke("M520 446 H640 M520 474 H640 M520 502 H640", LAPIS, 7),
     man(570, 462, 1.15, "b", "smile", ((-46, -88), (44, -84)), pose="sit", style="king", look=-1.2, rot=-6), rect(476, 530, 200, 30, WOOD, 6, True), man(230, 572, 1.25, "hero", "talk", WIDE, look=1.2),
     jar(60, 560, 1.2, TURQ, GOLD), jar(118, 572, 1.0), jar(420, 566, 1.0, CORAL, GOLD_L), ape(728, 566, 1.05, flip=True, held=grapes(40, -64, .8)), frieze()])

svg(21, "Tell me about the snake",
    "At night on the flat roof of a mud-brick house, the sailor sits with his little girl in his lap, and they look at each other. A small wooden toy snake painted gold lies beside them, and a full moon shines over the quiet sea.", NIGHT,
    [stars([(70, 90), (190, 170), (330, 70), (440, 180), (740, 90), (690, 260), (40, 260)]), moon(500, 130, 56), sea(340, "#2C5C96", "#22407C"), stroke("M500 372 h60 M486 392 h88 M508 412 h44", "#FFF3CF", 5, .7), palm(730, 470, 1.35, -30, col="#2F6E58", dark="#1F5147"),
     rect(-20, 440, 840, 200, "#A9764F"), rect(-20, 428, 840, 26, "#C99565"), rect(130, 540, 470, 40, CORAL, 8, True), stroke("M160 544 V576 M190 544 V576 M540 544 V576 M570 544 V576", GOLD_L, 6),
     man(340, 572, 1.5, "hero", "smile", ((-34, -84), (68, -106)), pose="sit", look=.7, nod=1.2), man(396, 552, .86, "hero", "happy", ((-34, -112), (34, -84)), pose="sit", dress=True, look=-1, nod=-.8), stroke("M442 497 L404 508", WHO["hero"][1], 25), stroke("M442 497 L404 508", WHO["hero"][0], 20), ell(400, 509, 15, 14, WHO["hero"][1]), ell(400, 509, 13, 12, WHO["hero"][0]),
     ribbon([(640, 552), (668, 566), (694, 548), (722, 566), (752, 552)], 18, 4, step=18), ell(636, 546, 15, 12, GOLD), ell(630, 543, 2.4, 2.4, INK), ell(641, 543, 2.4, 2.4, INK)])
