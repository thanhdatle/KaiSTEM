#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "Jack and the Beanstalk".

Usage: python3 beanstalk_gen.py <output-dir>

The cast is fixed: Jack = ginger hair, red tunic with a yellow pocket, navy trousers; his mother = teal dress,
cream apron, brown bun; the old man = violet coat, tall pointed hat, white beard; Milky-white = white cow, blue
collar; the giant = orange beard, green waistcoat, blue slippers; his wife = plum dress, yellow apron, grey bun;
a golden hen and a golden harp with a face. There are five magic beans, all pink with white spots.
"""
import math
import sys
from functools import partial

from paper import CHEEK, INK, LIP, cloud, craft, ell, group, hair_front, human_face, path, person, rect, stroke, sun, torn, tufts, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "beanstalk")
RED, RED_D, NAVY, GINGER, SKIN = "#DB4437", "#A92F28", "#34466F", "#C8602B", "#F3C7A2"
TEAL, TEAL_D, PLUM, PLUM_D, CREAM = "#2C9A94", "#1D7370", "#8E4A7D", "#673159", "#FFF4DC"
GOLD, GOLD_D, GOLD_L, ORANGE, ORANGE_D = "#F3BE3E", "#C68A1E", "#FFE08A", "#E27B32", "#B95A1E"
LEAF, LEAF_D, LEAF_L, STEM = "#4FA05A", "#2F7A4B", "#8CC665", "#6DB557"
WOOD, WOOD_D, IRON, IRON_D, COPPER, COPPER_D = "#B27C4C", "#74492C", "#4B5470", "#30364F", "#D2824A", "#9C5528"
BEAN, STONE = "#D8528E", "#9483B4"
DAY = [(0, "#86CFE3"), (1, "#FFF3CF")]
MORN = [(0, "#F7C58E"), (1, "#FFF1CC")]
SKYLAND = [(0, "#8E8AD6"), (.6, "#F3B7C4"), (1, "#FFE3B8")]
DUSK = [(0, "#6E63B0"), (.55, "#F2938A"), (1, "#FFD08A")]
NIGHT = [(0, "#1B2456"), (1, "#565AA0")]
ROOM = [(0, "#6E5C96"), (1, "#A88BB4")]
Pts = tuple[tuple[float, float], tuple[float, float]]
DOWN, UP, CLIMB = ((-44, -90), (44, -90)), ((-58, -216), (58, -216)), ((-52, -238), (46, -206))
STAND, STEP = ((-15, -4), (15, -4)), ((-30, -34), (20, -6))


def at(x: float, y: float, s: float, *pts: tuple[float, float]) -> tuple:
    """Page points turned into a figure's own coordinates, so hands land exactly on things."""
    return tuple(((a - x) / s, (b - y) / s) for a, b in pts)


# ---------------------------------------------------------------- people
def bean(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    out = path("M-15 -4 Q-14 -15 0 -13 Q17 -13 17 2 Q14 14 5 9 Q-1 3 -7 8 Q-16 8 -15 -4Z", BEAN) + ell(-6, -6, 2.4, 2.4, "#fff") + ell(5, -5, 2.4, 2.4, "#fff") + ell(11, 3, 2.2, 2.2, "#fff")
    return group(x, y, s, out, shadow=False, rot=rot)


def jack(x: float, y: float, s: float, mood: str = "smile", hands: Pts = DOWN, feet: Pts = STAND, front: str = "", rot: float = 0, tilt: float = 0, peep: bool = False, jam: bool = False) -> str:
    """Jack, about 230 units tall. hands and feet are in his own units; peep: the last bean shows in his pocket."""
    out = ""
    for sgn, (fx, fy) in zip((-1, 1), feet):
        out += stroke(f"M{sgn * 13} -84 Q{(sgn * 13 + fx) / 2 + sgn * 12:g} {(-84 + fy) / 2:g} {fx} {fy - 8}", NAVY, 21) + ell(fx + sgn * 3, fy, 15, 8, "#6B4630")
    out += path("M-26 -150 Q-36 -110 -40 -74 Q0 -64 40 -74 Q36 -110 26 -150 Q0 -160 -26 -150Z", RED) + path("M-26 -150 Q-36 -110 -40 -74 Q-30 -70 -18 -69 Q-20 -110 -14 -153Z", RED_D, flat=True)
    out += (bean(20, -108, .7, -60) if peep else "") + rect(6, -106, 26, 24, GOLD, 4) + stroke("M9 -100 H29", GOLD_D, 2.4) + f'<rect x="-8" y="-166" width="16" height="18" fill="{SKIN}"/>'
    for sgn, (hx, hy) in zip((-1, 1), hands):
        d = f"M{sgn * 24} -140 Q{(sgn * 24 + hx) / 2 + sgn * 12:g} {(-140 + hy) / 2 + 10:g} {hx:g} {hy:g}"
        out += stroke(d, RED_D, 19) + stroke(d, RED, 15)
    out += front + "".join(ell(hx, hy, 9.5, 9.5, SKIN) for hx, hy in hands)
    head = ell(-32, 2, 6, 8, SKIN) + ell(32, 2, 6, 8, SKIN) + ell(0, 0, 32, 32, SKIN) + hair_front("short", GINGER) + path("M-6 -34 Q0 -56 16 -52 Q8 -46 12 -34Z", GINGER, flat=True)
    head += human_face(mood, "#8E4420") + (ell(4, 7, 5, 4, "#B3203F") + ell(-18, 18, 5, 4, "#B3203F") + ell(hands[1][0], hands[1][1] + 188, 6, 6, "#B3203F") if jam else "")
    return group(x, y, s, out + f'<g transform="translate(0 -188) rotate({tilt})">{head}</g>', rot=rot)


def mother(x: float, y: float, s: float, mood: str = "smile", arms: Pts = DOWN, front: str = "") -> str:
    return person(x, y, s, robe=TEAL, robe_d=TEAL_D, hair="#6B4630", style="bun", skin=SKIN, mood=mood, arms=arms, apron=CREAM, front=front)


def wife(x: float, y: float, s: float, mood: str = "smile", arms: Pts = DOWN, front: str = "") -> str:
    return person(x, y, s, robe=PLUM, robe_d=PLUM_D, hair="#CFCAD6", style="bun", skin="#EDB99A", mood=mood, arms=arms, apron="#F6CF66", front=front)


def giant_head(mood: str) -> str:
    """The giant's head, centred on (0, 0), about 130 wide with his hair. peek: asleep, with one eye just open."""
    out = path("M-50 -8 L-76 -20 L-58 -32 L-70 -54 L-42 -50 L-38 -76 L-12 -58 L6 -84 L20 -58 L46 -74 L46 -48 L72 -50 L58 -28 L76 -14 L50 -6Z", ORANGE_D)
    out += ell(-52, 6, 12, 15, "#E6A585") + ell(52, 6, 12, 15, "#E6A585") + ell(0, 0, 52, 50, "#F0B594")
    out += path("M-52 6 Q-74 50 -48 66 L-42 88 L-22 80 L-6 102 L12 82 L34 92 L40 70 Q74 50 52 6 Q42 26 22 20 Q0 10 -22 20 Q-42 26 -52 6Z", ORANGE)
    out += path("M-44 -20 Q-34 -54 0 -52 Q34 -54 44 -20 Q20 -40 0 -36 Q-20 -40 -44 -20Z", ORANGE_D)
    face = {"shout": "grump", "peek": "asleep"}.get(mood, mood)
    out += f'<g transform="translate(0 2) scale(1.5)">{human_face(face, ORANGE_D)}</g>'
    if mood == "shout":
        out += path("M-24 28 Q0 18 24 28 Q26 62 0 64 Q-26 62 -24 28Z", "#7A2630") + path("M-16 29 Q0 23 16 29 L14 36 Q0 32 -14 36Z", "#fff", flat=True) + ell(0, 54, 13, 7, "#E87A86")
    if mood == "peek":
        out += ell(18, -2, 13, 13, "#fff") + ell(15, 0, 6.5, 6.5, INK) + ell(17, -3, 2, 2, "#fff") + stroke("M4 -20 Q18 -30 32 -18", ORANGE_D, 6)
    return out + ell(0, 10, 15, 12, "#E6967A") + ell(-4, 6, 5, 3, "#fff", .4)


def slipper(x: float, y: float, sgn: int) -> str:
    return path(f"M{x - 28} {y} Q{x - 32} {y - 32} {x + sgn * 4} {y - 34} Q{x + 36} {y - 30} {x + 36 if sgn > 0 else x + 28} {y}Z", "#3F86C6") + ell(x + sgn * 12, y - 26, 9, 9, GOLD_L)


def giant(x: float, y: float, s: float, mood: str = "grump", hands: Pts = ((-100, -110), (100, -110)), feet: Pts = ((-34, 0), (34, 0)), rot: float = 0, tilt: float = 0, head: tuple = (0, -282), front: str = "") -> str:
    """The giant, about 360 units tall and very wide. hands and feet are in his own units."""
    out = ""
    for sgn, (fx, fy) in zip((-1, 1), feet):
        out += stroke(f"M{sgn * 34} -86 Q{(sgn * 34 + fx) / 2 + sgn * 14:g} {(-86 + fy) / 2:g} {fx} {fy - 26}", "#7A5B45", 42) + slipper(fx, fy, sgn)
    out += path("M-54 -230 Q-112 -150 -92 -78 Q0 -52 92 -78 Q112 -150 54 -230 Q0 -248 -54 -230Z", "#F6E3BE") + stroke("M0 -236 V-68", "#D9BE8E", 4)
    out += path("M-54 -230 Q-112 -150 -92 -78 Q-60 -64 -26 -62 Q-14 -150 -30 -238Z M54 -230 Q112 -150 92 -78 Q60 -64 26 -62 Q14 -150 30 -238Z", "#4E8A55")
    out += stroke("M-94 -92 Q0 -66 94 -92", WOOD_D, 15) + rect(-17, -92, 34, 26, GOLD, 5)
    for sgn, (hx, hy) in zip((-1, 1), hands):
        d = f"M{sgn * 62} -208 Q{(sgn * 62 + hx) / 2 + sgn * 26:g} {(-208 + hy) / 2 + 14:g} {hx:g} {hy:g}"
        out += stroke(d, "#D9BE8E", 41) + stroke(d, "#F6E3BE", 34)
    out += front + "".join(ell(hx, hy, 22, 20, "#F0B594") for hx, hy in hands)
    return group(x, y, s, out + f'<g transform="translate({head[0]} {head[1]}) rotate({tilt})">{giant_head(mood)}</g>', rot=rot)


# ---------------------------------------------------------------- animals and treasures
def eye(x: float, y: float, r: float) -> str:
    return ell(x, y, r, r, INK) + ell(x + r * .3, y - r * .35, r * .35, r * .35, "#fff")


def cow(x: float, y: float, s: float, sad: bool = False, flip: bool = False) -> str:
    """Milky-white, side on, facing right with her face turned to us, about 160 units tall."""
    out = stroke("M-52 -60 V-10 M42 -60 V-10", "#D8D3DE", 20) + stroke("M-88 -96 Q-108 -64 -100 -34", "#E9E5EC", 7) + ell(-100, -28, 8, 12, "#C9BFCF")
    out += ell(-6, -84, 88, 42, "#FBF9F6") + stroke("M-30 -60 V-10 M62 -60 V-10", "#FBF9F6", 20) + ell(4, -46, 22, 13, "#F3B3B0") + stroke("M-6 -36 v6 M12 -36 v6", "#F3B3B0", 6)
    out += "".join(rect(a - 11, -10, 22, 10, "#6A5A66", 3) for a in (-52, 42, -30, 62)) + stroke("M72 -90 Q92 -62 122 -72", "#3E78C0", 11) + ell(100, -58, 9, 10, GOLD)
    out += stroke("M82 -136 Q72 -150 76 -164 M118 -136 Q128 -150 124 -164", "#E9D3A0", 8) + ell(60, -124, 17, 9, "#E3DEE8") + ell(140, -124, 17, 9, "#E3DEE8")
    out += ell(100, -108, 34, 38, "#FBF9F6") + ell(100, -80, 30, 18, "#F6BDB8") + ell(90, -82, 3.6, 5, "#B9736F") + ell(110, -82, 3.6, 5, "#B9736F") + eye(86, -114, 5.6) + eye(114, -114, 5.6)
    out += stroke("M92 -68 q8 -6 16 0 M76 -126 L90 -130 M124 -126 L110 -130" if sad else "M90 -71 q10 8 20 0 M80 -127 q6 -4 12 0 M108 -127 q6 -4 12 0", INK, 2.8)
    return group(x, y, s, out, flip)


def hen(x: float, y: float, s: float, flip: bool = False, legs: bool = True) -> str:
    """The golden hen, facing right, about 90 units tall."""
    out = stroke("M-8 -14 V-2 h12 M10 -14 V-2 h12", ORANGE_D, 4) if legs else ""
    out += path("M-24 -38 L-58 -72 Q-48 -50 -62 -48 Q-48 -38 -52 -24 L-22 -18Z", GOLD_D) + ell(24, -84, 7, 8, "#D4392E") + ell(35, -84, 7, 8, "#D4392E") + ell(-2, -34, 38, 27, GOLD)
    out += path("M8 -36 Q14 -80 30 -80 Q52 -76 42 -38Z", GOLD, flat=True) + path("M14 -40 Q-6 -56 -32 -38 Q-20 -32 -20 -24 Q8 -16 14 -40Z", GOLD_L)
    return group(x, y, s, out + path("M43 -72 L62 -68 L43 -58Z", ORANGE) + eye(33, -67, 4.6) + ell(41, -50, 4, 8, "#D4392E"), flip)


def harp(x: float, y: float, s: float, mood: str = "smile", rot: float = 0) -> str:
    """The golden harp, about 180 units tall, with a face at the top of her pillar."""
    out = stroke("M-20 -112 L-10 -18 M-4 -110 L4 -30 M12 -108 L18 -44 M28 -104 L32 -60", "#FFF9E2", 3) + stroke("M50 -100 L-20 -8", GOLD_D, 22) + stroke("M50 -100 L-20 -8", GOLD, 14)
    out += stroke("M-36 -8 V-124", GOLD_D, 17) + stroke("M-36 -8 V-124", GOLD, 11) + stroke("M-36 -118 Q-10 -140 14 -118 Q34 -102 54 -112", GOLD, 15) + rect(-54, -10, 52, 13, GOLD_D, 5)
    face = path("M-34 8 Q-44 -40 0 -40 Q44 -40 34 8 Q44 30 26 36 L-26 36 Q-44 30 -34 8Z", GOLD_D) + ell(0, 0, 28, 28, GOLD_L) + path("M-30 -4 Q-26 -34 0 -34 Q26 -34 30 -4 Q14 -22 0 -22 Q-14 -22 -30 -4Z", GOLD)
    face += f'<g transform="scale(.86)">{human_face(mood, GOLD_D)}</g>'
    return group(x, y, s, out + f'<g transform="translate(-36 -150)">{face}</g>', rot=rot)


def duck(x: float, y: float, s: float, flip: bool = False) -> str:
    out = path("M-36 -22 L-50 -38 Q-40 -2 -10 0 H16 Q38 -4 34 -26 Q10 -34 -36 -22Z", "#FFFDF5") + ell(26, -42, 16, 16, "#FFFDF5") + path("M-20 -20 Q0 -30 14 -18 Q2 -6 -20 -20Z", "#D9DCE4", flat=True)
    return group(x, y, s, out + path("M40 -48 Q58 -46 60 -40 Q50 -34 38 -36Z", ORANGE, flat=True) + eye(30, -46, 3), flip)


def bag(x: float, y: float, s: float, rot: float = 0) -> str:
    """A bag of gold, origin at its base."""
    out = path("M-14 -62 L-24 -84 L0 -76 L22 -86 L14 -62Z", "#A9713F") + path("M-16 -62 Q-50 -34 -42 -6 Q0 8 42 -6 Q50 -34 16 -62Z", "#C48A52") + stroke("M-17 -62 H17", RED_D, 7)
    return group(x, y, s, out + ell(0, -28, 14, 14, GOLD) + ell(0, -28, 8, 8, GOLD_L), rot=rot)


def coins(pts: list, r: float = 20) -> str:
    return "".join(ell(a, b, r, r * .5, GOLD_D) + ell(a, b - 6, r, r * .5, GOLD) + ell(a, b - 6, r * .6, r * .28, GOLD_L) for a, b in pts)


def axe(rot: float = 0) -> str:
    """An axe held at its middle, blade up."""
    return group(0, 0, 1, stroke("M0 50 V-62", WOOD_D, 10) + path("M-4 -66 H12 Q40 -78 46 -84 Q58 -52 44 -26 Q34 -36 12 -38 H-4Z", "#B8C1CE"), shadow=False, rot=rot)


# ---------------------------------------------------------------- the beanstalk
def leaf(x: float, y: float, s: float, rot: float) -> str:
    """A heart-shaped bean leaf, folded down the middle, growing from (x, y)."""
    out = stroke("M0 0 H22", LEAF_D, 5) + path("M16 0 Q8 -44 44 -46 Q82 -42 112 0Z", LEAF_L) + path("M16 0 Q8 44 44 46 Q82 42 112 0Z", LEAF)
    return group(x, y, s, out + stroke("M20 0 H104 M44 0 L58 -28 M44 0 L58 28 M68 0 L80 -18 M68 0 L80 18", LEAF_D, 2.6), rot=rot)


def stalk(p0: tuple, p1: tuple, w0: float, w1: float, sway: float = 0, leaves: float = .95, skip: tuple = ()) -> str:
    """Two green stems plaited into a ladder from p0 to p1, w0 wide at the start and w1 at the end."""
    n, (dx, dy) = 160, (p1[0] - p0[0], p1[1] - p0[1])
    ln = math.hypot(dx, dy)
    nx, ny, ph = -dy / ln, dx / ln, 0.0
    rows = []
    for i in range(n + 1):
        t = i / n
        w, off = w0 + (w1 - w0) * t, sway * math.sin(2 * math.pi * t)
        rows.append((p0[0] + dx * t + nx * off, p0[1] + dy * t + ny * off, w, ph))
        ph += ln / n / (w * 1.05) * math.pi

    def strand(sgn: int, part: list) -> str:
        side = [[(x + nx * w * (.27 * sgn * math.sin(p) + e), y + ny * w * (.27 * sgn * math.sin(p) + e)) for x, y, w, p in part] for e in (-.21, .21)]
        return "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in side[0] + side[1][::-1]) + "Z"

    out = path(strand(1, rows), LEAF_D) + path(strand(-1, rows), STEM)
    for k in range(0, int(ph / math.pi) + 1, 2):
        part = [r for r in rows if abs(r[3] - k * math.pi) < 1]
        out += path(strand(1, part), LEAF_D, flat=True) if len(part) > 2 else ""
    ang, tips = math.degrees(math.atan2(dy, dx)), ""
    for k in range(1, int(ph / math.pi)):
        x, y, w, _ = min(rows, key=lambda r: abs(r[3] - (k + .5) * math.pi))
        sgn = 1 if k % 2 else -1
        if k not in skip:
            tips += leaf(x + nx * w * .42 * sgn, y + ny * w * .42 * sgn, w / 100 * leaves, ang + sgn * 62)
    return group(0, 0, 1, out) + tips


# ---------------------------------------------------------------- places
def cottage(x: float, y: float, s: float, lit: bool = False, attic: str = "") -> str:
    """The very small house: thatched, with a blue door and one attic window. attic: who is in that window."""
    glass = "#FFD970" if lit else "#BFE3EC"
    out = rect(60, -262, 34, 70, "#B5654A") + rect(-104, -120, 208, 120, "#FBE7C2") + stroke("M-100 -60 H100 M-40 -118 V-2 M40 -118 V-2", "#C79A68", 7)
    out += path("M-138 -104 Q-80 -236 0 -240 Q80 -236 138 -104 Q110 -92 92 -106 Q70 -90 46 -106 Q22 -90 0 -106 Q-22 -90 -46 -106 Q-70 -90 -92 -106 Q-110 -92 -138 -104Z", "#E8BE62")
    out += stroke("M-96 -130 L-60 -196 M96 -130 L60 -196 M-58 -120 L-46 -150 M58 -120 L46 -150", "#C0903A", 4)
    out += path("M-34 -112 V-160 Q0 -200 34 -160 V-112Z", "#FBE7C2") + f'<rect x="-22" y="-160" width="44" height="42" rx="4" fill="{glass}"/>' + attic + stroke("M-22 -160 H22 V-118 H-22Z" + ("" if attic else " M0 -160 V-118"), WOOD_D, 5)
    out += path("M-26 0 V-62 Q0 -86 26 -62 V0Z", "#3E78C0") + ell(16, -34, 4, 4, GOLD) + rect(54, -88, 36, 38, glass, 3) + rect(-90, -88, 36, 38, glass, 3)
    return group(x, y, s, out)


def fields(near: str = "#A6CB66", mid: str = "#79B277", far: str = "#5FA08E") -> list:
    return [torn("M-20 372 Q120 296 300 344 Q520 280 820 350 V640 H-20Z", far), torn("M-20 412 Q200 352 430 400 Q640 424 820 384 V640 H-20Z", mid), torn("M-20 474 Q240 436 480 462 Q660 474 820 450 V640 H-20Z", near)]


def bank(y: float, col: str, step: int = 130, lift: float = 60, shift: int = 0) -> str:
    """A bumpy bank of cloud right across the page."""
    d = f"M-20 640 V{y}" + "".join(f" Q{a + step / 2:g} {y - lift} {a + step:g} {y + (8 if i % 2 else -6)}" for i, a in enumerate(range(-20 - shift, 830, step)))
    return torn(d + " V640Z", col)


def stars(pts: list) -> str:
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in pts)


def moon(x: float, y: float, r: float) -> str:
    return ell(x, y, r + 18, r + 18, "#FFF3C4", .18) + ell(x, y, r, r, "#FFF3C4")


def cabbage(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, ell(-14, -12, 20, 15, "#5E9F6B") + ell(14, -12, 20, 15, "#5E9F6B") + ell(0, -18, 19, 17, "#9CD08A") + stroke("M0 -4 V-30 M0 -12 L-10 -24 M0 -12 L10 -24", "#E3F2C9", 2.4), shadow=False)


def word(x: float, y: float, text: str, size: int = 44, col: str = "#7C2D5A", rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


def giant_room(floor: float = 470, window: tuple = ()) -> list:
    """The giant's kitchen: violet stone, a tiled floor, and maybe a tall window full of clouds."""
    out = [stroke("M40 90 h90 M250 50 h70 M560 120 h90 M110 260 h80 M690 250 h80 M420 200 h60 M20 380 h70 M600 350 h80 M330 330 h60", STONE, 9, .55)]
    if window:
        x, y = window
        out += [path(f"M{x - 62} {y + 170} V{y + 50} Q{x} {y - 50} {x + 62} {y + 50} V{y + 170}Z", "#A9D8EE"), cloud(x - 4, y + 110, .7), stroke(f"M{x - 62} {y + 170} V{y + 50} Q{x} {y - 50} {x + 62} {y + 50} V{y + 170}Z M{x} {y + 4} V{y + 170}", WOOD_D, 11), rect(x - 80, y + 166, 160, 18, WOOD)]
    return out + [torn(f"M-20 {floor} Q400 {floor - 14} 820 {floor} V640 H-20Z", "#C98F72"), stroke(f"M-10 {floor + 56} H810 M120 {floor + 6} L60 610 M330 {floor + 4} L300 610 M540 {floor + 4} L570 610 M720 {floor + 6} L780 610", "#A56E56", 4)]


def oven(x: float, y: float, s: float, inside: str = "") -> str:
    """The big iron oven with its door swung open. inside: whoever is sitting in it."""
    out = rect(-40, -330, 56, 90, IRON_D) + rect(-130, -250, 260, 250, IRON, 12) + rect(-142, -262, 284, 24, IRON_D, 6) + path("M-92 -30 V-150 Q0 -226 92 -150 V-30Z", "#1F2233")
    out += "".join(ell(a, -12, 7, 7, GOLD) for a in (-60, 0, 60)) + inside + rect(-100, -40, 200, 16, IRON_D, 4)
    return group(x, y, s, out + path("M94 -36 V-150 L168 -196 V-10Z", "#657093") + stroke("M146 -120 V-88", GOLD, 9))


def copper(x: float, y: float, s: float, inside: str = "", lift: float = 0) -> str:
    """The copper, a great wash-pot on bricks. lift: how far the lid is raised by the head inside."""
    out = rect(-94, -56, 188, 56, "#B5654A") + stroke("M-90 -28 H90 M-40 -52 V-30 M30 -52 V-30 M-66 -26 V-4 M0 -26 V-4 M62 -26 V-4", "#E3B393", 4)
    out += ell(0, -172, 98, 24, "#4A2817") + inside + path("M-100 -172 Q0 -130 100 -172 Q104 -80 60 -52 H-60 Q-104 -80 -100 -172Z", COPPER) + path("M-78 -146 Q-76 -96 -54 -70 Q-64 -110 -62 -140Z", "#F0B07A", flat=True)
    return group(x, y, s, out + f'<g transform="translate(0 {-lift}) rotate({-7 if lift else 0})">' + ell(0, -180, 104, 20, WOOD) + rect(-14, -208, 28, 20, WOOD_D, 6) + "</g>")


def table(y: float) -> str:
    return rect(-20, y, 840, 40, WOOD, 4, True) + rect(-20, y + 40, 840, 16, WOOD_D, 2) + rect(50, y + 56, 60, 300, WOOD_D) + rect(690, y + 56, 60, 300, WOOD_D)


def tall_house(x: float, y: float, s: float) -> str:
    out = rect(-150, -470, 300, 470, "#8D7CC0") + path("M-186 -452 L0 -640 L186 -452Z", "#4C4A86") + stroke("M-120 -480 H120 M-88 -520 H88 M-50 -562 H50", "#6C6AAE", 6)
    out += "".join(rect(a, -420, 66, 88, "#FFE3A0", 30) + stroke(f"M{a + 33} -416 V-336", WOOD_D, 5) for a in (-142, 76)) + stroke("M-130 -290 h60 M60 -300 h60 M-130 -60 h44 M100 -120 h36 M100 -40 h36", "#A99AD6", 7)
    return group(x, y, s, out + path("M-74 0 V-210 Q0 -290 74 -210 V0Z", "#5A3A4E") + rect(-104, -14, 208, 18, "#C9BEE2"))


# ---------------------------------------------------------------- pages
svg(1, "Jack and the Beanstalk",
    "Jack, in his red tunic, climbs a huge plaited beanstalk with big green leaves. A giant with a wild orange beard looks down at him over the edge of a cloud. Far below is a tiny thatched house on a green hill.", DAY,
    [sun(90, 90, 42), cloud(250, 250, .8), '<clipPath id="g"><rect width="800" height="270"/></clipPath><g clip-path="url(#g)">' + giant(600, 482, 1.25, "oh", ((-104, -218), (104, -218))) + "</g>"]
    + [group(600, 236, 1, "".join(ell(a, b, r, r * .72, "#FFFDF6") for a, b, r in ((-170, 20, 62), (170, 20, 62), (-90, 36, 74), (90, 36, 74), (0, 44, 84)))), "".join(ell(a, 209, 26, 22, "#F0B594") for a in (470, 730))]
    + [torn("M-20 520 Q160 440 400 500 Q620 460 820 510 V640 H-20Z", "#79B277"), torn("M-20 566 Q240 526 480 552 Q660 560 820 544 V640 H-20Z", "#A6CB66"), cottage(640, 560, .5)]
    + [stalk((330, 640), (330, -40), 118, 104, 10, .95, (3,)), jack(326, 420, 1.05, "happy", CLIMB, STEP)])

svg(2, "One drop of milk",
    "Outside a very small thatched house, Jack looks at Milky-white the cow. His mother, in a teal dress, holds a bucket upside down and one white drop falls out.", MORN,
    [sun(700, 96, 44), cloud(400, 90, .8, "#FFF8E8")] + fields() + [cottage(150, 470, 1.15), cow(420, 548, 1.35, True), jack(330, 580, .95, "sad", ((-40, -90), (52, -112)), tilt=6),
     mother(676, 570, 1.12, "sad", ((-50, -120), (46, -84)), front=group(-56, -112, 1, path("M-26 -30 H26 L20 22 H-20Z", "#9AA7BC") + ell(0, 22, 20, 6, "#6D7890"), shadow=False)),
     path("M612 482 Q624 500 612 506 Q600 500 612 482Z", "#fff"), tufts([(60, 566), (262, 584), (770, 570)], "#5C9348")])

svg(3, "Five magic beans",
    "On the lane, a funny old man in a violet coat and a tall pointed hat holds out a white cloth with five pink spotted beans on it. Jack looks at them, holding Milky-white by her rope.", DAY,
    [cloud(160, 90, .9), cloud(470, 60, .7)] + fields("#C2CF6B", "#8FBC6E", "#6FAE98") + [path("M-20 540 Q220 500 420 524 Q620 548 820 516 V584 Q620 612 420 590 Q220 566 -20 606Z", "#F0D9A6"), cow(122, 556, 1.15),
     stroke("M262 474 Q284 506 306 474", WOOD_D, 7), jack(348, 586, 1.2, "oh", ((-35, -93), (42, -104))),
     person(676, 590, 1.4, robe="#7B62B8", robe_d="#57428C", hair="#F4F0EA", skin="#EDB99A", mood="happy", beard="#F4F0EA", arms=((-66, -122), (30, -100)),
            hat=path("M-44 -22 Q-20 -36 0 -34 Q20 -36 44 -22 Q30 -60 34 -108 Q-20 -90 -30 -38Z", "#57428C") + stroke("M-32 -34 Q0 -46 33 -34", GOLD, 8)),
     group(504, 420, 1, path("M-88 -10 Q0 16 88 -10 L98 40 L52 26 L0 50 L-52 26 L-98 40Z", CREAM)), *[bean(504 + a, 408 + b, .95, r) for a, b, r in ((-68, -10, 10), (-34, 2, -14), (0, 6, 14), (34, 2, 0), (68, -10, -14))]])

svg(4, "BEANS?",
    "Indoors, Jack's cross mother flings four pink beans out of the open window. Jack stands behind her with a sad face, and one more bean peeps out of his yellow pocket.", [(0, "#F4D9A2"), (1, "#F9E8C4")],
    [rect(-10, 24, 820, 26, WOOD, 2), rect(60, 40, 24, 440, WOOD, 2), torn("M-20 372 Q400 360 820 372 V640 H-20Z", "#E59A76"), torn("M-20 480 Q400 468 820 480 V640 H-20Z", WOOD),
     rect(520, 90, 240, 250, "#8FD3E6", 4), path("M524 336 V286 Q640 240 756 280 V336Z", "#79B277"), sun(712, 140, 22), stroke("M520 90 H760 V340 H520Z", WOOD_D, 13), rect(500, 334, 280, 20, WOOD_D),
     rect(96, 230, 130, 14, WOOD_D), rect(112, 184, 30, 46, TEAL, 6), rect(160, 194, 40, 36, GOLD, 6), jack(210, 582, 1.35, "sad", ((-40, -86), (46, -86)), peep=True, tilt=-6),
     mother(430, 586, 1.5, "grump", ((-52, -100), (72, -196))), *[bean(a, b, 1.25, r) for a, b, r in ((572, 254, 20), (614, 208, -30), (662, 190, 50), (712, 214, 100))],
     word(310, 140, "BEANS?", 58, rot=-6)])

svg(5, "Something wiggled",
    "A rainy night. Jack sleeps in the lit attic window of the little house. Underground, four pink beans lie in the dark earth, and one has grown a tiny green sprout and a white root.", NIGHT,
    [moon(120, 92, 36), stars([(230, 60), (330, 120), (640, 60), (740, 130), (560, 130), (60, 200)]), torn("M-20 312 Q200 260 420 300 Q620 262 820 304 V640 H-20Z", "#35568A"),
     cottage(560, 392, 1.35, True, group(0, -132, .5, ell(0, 8, 40, 20, CREAM) + ell(0, 0, 32, 32, SKIN) + hair_front("short", GINGER) + human_face("asleep", GINGER), shadow=False)),
     stroke(" ".join(f"M{a} {b} l-5 18" for a, b in ((60, 260), (130, 200), (190, 300), (250, 180), (310, 250), (380, 60), (420, 200), (470, 90), (700, 200), (760, 260), (690, 90), (340, 340), (90, 340))), "#A9C8F0", 4, .8),
     torn("M-20 388 Q400 372 820 388 V640 H-20Z", "#3F7A62"), torn("M-20 420 Q400 410 820 420 V640 H-20Z", "#6A4636", "#C9A27E"), stroke("M60 580 h40 M690 470 h50 M420 590 h40 M560 570 h26", "#8A6049", 7),
     *[bean(a, b, 2, r) for a, b, r in ((130, 492, 10), (410, 516, -20), (560, 478, 30))], stroke("M272 512 Q276 550 262 576 M272 540 l16 14", "#F6E9D2", 7), stroke("M270 484 Q258 456 276 440", LEAF_L, 9), leaf(276, 442, .34, -50), bean(272, 500, 2.3, 0),
     stroke("M232 446 q-10 10 0 20 M312 446 q10 10 0 20", GOLD_L, 5)])

svg(6, "The green morning",
    "Jack stands at his attic window in a room full of green light. Outside, a huge plaited beanstalk with giant leaves fills the view.", [(0, "#7DBE84"), (1, "#C9E5A0")],
    [path("M-20 -20 H820 V80 L400 -10 L-20 100Z", "#4E8E66"), stroke("M0 92 L400 -8 L800 72", "#3E7355", 20), rect(330, 80, 380, 340, "#D5F0EC", 4), cloud(410, 150, .6), cloud(650, 330, .6),
     f'<clipPath id="v"><rect x="330" y="80" width="380" height="340"/></clipPath><g clip-path="url(#v)">{stalk((560, 470), (540, 20), 130, 120, 8, 1.05)}</g>', stroke("M330 80 H710 V420 H330Z", "#5B6B3C", 18), rect(300, 414, 440, 24, "#6D7B45"),
     torn("M-20 500 Q400 488 820 500 V640 H-20Z", "#6B9A5A"), rect(30, 380, 34, 190, "#5B6B3C"), path("M40 470 Q150 440 262 476 V566 H40Z", "#8FC7A0"), path("M56 474 Q60 430 112 436 Q150 444 142 476Z", "#EAF7DC"), rect(36, 530, 232, 26, "#5B6B3C"),
     jack(394, 584, 1.35, "happy", at(394, 584, 1.35, (334, 412), (474, 412)), tilt=8)])

svg(7, "Up, up, up!",
    "The beanstalk shoots up into a cloud, wide at the bottom and thin at the top. Jack climbs it, above the thatched roof. A black crow watches, and Jack's mother waves her arms down on the grass.", [(0, "#4FA9D8"), (1, "#D8F1E4")],
    [cloud(150, 130, .9), cloud(690, 220, .7), torn("M-20 560 Q300 520 820 556 V640 H-20Z", "#A6CB66"), cottage(130, 590, 1.0), stalk((400, 650), (500, 50), 210, 30, 0, .8, (2, 3)),
     group(500, 66, 1, "".join(ell(a, b, r, r * .7, "#fff") for a, b, r in ((-90, 0, 52), (90, -4, 54), (-34, -26, 56), (40, -28, 60), (0, 10, 60)))), jack(452, 400, .82, "smile", CLIMB, STEP, rot=8, tilt=-8),
     mother(676, 588, .8, "talk", UP), group(250, 266, 1, path("M-46 6 L-70 -4 L-60 16Z M-50 8 Q-20 -30 24 -18 Q30 10 -6 20 Q-34 22 -50 8Z", "#2F3350") + ell(26, -18, 17, 16, "#2F3350") + path("M40 -24 L64 -14 L40 -10Z", GOLD, flat=True) + ell(29, -21, 7, 7, "#fff") + ell(31, -21, 3.4, 3.4, INK) + path("M-14 0 Q-10 -44 -44 -56 Q-46 -18 -30 6Z", "#454B74"))])

svg(8, "The tall, tall woman",
    "A long pale road runs over the clouds to a tall violet house. In front of it stands a very tall woman in a plum dress and yellow apron. Tiny Jack, no higher than her knee, looks up and waves.", SKYLAND,
    [sun(96, 110, 40), cloud(260, 150, .8, "#FFF0EC"), bank(440, "#FBD9DA"), tall_house(590, 540, 1.2), bank(520, "#FFF6EC", 150, 40, 40), path("M-20 600 Q160 520 440 520 H720 Q520 548 330 640 H-20Z", "#E3C9E8"),
     wife(584, 536, 1.9, "oh", ((-52, -110), (42, -92))), jack(300, 578, .62, "happy", ((-44, -90), (60, -206)), tilt=10)])

svg(9, "Bread and jam",
    "Jack sits on the giant's table with jam on his face and his thumb, holding bread and jam. Beside him a loaf, a jam jar and a spoon are all bigger than he is. Behind the table the giant's wife holds her cheeks in alarm.", ROOM,
    giant_room(window=(150, 60)) + [wife(500, 640, 2.0, "oh", ((-38, -168), (38, -168))), table(450),
     group(150, 456, 1, path("M-120 0 V-110 Q-130 -176 -60 -172 H70 Q134 -172 122 -110 V0Z", "#D9954F") + path("M34 0 V-112 Q26 -166 74 -166 Q128 -168 118 -110 V0Z", "#FBE6BC") + stroke("M-80 -160 L-60 -110 M-34 -164 L-14 -112", "#B0702F", 8)),
     group(690, 456, 1, path("M-60 0 Q-72 -60 -60 -150 H60 Q72 -60 60 0Z", "#B3203F") + rect(-66, -178, 132, 34, CREAM, 8) + rect(-44, -106, 88, 62, "#FFF6E2", 6) + ell(-10, -74, 14, 13, "#D8344F") + ell(12, -72, 14, 13, "#D8344F")),
     jack(330, 474, .95, "oh", ((-34, -100), (38, -104)), ((-34, -30), (34, -30)), front=group(0, -100, 1, rect(-44, -22, 84, 40, "#F0C88A", 10) + rect(-38, -20, 72, 24, "#C22B49", 9), shadow=False), jam=True),
     group(500, 478, 1, stroke("M-20 0 L46 -30", "#C9D0DE", 11) + ell(-38, 6, 32, 15, "#C9D0DE")), stroke("M446 462 q-8 -8 0 -16 M566 446 q8 -8 0 -16", "#fff", 5), word(540, 90, "THUMP! THUMP!", 46, rot=4)])

svg(10, "Fee, fi, fo, fum",
    "The enormous giant, with a wild orange beard, green waistcoat and blue slippers, sniffs the air with a frown. Jack hides inside the big iron oven beside him with his hands over his mouth.", ROOM,
    giant_room() + [oven(180, 560, 1.12, inside=group(0, -34, .58, jack(0, 0, 1, "oh", ((-9, -172), (9, -168))))), giant(560, 584, 1.42, "grump", ((-84, -140), (100, -118)), tilt=-8),
     stroke("M430 160 q-24 -10 -40 4 M428 186 q-26 -2 -40 14 M432 208 q-20 6 -30 20", "#FFF3D8", 6), word(330, 76, "Sniff! Sniff!", 46, rot=-4)])

svg(11, "Tiptoe, tiptoe",
    "The giant is fast asleep with his head down on the table among his gold coins. Below him, little Jack tiptoes past his slippers with a bag of gold in his arms.", [(0, "#4B4377"), (1, "#8A6A98")],
    giant_room(500) + [giant(420, 590, 1.24, "asleep", ((-150, -216), (152, -216)), head=(0, -256)), rect(-20, 334, 840, 34, WOOD, 4, True), rect(-20, 368, 840, 12, WOOD_D, 2), group(420, 282, 1.24, giant_head("asleep"), rot=10), rect(60, 380, 50, 230, WOOD_D), rect(700, 380, 50, 230, WOOD_D),
     coins([(120, 330), (120, 318), (120, 306), (180, 332), (180, 320), (640, 330), (640, 318), (700, 332), (700, 320), (700, 308), (700, 296)], 26), bag(60, 338, 1.1), jack(212, 586, .78, "oh", ((20, -112), (40, -92)), ((-16, -4), (26, -22)), front=bag(26, -72, .8), rot=4),
     word(570, 90, "HONK-shoo!", 54, rot=6)])

svg(12, "Mind your head!",
    "We look straight down from the sky. Jack clings to the beanstalk as a bag of gold tumbles away. The stalk shrinks to a thread beside a tiny house, where his tiny mother holds up her arms.", [(0, "#8DBB62"), (1, "#8DBB62")],
    [group(0, 0, 1, "".join(path(d, c) for d, c in (("M-20 -20 H250 L210 210 L-20 250Z", "#6FAE74"), ("M250 -20 H560 L520 190 L210 210Z", "#C9CF6A"), ("M560 -20 H820 V230 L520 190Z", "#7FB968"), ("M-20 250 L210 210 L230 420 L-20 470Z", "#DDBF62"),
                                                       ("M520 190 L820 230 V430 L560 410Z", "#E3CC74"), ("M-20 470 L230 420 L260 640 H-20Z", "#7FB968"), ("M560 410 L820 430 V640 H590Z", "#5E9F6B")))),
     stroke("M-20 370 Q160 330 260 480 Q330 600 420 640", "#6FC0DA", 30), stroke("M210 210 L520 190 M250 0 L210 210 L230 420", "#4E8E5A", 7), "".join(ell(a, b, 13, 13, "#3F8357") for a, b in ((620, 90), (650, 110), (690, 80), (90, 150), (120, 170), (720, 520), (690, 550), (60, 540))),
     cottage(560, 440, .34), "".join(cabbage(a, b, .4) for a, b in ((440, 446), (462, 446), (440, 460), (462, 460))), stalk((250, -60), (506, 424), 190, 8, 0, .8, (2, 3)), mother(476, 440, .2, "oh", UP), jack(408, 304, 1.12, "talk", ((-50, -226), (44, -200)), STEP, rot=-14, tilt=10),
     bag(560, 270, .95, 24), stroke("M508 150 L526 186 M546 140 L558 176 M582 146 L588 178", "#FFF6E2", 6), cloud(720, 100, 1.1), cloud(80, 560, 1.0)])

svg(13, "Milky-white comes home",
    "Milky-white is home, with a daisy chain round her neck. Jack holds an empty bag and looks down at his toes while his mother looks at him with her hands on her hips. The beanstalk stands behind them.", DAY,
    [sun(90, 90, 38), cloud(560, 80, .9)] + fields() + [stalk((690, 500), (720, -40), 92, 84, 6, .9), cow(210, 556, 1.45), stroke("M306 420 Q340 474 390 446", LEAF, 5), "".join(ell(a + dx, b + dy, 5, 5, "#fff") for a, b in ((312, 432), (330, 452), (354, 460), (378, 450)) for dx, dy in ((-5, 0), (5, 0), (0, -5), (0, 5))) + "".join(ell(a, b, 4, 4, GOLD) for a, b in ((312, 432), (330, 452), (354, 460), (378, 450))),
     jack(470, 584, 1.15, "sad", ((-40, -86), (44, -92)), front=path("M36 -96 L56 -96 Q66 -60 58 -40 Q42 -34 30 -42 Q28 -70 36 -96Z", "#C48A52"), tilt=14), mother(636, 580, 1.3, "oh", ((-34, -100), (34, -100))), "".join(cabbage(a, 588, .9) for a in (50, 110, 170))])

svg(14, "In the copper",
    "The giant leans over and stares into the empty oven. Behind his back, Jack peeps out from under the wooden lid of a big copper wash-pot.", ROOM,
    giant_room(window=(520, 40)) + [oven(180, 566, 1.2), giant(440, 566, 1.12, "oh", ((-128, -196), (70, -96)), ((-20, 0), (60, 0)), rot=-14, tilt=-12),
     copper(682, 584, 1.08, group(0, -186, .95, ell(0, 0, 32, 32, SKIN) + hair_front("short", GINGER) + human_face("oh", GINGER), shadow=False), 62), word(170, 90, "No boy!", 48, rot=-4)])

svg(15, "Lay! Sing!",
    "Close up, the giant bangs his fists on the table and shouts. In front of him the golden hen has laid a shining golden egg, and the golden harp sings with her eyes shut.", ROOM,
    giant_room(window=(110, 40)) + [giant(400, 700, 1.75, "shout", ((-146, -170), (146, -170)), head=(0, -272)), table(480), hen(200, 492, 1.9), ell(118, 474, 21, 26, GOLD) + ell(111, 465, 6, 8, "#FFF6D0"), stroke("M84 440 l-12 -10 M118 432 v-14 M150 440 l10 -10", GOLD_L, 6),
     harp(652, 494, 1.4, "happy"), "".join(ell(a, b, 9, 7, CREAM) + stroke(f"M{a + 8} {b} v-30 q12 2 14 12", CREAM, 4) for a, b in ((712, 220), (752, 170), (700, 120))), stroke("M100 372 l-16 -18 M690 388 l18 -14", "#fff", 6)])

svg(16, "Master! Master!",
    "Jack stands beside the table with the golden hen under one arm and the golden harp under the other. The harp shouts, Jack stares at her, and behind them the sleeping giant opens one huge eye.", [(0, "#4B4377"), (1, "#8A6A98")],
    giant_room(520) + [rect(-20, 410, 840, 38, WOOD, 4, True), rect(-20, 448, 840, 14, WOOD_D, 2), rect(70, 462, 60, 160, WOOD_D), group(216, 270, 2.05, giant_head("peek"), rot=-8),
     jack(540, 588, 1.55, "oh", ((-52, -102), (62, -92)), front=hen(-46, -84, .92, True, False) + harp(90, -36, .84, "oh", 6), tilt=8), word(610, 100, "Master!", 64, rot=5)])

svg(17, "Run, Jack, run!",
    "Jack races along the road over the clouds with the hen under one arm and the harp under the other. Behind him comes the giant, shouting, in his blue slippers. The top of the beanstalk pokes through the cloud ahead.", DUSK,
    [sun(420, 150, 46), tall_house(60, 420, .42), bank(420, "#F7B5A8"), bank(500, "#FFE3CF", 150, 44, 60), path("M-20 548 Q400 520 820 556 V604 Q400 570 -20 606Z", "#D9A6CC"), stalk((716, 640), (740, 380), 84, 40, 0, 1.0),
     giant(236, 566, 1.2, "shout", ((-120, -250), (130, -196)), ((-78, -46), (72, 0)), rot=8), jack(556, 574, .84, "oh", ((-46, -106), (54, -104)), ((-60, -40), (54, -12)), front=hen(-48, -88, .84, True, False) + harp(86, -52, .74, "oh", 10), rot=10),
     stroke("M430 560 h-40 M446 530 h-30 M440 586 h-34", "#FFF6E2", 6)])

svg(18, "Down came the giant",
    "The giant climbs down the beanstalk out of the clouds, slippers first. Jack is below him, nearly at the bottom, with the hen on his shoulder and the harp on his arm. His mother stands frozen on the grass holding an axe.", DUSK,
    [torn("M-20 520 Q300 480 820 516 V640 H-20Z", "#6E9F68"), torn("M-20 566 Q300 536 820 562 V640 H-20Z", "#93B95C"), cottage(110, 566, .82), stalk((410, 620), (410, -30), 112, 100, 14, .85, (2, 4)),
     giant(410, 336, .8, "grump", ((-62, -352), (60, -326)), ((-46, -20), (48, 6))), group(410, 6, 1, "".join(ell(a, b, r, r * .6, "#FFE9DA") for a, b, r in ((-190, -8, 70), (190, -8, 70), (-110, -30, 60), (110, -30, 60)))),
     jack(410, 552, .86, "oh", ((-52, -222), (50, -112)), STEP, front=harp(84, -76, .62, "oh", 8), tilt=8), hen(366, 440, .62, True), mother(640, 584, 1.16, "oh", ((-46, -96), (52, -112)), front=group(52, -112, 1, axe(8), shadow=False)),
     stroke("M286 210 q-14 12 0 24 M272 200 q-22 22 0 44 M534 210 q14 12 0 24 M548 200 q22 22 0 44", "#FFF6E2", 5)])

svg(19, "SPLASH!",
    "The beanstalk is chopped through and lies toppled over. The giant has landed bottom first in the duck pond with his arms and slippers in the air, and two ducks jump out of the way. Jack stands by the stump with the axe.", DUSK,
    [cloud(140, 80, .9, "#FFE9DA")] + fields("#93B95C", "#6E9F68", "#5C8B86") + [stalk((236, 494), (830, 330), 84, 60, 10, .8, (2,)), ell(520, 540, 268, 50, "#3E8FB8") + ell(520, 536, 240, 38, "#6FC0DA"),
     giant(520, 588, 1.0, "oh", ((-150, -270), (150, -276)), ((-150, -128), (150, -128))), path("M352 536 Q520 492 690 536 Q664 582 520 584 Q378 582 352 536Z", "#6FC0DA"),
     "".join(path(f"M{a} 540 Q{a + k * 20} {t} {a + k * 58} {t + 10} Q{a + k * 40} {t + 60} {a + k * 34} 546Z", "#CDEEF6") for a, k, t in ((352, -1, 420), (690, 1, 420), (392, -1, 470), (650, 1, 470))), "".join(ell(a, b, 7, 9, "#CDEEF6") for a, b in ((330, 390), (300, 420), (720, 380), (752, 416), (420, 330), (628, 326))),
     duck(290, 262, .95, True), duck(716, 250, .95), group(172, 570, 1, path("M-44 0 V-62 L-20 -44 L4 -70 L22 -46 L44 -60 V0Z", LEAF_D) + path("M-10 0 L4 -70 L22 -46 L44 -60 V0Z", STEM)),
     jack(80, 584, 1.0, "oh", ((-34, -100), (46, -118)), front=group(46, -118, 1, axe(14), shadow=False)), word(520, 120, "SPLASH!", 80, "#2A5F9E", -4)])

svg(20, "The little word",
    "The giant sits in the duck pond with a duck on his head and a wobbly mouth. Jack stands on the bank and holds the golden harp up to him.", [(0, "#8B79C0"), (1, "#FFC79A")],
    [torn("M-20 350 Q200 290 420 330 Q640 290 820 340 V640 H-20Z", "#5C8B86"), torn("M-20 420 Q300 380 820 410 V640 H-20Z", "#7FAE60"), ell(510, 530, 350, 84, "#3E8FB8") + ell(510, 526, 320, 70, "#6FC0DA"),
     giant(530, 640, 1.32, "sad", ((-128, -186), (110, -110)), tilt=-6), path("M340 530 Q530 484 730 530 Q720 640 530 640 Q340 640 340 530Z", "#6FC0DA", flat=True), stroke("M372 548 q40 -12 80 0 M560 566 q40 -12 80 0 M620 536 q30 -10 60 0", "#CDEEF6", 5),
     duck(526, 184, 1.1), duck(690, 578, 1.0, True), torn("M-20 520 Q120 484 260 560 Q300 600 290 640 H-20Z", "#A6CB66"), jack(160, 580, 1.2, "sad", ((-34, -100), (92, -128)), ((-15, -4), (15, -4)), front="", tilt=8), harp(306, 452, .95, "smile"), ell(270, 430, 12, 12, SKIN),
     stroke("M766 560 V450 M784 566 V480", "#4E7F4E", 6), ell(766, 446, 8, 20, WOOD_D), ell(784, 476, 8, 18, WOOD_D)])

svg(21, "The fifth bean",
    "Night in the garden. The giant sleeps against the little house, with the harp playing beside him and the golden hen on her nest. Jack reaches down to a small heap of earth where a tiny green shoot is coming up, and Milky-white stands behind him.", NIGHT,
    [moon(650, 96, 42), stars([(60, 80), (180, 50), (420, 60), (520, 140), (760, 180), (340, 130)]), cloud(420, 96, .8, "#8E93CC"), torn("M-20 372 Q160 306 420 350 Q620 300 820 360 V640 H-20Z", "#35568A"), torn("M-20 446 Q300 410 820 440 V640 H-20Z", "#3F7A62"),
     cottage(130, 470, 1.2, True), cow(690, 470, .85, flip=True), giant(300, 590, 1.0, "asleep", ((-62, -110), (62, -110)), ((-90, 0), (90, 0)), tilt=-12), torn("M-20 566 Q300 548 820 560 V640 H-20Z", "#2F6655"),
     harp(470, 572, .78, "happy"), group(80, 580, 1, stroke("M-44 -8 Q0 14 44 -8 M-40 -18 Q0 2 40 -18", "#D9B25A", 12)), hen(80, 572, .85, legs=False), ell(650, 584, 62, 18, "#6A4636") + ell(650, 576, 40, 16, "#7D5442"),
     stroke("M650 568 Q644 544 654 526", LEAF_L, 7), leaf(654, 528, .3, -30), leaf(652, 534, .26, -150), ell(650, 540, 62, 62, GOLD_L, .14), jack(560, 588, .78, "smile", ((-20, -90), (74, -62)), tilt=10), stroke("M520 420 q-10 -10 0 -18 M540 400 q10 -10 0 -18", GOLD_L, 4)])
