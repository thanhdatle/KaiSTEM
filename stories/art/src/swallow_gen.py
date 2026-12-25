#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "The Swallow's Gift".

Usage: python3 swallow_gen.py <output-dir>

The cast is fixed: Heungbu = white clothes and a jade waistcoat, topknot and headband; his wife = cream jacket
and persimmon skirt; four children (pink, sky, plum, leaf); Nolbu = ink-blue coat and a wide black hat.
The little swallow wears a red thread on one leg from picture 06 on. Heungbu's vine has four gourds, Nolbu's twelve.
"""
import sys
from functools import partial
from typing import NamedTuple

from paper import CHEEK, INK, LIP, cloud, craft, ell, group, path, rect, stroke, sun, torn, tufts, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "swallow")
SKIN, HAIR = "#F2C7A0", "#2E2628"
JADE, JADE_D, JADE_L = "#5FA38C", "#3E7C69", "#A9CFBD"
PERS, PERS_D, RED = "#E8773A", "#BF5522", "#CF3B35"
BLUE, BLUE_D, NAVY = "#3A4C86", "#28366A", "#232C52"
CREAM, WOOD, WOOD_D, GOLD = "#FBF3E0", "#96694A", "#63422F", "#F0B93A"
THATCH, THATCH_D, SLATE, SLATE_D = "#DDB96E", "#A5803C", "#56617C", "#39435C"
GOURD, GOURD_D, PULP = "#E9E7B8", "#C3C486", "#FFFBEA"
LEAF, LEAF_D = "#5E9A5B", "#3F7747"
DAY = [(0, "#9FD3DC"), (1, "#FBF3DC")]
SPRING = [(0, "#B5DDE0"), (1, "#FCEBE4")]
AUTUMN = [(0, "#F0A25E"), (.6, "#F9D49A"), (1, "#FDF0CF")]
NIGHT = [(0, "#1D2950"), (1, "#53679A")]
STORM = [(0, "#5D6382"), (1, "#C9BF9A")]
DOWN, UP, OUT = ((-50, -84), (50, -84)), ((-58, -214), (58, -214)), ((-76, -118), (76, -118))
EARS = ((-38, -190), (38, -190))


class Who(NamedTuple):
    """One person's clothes. kind: man, rich, woman, girl or boy."""
    kind: str
    top: str
    top_d: str
    low: str
    low_d: str
    trim: str
    vest: str = ""


HEUNGBU = Who("man", "#FBF8EF", "#DAD3C0", "#EFE8D6", "#CFC6AF", "#8A6A4A", JADE)
WIFE = Who("woman", "#FFF1CF", "#E4D0A2", PERS, PERS_D, RED)
NOLBU = Who("rich", BLUE, BLUE_D, BLUE, BLUE_D, GOLD)
WORKER = Who("man", "#E9D9B8", "#C9B488", "#B9A27C", "#97815D", WOOD_D, "#9A5B3E")
KIDS = (Who("girl", "#FBE3A2", "#E2C26C", "#E5839A", "#C15F78", RED), Who("boy", "#7FB9D8", "#5B95B6", "#F3ECDA", "#D3C9B0", NAVY),
        Who("girl", "#F7D3DA", "#DDAAB6", "#80609E", "#604480", PERS), Who("boy", "#A9C56A", "#86A247", "#E9DCC0", "#C9B994", RED))


# ---------------------------------------------------------------- people
def face(mood: str, look: float) -> str:
    """Features on a head of radius 32. look: -1 left to 1 right; the whole face turns a little that way."""
    out = ell(-20, 10, 7, 5, CHEEK, .45) + ell(20, 10, 7, 5, CHEEK, .45)
    if mood in ("happy", "asleep"):
        k = -6 if mood == "happy" else 5
        out += stroke(f"M-17 -1 q5 {k} 10 0 M7 -1 q5 {k} 10 0", INK, 3)
    else:
        r = 5.6 if mood == "oh" else 4.5
        out += "".join(ell(a, -2, r, r, INK) + ell(a + 1.5 + look, -3.6, 1.5, 1.5, "#fff") for a in (-12, 12))
    brows = {"grump": "M-20 -16 L-6 -10 M20 -16 L6 -10", "sly": "M-20 -16 L-6 -10 M20 -16 L6 -10", "sad": "M-19 -10 L-7 -15 M19 -10 L7 -15"}
    out += stroke(brows.get(mood, "M-18 -13 q6 -4 12 0 M6 -13 q6 -4 12 0"), HAIR, 2.8) + '<path d="M-4 4 Q0 10 4 4Z" fill="#000" opacity=".18"/>'
    if mood in ("happy", "talk"):
        out += path("M-10 13 Q0 15 10 13 Q8 24 0 24 Q-8 24 -10 13Z", LIP)
    elif mood == "oh":
        out += ell(0, 18, 5.5, 7, LIP)
    elif mood in ("sad", "grump"):
        out += stroke("M-7 19 q7 -6 14 0", LIP, 3)
    else:
        out += stroke("M-8 14 q8 8 16 0", LIP, 3)
    return f'<g transform="translate({look * 5:g} 0)">{out}</g>'


def gat() -> str:
    """Nolbu's wide black horsehair hat."""
    return path("M-21 -28 L-17 -74 Q0 -80 17 -74 L21 -28Z", "#2A2730") + ell(0, -27, 62, 11, "#3A3642") + stroke("M-21 -34 Q0 -28 21 -34", GOLD, 4)


def head(who: Who, mood: str, look: float = 0, hat: bool = True) -> str:
    """A head centred on (0, 0)."""
    out = ""
    if who.kind == "woman":
        out += ell(-29, 22, 15, 13, HAIR) + stroke("M-50 26 L-14 18", GOLD, 5)
    elif who.kind in ("girl", "boy"):
        out += stroke("M24 14 Q42 34 36 60", HAIR, 13) + path("M36 54 l-13 18 l12 -2 l11 7Z", who.trim)
    else:
        out += ell(0, -42, 9, 13, HAIR)
    out += ell(-32, 2, 6, 8, SKIN) + ell(32, 2, 6, 8, SKIN) + ell(0, 0, 32, 32, SKIN)
    if who.kind in ("woman", "girl"):
        out += path("M-33 4 Q-38 -38 0 -38 Q38 -38 33 4 Q28 -20 0 -29 Q-28 -20 -33 4Z", HAIR)
    else:
        out += path("M-33 -4 Q-36 -38 0 -38 Q36 -38 33 -4 Q24 -22 0 -22 Q-24 -22 -33 -4Z", HAIR)
    if who.kind == "man":
        out += stroke("M-32 -13 Q0 -29 32 -13", "#FFFDF5" if who.vest == JADE else PERS, 7)
    out += face(mood, look)
    if who.kind == "rich":
        out += stroke(f"M{look * 5 - 2:g} 11 q-10 -3 -18 6 M{look * 5 + 2:g} 11 q10 -3 18 6", HAIR, 4) + path(f"M{look * 5 - 6:g} 28 h12 l-6 18Z", HAIR)
        out += gat() if hat else ""
    return out


def folk(x: float, y: float, s: float, who: Who, mood: str = "smile", arms: tuple = DOWN, look: float = 0, sit: bool = False,
         front: str = "", hat: bool = True, run: bool = False, rot: float = 0) -> str:
    """A person facing us, about 230 tall; sit: on the floor, 62 lower. arms: the hands, measured as if standing."""
    skirt, drop, out = who.kind in ("woman", "girl"), 62 if sit else 0, ""
    if sit:
        out += path("M-26 -66 Q-92 -44 -88 -8 Q-44 6 0 -2 Q44 6 88 -8 Q92 -44 26 -66Z", who.low) + stroke("M-60 -14 Q-20 -10 6 -26 M60 -14 Q30 -8 8 -14", who.low_d, 4)
    elif run:
        out += stroke("M-14 -74 Q-30 -40 -70 -34 M14 -74 Q46 -52 52 -12", who.low_d if who.kind == "rich" else who.low, 28) + ell(-80, -36, 9, 15, WOOD_D) + ell(62, -6, 17, 8, WOOD_D)
        out += path("M-28 -152 Q-86 -92 -76 -50 Q-20 -40 48 -52 Q66 -92 28 -152Z", who.low) if who.kind == "rich" else ""
    else:
        out += ell(-18, -4, 16, 7, WOOD_D) + ell(18, -4, 16, 7, WOOD_D)
        if skirt:
            out += path("M-24 -124 Q-72 -66 -62 -9 Q0 4 62 -9 Q72 -66 24 -124Z", who.low) + stroke("M-14 -104 Q-36 -60 -34 -14 M0 -104 V-10 M14 -104 Q36 -60 34 -14", who.low_d, 3)
        elif who.kind == "rich":
            out += path("M-28 -152 Q-80 -80 -58 -12 Q0 2 58 -12 Q80 -80 28 -152Z", who.low) + stroke("M2 -96 Q8 -50 4 -12", who.low_d, 4)
        else:
            out += path("M2 -92 H-36 Q-54 -48 -32 -12 H-8 Q0 -40 2 -76Z", who.low) + path("M-2 -92 H36 Q54 -48 32 -12 H8 Q0 -40 -2 -76Z", who.low) + stroke("M-33 -15 H-8 M8 -15 H33", who.trim, 5)
    if skirt:
        top = path("M-26 -152 Q-40 -130 -37 -110 Q0 -101 37 -110 Q40 -130 26 -152Z", who.top)
    elif who.kind == "rich":
        top = path("M-28 -152 Q-62 -110 -60 -76 Q0 -62 60 -76 Q62 -110 28 -152Z", who.top) + stroke("M-59 -88 Q0 -74 59 -88", who.trim, 7)
    else:
        top = path("M-27 -152 Q-46 -110 -42 -74 Q0 -64 42 -74 Q46 -110 27 -152Z", who.top)
    if who.vest:
        top += path("M-26 -152 Q-42 -112 -38 -82 L-7 -78 L-3 -124 L-12 -154Z", who.vest) + path("M26 -152 Q42 -112 38 -82 L9 -78 L5 -124 L12 -154Z", who.vest)
    top += stroke("M12 -154 L-5 -124 M-12 -154 L5 -122", "#FFFFFF", 6)
    if not who.vest:
        top += stroke("M5 -122 q12 -6 14 6 M5 -122 Q10 -100 4 -80 M5 -122 Q18 -104 15 -88", who.trim, 5.5)
    top += f'<rect x="-8" y="-166" width="16" height="16" fill="{SKIN}"/>'
    for sgn, (hx, hy) in zip((-1, 1), arms):
        ex, ey = (sgn * 24 + hx) / 2 + sgn * 14, (-140 + hy) / 2 + 12
        top += stroke(f"M{sgn * 25} -140 Q{ex:g} {ey:g} {hx} {hy}", who.top_d, 23) + stroke(f"M{sgn * 25} -140 Q{ex:g} {ey:g} {hx} {hy}", who.top, 18)
    k = 1.2 if who.kind in ("girl", "boy") else 1
    top += f'<g transform="translate(0 {-184 - 6 * k:g}) scale({k})">{head(who, mood, look, hat)}</g>' + front
    return group(x, y, s, out + f'<g transform="translate(0 {drop})">{top}' + "".join(ell(hx, hy, 10, 10, SKIN) for hx, hy in arms) + "</g>", rot=rot)


def kids(spots: list, s: float, mood: str = "happy", arms: tuple = DOWN, sit: bool = False) -> str:
    """The four children, at (x, y, look)."""
    return "".join(folk(x, y, s, who, mood, arms, look, sit) for who, (x, y, look) in zip(KIDS, spots))


# ---------------------------------------------------------------- birds
def red_thread(x: float, y: float) -> str:
    return stroke(f"M{x} {y - 12} V{y - 3}", RED, 9) + stroke(f"M{x + 3} {y - 8} l13 -5 M{x + 3} {y - 7} l12 5", RED, 3.4)


def swallow(x: float, y: float, s: float, flip: bool = False, band: bool = True, rot: float = 0, crown: bool = False, talk: bool = False, wrap: bool = False, shut: bool = False) -> str:
    """A swallow standing, facing right, about 105 tall. band: red thread on its leg. wrap: Nolbu's silly huge bandage."""
    out = path("M-30 -40 L-116 -26 L-62 -26 L-106 4 L-20 -20Z", NAVY) + stroke("M-6 -18 V0 h9 M14 -18 V0 h9", WOOD_D, 4) + (red_thread(14, 0) if band else "")
    out += path("M-50 -30 Q-20 -72 22 -84 Q56 -86 52 -56 Q48 -12 4 -11 Q-28 -11 -50 -30Z", CREAM) + path("M-52 -30 Q-24 -74 18 -88 L42 -76 Q26 -34 -52 -30Z", BLUE)
    out += path("M20 -62 Q-14 -68 -90 -22 Q-34 -18 -4 -28 Q22 -38 20 -62Z", NAVY)
    if wrap:
        out += path("M-54 -58 Q0 -76 58 -62 Q66 -34 56 0 Q0 12 -50 0 Q-62 -30 -54 -58Z", "#FFFDF5") + stroke("M-54 -44 L58 -52 M-56 -24 L60 -32 M-50 -8 L58 -14 M-30 -62 L36 2", "#D8CDB4", 3.4)
        out += path("M6 -34 Q-24 -62 -34 -36 Q-28 -14 6 -34 Q34 -62 46 -36 Q38 -14 6 -34Z", RED) + ell(6, -35, 8, 8, "#F06A5E")
    out += path("M50 -92 L74 -100 L58 -86 L70 -76 L50 -78Z" if talk else "M50 -92 L74 -84 L50 -77Z", "#3B3440") + ell(32, -86, 26, 24, BLUE) + ell(41, -75, 14, 11, "#C8603A")
    out += stroke("M31 -90 q7 6 14 0", "#fff", 3.4) if shut else ell(38, -91, 8, 8, "#fff") + ell(40, -91, 5, 5, INK) + ell(41.6, -93, 1.7, 1.7, "#fff")
    if crown:
        out += path("M12 -106 L6 -136 L22 -122 L32 -144 L42 -122 L58 -134 L52 -104 Q32 -112 12 -106Z", GOLD) + ell(32, -118, 5, 5, RED)
    return group(x, y, s, out, flip, rot=rot)


def flying(x: float, y: float, s: float, rot: float = 0, flip: bool = False, band: bool = True, seed: bool = False) -> str:
    """A swallow in flight to the right, centred on its body."""
    out = path("M6 -10 Q8 -78 -34 -136 Q48 -92 44 -10Z", NAVY) + path("M-46 -8 L-142 -34 L-84 0 L-138 36 L-40 12Z", NAVY)
    out += stroke("M-18 14 l-18 14 M-4 16 l-16 16", WOOD_D, 4)
    if band:
        out += stroke("M-14 26 l-6 6", RED, 9) + stroke("M-20 30 l-14 2 M-19 32 l-8 11", RED, 3.4)
    out += path("M-58 0 Q-20 -30 50 -26 Q76 -10 56 10 Q0 34 -58 0Z", CREAM) + path("M-60 0 Q-20 -34 50 -30 L62 -10 Q10 4 -60 0Z", BLUE)
    out += path("M34 -8 Q-10 -62 -116 -84 Q-72 -8 -8 14 Q26 14 34 -8Z", "#31407A") + stroke("M-90 -68 Q-40 -30 8 -4 M-62 -36 Q-30 -12 2 4", "#5468A6", 3)
    out += path("M76 -20 L100 -10 L76 -4Z", "#3B3440") + ell(60, -14, 23, 21, BLUE) + ell(68, -4, 12, 9, "#C8603A") + ell(65, -19, 7.4, 7.4, "#fff") + ell(67, -19, 4.6, 4.6, INK)
    return group(x, y, s, out + (gold_seed(104, -8, .34) if seed else ""), flip, rot=rot)


def chick(x: float, y: float, s: float) -> str:
    """A nestling's head with a wide-open beak."""
    return group(x, y, s, ell(0, 0, 24, 23, BLUE) + ell(0, 12, 16, 12, "#D98A62") + path("M-13 4 L0 -16 L13 4 L0 24Z", "#F7C048") + path("M-7 4 L0 -7 L7 4 L0 15Z", "#D9534A", flat=True) + ell(-14, -8, 4, 4, "#fff") + ell(14, -8, 4, 4, "#fff") + ell(-14, -8, 2.4, 2.4, INK) + ell(14, -8, 2.4, 2.4, INK), shadow=False)


def goose(x: float, y: float, s: float, flip: bool = False, wings: bool = False) -> str:
    """A honking goose facing right, about 150 tall."""
    out = stroke("M-10 -14 V0 h14 M12 -14 V0 h14", PERS, 6) + path("M-72 -62 Q-30 -50 0 -66 Q30 -76 34 -60 L36 -126 Q50 -146 66 -122 Q58 -80 56 -44 Q44 -8 0 -10 Q-52 -14 -72 -62Z", "#FFFDF7")
    out += path("M8 -46 Q-20 -130 -78 -132 Q-66 -60 -16 -30Z" if wings else "M20 -48 Q-10 -66 -56 -48 Q-30 -20 4 -26Z", "#DDE3EA")
    out += path("M66 -140 L98 -152 L80 -134 L96 -118 L64 -122Z", PERS) + ell(52, -132, 20, 18, "#FFFDF7") + ell(57, -136, 4, 4, INK)
    return group(x, y, s, out, flip)


# ---------------------------------------------------------------- gourds and things
def gold_seed(x: float, y: float, s: float) -> str:
    return group(x, y, s, path("M-34 0 Q-20 -24 14 -20 Q34 -14 34 0 Q34 14 14 20 Q-20 24 -34 0Z", GOLD) + stroke("M-14 -8 v16 M-18 0 h9 M-2 -10 h11 M4 -10 v20 M-2 3 h12 M18 -8 v14 M14 -2 h9", "#9A6412", 2.6))


def gourd(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    """A big round pale gourd resting on (x, y), about 150 wide."""
    out = stroke("M0 -122 Q4 -140 18 -144", LEAF_D, 9) + path("M0 -128 Q78 -130 80 -62 Q78 0 0 0 Q-78 0 -80 -62 Q-78 -130 0 -128Z", GOURD)
    return group(x, y, s, out + stroke("M-10 -120 Q-54 -70 -26 -8 M10 -120 Q54 -70 26 -8", GOURD_D, 3, .7) + ell(-38, -84, 13, 20, "#fff", .5), rot=rot)


def half(x: float, y: float, s: float, rot: float = 0) -> str:
    """Half a gourd like a bowl, the white inside showing; (x, y) is its bottom."""
    return group(x, y, s, path("M-82 -76 Q-80 0 0 0 Q80 0 82 -76Z", GOURD) + stroke("M-42 -60 Q-34 -20 -10 -6 M42 -60 Q34 -20 10 -6", GOURD_D, 3, .7) + ell(0, -76, 82, 20, GOURD_D) + ell(0, -75, 73, 15, PULP), rot=rot)


def leaf(x: float, y: float, s: float = 1, rot: float = 0, col: str = LEAF) -> str:
    return group(x, y, s, path("M0 4 Q-34 14 -36 -14 Q-30 -36 0 -50 Q30 -36 36 -14 Q34 14 0 4Z", col) + stroke("M0 2 V-36 M0 -8 L-18 -20 M0 -8 L18 -20", LEAF_D, 2.6), shadow=False, rot=rot)


def vine(d: str, leaves: list, col: str = LEAF) -> str:
    return stroke(d, LEAF_D, 8) + "".join(leaf(x, y, .62, r, col) for x, y, r in leaves)


def jar(x: float, y: float, s: float) -> str:
    """A brown onggi jar."""
    return group(x, y, s, path("M-24 -84 H24 Q54 -50 24 0 H-24 Q-54 -50 -24 -84Z", "#7A4A34") + stroke("M-37 -52 Q0 -44 37 -52", "#A06A4A", 4) + rect(-30, -96, 60, 14, "#5C3526", 6) + ell(-18, -56, 5, 14, "#fff", .22))


def lattice(x: float, y: float, w: float, h: float, lit: bool = False) -> str:
    """A paper door with a wooden lattice."""
    bars = " ".join(f"M{x + w * i / 4:g} {y} V{y + h}" for i in range(1, 4)) + " ".join(f" M{x} {y + h * i / 5:g} H{x + w}" for i in range(1, 5))
    return rect(x, y, w, h, "#FFD98A" if lit else CREAM) + stroke(bars, WOOD, 2.6) + stroke(f"M{x} {y} H{x + w} V{y + h} H{x}Z", WOOD_D, 6)


def choga(x: float, y: float, s: float, lit: bool = False) -> str:
    """Heungbu's small house: mud walls, thatched roof tied down with straw rope. 380 wide, 225 tall."""
    out = rect(-130, -124, 260, 124, "#E2C79C") + stroke("M-126 -112 V-4 M126 -112 V-4 M-40 -112 V-4", WOOD_D, 12) + lattice(-24, -96, 60, 94, lit) + lattice(66, -86, 40, 40, lit)
    out += stroke("M-112 -40 l22 8 l-6 14 M-96 -78 l18 -6", "#B7935F", 3.4)
    out += path("M-192 -98 Q-176 -186 -92 -212 Q0 -236 92 -212 Q176 -186 192 -98 L168 -106 L150 -92 L122 -104 L96 -90 L64 -102 L32 -88 L0 -102 L-32 -88 L-64 -102 L-96 -90 L-122 -104 L-150 -92 L-168 -106Z", THATCH)
    return group(x, y, s, out + stroke("M-158 -160 Q0 -196 158 -160 M-180 -126 Q0 -156 180 -126 M-100 -208 Q-128 -160 -136 -104 M-36 -222 Q-48 -160 -48 -100 M36 -222 Q48 -160 48 -100 M100 -208 Q128 -160 136 -104", THATCH_D, 3.6))


def tiles() -> str:
    """A swooping grey tiled roof, for a house whose walls are 132 high."""
    out = path("M-240 -140 Q-186 -158 -150 -236 Q0 -220 150 -236 Q186 -158 240 -140 Q120 -112 0 -112 Q-120 -112 -240 -140Z", SLATE)
    out += stroke(" ".join(f"M{a * .62:g} -224 Q{a * .74:g} -170 {a} {-116 - abs(a) * .075:g}" for a in range(-200, 201, 40)), SLATE_D, 5)
    return out + "".join(ell(a, -115 - abs(a) * .085, 8, 8, "#C9CEDA") for a in range(-200, 201, 40)) + stroke("M-158 -240 Q0 -220 158 -240", SLATE_D, 17)


def giwa(x: float, y: float, s: float, roof: bool = True, lit: bool = False) -> str:
    """A big tiled house on a stone step. 480 wide, 245 tall."""
    out = rect(-196, -18, 392, 18, "#B9B5AC") + rect(-172, -134, 344, 118, "#F8EFDD") + lattice(-146, -108, 66, 88, lit) + lattice(-34, -108, 68, 88, lit) + lattice(80, -108, 66, 88, lit)
    return group(x, y, s, out + stroke("M-168 -130 V-20 M-58 -130 V-20 M58 -130 V-20 M168 -130 V-20 M-172 -126 H172", "#8C4A35", 12) + (tiles() if roof else ""))


def hills(near: str = "#A9C98A", mid: str = "#8FBFA8", far: str = "#A8CBD0") -> str:
    """Soft layered mountains and a meadow."""
    return (torn("M-20 330 Q70 210 170 290 Q260 170 380 280 Q500 180 600 290 Q710 200 820 310 V640 H-20Z", far)
            + torn("M-20 390 Q130 310 300 372 Q470 310 620 372 Q730 330 820 376 V640 H-20Z", mid) + torn("M-20 450 Q200 416 420 442 Q640 466 820 430 V640 H-20Z", near))


def fruit_tree(x: float, y: float, s: float) -> str:
    """A persimmon tree in autumn: orange fruit, few leaves."""
    out = stroke("M0 0 Q-8 -90 4 -150", WOOD_D, 24) + stroke("M2 -120 Q-50 -160 -90 -210 M4 -140 Q50 -180 96 -200 M4 -150 Q0 -210 14 -260 M-40 -160 Q-70 -150 -100 -150 M50 -180 Q80 -160 112 -156", WOOD_D, 11)
    return group(x, y, s, out + "".join(ell(a, b, 16, 15, PERS) + stroke(f"M{a - 6} {b - 14} h12", LEAF_D, 5) for a, b in ((-92, -196), (-104, -136), (-44, -142), (98, -184), (114, -140), (16, -250), (-14, -204), (54, -168))))


def blossom(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, "".join(ell(a, b, 9, 9, "#FCE4EA") for a, b in ((0, -10), (10, -3), (6, 9), (-6, 9), (-10, -3))) + ell(0, 0, 5, 5, "#E98AA0"), shadow=False)


def stars() -> str:
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in ((60, 70), (170, 40), (290, 110), (430, 50), (560, 90), (730, 60), (760, 190), (40, 200)))


def word(x: float, y: float, text: str, size: int = 44, col: str = NAVY, rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


def saw(ln: float) -> str:
    """A long two-handed saw centred on (0, 0), teeth down."""
    teeth = "".join(f"L{ln - 8 * i:g} {8 if i % 2 else 18} " for i in range(1, int(ln / 4)))
    return path(f"M{-ln} -12 H{ln} V8 {teeth}L{-ln} 8Z", "#C7D0DA") + stroke(f"M{-ln} -26 V20 M{ln} -26 V20", WOOD, 13)


def cloth(d: str, col: str, light: str, w: float = 46) -> str:
    """A long roll of silk, unrolling."""
    return stroke(d, col, w) + stroke(d, light, 5, .7)


# ---------------------------------------------------------------- pages
svg(1, "The Swallow's Gift",
    "A blue swallow with a red thread on its leg flies through a golden sky with a gold seed in its beak. Below, a man in a jade waistcoat and a girl look up beside a thatched house with two huge pale gourds on the roof.",
    [(0, "#F6B97A"), (1, "#FDF1D2")], [ell(210, 190, 130, 130, "#FFE3A0", .7), hills(), choga(560, 540, 1.3), vine("M390 540 Q350 420 420 330 Q520 270 640 272 Q740 290 770 380", [(372, 460, -40), (400, 366, 30), (470, 306, -20), (700, 300, 20), (764, 370, 60)]),
     gourd(500, 306, .95), gourd(648, 310, 1.1), folk(150, 578, 1.12, HEUNGBU, "happy", ((-50, -84), (62, -210)), .8), folk(300, 584, .74, KIDS[0], "happy", UP, -.4), flying(290, 200, 1.4, -8, seed=True)])

svg(2, "Two brothers",
    "On the left a big tiled house stands behind brown jars, and Nolbu in his blue coat and black hat stands frowning in front. On the right, outside a tiny thatched house, stand Heungbu, his wife and their four children.", DAY,
    [sun(420, 80, 36), hills(), giwa(196, 440, .98), *[jar(a, b, .8) for a, b in ((40, 540), (116, 548), (320, 540))], folk(222, 584, 1.0, NOLBU, "grump", ((20, -106), (-20, -100)), .8),
     choga(630, 440, .66), folk(478, 560, .74, HEUNGBU, "happy", ((-60, -190), (50, -84)), -.8), folk(562, 552, .72, WIFE, "smile", DOWN, -.6), kids([(628, 576, -.6), (670, 550, -.6), (712, 584, -.6), (756, 552, -.6)], .43)])

svg(3, "Feet through the wall",
    "At night two big bare feet poke out through the mud wall of the little thatched house. A small grey mouse on the ground looks up at the toes, astonished.", NIGHT,
    [stars(), ell(110, 130, 46, 46, "#FFF1C0"), torn("M-20 480 Q200 450 420 478 Q640 500 820 470 V640 H-20Z", "#4B6A68"), rect(270, 190, 560, 330, "#C9AB84"), stroke("M284 200 V512", WOOD_D, 24), lattice(610, 260, 130, 150, True),
     path("M190 236 Q220 60 420 10 L820 -30 V230 L770 210 L720 236 L660 212 L600 238 L540 212 L480 238 L420 214 L360 240 L300 216 L240 246Z", "#BD9B5C", True), stroke("M236 180 Q500 90 820 100 M330 60 Q300 150 310 214 M480 0 Q450 120 460 220 M640 -10 Q620 120 630 214", "#8A6A36", 6),
     path("M352 352 L390 330 L430 344 L480 326 L540 346 L566 384 L548 424 L570 452 L500 470 L440 458 L380 472 L350 430 L364 392Z", "#4A352C"),
     *[group(a, 458, 1.0, path("M-30 0 Q-40 -56 -30 -92 Q0 -112 30 -92 Q42 -50 28 0 Q0 14 -30 0Z", SKIN) + "".join(ell(t, u, r, r + 2, SKIN) for t, u, r in ts) + stroke("M-14 -14 Q0 -6 14 -14", "#D79A78", 3)) for a, ts in
       ((412, ((-26, -98, 9), (-9, -108, 9), (9, -112, 10), (28, -106, 14))), (504, ((-28, -106, 14), (-9, -112, 10), (9, -108, 9), (26, -98, 9))))],
     group(210, 556, 1.35, stroke("M-44 -10 Q-84 -4 -86 -38", "#C79A98", 5) + path("M-48 0 Q-52 -48 0 -50 Q46 -50 50 -20 Q40 0 -48 0Z", "#A9A6B4") + ell(16, -54, 15, 15, "#A9A6B4") + ell(16, -54, 8, 8, "#E5B5B3") + ell(30, -34, 7.5, 7.5, "#fff") + ell(32, -36, 4.6, 4.6, INK) + ell(52, -22, 5, 4.4, "#C2605E") + ell(40, -14, 4, 5, LIP) + stroke("M-20 -2 h12 M20 -2 h12", "#C79A98", 6)),
     stroke("M452 520 l-4 14 M330 330 l-18 -10 M590 340 l16 -12", "#FFF1C0", 5)])

wall = rect(-20, 250, 330, 250, "#E9DCC2") + rect(560, 250, 260, 250, "#E9DCC2") + "".join(rect(a, 226, b, 34, SLATE) for a, b in ((-20, 344), (546, 280)))
svg(4, "The rice is locked up",
    "Nolbu stands in his gateway holding up a big golden key and scowling. Heungbu holds out an empty bowl. A brown cow looks over the wall, and two hens stand by.", DAY,
    [cloud(120, 90, .8), torn("M-20 300 Q200 230 420 280 Q640 240 820 290 V640 H-20Z", "#8FBFA8"), group(690, 262, 1.1, path("M-40 -78 Q-74 -96 -66 -124 Q-46 -100 -26 -96Z M40 -78 Q74 -96 66 -124 Q46 -100 26 -96Z", CREAM) + ell(0, -56, 46, 44, "#A8683E") + ell(-54, -60, 18, 10, "#8A5230") + ell(54, -60, 18, 10, "#8A5230") + ell(0, -24, 38, 26, "#F0C9A8") + ell(-14, -26, 5, 6, "#8A5230") + ell(14, -26, 5, 6, "#8A5230") + ell(-18, -64, 8, 8, "#fff") + ell(18, -64, 8, 8, "#fff") + ell(-21, -62, 5, 5, INK) + ell(15, -62, 5, 5, INK)),
     wall, torn("M-20 492 Q300 474 520 490 Q700 500 820 486 V640 H-20Z", "#D9C596"), rect(318, 210, 234, 290, "#5C4436"), stroke("M320 210 V498 M550 210 V498", "#8C4A35", 24), group(435, 214, 1, path("M-190 0 Q-140 -16 -112 -76 Q0 -64 112 -76 Q140 -16 190 0 Q90 24 0 24 Q-90 24 -190 0Z", SLATE) + stroke("M-84 -64 L-124 4 M-42 -60 L-62 16 M0 -58 V18 M42 -60 L62 16 M84 -64 L124 4", SLATE_D, 6) + stroke("M-116 -80 Q0 -62 116 -80", SLATE_D, 15)),
     folk(450, 560, 1.42, NOLBU, "grump", ((-24, -96), (66, -176)), -.9, front=stroke("M66 -176 V-222", GOLD, 9) + '<circle cx="66" cy="-240" r="15" fill="none" stroke="#F0B93A" stroke-width="9"/>' + stroke("M66 -186 h16 M66 -198 h12", GOLD, 7)),
     folk(180, 584, 1.3, HEUNGBU, "sad", ((22, -108), (68, -112)), .9, front=path("M14 -128 H78 Q74 -96 46 -94 Q18 -96 14 -128Z", JADE_L) + ell(46, -128, 32, 7, "#7A8F84")),
     *[group(a, 574, .9, stroke("M-6 -12 V0 h10 M10 -12 V0 h10", PERS, 4) + path("M-26 -40 L-56 -70 Q-46 -48 -60 -44 Q-48 -34 -50 -22 L-20 -16Z", "#7E4030") + ell(0, -34, 36, 25, "#C9774A") + ell(28, -66, 18, 18, "#C9774A") + ell(26, -88, 8, 8, RED) + path("M44 -70 L60 -64 L44 -58Z", GOLD) + ell(34, -68, 3.4, 3.4, INK), True) for a in (640, 734)]])

svg(5, "Flap, flap, flop",
    "Under the thatched eaves, four hungry baby swallows open their beaks in a mud nest while a parent flies in. A fifth baby hangs by one leg in the strings of a reed blind, and Heungbu reaches up to it with both hands.", SPRING,
    [cloud(120, 330, .9), torn("M-20 500 Q100 420 240 470 Q380 430 480 500 V640 H-20Z", "#8FBFA8"), rect(470, 130, 350, 500, "#E2C79C"), stroke("M486 150 V600", WOOD_D, 26),
     "".join(rect(560, 160 + i * 21, 210, 13, "#C9A65A" if i % 2 else "#DABB72", 6) for i in range(12)), stroke("M600 150 V440 M730 150 V440", "#7B5A2E", 5), rect(-20, 122, 860, 34, WOOD),
     path("M-20 -20 H820 V120 L770 140 L720 112 L660 142 L600 114 L540 142 L480 114 L420 142 L360 114 L300 142 L240 114 L180 142 L120 114 L60 142 L-20 110Z", THATCH, True), stroke("M0 50 Q400 20 800 50 M90 0 L70 120 M250 0 L240 110 M410 0 V130 M570 0 L580 110 M720 0 L740 120", THATCH_D, 6),
     group(76, -12, 1, "".join(chick(a, b, 1.05) for a, b in ((214, 204), (262, 192), (312, 192), (360, 204))) + path("M172 212 Q286 246 402 212 L402 330 Q200 310 172 212Z", "#8A6248", True) + stroke("M204 244 h26 M254 256 h26 M314 250 h30 M250 282 h26 M320 294 h28", "#6B4834", 6), shadow=False),
     flying(120, 330, .72, -16, band=False), folk(650, 876, 1.9, HEUNGBU, "oh", ((-48, -252), (42, -252)), 0), swallow(660, 262, .9, band=False, rot=168), stroke("M632 256 q12 12 28 2", "#7B5A2E", 5)])

svg(6, "A small red thread",
    "On the floor of the little house, Heungbu and his wife sit on either side of a cushion and tie red thread around the leg of a baby swallow. Their four children watch from behind.", [(0, "#C9A67A"), (1, "#E5CBA0")],
    [stroke("M0 40 H800", WOOD_D, 30), stroke("M70 40 V470 M740 40 V470", WOOD_D, 24), lattice(110, 90, 140, 170), rect(-20, 462, 840, 160, "#A97F55"), rect(590, 140, 120, 10, WOOD), jar(650, 140, .6),
     kids([(268, 474, .8), (350, 460, .4), (450, 460, -.4), (532, 474, -.8)], .98, "oh"), folk(150, 584, 1.45, HEUNGBU, "smile", ((20, -86), (108, -92)), .9, True), folk(652, 584, 1.45, WIFE, "smile", ((-122, -92), (-26, -82)), -.9, True),
     path("M290 548 Q400 520 512 548 Q530 590 400 594 Q272 590 290 548Z", JADE, True), swallow(396, 548, 1.0, shut=True), stroke("M306 540 Q350 566 408 542 Q450 520 476 540", RED, 4), rect(540, 560, 30, 34, RED), stroke("M536 560 h38 M536 594 h38", WOOD_D, 7), stroke("M476 540 Q530 530 552 562", RED, 3)])

svg(7, "Goodbye for the winter",
    "At sunset in autumn the little swallow sits on a washing line between the thatched house and a persimmon tree, singing. Heungbu, his wife and the four children look up and wave, and other swallows are flying far off.", AUTUMN,
    [ell(400, 300, 74, 74, "#FFE7A0"), hills("#D9B566", "#C99A74", "#D8A58C"), *[stroke(f"M{a} {b} q10 -10 16 0 q8 -10 18 -2", NAVY, 5) for a, b in ((330, 90), (390, 64), (440, 100), (500, 76), (560, 110))], choga(70, 470, 1.15), fruit_tree(700, 520, 1.35),
     stroke("M196 270 Q450 330 690 270", WOOD_D, 5), path("M510 302 L590 294 L596 372 L516 378Z", "#FFF9EA"), path("M250 286 L300 296 L296 356 L246 348Z", "#F7D3DA"), swallow(400, 304, 1.0, talk=True),
     folk(232, 584, .98, HEUNGBU, "happy", ((-50, -84), (60, -206)), .7), folk(596, 586, .96, WIFE, "happy", ((-58, -206), (50, -84)), -.7), kids([(330, 592, .3), (396, 572, .1), (456, 592, -.2), (516, 574, -.5)], .6, "happy", ((-50, -84), (56, -214)))])

svg(8, "The Swallow King",
    "In a warm green land, the Swallow King, wearing a gold crown, sits on a huge pink lotus. The little swallow with the red thread stands below on a leaf, and between them a gold seed shines in the air. Two other swallows watch.", [(0, "#F7C98B"), (1, "#CFE8C4")],
    [ell(560, 200, 190, 190, "#FFF0B8", .6), torn("M-20 330 Q120 230 260 300 Q420 220 560 300 Q700 240 820 300 V640 H-20Z", "#7FBF9E"), torn("M-20 470 Q200 440 420 462 Q640 480 820 450 V640 H-20Z", "#4F9FA6"), *[leaf(a, b, c, r, "#3F8F68") for a, b, c, r in ((30, 330, 3.4, 40), (130, 200, 2.6, 80), (790, 330, 3.2, -40), (720, 170, 2.6, -80))],
     *[ell(a, b, c, c * .24, "#5DAE78") for a, b, c in ((210, 546, 160), (580, 560, 210), (420, 470, 60))], group(580, 540, 1.5, path("M-110 -40 Q-90 -110 -50 -20Z M110 -40 Q90 -110 50 -20Z", "#D96F90") + path("M-80 -10 Q-104 -84 -52 -104 Q-22 -60 -20 0Z M80 -10 Q104 -84 52 -104 Q22 -60 20 0Z", "#EE93AC") + path("M-46 0 Q-56 -72 0 -100 Q56 -72 46 0 Q0 14 -46 0Z", "#F9BFCD")),
     swallow(570, 396, 1.9, True, False, crown=True, talk=True), swallow(200, 544, 1.3), stroke("M376 250 v-26 M376 336 v26 M326 292 h-26 M428 292 h22 M340 258 l-16 -16 M412 258 l16 -16 M340 326 l-16 16", "#FFF6CE", 6), gold_seed(376, 292, 1.05), swallow(70, 440, .6, band=False), swallow(724, 496, .6, True, False)])

svg(9, "Plop! A seed",
    "Heungbu's two cupped hands hold a big gold seed marked with tiny lines like writing. The swallow with the red thread hovers just above, under a branch of pink blossom.", SPRING,
    [ell(400, 380, 210, 210, "#FFF6D2", .7), torn("M-20 420 Q160 330 330 400 Q560 330 820 410 V640 H-20Z", JADE_L), torn("M-20 520 Q200 480 420 510 Q640 530 820 500 V640 H-20Z", "#A9C98A"), stroke("M-10 60 Q120 50 230 120 Q300 160 350 140 M120 70 Q160 30 230 24 M200 104 Q190 170 220 210", WOOD_D, 13),
     *[blossom(a, b, c) for a, b, c in ((60, 60, 1.6), (130, 90, 1.4), (190, 34, 1.5), (236, 24, 1.3), (240, 128, 1.7), (300, 146, 1.4), (352, 138, 1.6), (222, 208, 1.6), (192, 158, 1.2), (560, 520, 1.1), (90, 480, 1.1), (700, 460, 1.0))],
     flying(540, 190, 1.55, 14, True), stroke("M400 250 v34 M372 262 v22 M428 262 v22", GOLD, 5),
     stroke("M90 640 Q170 560 262 500", "#DAD3C0", 104) + stroke("M90 640 Q170 560 262 500", "#FBF8EF", 92) + stroke("M710 640 Q630 560 538 500", "#DAD3C0", 104) + stroke("M710 640 Q630 560 538 500", "#FBF8EF", 92),
     path("M236 460 Q270 420 330 440 Q380 470 404 500 Q408 548 360 560 Q290 566 250 536Z", SKIN, True), path("M564 460 Q530 420 470 440 Q420 470 396 500 Q392 548 440 560 Q510 566 550 536Z", SKIN, True), gold_seed(400, 420, 2.5),
     path("M300 474 Q318 420 344 424 Q362 436 344 480Z M500 474 Q482 420 456 424 Q438 436 456 480Z", "#EAB88E"), stroke("M330 500 Q370 520 398 540 M470 500 Q430 520 402 540", "#D79A78", 4)])

svg(10, "Four gourds like moons",
    "Under a full moon the thatched house is covered in leafy vines, and four enormous pale gourds rest on its roof. Heungbu holds a saw and looks up; his wife holds up one hand to say wait.", NIGHT,
    [stars(), ell(140, 150, 76, 76, "#FFF3C8"), torn("M-20 400 Q160 300 330 380 Q560 300 820 390 V640 H-20Z", "#3F5C78"), torn("M-20 500 Q200 474 420 496 Q640 516 820 480 V640 H-20Z", "#3E6A62"), choga(500, 546, 1.55, True),
     vine("M250 556 Q200 440 280 340 Q380 230 520 240 Q690 230 740 350 Q780 420 760 540", [(232, 500, -40), (232, 430, 40), (268, 356, -30), (330, 350, 20), (742, 340, 40), (768, 420, -30), (764, 500, 50), (590, 390, 170), (420, 390, 190), (690, 380, 160)], "#4C8A63"),
     gourd(382, 344, .86, -6), gourd(478, 262, .86), gourd(596, 262, .86, 4), gourd(668, 350, .86, 6), folk(92, 584, 1.1, HEUNGBU, "talk", ((-50, -84), (56, -118)), .8, front=group(56, -106, .8, saw(56), rot=-70, shadow=False)), folk(276, 588, 1.06, WIFE, "smile", ((-66, -212), (50, -84)), -.9)])

svg(11, "Pull and push",
    "Heungbu and his wife stand on either side of a gourd as tall as they are, each holding one end of a long saw that has begun to cut into the top. The four children sit on the thatched roof behind and cheer.", AUTUMN,
    [hills("#D9B566", "#C99A74", "#D8A58C"), choga(400, 500, 1.75), kids([(214, 196, .5), (326, 156, .2), (474, 156, -.2), (586, 196, -.5)], .62, "happy", UP, True), gourd(400, 580, 1.95), stroke("M396 330 V360", "#8C8B54", 8),
     folk(146, 584, 1.36, HEUNGBU, "happy", ((50, -148), (76, -172)), .9), folk(654, 584, 1.36, WIFE, "happy", ((-76, -172), (-50, -148)), -.9), group(400, 346, 1, saw(152)), *[ell(a, b, 5, 4, PULP) for a, b in ((350, 382), (368, 404), (440, 388), (452, 410), (330, 410))], word(400, 536, "Seulgeun, seulgeun!", 36)])

svg(12, "Rice!",
    "A great white hill of rice pours out between the two halves of the split gourd. Heungbu throws up his arms, his wife scoops up a bowl of rice, and the four children sit in the rice laughing.", AUTUMN,
    [ell(400, 260, 240, 240, "#FFF0B8", .7), hills("#D9B566", "#C99A74", "#D8A58C"), half(120, 440, 1.9, -38), half(680, 440, 1.9, 38), path("M30 610 Q150 470 270 380 Q330 250 400 240 Q470 250 530 380 Q650 470 770 610Z", "#FFFEF8", True),
     stroke(" ".join(f"M{210 + (i * 157) % 383} {480 + (i * i * 7 + i * 29) % 113} l{6 - (i % 3) * 5} 9" for i in range(46)), "#D9D0B6", 4), stroke(" ".join(f"M{262 + (i * 113) % 277} {100 + (i * i * 11 + i * 37) % 139} l{8 - (i % 4) * 5} 10" for i in range(30)), "#FFFFFF", 6),
     kids([(262, 486, .5), (344, 388, .3), (456, 388, -.3), (532, 486, -.5)], .68, "happy", UP, True), folk(128, 588, 1.12, HEUNGBU, "happy", UP, .7), folk(690, 588, 1.12, WIFE, "happy", ((-70, -128), (-20, -116)), -.7, front=path("M-86 -142 H-14 Q-18 -106 -50 -104 Q-82 -106 -86 -142Z", JADE) + ell(-50, -144, 32, 14, "#FFFEF8")), word(400, 80, "Whoosh!", 54, PERS_D)])

svg(13, "A river of silk",
    "Long ribbons of silk, red, blue, gold, jade and pink, stream out of an open gourd and curl up across the sky. The children run under them and Heungbu's wife holds a length of pink silk to her cheek.", [(0, "#FBE3C0"), (1, "#FFF8E8")],
    [torn("M-20 480 Q200 440 420 470 Q640 490 820 450 V640 H-20Z", "#D9B566"), cloth("M150 470 Q160 250 330 250 T560 160 T830 60", RED, "#F28C7E"), cloth("M140 470 Q90 190 260 160 T500 80 T700 -30", BLUE, "#8FA3DE"), cloth("M170 470 Q220 330 380 330 T620 250 T830 180", GOLD, "#FFE9A6"), cloth("M180 480 Q270 400 420 410 T660 330 T830 300", JADE, "#C6E6D8"),
     half(160, 570, 1.7, 8), *[folk(a, b, .8, k, "happy", UP, -.5) for k, a, b in zip(KIDS, (318, 400, 482, 562), (584, 560, 586, 562))], folk(700, 588, 1.2, WIFE, "happy", ((-40, -160), (44, -112)), -.4, front=cloth("M-42 -160 Q-10 -96 42 -112 Q70 -60 52 -16", "#EE93AC", "#FBD3DC", 26))])

svg(14, "Tap, tap, tap",
    "Five carpenters with orange headbands finish a big new tiled house: two hammer on the roof, one climbs a ladder and two carry a plank. Heungbu's family of six watches from beside an open gourd.", DAY,
    [hills(), giwa(500, 474, 1.28), *[folk(a, b, .62, WORKER, "happy", ((-44, -92), (54, -170)), 0, front=stroke("M54 -170 V-208", WOOD, 7) + rect(38, -222, 34, 17, "#6C7484")) for a, b in ((430, 178), (570, 178))],
     stroke("M694 520 L734 250 M746 520 L778 250 M700 480 H750 M706 440 H754 M712 400 H760 M718 360 H764 M724 320 H770", WOOD, 9), folk(734, 440, .68, WORKER, "smile", ((-14, -196), (40, -196)), -.4), group(470, 588, 1, folk(-88, 0, .78, WORKER, "happy", ((-10, -98), (46, -98)), .5) + folk(120, 0, .78, WORKER, "happy", ((-46, -98), (10, -98)), -.5) + rect(-150, -86, 340, 20, "#D3A06A", shadow=True), shadow=False),
     half(70, 460, .95, -14), folk(80, 586, .92, HEUNGBU, "oh", DOWN, .8), folk(178, 580, .9, WIFE, "oh", DOWN, .8), kids([(36, 596, .8), (128, 596, .8), (222, 596, .8), (270, 580, .8)], .5, "happy", UP), word(200, 100, "Tap! Tap! Tap!", 44, PERS_D, -5)])

svg(15, "Come here, bird!",
    "Nolbu runs across a green field with his arms stretched out, his blue coat flapping. A swallow with no thread on its leg darts away just ahead of his fingers, and another circles overhead.", SPRING,
    [cloud(120, 100, 1.0), cloud(420, 70, .7), torn("M-20 380 Q180 250 380 360 Q600 260 820 370 V640 H-20Z", "#8FBFA8"), torn("M-20 520 Q200 440 420 490 Q640 520 820 440 V640 H-20Z", "#A9C98A"), tufts([(70, 560), (420, 580), (560, 540), (700, 570), (760, 520)], LEAF_D, 4),
     *[blossom(a, b, 1.1) for a, b in ((60, 510), (500, 560), (640, 510), (740, 590))], folk(240, 556, 1.55, NOLBU, "talk", ((60, -150), (92, -122)), 1, run=True, rot=11), stroke("M90 250 h-50 M80 300 h-60 M90 350 h-44", "#fff", 7, .8), flying(610, 300, 1.2, -18, band=False), flying(610, 100, .6, 8, True, band=False)])

svg(16, "There! All better!",
    "Nolbu sits on his wooden porch looking very pleased. Beside him stands a swallow wrapped from neck to toes in an enormous white bandage with a big red bow.", DAY,
    [rect(-20, -20, 840, 480, "#F8EFDD"), lattice(60, 60, 200, 330), lattice(540, 60, 200, 330), stroke("M20 -10 V450 M400 -10 V450 M780 -10 V450 M0 20 H800", "#8C4A35", 26), rect(-20, 446, 840, 170, "#B98455"), stroke("M0 500 H800 M0 552 H800", "#8D5F39", 4),
     folk(250, 570, 1.75, NOLBU, "sly", ((-30, -84), (92, -112)), .9, True), swallow(560, 560, 2.1, True, False, wrap=True), path("M690 540 Q730 500 760 540 Q776 572 730 578 Q684 576 690 540Z", "#FFFDF5"), stroke("M706 544 q24 -18 40 4 q2 16 -20 16", "#D8CDB4", 4), stroke("M700 572 Q660 590 610 566", "#FFFDF5", 13)])

svg(17, "Boom-tukka, boom!",
    "Out of a split gourd in Nolbu's yard have come two drummers and a dancer balancing on a tightrope with a fan. Nolbu covers his ears. Eleven more gourds sit on the tiled roof behind.", AUTUMN,
    [torn("M-20 330 Q200 250 420 310 Q640 250 820 320 V640 H-20Z", "#C99A74"), giwa(400, 420, 1.35), *[gourd(a, b, .5, r) for a, b, r in ((240, 118, 0), (320, 122, 5), (400, 124, 0), (480, 122, -5), (560, 118, 0), (168, 196, -8), (264, 206, 0), (352, 210, 4), (448, 210, 0), (536, 206, 6), (632, 196, 8))], torn("M-20 440 Q200 424 420 436 Q640 446 820 430 V640 H-20Z", "#D9C596"),
     stroke("M300 560 L330 350 L360 560 M700 560 L730 350 L760 560", WOOD_D, 11), stroke("M330 356 Q530 384 730 356", CREAM, 7), folk(530, 374, .74, KIDS[2]._replace(kind="woman", low=JADE, low_d=JADE_D), "happy", OUT, -.3, front=path("M76 -118 L70 -170 Q104 -178 124 -140Z", PERS)),
     half(530, 588, 1.1), *[folk(a, 588, .96, WORKER._replace(vest=v), "happy", ((-42, -92), (46, -128)), k, front=ell(0, -74, 36, 32, RED) + ell(0, -74, 26, 23, CREAM) + stroke("M46 -128 L18 -86 M-42 -92 L-16 -78", WOOD_D, 6)) for a, v, k in ((400, BLUE, -.7), (664, "#80609E", -.7))],
     folk(140, 584, 1.3, NOLBU, "sad", EARS, .7), word(306, 326, "BOOM!", 44, RED, -8), word(690, 336, "Tukka-tukka!", 28, RED, 5)])

svg(18, "Honk! Honk! Honk!",
    "Brown muddy water splashes out of a broken gourd. Nolbu stands knee-deep in it with a goose sitting on top of his hat, and four more geese honk and flap around him.", [(0, "#F3C38A"), (1, "#FBE9C4")],
    [rect(-20, 120, 840, 300, "#E9DCC2"), rect(-20, 96, 840, 40, SLATE), group(400, 240, 1, half(-170, 200, 1.7, -30) + half(190, 200, 1.7, 30), shadow=False), path("M250 440 Q270 250 210 180 Q300 220 330 330 Q350 240 400 210 Q440 250 460 330 Q500 220 590 180 Q530 260 550 440Z", "#9A7350", True),
     *[ell(a, b, 11, 13, "#9A7350") for a, b in ((170, 170), (240, 140), (620, 150), (560, 130), (680, 220), (120, 240))], goose(196, 390, .95, True, True), goose(640, 396, 1.0, False, True), folk(400, 620, 1.55, NOLBU, "oh", OUT, 0), goose(396, 214, .74), torn("M-20 512 Q100 490 220 514 T460 508 T700 514 T820 500 V640 H-20Z", "#8A6242", "#C9A27A"), stroke("M60 556 q30 -12 60 0 M330 566 q30 -12 60 0 M480 540 q30 -12 60 0", "#C9A27A", 5),
     goose(130, 580, 1.15), goose(690, 584, 1.15, True), word(130, 76, "HONK!", 44, PERS_D, -6), word(670, 78, "HONK!", 44, PERS_D, 6)])

svg(19, "Pee-yew!",
    "A great green smelly wind bursts from a gourd and blows the tiled roof right off Nolbu's house. Nolbu runs away holding his nose while his hat flies off, and nine gourds bounce down the hill.", STORM,
    [torn("M-20 400 Q180 330 380 390 Q600 330 820 380 V640 H-20Z", "#7C9A86"), giwa(560, 466, 1.05, roof=False), group(500, 330, 1.0, tiles(), rot=-13), torn("M-20 480 Q200 450 420 490 Q640 530 820 520 V640 H-20Z", "#B9B57C"),
     half(690, 580, 1.15, 12), stroke("M690 480 Q640 380 500 400 T300 330 T90 290 M680 470 Q560 440 430 460 T190 400 T-10 420 M700 470 Q740 330 640 290 T420 250", "#A9BF5A", 24, .75), stroke("M690 480 Q640 380 500 400 T300 330 M680 470 Q560 440 430 460 T190 400", "#DCE79A", 5, .9),
     *[rect(a, b, 30, 17, SLATE_D) for a, b in ((120, 120), (230, 60), (660, 90), (730, 180), (60, 210), (380, 40))], group(120, 176, 1.0, gat(), rot=-24), *[gourd(a, b, .42, r) for a, b, r in ((40, 520, -20), (104, 482, 15), (180, 510, 30), (330, 500, -15), (420, 540, 20), (70, 596, 10), (380, 598, -20), (480, 592, 25), (560, 560, 10))],
     folk(240, 586, 1.2, NOLBU, "sad", ((-70, -140), (6, -166)), -.7, run=True, rot=-9, hat=False, front=stroke("M27 -138 Q34 -150 6 -166", BLUE_D, 23) + stroke("M27 -138 Q34 -150 6 -166", BLUE, 18) + ell(1, -172, 13, 13, "#D79A78") + ell(1, -172, 11, 11, SKIN)), word(610, 60, "Pee-yew!", 46, "#5F7424", 5)])

svg(20, "Come in, brother",
    "On a cold night Heungbu stands in the bright doorway of his new house and holds out both hands. Nolbu stands outside with no hat, looking sorry, and gives him his hand. A last gourd sits by the door.", NIGHT,
    [stars(), ell(110, 110, 40, 40, "#FFF3C8"), torn("M-20 380 Q120 300 420 360 V640 H-20Z", "#3F5C78"), torn("M-20 530 Q300 510 820 524 V640 H-20Z", "#5B7492"), rect(330, 120, 500, 420, "#D9CDB8"), stroke("M350 130 V530 M620 130 V530 M330 150 H820", "#7A3F2E", 24), rect(366, 168, 240, 372, "#FFD98A"), path("M366 540 L606 540 L520 640 H180Z", "#F3C878", flat=True), lattice(650, 200, 130, 220, True),
     path("M230 130 Q300 100 350 -20 H820 V140 Q600 160 420 146 Q300 146 230 130Z", SLATE, True), stroke("M380 -20 Q360 80 310 134 M460 -20 Q450 80 420 142 M550 -20 V146 M640 -20 V148 M730 -20 V146", SLATE_D, 7),
     folk(490, 560, 1.4, HEUNGBU, "happy", ((-104, -102), (-86, -86)), -.9), folk(206, 584, 1.35, NOLBU, "sad", ((-50, -84), (100, -114)), .8, hat=False), gourd(690, 584, 1.05), stroke("M30 560 q30 -8 60 0 M60 588 q30 -8 60 0", "#7F93B8", 4)])


def sleeper(x: float, who: Who, s: float, foot: float) -> str:
    """Someone asleep, seen from above: head on a pillow, bare feet out of the far end of the quilt."""
    toes = "".join(group(x + a, foot, .5 * s, path("M-26 -40 Q-36 30 -24 48 Q0 60 24 48 Q36 30 26 -40Z", SKIN) + "".join(ell(t, 52, 8, 10, SKIN) for t in (-20, -7, 7, 20)), shadow=False) for a in (-17 * s, 17 * s))
    return toes + rect(x - 44 * s, 176 - 40 * s, 88 * s, 78 * s, CREAM, 14) + group(x, 176, s, head(who, "asleep", 0, False))


row = ((78, KIDS[0], .92, 484), (170, KIDS[1], .92, 484), (276, WIFE, 1.15, 502), (400, HEUNGBU, 1.2, 508), (530, NOLBU, 1.2, 508), (640, KIDS[2], .92, 484), (730, KIDS[3], .92, 484))
patch_cols = (JADE, "#F7D3DA", BLUE, GOLD, "#FFF1CF", PERS, "#A9C56A", "#80609E", JADE_L)
svg(21, "Goodnight, brothers",
    "Seen from above, the whole family sleeps in a row under one long patchwork quilt, with Heungbu and Nolbu side by side in the middle and bare feet sticking out at the bottom. Below their feet are half a gourd of soup, seven bowls and a sleeping swallow.", [(0, "#8E6B4F"), (1, "#A97F55")],
    [stroke("M0 60 H800 M0 300 H800 M0 540 H800", "#7A5A40", 4), *[sleeper(*r) for r in row],
     group(0, 0, 1, path("M24 214 H776 L780 486 H20Z", JADE_D) + "".join(rect(26 + (i % 12) * 62.4, 218 + (i // 12) * 66, 62, 65, patch_cols[(i * 4 + i // 12) % 9], 2) for i in range(48)), shadow=True),
     half(74, 594, .62), ell(74, 547, 41, 7, "#F2D58C"), *[group(a, b, .6, ell(0, 0, 32, 32, "#F8F4EA") + ell(0, 0, 23, 23, "#D5DDD2"), shadow=True) for a, b in [(176 + 66 * i, 574) for i in range(7)]],
     swallow(716, 590, .55, True, shut=True)])
