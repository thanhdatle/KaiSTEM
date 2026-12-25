#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "The Three Bears".

Usage: python3 threebears_gen.py <output-dir>

The cast is fixed: Papa Bear is big and dark in a moss-green waistcoat, Mama Bear is middle-sized in a
berry-red spotted dress, Wee Bear is small in honey-yellow dungarees, and Goldilocks wears blue with red boots.
Bowls, chairs and beds follow the same code: big green, middle red, wee yellow.
"""
import sys
from functools import partial

from paper import BEASTS, INK, beast_head, burst, cloud, craft, ell, group, hair_front, human_face, path, rect, stroke, sun, torn, tufts, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "threebears")
MOSS, MOSS_D, BERRY, BERRY_D, HONEY, HONEY_D = "#6E8B3D", "#4C6529", "#B8324A", "#86203A", "#F3BC3E", "#B97A1A"
BLUE, BLUE_D, GOLD, GOLD_D, SKIN = "#4C86B8", "#33648F", "#F7CC52", "#DDA52E", "#F6CDAA"
WOOD, WOOD_D, WOOD_L, CREAM = "#A56F43", "#6B4229", "#CB9561", "#FFF3D9"
BEASTS["papa"] = ("#6A4835", "#4A3024", "#E8CFA2", "#B08467", "round")
BEASTS["mama"] = ("#95623F", "#6E4429", "#F1DCB4", "#D3A17E", "round")
BEASTS["wee"] = ("#BE8150", "#925C34", "#FBE9C6", "#EBBB95", "round")
CODE = {"papa": (MOSS, MOSS_D), "mama": (BERRY, BERRY_D), "wee": (HONEY, HONEY_D), "guest": (BLUE, BLUE_D)}
SIZE = {"papa": 1.36, "mama": 1.04, "wee": .7}
MORNING = [(0, "#F9DC8C"), (1, "#FFF6DC")]
NOON = [(0, "#A9D8D2"), (1, "#FBF3CB")]
GOLDEN = [(0, "#EE9A5A"), (.6, "#F9CF86"), (1, "#FDEBBE")]
DOWN, UP = ((-54, -58), (54, -58)), ((-64, -140), (64, -140))


# ---------------------------------------------------------------- the cast
def bear_head(who: str, mood: str = "smile", look: float = 0) -> str:
    """A bear's head. Extra mood: blow (eyes shut, cheeks puffed, lips in an O)."""
    if mood != "blow":
        out = beast_head(who, mood, look)
    else:
        light = BEASTS[who][2]
        out = beast_head(who, "squint") + ell(0, 28, 16, 10, light) + ell(-28, 20, 13, 12, light) + ell(28, 20, 13, 12, light) + ell(0, 29, 6, 6, "#7A2630")
    if who == "mama":
        out += "".join(ell(34 + a, -44 + b, 6, 6, "#fff") for a, b in ((0, -7), (7, -1), (4, 7), (-4, 7), (-7, -1))) + ell(34, -44, 4.5, 4.5, HONEY)
    return out


def outfit(who: str) -> str:
    """Papa's waistcoat, Mama's spotted dress or Wee Bear's dungarees, over a standing body."""
    col, dark = CODE[who]
    if who == "papa":
        out = path("M-34 -112 Q-58 -76 -50 -34 L-10 -28 L-6 -70 L-22 -114Z", col) + path("M34 -112 Q58 -76 50 -34 L10 -28 L6 -70 L22 -114Z", col)
        return out + "".join(ell(16, b, 3.6, 3.6, HONEY) for b in (-66, -48)) + stroke("M-42 -54 h18", dark, 4)
    if who == "mama":
        out = path("M-32 -112 Q-50 -66 -62 -22 Q0 -8 62 -22 Q50 -66 32 -112 Q0 -98 -32 -112Z", col)
        out += "".join(ell(a, b, 4, 4, "#F6C9C6") for a, b in ((-20, -84), (12, -88), (-36, -52), (-6, -60), (28, -58), (-22, -32), (10, -34), (42, -34)))
        return out + path("M-30 -113 Q0 -88 30 -113 L22 -96 Q0 -78 -22 -96Z", CREAM)
    out = stroke("M-26 -108 L-20 -78 M26 -108 L20 -78", col, 10) + path("M-26 -84 H26 L30 -62 Q54 -56 50 -24 Q26 -12 0 -22 Q-26 -12 -50 -24 Q-54 -56 -30 -62Z", col)
    return out + path("M-14 -66 H14 V-50 Q0 -40 -14 -50Z", dark, flat=True) + ell(-20, -78, 4, 4, CREAM) + ell(20, -78, 4, 4, CREAM)


def bear(who: str, x: float, y: float, zoom: float = 1, mood: str = "smile", look: float = 0, arms: tuple = DOWN, sit: bool = False,
         front: str = "", step: int = 0) -> str:
    """A bear facing us, 200 units tall before SIZE. sit: origin is the seat. step: 1 or -1 lifts a foot.
    front: things held, drawn under the paws."""
    coat, dark, light, _, _ = BEASTS[who]
    out = ""
    if not sit:
        for sgn in (-1, 1):
            lift = -14 if step == sgn else 0
            out += stroke(f"M{sgn * 23} -36 V{-14 + lift}", dark, 30) + ell(sgn * 27, -8 + lift, 24, 11, coat)
    out += ell(0, -68, 52, 52, coat) + ell(0, -62, 30, 38, light) + outfit(who)
    for sgn, (hx, hy) in zip((-1, 1), arms):
        d = f"M{sgn * 38} -98 Q{(sgn * 38 + hx) / 2 + sgn * 12:g} {(-98 + hy) / 2 + 8:g} {hx} {hy}"
        out += stroke(d, dark, 26) + stroke(d, coat, 21)
    out += front + "".join(ell(hx, hy, 14, 13, coat) for hx, hy in arms)
    if sit:
        out += "".join(ell(a, -18, 20, 20, coat) + ell(a, -14, 10, 8, light) + "".join(ell(a + b, -28 + abs(b) * .3, 3.4, 3.4, light) for b in (-9, 0, 9)) for a in (-36, 36))
    big = 1.18 if who == "wee" else 1
    return group(x, y, SIZE[who] * zoom, out + f'<g transform="translate(0 -146) scale({big})">{bear_head(who, mood, look)}</g>')


def girl_head(mood: str = "smile") -> str:
    """Goldilocks: a cloud of yellow curls and a red bow."""
    out = "".join(ell(a, b, 17, 17, c) for a, b, c in ((-20, -30, GOLD_D), (20, -30, GOLD_D), (-37, -10, GOLD), (37, -10, GOLD), (-41, 14, GOLD_D), (41, 14, GOLD_D), (-36, 36, GOLD), (36, 36, GOLD)))
    out += ell(0, 0, 32, 32, SKIN) + hair_front("short", GOLD) + human_face(mood, GOLD_D)
    return out + path("M0 -38 L-24 -54 Q-28 -38 -22 -26Z", BERRY, flat=True) + path("M0 -38 L24 -54 Q28 -38 22 -26Z", BERRY, flat=True) + ell(0, -39, 6, 7, BERRY_D)


def girl(x: float, y: float, s: float, mood: str = "smile", arms: tuple = ((-46, -62), (46, -62)), pose: str = "stand", front: str = "", rot: float = 0) -> str:
    """Goldilocks, 185 units tall. pose: stand; sit (origin is the seat, legs hang); floor (legs stuck out in front)."""
    out = ""
    if pose == "stand":
        out += stroke("M-14 -46 V-18 M14 -46 V-18", CREAM, 13) + stroke("M-14 -16 V-7 h-6 M14 -16 V-7 h6", BERRY, 15)
    drop = "" if pose == "stand" else ' transform="translate(0 38)"'
    body = path("M-20 -120 Q-28 -84 -46 -44 Q0 -32 46 -44 Q28 -84 20 -120 Q0 -110 -20 -120Z", BLUE) + path("M-14 -88 H14 L24 -44 Q0 -38 -24 -44Z", CREAM)
    body += path("M-22 -120 Q0 -98 22 -120 L16 -106 Q0 -92 -16 -106Z", CREAM, flat=True)
    legs = ""
    if pose == "sit":
        legs = stroke("M-15 -4 L-17 24 M15 -4 L17 24", CREAM, 13) + stroke("M-17 26 V38 h-6 M17 26 V38 h6", BERRY, 15)
    elif pose == "floor":
        legs = stroke("M-18 -8 L-44 2 M18 -8 L44 2", CREAM, 14) + ell(-54, -4, 14, 17, BERRY) + ell(54, -4, 14, 17, BERRY) + ell(-54, -4, 8, 10, BERRY_D) + ell(54, -4, 8, 10, BERRY_D)
    limbs = ""
    for sgn, (hx, hy) in zip((-1, 1), arms):
        d = f"M{sgn * 20} -110 Q{(sgn * 20 + hx) / 2 + sgn * 10:g} {(-110 + hy) / 2 + 8:g} {hx} {hy}"
        limbs += stroke(d, BLUE_D, 17) + stroke(d, BLUE, 13)
    limbs += front + "".join(ell(hx, hy, 9, 9, SKIN) for hx, hy in arms)
    top = body + limbs + f'<g transform="translate(0 -148)">{girl_head(mood)}</g>'
    return group(x, y, s, out + (legs if pose == "sit" else "") + f"<g{drop}>{top}</g>" + (legs if pose == "floor" else ""), rot=rot)


def shade(who: str, x: float, y: float, eyes: float = 5) -> str:
    """A bear as a dark cut-out with bright eyes, tiptoeing."""
    c = "#2E2138"
    out = stroke("M-22 -36 V-12 M24 -36 L30 -20", c, 30) + ell(-28, -8, 24, 11, c) + ell(38, -16, 22, 11, c) + ell(0, -68, 53, 54, c)
    out += stroke("M36 -98 Q66 -90 74 -116 M20 -98 Q40 -70 60 -92", c, 23) + ell(-34, -182, 16, 16, c) + ell(34, -182, 16, 16, c) + ell(0, -146, 50, 43, c)
    out += "".join(ell(a, -152, 10, 11, "#FFF6DC") + ell(a + eyes, -154, 5, 5, INK) for a in (-14, 22))
    return group(x, y, SIZE[who], out)


# ---------------------------------------------------------------- bowls, chairs, beds
def bowl(who: str, x: float, y: float, s: float, full: bool = True, steam: float = 0, spoon: bool = False, rot: float = 0) -> str:
    """A bowl standing at (x, y). steam: how high it curls. Wee Bear's and the guest's
    porridge has two raisins, like eyes."""
    col, dark = CODE[who]
    out = path("M-46 -38 H46 Q42 0 14 0 H-14 Q-42 0 -46 -38Z", col) + stroke("M-38 -20 Q0 -8 38 -20", dark, 4) + ell(0, -38, 46, 12, dark) + ell(0, -38, 39, 8.5, "#F6E3B4" if full else "#8A6032")
    if full and who in ("wee", "guest"):
        out += ell(-11, -39, 4, 3, "#4A2A33") + ell(11, -39, 4, 3, "#4A2A33")
    if spoon:
        out += stroke("M16 -40 L44 -84", WOOD_D, 7) + ell(46, -88, 7, 9, WOOD_D)
    if steam:
        out += group(0, -52, 1, stroke(" ".join(f"M{a} 0 q-9 {-steam / 4:g} 0 {-steam / 2:g} t0 {-steam / 2:g}" for a in (-22, 2, 26)), "#FFFFFF", 5, .9), shadow=False)
    return group(x, y, s, out, rot=rot)


BIG = {"papa": 1.72, "mama": 1.34, "wee": .92}


def chair(who: str, x: float, y: float, zoom: float = 1, state: str = "whole", rot: float = 0) -> str:
    """A chair standing at (x, y); its seat is 74 units up. Papa's is hard slats, Mama's is squashy, Wee Bear's
    (Stumpy) has a heart in its back. state, for Stumpy: whole, broken (a leg gone) or mended (stick leg)."""
    col, dark = CODE[who]
    if who == "mama":
        out = stroke("M-42 -20 V-6 M42 -20 V-6", WOOD_D, 14) + path("M-52 -40 Q-64 -178 0 -180 Q64 -178 52 -40Z", col) + "".join(ell(a, b, 4, 4, BERRY_D) for a, b in ((-22, -140), (22, -140), (0, -118), (0, -156)))
        out += rect(-58, -56, 116, 42, dark, 12) + path("M-50 -60 Q-54 -86 0 -86 Q54 -86 50 -60 Q0 -48 -50 -60Z", "#D9596B") + rect(-74, -104, 28, 88, col, 13) + rect(46, -104, 28, 88, col, 13)
        return group(x, y, BIG[who] * zoom, out, rot=rot)
    out = stroke("M-44 -70 V-184 M44 -70 V-184", dark, 13)
    if who == "papa":
        out += "".join(rect(-46, b, 92, 18, col) for b in (-178, -146, -114)) + stroke("M-30 -62 V-22 M30 -62 V-22", WOOD_D, 9)
    else:
        out += path("M-46 -172 Q0 -200 46 -172 V-104 H-46Z", col) + path("M0 -116 Q-34 -138 -18 -154 Q-6 -162 0 -148 Q6 -162 18 -154 Q34 -138 0 -116Z", BERRY, flat=True)
    out += stroke("M-46 -64 V-6" + ("" if state != "whole" else " M46 -64 V-6"), dark, 14)
    if state == "mended":
        out += stroke("M46 -76 Q54 -40 46 -5 M50 -34 l15 -12", WOOD_D, 13) + stroke("M36 -62 l22 6 M36 -54 l22 6 M36 -46 l22 6", CREAM, 4.5)
    out += rect(-58, -80, 116, 20, col, 6)
    return group(x, y, BIG[who] * zoom, out, rot=rot)


def chair_leg(x: float, y: float, rot: float = 0, s: float = 1) -> str:
    """Stumpy's snapped-off leg."""
    return group(x, y, s, path("M-7 -30 L-2 -22 L2 -32 L7 -24 V30 H-7Z", HONEY_D), rot=rot)


def good_stick(x: float, y: float, rot: float = 0, s: float = 1) -> str:
    """Wee Bear's very good stick: a bend, a twig and one leaf."""
    return group(x, y, s, stroke("M0 50 Q9 0 0 -52 M5 -8 L22 -28", WOOD_D, 11) + path("M22 -28 Q24 -52 44 -52 Q46 -32 22 -28Z", "#8DAE4A"), rot=rot)


def bed(who: str, x: float, y: float, s: float, sleeper: str = "") -> str:
    """A bed from the side, 220 long, head on the left. Papa's is high at the head, Mama's at the foot.
    sleeper: drawn on the pillow, with the blanket on top."""
    col, dark = CODE[who]
    head, foot = {"papa": (-190, -92), "mama": (-128, -150), "wee": (-128, -84)}[who]
    out = rect(-120, head, 22, -head, WOOD, 8) + rect(-108, -62, 216, 34, CREAM) + stroke("M-104 -24 H104", WOOD_D, 16)
    if who == "papa":
        out += path("M-100 -62 L-98 -138 Q-40 -132 -30 -62Z", "#EFE3CB") + ell(-66, -112, 36, 20, "#fff")
    else:
        out += ell(-66, -74, 36, 18, "#fff")
    out += sleeper
    top = -104 if sleeper else -76
    end = -126 if who == "mama" else -70
    out += path(f"M-36 {top + 4} Q10 {top - 16} 60 {top + 6 if who != 'mama' else -112} Q92 {end - 6} 106 {end} V-34 Q40 -26 -40 -34 Q-50 -70 -36 {top + 4}Z", col)
    out += stroke(f"M-28 {top + 10} Q-38 -66 -30 -40", CREAM, 9) + "".join(rect(a, -62, 17, 17, c, 3) for a, c in ((0, dark), (34, CREAM), (68, dark)))
    return group(x, y, s, out + rect(100, foot, 20, -foot, WOOD, 8))


def table(x0: float, x1: float, y: float, legs: float = 90) -> str:
    out = rect(x0 + 24, y + 10, 26, legs, WOOD_D) + rect(x1 - 50, y + 10, 26, legs, WOOD_D)
    return out + rect(x0, y, x1 - x0, 26, WOOD_L, 8, True)


# ---------------------------------------------------------------- places
def tree(x: float, y: float, s: float = 1, col: str = MOSS, light: str = "#8CA84E") -> str:
    out = stroke("M0 0 V-110 M0 -66 L-26 -96 M0 -76 L26 -104", WOOD_D, 18) + ell(-38, -116, 46, 42, col) + ell(38, -120, 46, 42, col) + ell(0, -160, 52, 48, light)
    return group(x, y, s, out)


def trunk(x: float, y: float, w: float, col: str = "#7A5138") -> str:
    """A tall tree that goes up out of the picture."""
    out = path(f"M{x - w} {y} Q{x - w * .5:g} {y - 60} {x - w * .5:g} -20 H{x + w * .5:g} Q{x + w * .5:g} {y - 60} {x + w} {y} Q{x} {y - 14} {x - w} {y}Z", col, True)
    return out + stroke(f"M{x - w * .15:g} {y - 60} V{y - 170} M{x + w * .2:g} {y - 140} V{y - 280} M{x - w * .2:g} {y - 260} V{y - 360}", "#5B3A28", 4)


def leaves(y: float, col: str) -> str:
    """A hanging bank of leaves along the top."""
    return torn(f"M-20 -40 V{y} Q60 {y + 46} 150 {y + 4} Q240 {y + 56} 340 {y + 6} Q440 {y + 50} 530 {y} Q640 {y + 54} 720 {y + 4} Q780 {y + 30} 820 {y} V-40Z", col)


def mushrooms(pts: list) -> str:
    return "".join(group(x, y, s, path("M-7 0 L-5 -22 H5 L7 0Z", CREAM) + path("M-24 -18 Q-20 -46 0 -46 Q20 -46 24 -18 Q0 -10 -24 -18Z", BERRY) + ell(-8, -31, 4, 3.4, "#fff") + ell(8, -28, 3.4, 3, "#fff")) for x, y, s in pts)


def ground(y: float, near: str = "#9DB255", far: str = "#7C9A4C", lane: bool = True) -> list:
    out = [torn(f"M-20 {y - 54} Q180 {y - 104} 380 {y - 60} Q600 {y - 110} 820 {y - 60} V640 H-20Z", far), torn(f"M-20 {y} Q240 {y - 30} 440 {y - 4} Q660 {y + 18} 820 {y - 10} V640 H-20Z", near)]
    return out + ([path("M-10 566 Q220 520 430 548 Q640 572 810 536 V590 Q620 622 420 604 Q200 580 -10 624Z", "#EBCB86")] if lane else [])


def cottage(x: float, y: float, s: float, lit: bool = False) -> str:
    """The bears' house: honey walls, a mossy roof, a berry-red door and three windows, big, middle and wee."""
    glass = "#FFE08A" if lit else "#CDE6E0"
    out = rect(74, -276, 40, 80, "#B4775A") + rect(66, -286, 56, 16, "#8E5640") + ell(98, -308, 15, 12, "#fff", .8) + ell(116, -334, 20, 15, "#fff", .65)
    out += rect(-140, -140, 280, 140, "#F5CE72") + stroke("M-134 -134 V-4 M134 -134 V-4 M-134 -8 H134", WOOD, 10)
    out += path("M-184 -118 Q-120 -190 -88 -256 Q0 -274 88 -256 Q120 -190 184 -118 Q150 -132 122 -118 T60 -118 T0 -118 T-60 -118 T-122 -118 T-184 -118Z", MOSS)
    out += path("M0 -266 Q60 -268 88 -256 Q120 -190 184 -118 Q150 -132 122 -118 T60 -118 T0 -118Z", "#839F4B") + stroke("M-94 -220 q18 10 36 0 t36 0 t36 0 t36 0 t36 0 M-124 -174 q20 10 40 0 t40 0 t40 0 t40 0 t40 0 t40 0", MOSS_D, 4)
    out += path("M-30 0 V-74 Q0 -108 30 -74 V0Z", BERRY) + stroke("M-30 0 V-74 Q0 -108 30 -74 V0", WOOD_D, 7) + ell(18, -42, 4.5, 4.5, HONEY)
    for a, w in ((-118, 58), (48, 42), (102, 24)):
        out += rect(a, -96, w, w, glass) + stroke(f"M{a} -96 h{w} v{w} h{-w}Z M{a + w / 2:g} -96 v{w}", CREAM, 5)
    return group(x, y, s, out)


def window(x: float, y: float, w: float, h: float, night: bool = False) -> str:
    """A window with a view of the wood, or of the moon."""
    if night:
        out = rect(x, y, w, h, "#2A3866") + ell(x + w * .7, y + h * .32, 17, 17, "#FFF3C4") + "".join(ell(x + w * a, y + h * b, 2.6, 2.6, "#FFF7D6") for a, b in ((.2, .2), (.3, .6), (.8, .75)))
    else:
        out = rect(x, y, w, h, "#CFE8DF") + path(f"M{x} {y + h} V{y + h * .6:g} Q{x + w * .25:g} {y + h * .3:g} {x + w * .5:g} {y + h * .6:g} Q{x + w * .8:g} {y + h * .34:g} {x + w} {y + h * .66:g} V{y + h}Z", "#8CA84E", flat=True)
    return out + stroke(f"M{x} {y} h{w} v{h} h{-w}Z M{x + w / 2:g} {y} v{h} M{x} {y + h / 2:g} h{w}", WOOD_D, 9) + rect(x - 14, y + h, w + 28, 14, WOOD)


def room(wall: str, stripe: str, floor: float = 440, night: bool = False) -> list:
    """A papered wall and a plank floor."""
    planks, line = ("#5C4660", "#46344D") if night else ("#C48D55", "#9A683B")
    out = [f'<rect width="800" height="600" fill="{wall}"/>', stroke(" ".join(f"M{a} 0 V{floor}" for a in range(30, 800, 62)), stripe, 16, .5)]
    return out + [torn(f"M-20 {floor} H820 V640 H-20Z", planks), stroke(f"M0 {floor + 46} H800 M0 {floor + 98} H800 M170 {floor + 4} V{floor + 44} M520 {floor + 50} V{floor + 94}", line, 4)]


def rug(x: float, y: float, rx: float, ry: float, col: str = MOSS, mid: str = "#A9BC67") -> str:
    return ell(x, y, rx, ry, col) + ell(x, y, rx * .8, ry * .74, mid) + ell(x, y, rx * .52, ry * .44, col)


def stove(x: float, y: float) -> str:
    """A tiled hearth with the porridge pot over the fire."""
    out = rect(-110, -330, 220, 330, "#D9A06C") + stroke("M-108 -270 H108 M-108 -215 H108 M-60 -328 V-272 M20 -328 V-272 M-20 -268 V-218 M66 -268 V-218", "#B97C4C", 4) + path("M-78 0 V-130 Q0 -204 78 -130 V0Z", "#46302C")
    out += path("M-50 0 Q-44 -46 -22 -28 Q-8 -72 8 -34 Q34 -56 48 0Z", "#EC7F33") + path("M-26 0 Q-16 -30 0 -18 Q16 -34 26 0Z", "#FFD766") + rect(-126, -346, 252, 20, WOOD_D)
    return group(x, y, 1, out + stroke("M-40 -92 Q0 -146 40 -92", INK, 5) + path("M-46 -94 H46 Q56 -44 24 -42 H-24 Q-56 -44 -46 -94Z", "#5A5560") + ell(0, -94, 47, 9, "#F6E3B4"))


def word(x: float, y: float, text: str, size: int = 44, rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{BERRY_D}" stroke="#FFF6E2" stroke-width="8" paint-order="stroke">{text}</text>')


def spoon(x: float, y: float, rot: float) -> str:
    return group(x, y, 1, stroke("M0 0 V-46", WOOD_D, 7) + ell(0, -56, 10, 13, WOOD_D) + ell(0, -57, 7, 8, "#F6E3B4"), rot=rot, shadow=False)


KITCHEN, PARLOUR, ATTIC = ("#F8DD9A", "#F2CC78"), ("#E3C9A0", "#D5B383"), ("#D9DDB0", "#C6CD92")

# ---------------------------------------------------------------- pages
svg(1, "The Three Bears",
    "Three bears, one big, one middle-sized and one wee, stand outside a yellow cottage, each with a bowl of the right size. A girl with golden curls and a red bow peeps out from behind a tree.", MORNING,
    [sun(196, 96, 42), cloud(700, 84, .8)] + ground(420) + [tree(760, 430, 1.2), cottage(470, 462, 1.26), girl(156, 566, .92, "smile", ((-40, -62), (22, -76))), trunk(74, 590, 74),
     bear("papa", 664, 580, 1, "happy", arms=((-34, -66), (34, -66)), front=bowl("papa", 0, -44, .95)), bear("mama", 474, 584, 1, "happy", arms=((-32, -66), (32, -66)), front=bowl("mama", 0, -46, .82)),
     bear("wee", 334, 588, 1, "smile", -4, arms=((-28, -66), (28, -66)), front=bowl("wee", 0, -48, .72)), mushrooms([(238, 592, .8), (776, 594, .9)])])

svg(2, "Three bears in a wood",
    "A yellow cottage with a mossy roof stands among the trees. In front of it a big bear in a green waistcoat, a middle-sized bear in a red spotted dress and a wee bear in yellow dungarees all wave.", MORNING,
    [sun(420, 90, 40)] + ground(400) + [tree(40, 420, 1.3, "#5E7D3B", MOSS), tree(420, 380, .9), tree(560, 384, 1.1, "#5E7D3B", MOSS), tree(770, 400, 1.3), cottage(208, 474, 1.12),
     bear("papa", 440, 572, .96, "happy", arms=((-54, -58), (68, -146))), bear("mama", 598, 580, .96, "happy", arms=((-54, -58), (66, -146))), bear("wee", 716, 584, .96, "happy", arms=UP), tufts([(60, 520), (330, 510), (770, 500)], MOSS_D)])

svg(3, "Three chairs",
    "The three bears sit in a row on their chairs: Papa Bear on a tall green wooden one, Mama Bear on a squashy red one, and Wee Bear on a little yellow one with a heart on its back.", MORNING,
    room(*PARLOUR) + [window(330, 60, 150, 130), rug(400, 536, 370, 50), chair("papa", 176, 550, 1.06), chair("mama", 440, 554, 1.08), chair("wee", 668, 556, 1.1),
     bear("papa", 176, 418, .9, "smile", 5, ((-46, -46), (46, -46)), True), bear("mama", 440, 452, .92, "smile", 5, ((-46, -46), (46, -46)), True), bear("wee", 668, 482, .94, "happy", arms=((-62, -30), (62, -30)), sit=True)])

svg(4, "Too hot!",
    "The three bears stand at the kitchen table with puffed cheeks, blowing on three steaming bowls of porridge: a big green bowl, a middle red bowl and a wee yellow bowl.", MORNING,
    room(*KITCHEN) + [stove(420, 442), window(620, 90, 130, 120), bear("papa", 176, 540, 1.12, "blow", arms=((-62, -52), (62, -52))), bear("mama", 420, 524, 1.12, "blow", arms=((-62, -60), (62, -60))),
     rect(576, 498, 100, 72, WOOD_D), bear("wee", 626, 500, 1.2, "blow", arms=((-58, -62), (58, -62))), table(30, 770, 494), bowl("papa", 176, 500, 1.45, steam=22), bowl("mama", 420, 500, 1.1, steam=26), bowl("wee", 626, 500, .82, steam=26)])

svg(5, "A very good stick",
    "The bears walk along a path under tall trees. Wee Bear marches in front, holding up a stick with one leaf on it, and Papa Bear and Mama Bear smile at him.", NOON,
    [torn("M-20 300 Q200 250 420 290 T820 270 V640 H-20Z", "#B9CC7C")] + ground(430, "#8FA84E", "#A3BA62") + [trunk(70, 470, 40, "#94684A"), trunk(330, 440, 30, "#A97F5C"), trunk(520, 450, 34, "#94684A"), trunk(745, 480, 52), leaves(56, "#5E7D3B"), leaves(16, MOSS),
     bear("papa", 170, 572, 1.02, "talk", 6, arms=((-54, -58), (56, -66)), step=1), bear("mama", 372, 582, 1.02, "talk", 6, arms=((-54, -58), (56, -66)), step=-1),
     bear("wee", 586, 576, 1.16, "happy", arms=((-60, -70), (66, -150)), step=1, front=good_stick(68, -176, 8, 1.15)), mushrooms([(480, 500, .8), (716, 580, 1.1), (30, 590, .9)])])

svg(6, "Knock, knock, knock",
    "Goldilocks, a girl in a blue dress with golden curls and red boots, knocks at the big red door of the yellow cottage. Nobody is at the window.", NOON,
    ['<rect width="800" height="600" fill="#F5CE72"/>', stroke("M40 150 V560 M770 150 V560 M40 330 H330", WOOD, 24), torn("M-20 -40 H820 V96 Q760 140 690 104 T550 104 T410 104 T270 104 T130 104 T-20 104Z", MOSS), torn("M-20 548 Q300 530 820 546 V640 H-20Z", "#9DB255"),
     window(82, 180, 190, 130), path("M430 560 V270 Q580 130 730 270 V560Z", BERRY, True), stroke("M430 560 V270 Q580 130 730 270 V560", WOOD_D, 20), stroke("M505 216 V552 M580 200 V552 M655 216 V552", BERRY_D, 5), rect(446, 388, 70, 12, INK), ell(476, 432, 6, 9, INK), rect(410, 552, 340, 26, "#C9B79A"),
     girl(350, 588, 1.62, "smile", ((-46, -62), (72, -132))), burst(478, 372, 20, CREAM, 6), word(346, 190, "Knock!", 38, -8), word(356, 242, "Knock!", 38, -8), mushrooms([(90, 590, 1.1), (160, 596, .8)])])

svg(7, "Two bowls",
    "Goldilocks stands behind the bears' table with a spoon in her hand and her mouth in a round O. The big green bowl steams, the middle red bowl does not, and the wee yellow bowl has two raisins in it.", MORNING,
    room(*KITCHEN) + [window(80, 80, 150, 140), rect(560, 150, 200, 16, WOOD_D), rect(590, 96, 40, 54, HONEY), rect(588, 88, 44, 12, WOOD), rect(660, 110, 34, 40, BLUE), rect(658, 102, 38, 12, WOOD), girl(350, 560, 1.62, "oh", ((-74, -106), (56, -58)), front=spoon(-74, -104, -30)),
     table(20, 780, 470, 130), bowl("papa", 170, 478, 2.0, steam=52), bowl("mama", 466, 478, 1.5), bowl("wee", 672, 478, 1.05)])

svg(8, "Just right!",
    "A close look at Goldilocks, eyes shut and smiling, with a spoon in one hand and the wee yellow bowl in the other. The bowl is empty, and there is porridge on her cheeks.", [(0, "#F9D27A"), (1, "#F9D27A")],
    [torn("M-20 330 Q200 240 420 300 T820 270 V640 H-20Z", "#F3BC5A"),
     girl(400, 664, 3.0, "happy", ((-66, -92), (62, -86)), front=spoon(-66, -90, 14) + bowl("wee", 82, -72, .62, False)), "".join(ell(a, b, 9, 7, "#FFF6DC") for a, b in ((346, 270), (452, 276), (366, 292))), rect(-10, 556, 820, 60, WOOD_L, 4, True)])

svg(9, "Too soft!",
    "Goldilocks has sunk deep into the squashy red chair, with her red boots sticking up. The tall green chair stands on one side and the little yellow chair on the other.", MORNING,
    room(*PARLOUR) + [window(560, 60, 150, 130), rug(400, 536, 370, 50), chair("papa", 150, 544, 1.12), chair("mama", 424, 560, 1.5), girl(424, 484, 1.16, "oh", ((-62, -96), (62, -96)), "floor"),
     path("M314 478 Q424 520 534 478 L526 520 Q424 548 322 520Z", BERRY), chair("wee", 690, 556, 1.05)])

svg(10, "Crack!",
    "Goldilocks sits on the floor with her legs stuck out and her arms in the air. Beside her the little yellow chair has tipped over sideways, and one of its legs is flying off.", MORNING,
    [f'<rect width="800" height="600" fill="{PARLOUR[0]}"/>', torn("M-20 380 H820 V640 H-20Z", "#C48D55"), stroke("M0 440 H800 M0 520 H800", "#9A683B", 4), rug(390, 510, 370, 76, BERRY, "#E2A15B"),
     chair("wee", 500, 552, 1.6, "broken", 34), burst(704, 392, 26, CREAM, 8), chair_leg(716, 286, 38, 1.7), girl(250, 520, 1.7, "oh", ((-70, -140), (70, -140)), "floor"), word(500, 116, "CRACK!", 84, -6)])

svg(11, "Three beds",
    "In the bedroom under the roof, Goldilocks sits up on the big green bed, frowning beside its tall pile of pillows. The middle red bed and the wee yellow bed stand empty.", MORNING,
    room(*ATTIC) + [path("M-10 -10 H250 L-10 230Z", WOOD, True), path("M810 -10 H550 L810 230Z", WOOD, True), window(330, 70, 140, 130), bed("papa", 210, 500, 1.56), girl(236, 366, 1.05, "grump", ((-46, -60), (46, -60)), "floor"),
     bed("mama", 610, 470, 1.12), bed("wee", 556, 584, .86)])


def top_bed(who: str, x: float, y: float, w: float, h: float, sleeper: str = "") -> str:
    """A bed seen from the ceiling, pillow at the top."""
    col, dark = CODE[who]
    out = rect(-w / 2 - 10, -14, w + 20, h + 26, WOOD_D, 10) + rect(-w / 2, 0, w, h, CREAM, 8) + rect(-w * .36, h * .05, w * .72, h * .2, "#fff", 14) + sleeper
    top = h * .36
    out += rect(-w / 2 - 6, top, w + 12, h - top, col, 10) + rect(-w / 2 - 6, top, w + 12, h * .08, CREAM, 8)
    out += "".join(rect(a * w - w * .09, top + b * h, w * .18, w * .18, dark if (i % 2) else CREAM, 4) for i, (a, b) in enumerate(((-.3, .16), (0, .16), (.3, .16), (-.3, .38), (0, .38), (.3, .38))))
    return group(x, y, 1, out)


svg(12, "Fast asleep",
    "The bedroom from above: a big green bed, a middle red bed and a wee yellow bed. Goldilocks is asleep in the wee bed, with her golden curls on the pillow and her red boots poking out at the end.", MORNING,
    ['<rect width="800" height="600" fill="#B98552"/>', stroke(" ".join(f"M{a} 0 V600" for a in range(50, 800, 84)), "#94623A", 4), path("M560 -10 H760 L660 610 H420Z", "#FFE9A8", flat=True).replace("/>", ' opacity=".28"/>'), ell(690, 520, 80, 56, MOSS) + ell(690, 520, 52, 34, "#A9BC67"),
     top_bed("papa", 170, 60, 236, 470), top_bed("mama", 424, 90, 184, 370), top_bed("wee", 648, 120, 150, 262, group(0, 52, 1.08, girl_head("asleep"), shadow=False)),
     ell(630, 398, 14, 20, BERRY), ell(668, 398, 14, 20, BERRY), word(724, 84, "zzz", 40, -10)])

svg(13, "Who has been eating?",
    "The bears are back at the table. Papa Bear and Mama Bear stare at the spoons standing in their bowls, and Wee Bear holds his empty yellow bowl upside down over his head.", NOON,
    room(*KITCHEN) + [window(60, 70, 150, 130), stove(492, 442), bear("papa", 610, 560, 1.12, "oh", -5, ((-66, -56), (66, -56))), bear("mama", 372, 560, 1.12, "oh", -4, ((-62, -60), (62, -60))),
     rect(100, 520, 100, 70, WOOD_D), bear("wee", 150, 530, 1.24, "oh", 5, ((-60, -240), (60, -240)), front=bowl("wee", 0, -278, 1.35, False, rot=180)), table(30, 770, 494), bowl("papa", 610, 500, 1.45, spoon=True), bowl("mama", 372, 500, 1.1, spoon=True)])

svg(14, "Poor Stumpy",
    "Wee Bear looks sad, holding a little yellow chair leg in his paws. His broken chair leans beside him. Papa Bear and Mama Bear stand behind him with worried faces.", NOON,
    room("#D3B795", "#C4A27A", 400) + [rug(400, 540, 390, 60), bear("papa", 214, 556, 1.32, "sad", 5, ((-56, -58), (76, -62))), bear("mama", 678, 552, 1.32, "sad", -5, ((-66, -52), (56, -58))),
     bear("wee", 398, 588, 1.4, "sad", 0, ((-28, -70), (28, -70)), front=chair_leg(0, -70, 90, 1.7)), chair("wee", 556, 586, .98, "broken", 13)])

svg(15, "Up the stairs",
    "Three dark bear shapes with bright eyes tiptoe up the stairs, the wee one in front, then the middle one, then the big one. Warm light shines from the open door at the top.", [(0, "#5B4568"), (1, "#3F3150")],
    [stroke(" ".join(f"M{a} 0 V600" for a in range(20, 800, 70)), "#65507A", 14, .5), path("M640 250 V96 Q706 40 772 96 V250Z", "#FFD978", True), path("M640 250 L470 330 L250 600 H800 V250Z", "#FFD978", flat=True).replace("/>", ' opacity=".22"/>'),
     torn("M-20 560 H150 V508 H270 V456 H390 V404 H500 V352 H600 V300 H820 V640 H-20Z", "#8A6248", "#F3D9AE"), stroke("M150 566 V512 M270 566 V460 M390 566 V408 M500 566 V356 M600 566 V304", "#6B4836", 5),
     shade("papa", 190, 504), shade("mama", 390, 402), shade("wee", 556, 350), word(150, 156, "creak…", 40, -10), word(352, 118, "crick…", 32, -6), word(530, 140, "eek!", 26, 6)])


def front_bed(who: str, x: float, y: float, s: float, sleeper: str) -> str:
    """A bed seen from its foot end, somebody sitting up in it."""
    col, dark = CODE[who]
    out = path("M-120 0 V-190 Q0 -240 120 -190 V0Z", WOOD) + rect(-84, -170, 168, 70, "#fff", 26) + sleeper
    out += path("M-112 -84 Q0 -112 112 -84 V0 H-112Z", col) + "".join(rect(a, -66, 26, 26, c, 4) for a, c in ((-84, dark), (-36, CREAM), (12, dark), (60, CREAM)))
    return group(x, y, s, out + path("M-128 6 V-44 Q0 -20 128 -44 V6Z", WOOD_L))


svg(16, "Here she is!",
    "Goldilocks sits up in the wee yellow bed with wide eyes. Papa Bear and Mama Bear lean in on one side, and Wee Bear points at her from the other.", NOON,
    room(*ATTIC, 420) + [window(560, 60, 150, 130), bear("papa", 128, 556, 1.2, "oh", 6, ((-52, -58), (58, -72))), bear("mama", 312, 540, 1.16, "oh", 6, ((-50, -54), (46, -60))),
     front_bed("wee", 484, 588, 1.08, girl(0, -92, .98, "oh", ((-46, -62), (46, -62)), "sit")), bear("wee", 700, 580, 1.36, "talk", -6, ((-86, -104), (56, -60)))])

svg(17, "Wait",
    "Goldilocks sits on the sill of the open window, ready to go, and looks sorry. Wee Bear stands in the room beside the wee bed with the broken chair leg in his paws and a tear on his cheek.", NOON,
    room(*ATTIC, 440) + [rect(420, 60, 300, 290, "#BFE3DC"), path("M420 350 V240 Q500 170 580 236 Q660 180 720 240 V350Z", "#8CA84E", flat=True), stroke("M420 350 V60 H720 V350", WOOD_D, 16), path("M420 60 L340 90 V376 L420 350Z", "#DDF0EA"), stroke("M340 90 V376 M340 232 L420 206", WOOD, 9), path("M720 60 L786 90 V376 L720 350Z", "#DDF0EA"), stroke("M786 90 V376 M786 232 L720 206", WOOD, 9),
     rect(400, 344, 340, 26, WOOD, 6, True), girl(566, 348, 1.42, "sad", ((-62, -40), (62, -40)), "sit"), bed("wee", 82, 500, .98), bear("wee", 292, 580, 1.62, "sad", 6, ((-28, -70), (28, -70)), front=chair_leg(0, -70, 90, 1.7)), path("M318 420 q-10 16 0 20 q10 -4 0 -20Z", "#6FB7DE")])

svg(18, "Plop!",
    "The little yellow chair stands on the table, dripping with glue, and its leg has dropped off. Goldilocks holds a ball of string, Wee Bear holds up his paws, and Papa Bear has a glue brush stuck to his paw.", GOLDEN,
    room("#C9D0A0", "#B7C088", 430) + [rect(40, 110, 170, 14, WOOD_D), rect(60, 60, 34, 50, BERRY), rect(110, 74, 40, 36, HONEY), rect(166, 50, 26, 60, BLUE), window(600, 70, 140, 120),
     bear("papa", 400, 500, 1.12, "hmm", 0, ((-70, -96), (70, -96)), front=group(-74, -104, 1, stroke("M0 0 V-44", WOOD_L, 9) + rect(-12, -66, 24, 24, CREAM), rot=-16)),
     girl(146, 596, 1.44, "oh", ((-46, -66), (58, -104)), front=ell(62, -118, 18, 17, CREAM) + stroke("M48 -124 q14 -10 28 0 M46 -116 q16 -8 32 2 M50 -108 q12 -6 26 2", "#C9A871", 2.6)),
     bear("wee", 668, 592, 1.6, "oh", -6, ((-60, -120), (60, -120))), table(214, 588, 500),
     chair("wee", 392, 502, .86, "broken", 4), path("M384 452 H440 Q436 484 430 462 Q420 456 416 474 Q408 456 402 464 Q394 456 384 452Z", "#FFFDF0"), chair_leg(474, 476, 62, .95), word(546, 424, "Plop!", 38, 8)])

svg(19, "Stumpy can rock",
    "Outside in the golden light, Wee Bear sits on his mended chair with his arms in the air. One leg is now a brown stick tied on with string. Goldilocks claps, and Papa Bear and Mama Bear watch from the cottage.", GOLDEN,
    [sun(120, 110, 46)] + ground(400, "#A9B552", "#8C9F48", False) + [cottage(630, 430, 1.05), tree(60, 420, 1.1), bear("papa", 612, 484, .66, "happy"), bear("mama", 730, 488, .66, "happy"), ell(420, 578, 150, 20, "#7C8C3A", .6),
     chair("wee", 420, 580, 1.6, "mended", -5), bear("wee", 410, 478, 1.36, "happy", arms=UP, sit=True), girl(190, 586, 1.3, "happy", ((-10, -92), (12, -94))), stroke("M280 560 q-16 -20 -8 -44 M562 562 q18 -20 10 -46", CREAM, 7), tufts([(60, 560), (700, 560), (740, 540)], MOSS_D)])

svg(20, "Four bowls",
    "Goldilocks and the three bears sit side by side at a long table outside under paper lanterns. There are four bowls: big green, middle red, wee yellow and one blue.", [(0, "#D9736A"), (.6, "#F5B77A"), (1, "#FCE0AC")],
    [torn("M-20 330 Q160 260 380 310 T820 280 V640 H-20Z", "#7A8B45")] + ground(430, "#94A44C", "#6C7F40", False) + [tree(20, 440, 1.3, "#5E7D3B", MOSS), tree(790, 430, 1.4, "#5E7D3B", MOSS), stroke("M60 150 Q240 240 410 170 T750 150", WOOD_D, 4),
     "".join(group(a, b, 1, ell(0, 24, 20, 22, c) + ell(0, 24, 9, 19, "#FFF1B8", .8) + stroke("M-9 3 H9 M-9 45 H9", WOOD_D, 5)) for a, b, c in ((150, 186, HONEY), (270, 202, BERRY), (400, 172, HONEY), (530, 148, MOSS), (650, 148, BERRY))),
     bear("papa", 142, 550, .98, "blow", arms=((-62, -50), (62, -50))), bear("mama", 338, 550, 1.0, "happy", 4, arms=((-62, -56), (62, -56))), bear("wee", 508, 520, 1.16, "talk", 6, ((-58, -56), (64, -64))), girl(666, 550, 1.12, "happy", ((-52, -60), (52, -60))),
     table(20, 780, 488), bowl("papa", 142, 494, 1.4), bowl("mama", 338, 494, 1.08), bowl("wee", 508, 494, .8), bowl("guest", 666, 494, .9)])


def dreamer(who: str, s: float) -> str:
    """A sleeping bear's head on a pillow in bed()."""
    return group(-64, {"papa": -128, "mama": -94, "wee": -94}[who], s, bear_head(who, "squint"), shadow=False)


svg(21, "Goodnight, Stumpy",
    "Moonlight in the bedroom. The big bear, the middle bear and the wee bear are asleep in their green, red and yellow beds, and the little mended chair stands beside the wee bed.", [(0, "#2B3560"), (1, "#2B3560")],
    room("#46507F", "#515C8E", 380, True) + [path("M-10 -10 H220 L-10 190Z", "#5C4660", True), path("M810 -10 H580 L810 190Z", "#5C4660", True), window(330, 50, 140, 140, True), path("M330 200 H470 L640 600 H250Z", "#FFF3C4", flat=True).replace("/>", ' opacity=".12"/>'),
     bed("papa", 200, 446, 1.46, dreamer("papa", .86)), bed("mama", 612, 428, 1.18, dreamer("mama", .78)), bed("wee", 420, 580, 1.0, dreamer("wee", .7)), chair("wee", 620, 584, .95, "mended")])
