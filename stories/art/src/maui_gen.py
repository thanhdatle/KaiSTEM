#!/usr/bin/env python3
"""Generates the 13 flip-book SVGs for "Māui and the Sun".

Usage: python3 maui_gen.py <output-dir>

The cast is fixed: Māui, the smallest, has a red cape; his four big brothers have green, yellow,
blue and cream capes. All wear plain flax kilts and topknots. The clothes are deliberately plain:
no tattoo, carving or weaving patterns. The sun is a big folded-paper face.
"""
import sys
from functools import partial
from math import cos, pi, radians, sin

from paper import CHEEK, INK, cloud, craft, ell, group, path, rect, stroke, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "maui")
SKIN, SKIN_D, HAIR = "#B97A50", "#8F5836", "#2A1D1A"
FLAX, FLAX_D, FLAX_L = "#C9B45E", "#7F6B2B", "#F0E2A0"
LEAF, LEAF_D = "#6FA052", "#3F7146"
CLAY, CLAY_D = "#B9744A", "#85492F"
WOOD, BONE = "#6B4630", "#F6EBD0"
RED, GREEN, YELLOW, BLUE, CREAM = ("#D8452F", "#9E2C22"), ("#4C8C57", "#2F6340"), ("#E8AE35", "#B07A1B"), ("#3E7CA8", "#28587E"), ("#EFE0BF", "#BFA77C")
BIG = (GREEN, YELLOW, BLUE, CREAM)
DAY = [(0, "#58B5CF"), (1, "#E5F2D4")]
DUSK = [(0, "#3D2F6B"), (.45, "#B3507A"), (.75, "#F28A4B")]
NIGHT = [(0, "#0D1A40"), (1, "#36508C")]
DAWN = [(0, "#101C48"), (.45, "#44407F"), (.8, "#E8703C")]
DOWN, UP, OUT, HAUL = ((-50, -66), (50, -66)), ((-58, -196), (58, -196)), ((-68, -112), (68, -112)), ((44, -92), (76, -100))
FEET = {"stand": (-15, 15), "walk": (-30, 28), "brace": (-32, 38)}
Pair = tuple[float, float]


# ---------------------------------------------------------------- people
def face(mood: str, look: Pair) -> str:
    """moods: happy, smile, oh, firm, shh."""
    out = ell(-23, 12, 8, 6, CHEEK, .4) + ell(23, 12, 8, 6, CHEEK, .4)
    if mood == "happy":
        out += stroke("M-22 -1 q8 -9 16 0 M6 -1 q8 -9 16 0", INK, 3.6)
    else:
        r = 10 if mood == "oh" else 8.5
        out += "".join(ell(a, -3, r, r, "#fff") + ell(a + look[0], -3 + look[1], 5, 5, INK) + ell(a + look[0] + 1.5, -5 + look[1], 1.6, 1.6, "#fff") for a in (-14, 14))
    out += stroke("M-24 -20 L-7 -14 M24 -20 L7 -14" if mood == "firm" else "M-22 -17 q8 -6 15 -1 M22 -17 q-8 -6 -15 -1", HAIR, 3.4)
    out += stroke("M-4 9 q4 4 8 0", SKIN_D, 3)
    if mood == "oh":
        return out + ell(0, 23, 6, 8, "#6B2420")
    if mood in ("happy", "firm"):
        return out + path("M-13 16 Q0 19 13 16 Q10 31 0 31 Q-10 31 -13 16Z", "#6B2420") + path("M-11 17 Q0 20 11 17 L9 22 Q0 24 -9 22Z", "#fff")
    return out + stroke("M-9 19 q9 8 18 0", "#6B2420", 3.4)


def head(mood: str = "happy", look: Pair = (0, 0), back: bool = False) -> str:
    """A head with a topknot, centred on (0, 0), about 80 wide. back: seen from behind."""
    out = ell(0, -46, 15, 15, HAIR) + stroke("M-10 -36 H10", FLAX, 6)
    out += ell(-38, 4, 7, 9, SKIN) + ell(38, 4, 7, 9, SKIN)
    if back:
        return out + ell(0, 0, 38, 38, HAIR) + stroke("M0 -34 Q-22 -18 -26 10 M0 -34 Q22 -18 26 10 M0 -34 V14", "#4A3630", 2.4)
    out += ell(0, 0, 38, 38, SKIN) + path("M-39 0 Q-40 -42 0 -42 Q40 -42 39 0 Q30 -24 0 -27 Q-30 -24 -39 0Z", HAIR)
    return out + face(mood, look)


def boy(x: float, y: float, s: float, cape: tuple, mood: str = "happy", arms: tuple = DOWN, look: Pair = (0, 0),
        legs: str = "stand", front: str = "", flip: bool = False, rot: float = 0, back: bool = False) -> str:
    """One of the five brothers, about 220 units tall (sitting: 175). arms: the two hands. front: a thing held."""
    under = "" if legs == "sit" else "".join(stroke(f"M{sgn * 14} -50 L{f} -8", SKIN, 17) + ell(f + 4, -5, 14, 7, SKIN_D) for sgn, f in zip((-1, 1), FEET[legs]))
    body = path("M-26 -126 H26 L30 -84 H-30Z", SKIN)
    body += path("M-29 -92 H29 L40 -38 L30 -44 L20 -37 L10 -44 L0 -37 L-10 -44 L-20 -37 L-30 -44 L-40 -38Z", FLAX)
    body += stroke("M-20 -82 L-27 -48 M-7 -82 L-9 -48 M7 -82 L9 -48 M20 -82 L27 -48", FLAX_D, 2.6) + stroke("M-29 -90 H29", FLAX_D, 6)
    if back:
        body += path("M-22 -130 Q-54 -112 -56 -44 Q0 -34 56 -44 Q54 -112 22 -130Z", cape[0]) + stroke("M-34 -100 L-38 -50 M-12 -104 L-13 -46 M12 -104 L13 -46 M34 -100 L38 -50", cape[1], 3)
    else:
        body += path("M-20 -130 Q-52 -116 -54 -58 L-38 -64 L-26 -56 L-2 -112 L2 -112 L26 -56 L38 -64 L54 -58 Q52 -116 20 -130 Q0 -122 -20 -130Z", cape[0])
        body += stroke("M-38 -100 L-42 -72 M-26 -104 L-30 -74 M38 -100 L42 -72 M26 -104 L30 -74", cape[1], 3) + ell(0, -116, 7, 6, cape[1])
        for sgn, (hx, hy) in zip((-1, 1), arms):
            d = f"M{sgn * 32} -112 Q{(sgn * 32 + hx) / 2 + sgn * 7:g} {(-112 + hy) / 2 + 12:g} {hx} {hy}"
            body += stroke(d, SKIN_D, 18) + stroke(d, SKIN, 14.5)
        body += front + "".join(ell(hx, hy, 10, 10, SKIN) for hx, hy in arms)
    body += f'<g transform="translate(0 -160)">{head(mood, look, back)}</g>'
    if legs == "sit":
        shins = "" if back else stroke("M30 -14 Q8 -20 -20 -5 M-30 -14 Q-8 -20 20 -5", SKIN, 16) + ell(-26, -4, 11, 6, SKIN_D) + ell(26, -4, 11, 6, SKIN_D)
        body = f'<g transform="translate(0 40)">{body}</g>' + shins
    return group(x, y, s, under + body, flip, rot=rot)


def at(x: float, y: float, s: float, p: Pair, flip: bool = False, rot: float = 0) -> str:
    """Where a point p on a figure lands on the page, as path text."""
    px, py, a = p[0] * (-s if flip else s), p[1] * s, radians(rot)
    return f"{x + px * cos(a) - py * sin(a):.0f} {y + px * sin(a) + py * cos(a):.0f}"


def hauler(x: float, y: float, s: float, cape: tuple, to: str, flip: bool = False, mood: str = "firm", rot: float = 9) -> str:
    """A brother leaning back on a rope that runs to the point `to`. Not flipped: he pulls from the left side."""
    r = rot if flip else -rot
    hands = [at(x, y, s, p, flip, r) for p in HAUL]
    return rope(f"M{to} L{hands[1]} L{hands[0]}", 9 * s + 1) + boy(x, y, s, cape, mood, HAUL, (3, -3), "brace", flip=flip, rot=r)


def jawbone(x: float, y: float, rot: float = 0) -> str:
    """The magic jawbone: a plain pale curved club, held at (x, y)."""
    return group(x, y, 1, path("M-8 16 Q-14 -34 8 -66 Q26 -92 56 -84 Q64 -72 50 -64 Q28 -58 18 -34 Q8 -10 8 16Z", BONE) + stroke("M0 6 Q-2 -34 18 -58 Q30 -72 46 -74", "#CDB98C", 3), rot=rot, shadow=False)


# ---------------------------------------------------------------- the sun
def polar(a: float, r: float) -> str:
    return f"{r * cos(a):.1f} {r * sin(a):.1f}"


def rays(turn: float = 0) -> str:
    """Sixteen folded rays, one side of each fold lighter than the other."""
    out = ""
    for i in range(16):
        a, tip = radians(turn) + i * pi / 8, 150 if i % 2 else 176
        lit, dim = ("#FFB13B", "#E8722A") if i % 2 else ("#F2703A", "#C5402B")
        out += path(f"M{polar(a - .2, 88)} L{polar(a, tip)} L{polar(a, 88)}Z", lit) + path(f"M{polar(a + .2, 88)} L{polar(a, tip)} L{polar(a, 88)}Z", dim)
    return out


def big_sun(x: float, y: float, s: float, mood: str = "calm", look: Pair = (0, 0), turn: float = 0, rot: float = 0) -> str:
    """The sun; his face is 200 units wide, 350 with rays. moods: race, oh, roar, calm, sleepy."""
    out = ell(0, 0, 126, 126, "#FFE08A", .4) + rays(turn) + ell(0, 0, 100, 100, "#F28C2E") + ell(0, 0, 87, 87, "#FFC64A")
    out += path("M0 -87 A87 87 0 0 1 0 87Z", "#F7B238", flat=True) + ell(-56, 24, 17, 13, "#EE6A3C", .65) + ell(56, 24, 17, 13, "#EE6A3C", .65)
    if mood == "sleepy":
        out += stroke("M-48 -12 q16 13 32 0 M16 -12 q16 13 32 0", INK, 5.5)
    else:
        r = 23 if mood == "oh" else 19
        out += "".join(ell(a, -14, r, r, "#fff") + ell(a + look[0], -14 + look[1], 9, 9, INK) + ell(a + look[0] + 3, -18 + look[1], 3, 3, "#fff") for a in (-32, 32))
    brow = {"race": "M-60 -52 L-14 -36 L-16 -26 L-60 -40Z M60 -52 L14 -36 L16 -26 L60 -40Z", "oh": "M-56 -52 Q-36 -70 -16 -56 L-18 -47 Q-36 -58 -52 -44Z M56 -52 Q36 -70 16 -56 L18 -47 Q36 -58 52 -44Z"}
    out += path(brow["race"] if mood == "roar" else brow.get(mood, "M-56 -40 Q-34 -58 -14 -42 L-16 -34 Q-34 -46 -52 -32Z M56 -40 Q34 -58 14 -42 L16 -34 Q34 -46 52 -32Z"), "#B8472A", flat=True)
    out += path("M0 -8 L-13 20 L0 25Z", "#FFDB80", flat=True) + path("M0 -8 L13 20 L0 25Z", "#E08A2C", flat=True)
    if mood == "race":
        out += path("M-38 36 Q0 46 38 36 Q30 68 0 68 Q-30 68 -38 36Z", "#7A2620", flat=True) + path("M-35 38 Q0 48 35 38 L31 49 Q0 58 -31 49Z", "#fff", flat=True)
    elif mood == "roar":
        out += path("M-32 36 Q0 26 32 36 Q38 78 0 78 Q-38 78 -32 36Z", "#7A2620", flat=True) + ell(0, 66, 17, 8, "#E8705F")
    elif mood == "oh":
        out += ell(0, 53, 13, 18, "#7A2620")
    else:
        out += stroke("M-28 40 Q0 64 28 40", "#7A2620", 6)
    return group(x, y, s, out, rot=rot)


def zoom(x: float, y: float, s: float = 1) -> str:
    """Speed lines streaming to the left."""
    return group(x, y, s, stroke("M0 -70 h-120 M-20 -30 h-190 M-10 10 h-130 M-24 50 h-180 M0 90 h-90", "#FFF3CF", 10, .85), shadow=False)


# ---------------------------------------------------------------- things
def rope(d: str, w: float = 11) -> str:
    """A plaited flax rope along a path."""
    return stroke(d, FLAX_D, w + 4) + stroke(d, FLAX, w) + f'<path d="{d}" stroke="{FLAX_L}" stroke-width="{w * .6:g}" stroke-dasharray="5 8" fill="none"/>'


def loop(x: float, y: float, rx: float, ry: float, w: float = 11) -> str:
    return rope(f"M{x - rx:g} {y:g} A{rx:g} {ry:g} 0 1 1 {x + rx:g} {y:g} A{rx:g} {ry:g} 0 1 1 {x - rx:g} {y:g}Z", w)


def coil(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, loop(0, 0, 25, 32, 8) + loop(5, 3, 21, 28, 8), shadow=False)


def flax(x: float, y: float, s: float = 1, col: str = LEAF, dark: str = LEAF_D) -> str:
    """A harakeke bush: a fan of long folded leaves."""
    out = ""
    for tx, ty in ((-112, -70), (112, -74), (-84, -128), (86, -124), (-46, -164), (50, -168), (-14, -186), (18, -140)):
        out += path(f"M-11 0 Q{tx * .25 - 14:g} {ty * .7:g} {tx} {ty} Q{tx * .25 + 14:g} {ty * .6:g} 11 0Z", col)
        out += path(f"M0 0 Q{tx * .25:g} {ty * .65:g} {tx} {ty} Q{tx * .25 + 14:g} {ty * .6:g} 11 0Z", dark, flat=True)
    return group(x, y, s, out + ell(0, 0, 30, 9, dark))


def fire(x: float, y: float, s: float = 1, lit: bool = True) -> str:
    out = stroke("M-44 -4 L40 -16 M-40 -16 L44 -4", WOOD, 13)
    if lit:
        out += path("M-34 -14 Q-40 -52 -16 -44 Q-10 -88 8 -92 Q8 -62 24 -56 Q40 -40 32 -14Z", "#EE6B2F") + path("M-16 -14 Q-18 -38 0 -52 Q18 -34 16 -14Z", "#FFD15A", flat=True)
    return group(x, y, s, out + "".join(ell(a, 0, 13, 9, "#7C7A86") for a in (-50, -25, 0, 25, 50)))


def fish(x: float, y: float, s: float, col: str, half: str = "", rot: float = 0) -> str:
    """A fish; half: a second colour for its tail end."""
    out = path("M34 0 L62 -20 L56 0 L62 20Z", half or col) + path("M-46 0 Q-10 -34 40 0 Q-10 34 -46 0Z", col)
    if half:
        out += path("M0 -16 Q20 -14 40 0 Q20 14 0 16Z", half, flat=True)
    return group(x, y, s, out + ell(-28, -4, 4, 4, INK), rot=rot, shadow=False)


def hut(x: float, y: float, s: float = 1) -> str:
    """A shelter of leafy boughs."""
    out = path("M-92 0 Q-60 -110 0 -152 Q60 -110 92 0Z", LEAF_D) + path("M-26 0 Q-24 -66 0 -78 Q24 -66 26 0Z", "#1D2A33", flat=True)
    out += stroke("M-8 -160 L-84 -4 M8 -160 L84 -4", WOOD, 9)
    for a, b, c in ((-62, -30, 30), (-48, -66, 34), (-30, -100, 38), (62, -30, -30), (48, -66, -34), (30, -100, -38), (0, -126, 0)):
        out += f'<g transform="translate({a} {b}) rotate({c})">' + path("M0 -20 Q20 -2 0 26 Q-20 -2 0 -20Z", LEAF) + "</g>"
    return group(x, y, s, out)


def wall(x: float, y: float, w: float, h: float) -> str:
    """A long wall of patted clay."""
    lines = " ".join(f"M{x + 16 + (i % 2) * 24:g} {y + 24 + i * 24:g} H{x + w - 40 + (i % 2) * 18:g}" for i in range(int((h - 16) // 24)))
    return group(0, 0, 1, rect(x, y, w, h, CLAY, 14) + stroke(lines, CLAY_D, 3, .6))


def stars(pts: list[Pair]) -> str:
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in pts)


def word(x: float, y: float, text: str, size: int = 44, rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="#9E2C22" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


def land(y: float, col: str, lean: float = 0) -> str:
    return torn(f"M-20 {y + lean} Q180 {y - 34} 400 {y} Q620 {y + 26} 820 {y - lean} V640 H-20Z", col)


STARS = [(60, 60), (150, 130), (250, 50), (350, 110), (470, 40), (560, 120), (660, 50), (740, 140), (40, 200), (700, 220)]

# ---------------------------------------------------------------- pages
svg(1, "Māui and the Sun",
    "Māui, a boy with a topknot and a red cape, grins and pulls on a thick flax rope. The other end is looped round an enormous sun with a surprised face and folded paper rays.", DAWN,
    [stars(STARS[:3]), big_sun(520, 236, 1.18, "oh", (-7, 5)), loop(520, 236, 126, 126, 13), land(478, "#2F6B66", -20), land(540, "#24504F", 10), flax(730, 610, .95), flax(40, 620, .8),
     hauler(212, 580, 1.6, RED, "400 280", mood="happy", rot=6)])

svg(2, "Too fast!",
    "The sun races across the sky with a big toothy grin and speed lines behind him. Five brothers in green, yellow, red, blue and cream capes look up from a green hill with their arms in the air. The one in red is the smallest.", DAY,
    [cloud(110, 80, .8), zoom(440, 150, 1.05), big_sun(580, 150, .74, "race", (8, 0), 8, 8), torn("M-20 372 Q200 330 400 350 Q640 372 820 326 V640 H-20Z", "#3E9AA6"), land(410, "#8DBB62", 14), land(500, "#6CA354", -10),
     *[boy(x, y, s, c, "oh", UP, (3, -4)) for x, y, s, c in ((92, 562, 1.0, GREEN), (244, 578, 1.05, YELLOW), (400, 580, .8, RED), (556, 578, 1.05, BLUE), (708, 562, 1.0, CREAM))]])

svg(3, "Half a dinner",
    "The grinning sun drops behind the hills and the sky turns purple. By a small fire Māui, in his red cape, holds a fish on a stick, brown at one end and still silver at the other, while his brother in green looks at it. Two brothers lose sight of their ball in the gloom, and one in cream holds out his empty hands.", DUSK,
    [stars(STARS[:4]), big_sun(622, 260, .74, "race", (-6, 3), 4), torn("M-20 320 Q200 270 420 330 Q640 350 820 290 V640 H-20Z", "#5A4A82"), land(430, "#3D4A6E", -12),
     boy(500, 442, .72, YELLOW, "oh", OUT, (4, -4)), boy(742, 442, .72, BLUE, "oh", OUT, (-4, -4)), ell(622, 356, 14, 14, "#E9D9A6"),
     fire(250, 566, 1.05), boy(98, 574, 1.15, GREEN, "oh", DOWN, (4, 2)),
     boy(396, 580, 1.0, RED, "oh", ((-62, -112), (50, -66)), (-4, 1), front=stroke("M-46 -106 L-206 -160", WOOD, 7) + fish(-138, -138, .95, "#A9632F", "#C9D3DC", 18)), boy(622, 588, .95, CREAM, "oh", OUT, (-4, 2))])

svg(4, "Let us catch the sun",
    "Close up, Māui in his red cape points at the sun, which is dashing away in the corner of a pink morning sky. His four big brothers stare at him with round eyes and open mouths.", [(0, "#F08C8A"), (1, "#FCE3B4")],
    [zoom(622, 92, .5), big_sun(690, 96, .4, "race", (8, 0), 8), torn("M-20 380 Q200 330 460 366 Q660 390 820 340 V640 H-20Z", "#C77F7A"), land(456, "#7FA65C", 8),
     boy(438, 480, .86, GREEN, "oh", DOWN, (-4, 0)), boy(624, 480, .86, CREAM, "oh", DOWN, (-4, 0)), boy(530, 588, .98, YELLOW, "oh", DOWN, (-4, 0)), boy(722, 590, .98, BLUE, "oh", DOWN, (-4, 0)),
     boy(196, 590, 1.85, RED, "firm", ((-46, -74), (84, -194)), (3, -3), front=stroke("M84 -194 L98 -210", SKIN, 8))])

svg(5, "Ropes of flax",
    "Among tall green flax bushes, Māui and two brothers sit and plait one long rope. Behind them the brothers in blue and cream capes pull on another rope to see if it is strong.", DAY,
    [cloud(140, 70, .8), cloud(640, 80, .9), flax(400, 350, 1.0), land(330, "#A9C878", 10), flax(60, 372, 1.0), flax(744, 372, 1.0),
     hauler(230, 402, .84, BLUE, "400 318", mood="happy", rot=12), hauler(570, 402, .84, CREAM, "400 318", True, "happy", 12), land(448, "#7DB05A", -8),
     rope("M-20 556 Q60 590 136 524 Q220 548 354 530 Q400 552 446 530 Q560 548 664 524 Q740 590 820 550", 13),
     *[boy(x, 590, s, c, m, ((-40, -84), (40, -84)), lk, "sit", front=rope("M-44 -84 Q0 -72 44 -84", 12)) for x, s, c, m, lk in ((160, 1.2, GREEN, "happy", (0, 0)), (400, 1.05, RED, "smile", (0, 4)), (640, 1.2, YELLOW, "happy", (0, 0)))],
     flax(6, 624, .7), flax(796, 624, .7)])

svg(6, "Walking by night",
    "Under a big round moon, the five brothers walk in a line along a dark hill above the sea. Māui goes first with his pale curved jawbone, and his four brothers carry coils of rope.", NIGHT,
    [stars(STARS), ell(590, 130, 82, 82, "#FFF3C8", .18), ell(590, 130, 60, 60, "#FFF3C8"), torn("M-20 330 H820 V640 H-20Z", "#24538A", "#9FC4E0"), stroke("M582 350 h50 M590 372 h34 M584 394 h46", "#FFF3C8", 6, .6),
     torn("M-20 470 Q200 440 420 458 Q640 474 820 440 V640 H-20Z", "#1E3A4F", "#8FB0C4"),
     *[boy(x, y, .98, c, "smile", ((-46, -66), (52, -84)), (4, 0), "walk", front=coil(54, -58)) for x, y, c in ((76, 532, GREEN), (226, 524, YELLOW), (376, 524, BLUE), (526, 530, CREAM))],
     boy(686, 530, .84, RED, "smile", ((-46, -66), (62, -120)), (4, 0), "walk", front=jawbone(62, -120, 8)), torn("M-20 566 Q300 540 820 560 V640 H-20Z", "#122838", "#5F8298")])

svg(7, "Hiding by day",
    "In bright daylight five faces peep out from behind big flax bushes, all looking up. Above them the sun zooms past, looking straight ahead.", [(0, "#3FA9C9"), (1, "#FBE7A8")],
    [zoom(330, 140, 1.0), big_sun(466, 142, .72, "race", (9, 0), 10, 6), land(380, "#E2BE6C", 12),
     *[group(x, y, s, path("M-20 34 Q-54 50 -56 190 H56 Q54 50 20 34Z", c[0]) + head(m, (2, -5)), shadow=False) for x, y, s, c, m in ((96, 424, 1.2, GREEN, "oh"), (250, 408, 1.2, YELLOW, "smile"), (404, 446, 1.05, RED, "smile"), (556, 408, 1.2, BLUE, "smile"), (708, 424, 1.2, CREAM, "oh"))],
     *[flax(x, 632, s, *k) for x, s, k in ((12, 1.0, (LEAF_D, "#2C5638")), (173, 1.05, (LEAF, LEAF_D)), (329, 1.0, (LEAF_D, "#2C5638")), (481, 1.0, (LEAF, LEAF_D)), (632, 1.05, (LEAF_D, "#2C5638")), (790, 1.0, (LEAF, LEAF_D)))]])

svg(8, "At the edge of the world",
    "Before dawn, an orange glow shines from a great round hole in the ground with loops of rope laid round it. There is a long clay wall and a leafy hut on each side. Māui sets the rope, two brothers pat the walls, and two carry leafy branches.", DAWN,
    [stars(STARS), torn("M-20 300 Q200 280 400 290 Q620 300 820 276 V640 H-20Z", "#7A4660"), wall(100, 266, 214, 116), wall(486, 266, 214, 116), hut(66, 392, 1.0), hut(734, 392, 1.0), land(384, "#4D3B5C"),
     ell(400, 452, 176, 60, "#FFB24A", .35), ell(400, 452, 146, 46, "#7A2620"), ell(400, 458, 122, 34, "#F2703A"), ell(400, 464, 88, 21, "#FFC64A"),
     loop(400, 452, 160, 53, 11), rope("M240 452 Q170 440 92 398", 11), rope("M560 452 Q630 440 708 398", 11),
     boy(206, 432, .8, GREEN, "smile", ((-44, -72), (48, -152)), (3, -1)), boy(594, 432, .8, YELLOW, "smile", ((-48, -152), (44, -72)), (-3, -1)),
     *[boy(x, 594, .86, c, "smile", ((-34, -78), (36, -78)), lk, "walk", front=stroke("M-76 -70 L78 -90", WOOD, 9) + "".join(ell(a, b, 15, 9, LEAF) for a, b in ((-78, -80), (-64, -62), (76, -100), (66, -78))), flip=f) for x, c, lk, f in ((120, BLUE, (4, 0), False), (680, CREAM, (4, 0), True))],
     boy(318, 594, .74, RED, "smile", ((-50, -84), (66, -108)), (4, -2), front=rope("M-54 -80 Q0 -66 66 -108 L96 -124", 13))])

svg(9, "Pull! Pull! Pull!",
    "The huge sun bursts out of his hole, wide-eyed, with rope loops tight round him. Two brothers on each side lean back and haul on the ropes, and Māui in his red cape shouts with his arms up.", [(0, "#2C2A66"), (.5, "#E2603C"), (1, "#FFC765")],
    [torn("M-20 410 Q180 372 400 390 Q620 372 820 410 V640 H-20Z", "#8A3F3C"), ell(400, 440, 214, 56, "#3A1626"), ell(400, 448, 186, 42, "#F2703A"),
     big_sun(400, 260, 1.1, "oh", (0, 7), 11), loop(400, 260, 114, 114, 12), loop(400, 266, 126, 123, 12), land(488, "#5B2F47"),
     *[hauler(*a) for a in ((76, 456, .8, GREEN, "276 284"), (724, 456, .8, BLUE, "524 284", True), (192, 590, .96, YELLOW, "290 326"), (608, 590, .96, CREAM, "510 326", True))],
     boy(400, 592, .86, RED, "happy", UP), word(400, 50, "Pull! Pull! Pull!", 46)])

svg(10, "Slow down, Sun!",
    "Māui stands on the clay wall, holding up his pale curved jawbone and one flat hand. The sun, tied in rope loops, roars at him with a cross face. Four brothers below hold the ropes tight.", [(0, "#472B68"), (1, "#F58B4A")],
    [big_sun(262, 214, 1.14, "roar", (8, 3), 5), loop(262, 214, 118, 118, 12), loop(262, 220, 130, 127, 12), torn("M-20 430 Q180 392 420 420 Q620 440 820 410 V640 H-20Z", "#6E3547"), wall(520, 344, 250, 180),
     boy(630, 350, 1.18, RED, "firm", ((-76, -128), (56, -150)), (-4, -1), "brace", front=jawbone(56, -150, 14)), land(510, "#46294A"),
     *[hauler(*a) for a in ((66, 588, .86, GREEN, "150 280"), (196, 594, .86, YELLOW, "226 346"), (392, 594, .86, BLUE, "310 340", True), (520, 588, .86, CREAM, "376 290", True))]])

svg(11, "Tama-nui-te-rā",
    "The sun fills the sky, calm now, with a kind smile, and looks down at Māui. The ropes lie loose on the ground. Māui smiles up at him with the jawbone lowered, and his four brothers stand on either side.", [(0, "#F0934A"), (1, "#FFE2A0")],
    [big_sun(400, 238, 1.32, "calm", (0, 8), 11), land(478, "#A65A41"), rope("M-20 540 Q120 500 210 548 Q300 590 400 556 Q520 520 600 560 Q700 594 820 540", 12), loop(300, 574, 60, 15, 10), loop(520, 578, 60, 15, 10),
     *[boy(x, y, .9, c, "smile", DOWN, (lx, -5)) for x, y, c, lx in ((74, 566, GREEN, 3), (196, 582, YELLOW, 3), (604, 582, BLUE, -3), (726, 566, CREAM, -3))],
     boy(400, 592, .8, RED, "smile", ((-46, -66), (52, -66)), (0, -5), front=jawbone(52, -66, 100))])

svg(12, "A long, long day",
    "High in a clear blue sky the sun smiles and strolls along. On the grass two brothers throw a ball, two sit with a brown cooked fish on a green leaf between them, and Māui waves up at the sun.", [(0, "#4FB3D6"), (1, "#EAF5D0")],
    [cloud(90, 120, .7), cloud(700, 80, .9), big_sun(330, 136, .7, "calm", (4, 5), 6), torn("M-20 330 H820 V640 H-20Z", "#3FA0B4"), land(384, "#A5CB6E", 14), flax(40, 400, .7), flax(760, 392, .8), land(470, "#7DB457", -10),
     boy(462, 436, .8, YELLOW, "happy", ((-46, -66), (58, -186)), rot=-5), boy(610, 436, .8, BLUE, "happy", UP), ell(536, 262, 14, 14, "#E9B54A"),
     boy(96, 588, 1.12, GREEN, "happy", ((-46, -76), (52, -70)), legs="sit"), boy(356, 588, 1.12, CREAM, "happy", ((-52, -70), (46, -76)), legs="sit"),
     path("M150 582 Q226 540 302 582 Q226 610 150 582Z", LEAF_D), fish(220, 574, 1.0, "#A9632F"), boy(716, 588, .95, RED, "happy", ((-58, -196), (46, -66)))])

svg(13, "Goodnight, Sun",
    "The sleepy sun, eyes shut and smiling, sinks slowly into a purple and gold sea. Five brothers sit in a row on the beach with their backs to us, watching him go. The smallest, in the red cape, is in the middle.", [(0, "#2B2A62"), (.4, "#A34C7E"), (.7, "#F7A65A")],
    [stars(STARS[:3] + STARS[6:8]), big_sun(400, 288, 1.15, "sleepy", turn=11), torn("M-20 372 H820 V640 H-20Z", "#574387", "#FFD9A0"), torn("M-20 424 H820 V640 H-20Z", "#43356F", "#E59A7A"),
     stroke("M310 398 h180 M334 442 h140 M350 462 h100", "#FFC865", 7, .75), land(506, "#2E2A50"),
     *[boy(x, y, s, c, legs="sit", back=True) for x, y, s, c in ((112, 576, 1.0, GREEN), (258, 584, 1.0, YELLOW), (400, 584, .8, RED), (542, 584, 1.0, BLUE), (688, 576, 1.0, CREAM))]])
