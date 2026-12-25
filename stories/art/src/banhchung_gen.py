#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "Bánh Chưng, Bánh Dày".

Usage: python3 banhchung_gen.py <output-dir>

The cast is fixed: Lang Liêu = cream wrap, green sash and green headband; the king = long red wrap, white beard and
a fan of feathers; three brothers = orange (crab), teal (mountain) and plum (fish), each with one feather.
The brown hen belongs to Lang Liêu. Pages 20 and 21 are today: Grandma in plum, Dad in blue, a boy in yellow.
"""
import sys
from functools import partial
from typing import NamedTuple

from paper import INK, cloud, craft, ell, group, hair_back, hair_front, human_face, path, rect, stroke, sun, torn, tufts, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "banhchung")
SKIN, SKIN_D, HAIR = "#E9B68C", "#C98F63", "#2E2422"
LEAF, LEAF_D, LEAF_L = "#4E9A4A", "#2F6E3A", "#8CC46A"
RICE, BEAN, PORK = "#FFFBEF", "#F2C94C", "#E79A8C"
RED, OCHRE, GOLD = "#BE3A2B", "#D9952F", "#F2C14A"
WOOD, WOOD_D, WOOD_L = "#A46B3F", "#69412A", "#D9AE74"
DAY = [(0, "#8FD0D2"), (1, "#FBF3D2")]
MORN = [(0, "#F9C9A0"), (1, "#FDF1CF")]
DUSK = [(0, "#E8824E"), (1, "#FBDD9C")]
NIGHT = [(0, "#14284A"), (1, "#3F6A7E")]
DREAM = [(0, "#2B2A66"), (1, "#8C6BB0")]
DOWN, HOLD, UP = ((-44, -84), (44, -84)), ((-26, -92), (26, -92)), ((-62, -206), (62, -206))
STARS = [(60, 60), (150, 120), (250, 50), (360, 100), (470, 44), (560, 130), (660, 60), (750, 120)]


class Look(NamedTuple):
    """What somebody always wears."""
    robe: str
    dark: str
    sash: str
    hat: str = "feather"
    hair: str = HAIR
    style: str = "bun"
    beard: str = ""
    legs: str = SKIN
    long: bool = False
    sleeves: bool = False


LIEU = Look("#F6E6BE", "#D8BE86", LEAF, "band")
KING = Look(RED, "#8E2820", GOLD, "crown", "#F4F1EA", "short", "#F4F1EA", long=True)
CRAB = Look("#E58A3A", "#B8621F", "#7A3B22")
HILL = Look("#3C8C8A", "#27655F", GOLD)
FISH = Look("#8A4F86", "#643460", "#F0C9A0")
SPIRIT = Look("#FFF6D8", "#F0D68E", "#F2B84A", "glow", "#FFFFFF", "short", "#FFFFFF", long=True)
GRAN = Look("#94507C", "#6E365A", "#94507C", "", "#C9C4C6", "bun", legs="#3E3A4E", sleeves=True)
DAD = Look("#3F78A8", "#2A567E", "#3F78A8", "", HAIR, "short", legs="#4A4A58", sleeves=True)
BOY = Look("#F2BE3A", "#C99320", "#F2BE3A", "", HAIR, "short", legs="#5B7FA6", sleeves=True)


# ---------------------------------------------------------------- people
def feather(x: float, y: float, rot: float, col: str, s: float = 1) -> str:
    return group(x, y, s, path("M0 0 Q-13 -30 0 -60 Q13 -30 0 0Z", col) + stroke("M0 0 V-46", INK, 1.6, .35), shadow=False, rot=rot)


def headgear(kind: str, sash: str) -> str:
    """Headband, one feather, or the king's fan of feathers, around a head centred on (0, 0)."""
    if kind == "crown":
        cols = ("#FFFFFF", GOLD, LEAF)
        fan = "".join(feather(a * .42, -26, a, cols[i % 3], 1.05) for i, a in enumerate(range(-66, 67, 22)))
        return fan + stroke("M-32 -14 Q0 -30 32 -14", "#7A231B", 13) + "".join(ell(a, b, 4, 4, GOLD) for a, b in ((-20, -20), (0, -23), (20, -20)))
    if kind == "feather":
        return feather(18, -22, 20, "#FFF6E0", .8) + stroke("M-32 -13 Q0 -28 32 -13", sash, 7)
    if kind == "band":
        return stroke("M-32 -13 Q0 -28 32 -13", LEAF, 8)
    return ""


def head(who: Look, mood: str = "smile", look: tuple = (0, 0)) -> str:
    """A head centred on (0, 0). look: where the face turns, each from -1 to 1 (right and down are +)."""
    out = hair_back(who.style, who.hair) + ell(-32, 2, 6, 8, SKIN) + ell(32, 2, 6, 8, SKIN) + ell(0, 0, 32, 32, SKIN) + hair_front(who.style, who.hair)
    face = human_face(mood, who.beard or HAIR)
    if who.beard:
        face = path("M-25 12 Q-26 44 0 62 Q26 44 25 12 Q14 24 0 11 Q-14 24 -25 12Z", who.beard) + face
    return out + f'<g transform="translate({look[0] * 8:g} {look[1] * 5:g})">{face}</g>' + headgear(who.hat, who.sash)


def figure(x: float, y: float, s: float, who: Look, mood: str = "smile", arms: tuple = DOWN, look: tuple = (0, 0),
           front: str = "", pose: str = "stand", rot: float = 0, tilt: float = 0) -> str:
    """A person about 235 units tall. pose: stand, run, or sit (cross-legged, everything above the lap 62 lower).
    arms and front use standing coordinates in every pose."""
    legs, top = "", ""
    if pose == "sit":
        cloth, edge = (who.robe, who.dark) if who.long else (who.legs, SKIN_D if who.legs == SKIN else INK)
        shins = ("M34 -34 Q78 -34 66 -15 Q30 -6 -22 -10", "M-34 -34 Q-78 -34 -66 -15 Q-30 -6 22 -10")
        legs = "".join(stroke(d, edge, 21) + stroke(d, cloth, 17) for d in shins)
        legs += "".join(ell(a, -5, 15, 8, edge) + ell(a, -6, 13, 6.5, SKIN) for a in (-32, 32))
    elif pose == "run":
        legs = stroke("M-14 -72 Q-30 -40 -62 -34 M14 -72 Q40 -50 46 -10", who.legs, 19) + ell(-70, -36, 9, 13, SKIN) + ell(54, -6, 16, 8, SKIN)
    elif not who.long:
        legs = stroke("M-15 -72 V-12 M15 -72 V-12", who.legs, 19) + ell(-19, -5, 16, 8, SKIN) + ell(19, -5, 16, 8, SKIN)
    else:
        legs = ell(-17, -4, 16, 8, SKIN) + ell(17, -4, 16, 8, SKIN)
    hem, hx = (-10, 50) if who.long and pose != "sit" else (-62, 42)
    top += rect(-9, -168, 18, 24, SKIN_D)
    top += path(f"M-28 -150 Q-38 -108 {-hx} {hem} Q0 {hem + 10} {hx} {hem} Q38 -108 28 -150 Q0 -158 -28 -150Z", who.robe)
    if not who.sleeves:
        top += path("M-15 -153 L6 -126 L17 -153Z", SKIN) + stroke("M-18 -152 L26 -108", who.dark, 6)
        top += stroke(f"M{-hx + 3} {hem - 7} Q0 {hem + 3} {hx - 3} {hem - 7}", who.sash, 7) + stroke("M-34 -104 Q0 -96 34 -104", who.sash, 12) + stroke("M16 -98 L22 -72", who.sash, 9)
    else:
        top += stroke("M0 -150 V-62", who.dark, 3) + "".join(ell(0, b, 3, 3, "#FFF4DF") for b in (-136, -114, -92))
    if who.hat == "crown":
        top += ell(0, -122, 15, 15, "#B9852F") + ell(0, -122, 6, 6, GOLD)
    for sgn, (ax, ay) in zip((-1, 1), arms):
        d = f"M{sgn * 27} -140 Q{(sgn * 27 + ax) / 2 + sgn * 13:g} {(-140 + ay) / 2 + 12:g} {ax} {ay}"
        top += stroke(d, who.dark if who.sleeves or who.long else SKIN_D, 18) + stroke(d, who.robe if who.sleeves or who.long else SKIN, 14.5)
        if not who.sleeves and not who.long:
            top += ell(sgn * 27, -141, 13, 12, who.robe)
    top += f'<g transform="translate(0 -188) rotate({tilt:g}) scale(1.16)">{head(who, mood, look)}</g>'
    top += front + "".join(ell(a, b, 10, 10, SKIN) for a, b in arms)
    return group(x, y, s, legs + (f'<g transform="translate(0 44)">{top}</g>' if pose == "sit" else top), rot=rot)


def hen(x: float, y: float, s: float = 1, flip: bool = False, pose: str = "stand") -> str:
    """The brown hen, facing right. pose: stand, peck (head down) or sleep (no legs, eyes shut)."""
    out = "" if pose == "sleep" else stroke("M-6 -22 V-2 h10 M10 -22 V-2 h10", OCHRE, 5)
    out += path("M-46 -78 Q-20 -52 14 -58 Q44 -50 34 -28 Q20 -12 -8 -14 Q-42 -18 -46 -78Z", "#A8603A") + path("M-22 -46 Q0 -54 14 -38 Q-2 -22 -22 -46Z", "#7E4227")
    eye = stroke("M2 -8 q4 4 8 0", INK, 2.6) if pose == "sleep" else ell(6, -7, 3.4, 3.4, INK)
    face = path("M-9 -16 l3 -13 l6 7 l5 -9 l4 9 l7 -4 l-3 12Z", RED) + ell(2, -4, 16, 16, "#B96D44") + path("M16 -8 L30 -2 L16 4Z", GOLD) + ell(14, 10, 4, 6, RED) + eye
    fx, fy, r = {"stand": (30, -74, 0), "peck": (48, -24, 48), "sleep": (26, -54, 14)}[pose]
    out += stroke(f"M20 -44 L{fx} {fy}", "#B96D44", 20) + f'<g transform="translate({fx} {fy}) rotate({r})">{face}</g>'
    return group(x, y, s, out, flip)


# ---------------------------------------------------------------- food and things
def cake(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    """A square bánh chưng in its leaves, tied with bamboo string; origin is the middle, 100 wide."""
    out = rect(-50, -50, 100, 100, LEAF, 5) + path("M-48 -48 L48 -48 L0 2Z", "#5FAA55", flat=True) + path("M-48 48 L48 48 L0 2Z", "#3F8743", flat=True)
    out += stroke("M-36 -46 L-10 -16 M36 -46 L10 -16 M-36 44 L-12 18 M36 44 L12 18", LEAF_D, 1.8, .6)
    return group(x, y, s, out + stroke("M-18 -50 V50 M18 -50 V50 M-50 -18 H50 M-50 18 H50", "#EBD9A0", 4.5), rot=rot)


def moon_cake(x: float, y: float, s: float = 1) -> str:
    """A round white bánh dày on a circle of leaf; origin is the middle, 100 wide."""
    return group(x, y, s, ell(0, 0, 53, 53, LEAF) + ell(0, 0, 43, 43, RICE) + ell(-14, -17, 13, 7, "#fff") + stroke("M-24 25 Q0 40 25 23", "#DDD3BA", 3.5))


def cut_cake(x: float, y: float, s: float = 1, gone: bool = True) -> str:
    """An opened bánh chưng seen from above, cut into eight; gone: one piece has been taken."""
    out = path("M-96 -10 Q-60 -76 0 -84 Q66 -76 96 -6 Q60 72 0 84 Q-60 72 -96 -10Z", LEAF_D) + rect(-52, -52, 104, 104, "#B9CF7C", 6) + rect(-34, -34, 68, 68, BEAN, 14) + ell(0, 0, 17, 14, PORK)
    out += stroke("M-52 -52 L52 52 M52 -52 L-52 52 M0 -52 V52 M-52 0 H52", "#7E9A4C", 3)
    return group(x, y, s, out + (path("M0 0 L52 -52 V0Z", LEAF_D, flat=True) if gone else ""))


def basket(x: float, y: float, s: float = 1) -> str:
    """A woven basket heaped with white rice."""
    out = path("M-60 -50 Q-40 -96 0 -98 Q40 -96 60 -50Z", RICE) + stroke("M-30 -66 l6 -5 M-8 -82 l7 3 M14 -70 l6 -5 M34 -62 l6 3 M-12 -62 l6 -3", "#D9CFB2", 3)
    out += path("M-66 -54 H66 L50 0 H-50Z", WOOD_L) + stroke("M-60 -36 H60 M-56 -18 H56 M-36 -50 L-30 -4 M-12 -50 L-10 -4 M12 -50 L10 -4 M36 -50 L30 -4", WOOD, 3) + stroke("M-66 -54 H66", WOOD, 9)
    return group(x, y, s, out)


def bowl(x: float, y: float, s: float, col: str) -> str:
    """A clay bowl seen from above, full of something."""
    return group(x, y, s, ell(0, 0, 62, 58, "#9A5A3C") + ell(0, 0, 48, 44, col) + "".join(ell(a, b, 5, 4, "#fff", .45) for a, b in ((-20, -14), (8, -22), (22, 4), (-6, 8), (-24, 16), (12, 24))))


def fire(x: float, y: float, s: float = 1) -> str:
    out = ell(0, -30, 150, 100, "#FFC65C", .18) + stroke("M-70 -4 L64 -16 M-64 -16 L70 -4", WOOD_D, 14)
    out += path("M-62 -8 Q-78 -40 -56 -72 Q-52 -48 -40 -46 Q-44 -74 -22 -92 Q-20 -62 -6 -56 Q-4 -88 18 -100 Q16 -66 32 -56 Q42 -62 50 -84 Q78 -44 62 -8Z", "#EE6A2C", flat=True)
    out += path("M-46 -8 Q-54 -30 -42 -42 Q-34 -26 -26 -28 Q-26 -50 -14 -58 Q-10 -34 2 -32 Q6 -54 18 -62 Q20 -36 32 -30 Q42 -34 44 -46 Q56 -24 46 -8Z", GOLD, flat=True)
    return group(x, y, s, out, shadow=False)


def pot(x: float, y: float, s: float = 1) -> str:
    """A big clay pot on stones over a fire, with green cakes showing at the top and steam rising."""
    out = "".join(stroke(f"M{a} -214 q-16 -20 0 -40 q16 -20 0 -42", "#fff", 9, .55) for a in (-42, 4, 48))
    out += "".join(rect(a, -206, 44, 40, LEAF, 4) + stroke(f"M{a + 22} -206 V-172 M{a} -192 H{a + 44}", "#EBD9A0", 3) for a in (-66, -20, 26))
    out += path("M-84 -180 H84 Q122 -100 62 -58 Q0 -42 -62 -58 Q-122 -100 -84 -180Z", "#9A5236") + stroke("M-92 -180 H92", "#7A3B26", 15) + stroke("M-94 -132 l16 14 l16 -14 l16 14 l16 -14 l16 14 l16 -14 l16 14 l16 -14 l16 14 l16 -14 l16 14", "#C98050", 4)
    return group(x, y, s, "".join(ell(a, -22, 24, 34, "#7E7F88") for a in (-88, 88)) + out) + fire(x, y, s * .95)


def crab(x: float, y: float, s: float = 1) -> str:
    out = stroke("M-44 -20 L-78 -4 M-46 -30 L-86 -24 M44 -20 L78 -4 M46 -30 L86 -24 M-40 -46 Q-76 -54 -70 -84 M40 -46 Q76 -54 70 -84", "#C93E2A", 10)
    out += "".join(path(f"M{a * 58} -84 Q{a * 50} -122 {a * 78} -122 L{a * 72} -100 L{a * 92} -114 Q{a * 98} -84 {a * 72} -78Z", "#DB4B32") for a in (-1, 1))
    out += ell(0, -34, 54, 34, "#E2573A") + stroke("M-14 -64 V-78 M14 -64 V-78", "#C93E2A", 5) + "".join(ell(a, -82, 8, 8, "#fff") + ell(a, -82, 4, 4, INK) for a in (-14, 14))
    return group(x, y, s, out + stroke("M-14 -28 q14 10 28 0", INK, 3))


def fish(x: float, y: float, s: float = 1, col: str = "#5C9CB8", rot: float = 0) -> str:
    """A fish facing left; origin is the middle, about 200 long."""
    out = path("M66 0 L112 -36 Q100 0 112 36Z", "#3F7A96") + path("M-10 -36 Q14 -66 44 -30Z", "#3F7A96") + path("M-96 4 Q-60 -44 0 -42 Q54 -34 80 0 Q50 38 0 42 Q-66 42 -96 4Z", col)
    out += "".join(stroke(f"M{a} -16 q12 14 0 30", "#DDEFF2", 4, .7) for a in (-20, 6, 32)) + ell(-60, -8, 10, 10, "#fff") + ell(-61, -7, 5, 5, INK) + stroke("M-90 10 q12 6 22 0", INK, 3)
    return group(x, y, s, out, rot=rot)


def fruit(x: float, y: float, s: float = 1) -> str:
    """A tower of ten round fruits."""
    cols = ("#F08C2E", "#D9432F", "#F2C14A", "#8CB84A")
    pts = [(a * 38 - r * 19, -20 - (3 - r) * 34) for r in range(3, -1, -1) for a in range(r + 1)]
    return group(x, y, s, "".join(ell(a, b, 21, 20, cols[i % 4]) + stroke(f"M{a} {b - 16} l4 -7", LEAF_D, 4) for i, (a, b) in enumerate(pts)))


def mushrooms(x: float, y: float, s: float = 1) -> str:
    out = "".join(rect(a - 9, b, 18, -b, "#F3E3C4", 5) + path(f"M{a - 34} {b + 4} Q{a} {b - 54} {a + 34} {b + 4} Q{a} {b + 14} {a - 34} {b + 4}Z", c) + ell(a - 8, b - 12, 5, 4, "#fff", .7)
                  for a, b, c in ((-38, -38, "#B4653A"), (40, -44, "#8C4A34"), (0, -76, "#C97C42")))
    return group(x, y, s, out)


def drum(x: float, y: float, s: float = 1) -> str:
    """A bronze drum with a star on top."""
    out = path("M-70 -96 Q-84 -70 -52 -50 Q-54 -24 -70 0 Q0 18 70 0 Q54 -24 52 -50 Q84 -70 70 -96Z", "#A8763A") + stroke("M-52 -48 Q0 -34 52 -48 M-60 -20 Q0 -4 60 -20", "#7A5226", 4) + ell(0, -98, 74, 24, "#C99548")
    return group(x, y, s, out + ell(0, -98, 52, 16, "#A8763A") + path("M0 -112 L7 -102 L34 -98 L7 -94 L0 -84 L-7 -94 L-34 -98 L-7 -102Z", GOLD, flat=True))


# ---------------------------------------------------------------- places
def stilt_house(x: float, y: float, s: float = 1, lit: bool = False, w: float = 130) -> str:
    """A wooden house on stilts with a curved roof that sweeps up at both ends. w: half its width."""
    out = stroke(" ".join(f"M{a:g} -66 V0" for a in (-w + 14, -w / 3, w / 3, w - 14)), WOOD_D, 14) + rect(-w, -150, 2 * w, 88, WOOD)
    out += stroke(" ".join(f"M{a:g} -146 V-68" for a in range(int(-w) + 20, int(w), 22)), WOOD_D, 2.5, .6) + rect(-24, -132, 48, 68, "#FFD36B" if lit else "#4A2E20") + rect(-w - 14, -70, 2 * w + 28, 12, WOOD_D)
    out += stroke("M-14 -62 L-26 0 M18 -62 L10 0 M-16 -46 H15 M-20 -26 H13 M-23 -10 H11", WOOD_L, 6)
    out += path(f"M{-w - 26} -138 Q{-w} -200 {-w - 52} -262 Q0 -196 {w + 52} -262 Q{w} -200 {w + 26} -138 Q0 -156 {-w - 26} -138Z", "#C39A4E")
    out += stroke(f"M{-w - 46} -258 Q0 -194 {w + 46} -258", "#8A5F2B", 9) + stroke(" ".join(f"M{a * w:g} -212 L{a * w * 1.08:g} -152" for a in (-.8, -.5, -.2, .2, .5, .8)), "#98703A", 3)
    return group(x, y, s, out)


def karst(x: float, y: float, w: float, h: float, col: str) -> str:
    """A tall rounded limestone hill."""
    return group(x, y, 1, path(f"M{-w} 0 Q{-w * 1.1:g} {-h * .6:g} {-w * .5:g} {-h * .92:g} Q0 {-h * 1.1:g} {w * .5:g} {-h * .86:g} Q{w * 1.1:g} {-h * .6:g} {w} 0Z", col) + path(f"M{w * .1:g} {-h:g} Q{w * .7:g} {-h * .8:g} {w} 0 H{w * .3:g} Q{w * .5:g} {-h * .5:g} {w * .1:g} {-h:g}Z", "#1B3B4A22", flat=True))


def bamboo(x: float, y: float, h: float, col: str = "#6FA64C") -> str:
    out = stroke(f"M0 0 Q6 {-h / 2:g} 0 {-h}", col, 14) + stroke(" ".join(f"M-7 {-b} H9" for b in range(40, int(h), 48)), LEAF_D, 3)
    return group(x, y, 1, out + "".join(path(f"M0 {-b} Q{a * 40} {-b - 26} {a * 74} {-b + 8} Q{a * 34} {-b + 6} 0 {-b}Z", LEAF if a > 0 else LEAF_D) for a, b in ((1, h - 4), (-1, h - 20), (1, h * .72), (-1, h * .6))))


def banana(x: float, y: float, s: float = 1, flip: bool = False) -> str:
    """A clump of big arching leaves."""
    leaf = "M0 0 Q-34 -70 0 -190 Q34 -70 0 0Z"
    return group(x, y, s, "".join(group(0, 0, 1, path(leaf, c) + stroke("M0 -6 V-170", LEAF_L, 3), shadow=False, rot=r) for r, c in ((-62, LEAF_D), (58, LEAF_D), (-30, LEAF), (32, LEAF), (2, "#5FAA55"))), flip)


def valley(night: bool = False) -> list:
    """Karst hills behind stepped rice fields."""
    k, a, b, c = ("#2B4F62", "#27504F", "#2C5F50", "#3B7058") if night else ("#7DB0A4", "#6DA877", "#86BB5C", "#A9CB62")
    out = [karst(90, 400, 74, 210, k), karst(230, 400, 56, 140, k), karst(600, 400, 60, 170, k), karst(724, 400, 82, 240, k)]
    return out + [torn("M-20 366 Q200 326 420 356 Q620 330 820 362 V640 H-20Z", a), torn("M-20 420 Q240 394 440 416 Q640 436 820 406 V640 H-20Z", b), torn("M-20 486 Q220 462 420 482 Q640 500 820 472 V640 H-20Z", c)]


def stars() -> str:
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in STARS)


def moon(x: float, y: float, r: float = 42) -> str:
    return ell(x, y, r + 16, r + 16, "#FFF3C4", .2) + ell(x, y, r, r, "#FFF3C4")


def blossom(x: float, y: float, s: float = 1, flip: bool = False) -> str:
    """A branch of pink peach blossom reaching right."""
    pts = [(40, -26), (76, -20), (92, -58), (124, -40), (150, -72), (168, -34), (196, -58), (60, -56)]
    out = stroke("M0 0 Q60 -10 100 -36 T200 -60 M60 -14 L64 -56 M104 -38 L150 -72 M124 -46 L170 -34", WOOD_D, 7)
    return group(x, y, s, out + "".join("".join(ell(a + c, b + d, 7, 7, "#F28FAE") for c, d in ((0, -8), (8, -2), (5, 7), (-5, 7), (-8, -2))) + ell(a, b, 4, 4, GOLD) for a, b in pts), flip)


def word(x: float, y: float, text: str, size: int = 44, rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="#8E2820" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


def hall(wall: str = "#B9794A") -> list:
    """Inside a wooden hall: planks, posts, a mat floor."""
    return [rect(-10, -10, 820, 480, wall), stroke(" ".join(f"M{a} 0 V460" for a in range(40, 800, 62)), "#8F5833", 3), stroke("M70 0 V470 M730 0 V470", WOOD_D, 34), path("M-20 0 H820 V46 Q400 96 -20 46Z", "#7A4A2C"),
            path("M-20 452 H820 V640 H-20Z", "#DDB877"), stroke("M0 492 H800 M0 534 H800 M0 578 H800", "#C49A58", 3)]


def boat(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M-150 -46 Q-120 0 -70 4 H70 Q120 0 150 -46 Q0 -14 -150 -46Z", WOOD) + stroke("M-140 -40 Q0 -8 140 -40", WOOD_D, 6))


def water(y: float, col: str = "#4FA3B5") -> str:
    return torn(f"M-20 {y} Q200 {y - 14} 400 {y} T820 {y - 4} V640 H-20Z", col) + stroke(" ".join(f"M{a} {y + b} q18 -9 36 0 t36 0" for a, b in ((60, 40), (300, 60), (560, 36), (180, 100), (640, 90), (430, 120))), "#D5EEF0", 4, .7)


def table(x: float, y: float, w: float) -> str:
    return rect(x - w / 2 + 12, y, 14, 54, WOOD_D) + rect(x + w / 2 - 26, y, 14, 54, WOOD_D) + rect(x - w / 2, y - 6, w, 20, RED, 5, True)


# ---------------------------------------------------------------- pages
svg(1, "Bánh Chưng, Bánh Dày",
    "A smiling young man with a green headband holds up a square green cake in one hand and a round white cake in the other. Behind him are green rice fields and a wooden house on stilts.", DAY,
    [sun(400, 150, 118)] + valley() + [stilt_house(640, 440, .72), banana(10, 600, 1.3), banana(796, 610, 1.2),
     figure(400, 640, 2.0, LIEU, "happy", ((-88, -190), (88, -190))), cake(212, 214, 1.35, -5), moon_cake(588, 222, 1.4)])

TEAM = [CRAB, HILL, FISH, Look("#C9543F", "#93382A", GOLD), Look("#6C8C3C", "#4C6628", "#F0C9A0"), Look("#4A6FA5", "#304E7C", GOLD)]
back = "".join(figure(54 + i * 69, 494, .54, TEAM[i % 6], ("happy", "talk", "smile")[i % 3], DOWN if i % 2 else UP) for i in range(11))
fore = "".join(figure(54 + i * 69, 590, .54, LIEU if i == 8 else TEAM[(i + 3) % 6], "smile" if i == 8 else ("talk", "happy", "smile", "oh")[i % 4], DOWN) for i in range(11))
svg(2, "Twenty-two sons",
    "An old king with a white beard and a fan of feathers on his head stands beside a big wooden house on stilts. Below him his twenty-two sons stand in two long rows. One of them has a green headband.", DAY,
    [cloud(120, 80, .9), cloud(690, 90, .8)] + valley() + [stilt_house(330, 352, 1.02, w=200), figure(640, 368, .92, KING, "happy", ((-66, -150), (66, -150)), (-.3, .8)), back, fore])

svg(3, "The king's wish",
    "In a wooden hall, the old king in his feather headdress raises one hand to speak, with a bronze drum beside him. Three of his sons sit on the floor and look up at him.", DUSK,
    hall() + [drum(700, 540, 1.1), figure(520, 580, 1.75, KING, "talk", ((-74, -190), (44, -84)), (-.8, .4)),
     figure(80, 560, .98, CRAB, "oh", HOLD, (1, -.8), pose="sit"), figure(214, 586, 1.0, FISH, "smile", HOLD, (1, -.8), pose="sit"), figure(330, 548, .84, HILL, "happy", HOLD, (1, -.8), pose="sit")])

svg(4, "Off they raced",
    "One brother in teal climbs a steep green mountain, one in plum paddles a boat out to sea, and one in orange runs along the shore with his arms in the air.", MORN,
    [sun(420, 120, 46), cloud(560, 80, .8), karst(660, 372, 40, 90, "#8DB9B0"), karst(740, 376, 52, 130, "#7DB0A4"), water(362), karst(120, 640, 210, 560, "#4F8F6A"), torn("M-20 520 Q240 470 470 540 Q600 580 660 640 H-20Z", "#EAD29A"),
     tufts([(70, 330), (130, 420), (60, 480), (190, 460)], "#8CC79A"), figure(256, 330, .85, HILL, "happy", ((-58, -190), (40, -206)), (-.6, -.8), pose="run", rot=-20), figure(612, 452, .82, FISH, "talk", ((-10, -84), (46, -100)), (.8, 0), pose="sit", front=stroke("M52 -146 L-26 20", WOOD_D, 8)), boat(612, 470, .95),
     figure(330, 578, .98, CRAB, "happy", UP, (.8, 0), pose="run", rot=5)])

svg(5, "Only rice",
    "Lang Liêu, in a cream wrap and green headband, sits on the ground outside his small house on stilts. He looks sadly at one basket of white rice. A brown hen looks at it too.", DAY,
    [cloud(520, 90, .9)] + valley() + [stilt_house(200, 510, 1.2), bamboo(752, 520, 390), bamboo(700, 510, 300), figure(420, 584, 1.35, LIEU, "sad", HOLD, (.9, .8), pose="sit"), basket(588, 584, 1.0), hen(724, 584, 1.05, True)])

svg(6, "One very small fish",
    "Lang Liêu stands on the river bank with a bamboo rod and a tiny orange fish on the end of the line. On the river, his brother in plum sits in a boat with an enormous blue fish.", DAY,
    [cloud(330, 70, .8), karst(110, 330, 70, 180, "#7DB0A4"), karst(250, 330, 56, 120, "#8DB9B0"), torn("M-20 300 Q300 270 820 296 V640 H-20Z", "#86BB5C"), water(344), torn("M470 640 Q490 500 620 476 Q720 462 820 470 V640Z", "#A9CB62"),
     figure(130, 474, 1.0, FISH, "happy", ((-46, -100), (74, -96)), (.9, .2), pose="sit"), fish(286, 424, 1.08), ell(206, 420, 11, 11, SKIN), boat(240, 508, 1.42),
     stroke("M640 420 L470 190", WOOD, 8), stroke("M470 190 V400", "#fff", 2.5), group(470, 414, .24, fish(0, 0, 1, "#F08C2E"), shadow=False, rot=70), figure(692, 588, 1.3, LIEU, "oh", ((-40, -128), (40, -84)), (-1, .5)), tufts([(520, 590), (780, 600), (590, 540)], LEAF_D)])

svg(7, "Wide awake",
    "At night Lang Liêu lies on his mat under a blue blanket with his eyes wide open. The moon shines through the window, the basket of rice stands by his feet, and the hen is asleep on the floor.", NIGHT,
    [rect(-10, -10, 820, 620, "#4A4560"), stroke(" ".join(f"M{a} 0 V430" for a in range(30, 800, 62)), "#393550", 3), rect(430, 60, 210, 190, "#1B3058"), "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in ((460, 100), (600, 90), (470, 200), (612, 210))), moon(540, 150, 38),
     stroke("M430 60 H640 V250 H430Z", "#2E2438", 13), path("M-20 420 H820 V640 H-20Z", "#6B5A6B"), path("M440 250 H630 L520 600 H180Z", "#FFF3C41C", flat=True), rect(60, 498, 600, 40, "#B89A6A", 8, True), rect(76, 452, 170, 54, "#E8DCC4", 20),
     group(166, 416, 1.65, head(LIEU, "oh", (.5, -.6)), rot=-12), path("M196 510 Q220 430 330 424 Q480 396 640 470 L652 516 H196Z", "#3F6F9A", True), stroke("M236 494 Q300 456 380 452 M420 494 Q500 450 600 474", "#5F92BC", 5), ell(262, 446, 16, 14, SKIN), ell(312, 434, 16, 14, SKIN),
     basket(728, 540, .8), hen(480, 592, .95, pose="sleep")])

svg(8, "A kind spirit",
    "In a purple dream, a glowing spirit with white hair, a white beard and a golden robe holds out a bunch of ripe rice. Lang Liêu sits on a cloud and looks up in surprise.", DREAM,
    [stars(), ell(530, 280, 270, 270, "#FFE9A8", .16), ell(530, 280, 210, 210, "#FFE9A8", .22), torn("M-20 500 Q120 440 300 490 Q520 440 820 500 V640 H-20Z", "#B79AD6"),
     figure(540, 590, 1.85, SPIRIT, "happy", ((-86, -140), (46, -96)), (-.8, .4), front=stroke("M-86 -120 Q-88 -170 -112 -204 M-86 -120 Q-86 -176 -84 -216 M-86 -120 Q-80 -170 -58 -204", LEAF_L, 5)
            + "".join(ell(a, b, 5, 8, GOLD) for a, b in ((-114, -208), (-120, -194), (-104, -196), (-108, -182), (-84, -222), (-91, -208), (-77, -208), (-85, -194), (-56, -208), (-50, -194), (-66, -196), (-62, -182)))),
     cloud(590, 580, 2.3, "#D9C6EC", 1), figure(170, 560, 1.15, LIEU, "oh", ((-50, -150), (50, -150)), (.9, -.8), pose="sit"), cloud(170, 580, 1.9, "#EBDDF6", 1)])

grid = "".join(rect(-120 + a * 82, -120 + b * 82, 76, 76, ("#7FB651", "#A9CB62", "#5FA05A", "#C9D66E")[(a * 2 + b) % 4]) for a in range(3) for b in range(3))
svg(9, "Square and round",
    "Two huge shapes float in the dream: a green square full of rice fields and a round blue sky with a sun and clouds. Below them Lang Liêu and the glowing spirit look up.", DREAM,
    [stars(), group(210, 200, 1.15, rect(-128, -128, 256, 256, "#6E4E2E", 6) + grid + stroke("M-120 -41 H120 M-120 41 H120", "#7CC3CE", 5), rot=-3),
     group(590, 200, 1.15, ell(0, 0, 136, 136, "#fff") + ell(0, 0, 127, 127, "#6CBBDD") + sun(44, -44, 26) + cloud(-44, 10, .85) + cloud(48, 62, .6)),
     torn("M-20 520 Q180 480 400 516 Q620 480 820 520 V640 H-20Z", "#B79AD6"), figure(320, 592, .98, LIEU, "happy", ((-56, -196), (44, -84)), (-.8, -.9)), figure(480, 592, 1.02, SPIRIT, "happy", ((-44, -84), (58, -196)), (.8, -.9))])

svg(10, "Swish, swish",
    "Early in the morning Lang Liêu sits by a stream and washes white rice in a flat basket. Water drips from the basket.", MORN,
    [sun(120, 110, 50), karst(620, 330, 74, 190, "#C5C79A"), karst(740, 330, 70, 130, "#B5C08E"), torn("M-20 316 Q300 280 820 310 V640 H-20Z", "#9CC766"), banana(730, 420, 1.0), figure(400, 520, 1.85, LIEU, "happy", ((-74, -86), (74, -86)), (0, .9), pose="sit"),
     water(500, "#63B4C4"), group(400, 500, 1.85, path("M-70 -26 Q0 -62 70 -26Z", RICE) + stroke("M-30 -36 l8 -3 M-6 -40 l8 3 M20 -38 l8 -2 M36 -32 l7 3 M-46 -31 l7 1", "#D9CFB2", 3) + path("M-78 -28 H78 Q56 10 0 12 Q-56 10 -78 -28Z", WOOD_L) + stroke("M-66 -14 H66 M-46 0 H46", WOOD, 3) + stroke("M-78 -28 H78", WOOD, 7) + ell(-74, -30, 10, 10, SKIN) + ell(74, -30, 10, 10, SKIN)),
     stroke("M330 540 v18 M380 548 v22 M430 546 v16 M474 538 v20", "#fff", 5, .9)])

leaves = "".join(group(400, 300, 1, path("M-250 0 Q-150 -76 0 -76 Q150 -76 250 0 Q150 76 0 76 Q-150 76 -250 0Z", c) + stroke("M-236 0 H236", LEAF_L, 4), rot=r) for r, c in ((90, LEAF_D), (0, LEAF)))
svg(11, "Hide good things inside",
    "Seen from above: big green leaves crossed on a wooden board, with a white square of rice on them, then yellow beans, then pink pork in the middle. Two hands pat the sides. Bowls of rice, beans and pork stand in the corners.", DAY,
    [rect(-10, -10, 820, 620, "#C08A55"), stroke("M0 120 H800 M0 250 H800 M0 380 H800 M0 510 H800", "#9A6A3C", 4), leaves, rect(306, 206, 188, 188, RICE, 14, True), stroke("M320 226 l8 4 M470 224 l6 -4 M322 372 l8 -4 M466 376 l8 3 M400 218 l8 2 M394 384 l8 -2 M318 300 l5 6 M478 300 l5 -6", "#D9CFB2", 4),
     rect(338, 238, 124, 124, BEAN, 22), rect(368, 276, 64, 48, PORK, 12), stroke("M374 292 H426 M374 308 H426", "#FBE3D6", 6), bowl(122, 116, 1.35, RICE), bowl(678, 116, 1.35, BEAN), bowl(686, 486, 1.25, PORK),
     group(0, 0, 1, stroke("M130 640 Q180 470 278 372", SKIN_D, 50) + stroke("M130 640 Q180 470 278 372", SKIN, 44) + ell(286, 354, 30, 34, SKIN) + stroke("M288 338 L312 316 M298 350 L324 336 M302 364 L328 356", SKIN, 15)),
     group(0, 0, 1, stroke("M560 640 Q560 480 520 384", SKIN_D, 50) + stroke("M560 640 Q560 480 520 384", SKIN, 44) + ell(514, 360, 30, 34, SKIN) + stroke("M512 342 L488 320 M502 354 L476 340 M498 366 L472 360", SKIN, 15))])

svg(12, "Not very square",
    "Lang Liêu throws up his hands. In front of him a lumpy leaf parcel has burst open and rice is spilling out, and the brown hen is pecking it up.", DAY,
    [cloud(120, 80, .8)] + valley() + [bamboo(60, 500, 340), stilt_house(650, 480, .95), figure(270, 578, 1.5, LIEU, "oh", ((-70, -178), (70, -178)), (.8, .8), pose="sit"),
     group(500, 580, 1.3, path("M-80 -6 Q-92 -56 -50 -72 Q-10 -96 30 -74 Q76 -70 74 -20 Q60 4 0 2 Q-60 6 -80 -6Z", LEAF) + path("M-10 -84 Q12 -98 28 -84 Q50 -86 52 -66 Q72 -60 66 -42 Q86 -36 84 -20 Q104 -16 104 0 H-2 Q-8 -14 6 -22 Q-6 -34 8 -44 Q-6 -56 -10 -84Z", RICE) + stroke("M-60 -4 Q-40 -50 -56 -72 M-74 -34 Q-30 -30 14 -40", "#EBD9A0", 5) + stroke("M50 -16 l7 3 M30 -56 l7 -3 M66 -4 l7 -2 M40 -36 l6 4", "#D9CFB2", 3)),
     "".join(ell(a, b, 6, 3.6, RICE) for a, b in ((646, 588), (664, 578), (680, 592), (630, 594), (700, 584))), hen(722, 588, 1.2, True, "peck")])

svg(13, "Pull it tight",
    "Close up, Lang Liêu smiles as he pulls the bamboo string tight around a big square green parcel. Three finished square parcels are stacked beside him.", DUSK,
    hall("#C98D58") + [figure(370, 594, 2.1, LIEU, "happy", ((-104, -125), (104, -125)), (0, .9), pose="sit"), cake(370, 482, 2.05),
     stroke("M268 446 Q200 420 152 424 M472 446 Q540 420 588 424", "#EBD9A0", 8), ell(152, 424, 22, 21, SKIN), ell(588, 424, 22, 21, SKIN), cake(706, 540, .92), cake(706, 446, .92), cake(706, 352, .92)])

svg(14, "All night long",
    "Under a starry sky, a big clay pot of green cakes steams over a fire. Lang Liêu sits beside it, tired, with one hand by his chin, and the hen sleeps next to him.", NIGHT,
    [stars(), moon(110, 130, 40)] + valley(True) + [stilt_house(660, 440, .8, True), torn("M-20 530 Q300 500 820 530 V640 H-20Z", "#4A5A48"), pot(330, 584, 1.35), figure(590, 584, 1.2, LIEU, "smile", ((-32, -154), (36, -78)), (-.9, .2), pose="sit", tilt=-8), hen(728, 586, 1.0, True, "sleep")])

svg(15, "Thump, thump, thump",
    "Lang Liêu lifts a long wooden pestle over a stone mortar full of sticky white rice. A strand of rice stretches up after the pestle. Three round white cakes sit on a mat beside him.", MORN,
    [sun(690, 110, 52)] + valley() + [banana(20, 520, 1.1), figure(270, 588, 1.6, LIEU, "talk", ((104, -178), (106, -222)), (.8, .6)), stroke("M440 396 Q434 420 442 462", RICE, 22), stroke("M440 160 V390", WOOD, 22), stroke("M440 346 V392", WOOD_D, 36),
     ell(438, 303, 17, 17, SKIN), ell(440, 233, 17, 17, SKIN), group(440, 588, 1.05, path("M-46 -108 Q0 -146 46 -108Z", RICE) + path("M-66 -108 H66 Q62 -50 34 -34 L48 0 H-48 L-34 -34 Q-62 -50 -66 -108Z", "#8C8F98") + stroke("M-66 -108 H66", "#A9ACB5", 12)),
     rect(540, 560, 250, 22, WOOD_L, 8, True), moon_cake(584, 523, .7), moon_cake(748, 523, .7), moon_cake(666, 520, .76), word(626, 330, "THUMP!", 60, -6)])

svg(16, "The great feast",
    "Four brothers stand behind red tables loaded with a crab, a fish, a tower of fruit and a pile of mushrooms. At the last, smallest table Lang Liêu stands with one square green cake and one round white cake.", DAY,
    [cloud(90, 60, .7)] + valley() + [stilt_house(400, 380, 1.1, w=230), figure(86, 560, 1.0, CRAB, "happy", ((-52, -150), (52, -150)), (.6, 0)), figure(246, 560, 1.0, FISH, "talk", ((-44, -112), (44, -112)), (1, 0)), figure(406, 560, 1.0, TEAM[3], "happy", ((-56, -140), (56, -140)), (.6, 0)),
     figure(562, 560, 1.0, HILL, "talk", ((-44, -112), (44, -112)), (1, .4)), figure(716, 560, 1.0, LIEU, "smile", ((-44, -100), (44, -100)), (-.8, .2)), table(86, 530, 148), table(246, 530, 148), table(406, 530, 148), table(562, 530, 140), table(716, 530, 126),
     crab(86, 530, .68), fish(246, 500, .68), fruit(406, 530, .62), mushrooms(562, 530, .82), cake(686, 498, .54), moon_cake(745, 498, .5)])

svg(17, "The king takes a bite",
    "The king shuts his eyes and smiles as he chews, holding a small piece of cake in his hand. The opened square cake lies on its leaf with one piece missing. Lang Liêu watches him with wide eyes.", DUSK,
    hall() + [figure(530, 640, 2.0, KING, "taste", ((-46, -140), (60, -84)), (-.3, .1)), figure(190, 650, 1.45, LIEU, "oh", ((-24, -124), (24, -124)), (1, -.4)), path("M-20 540 H820 V640 H-20Z", RED, True), stroke("M0 560 H800", GOLD, 5), cut_cake(330, 530, .74),
     group(426, 352, 1.0, path("M-26 16 L28 16 L0 -24Z", "#B9CF7C") + path("M-14 12 L16 12 L0 -10Z", BEAN, flat=True)), ell(434, 372, 18, 14, SKIN), moon_cake(690, 528, .8)])

svg(18, "Why did you make these?",
    "The king and Lang Liêu sit facing each other on a mat, with the square green cake and the round white cake between them. Lang Liêu draws a big shape in the air with his hands, and the king leans in to listen.", DUSK,
    [sun(400, 170, 84), karst(90, 420, 80, 210, "#C9824E"), karst(700, 420, 84, 230, "#C9824E"), torn("M-20 400 Q300 360 820 396 V640 H-20Z", "#B7A64E"), torn("M-20 470 Q300 446 820 466 V640 H-20Z", "#93A04A"), path("M60 520 H740 L800 612 H0Z", "#E6C98C", True), stroke("M50 548 H750 M28 576 H772", "#C49A58", 3),
     figure(180, 580, 1.5, LIEU, "talk", ((-66, -176), (66, -176)), (1, 0), pose="sit"), figure(618, 580, 1.6, KING, "smile", ((-34, -84), (34, -84)), (-1, .2), pose="sit", tilt=-7), cake(356, 520, .84), moon_cake(450, 526, .72)])

svg(19, "A new king, and seconds",
    "Lang Liêu now wears the fan of feathers, and the old king stands beside him, bareheaded, with his hands together. In front, three brothers hold up empty leaf plates and grin. The hen stands at the side.", DAY,
    [cloud(400, 60, .9)] + valley() + [blossom(-6, 150, .95), blossom(806, 150, 1.2, True), rect(170, 410, 460, 40, WOOD, 6, True), rect(130, 446, 540, 44, WOOD_D, 6, True), figure(310, 414, 1.25, LIEU._replace(hat="crown"), "happy", UP, (0, .6)), figure(490, 414, 1.25, KING._replace(hat=""), "happy", ((-12, -122), (10, -122)), (-.8, 0)),
     *[figure(x, 592, .9, w, m, ((-56, -168), (56, -168)), (d, -.7), front=group(-56, -178, .5, ell(0, 0, 58, 24, LEAF), shadow=False)) for x, w, m, d in ((180, CRAB, "happy", .6), (400, FISH, "talk", 0), (612, HILL, "happy", -.6))], hen(732, 590, 1.0, True)])

svg(20, "Everybody helps",
    "Today, in a bright room with pink blossom, a grandma, a dad and a small boy sit on a mat making cakes. Grandma ties a square parcel, Dad holds a green leaf, and the boy pats a heap of rice on a leaf. Four finished cakes are stacked at the side.", DAY,
    [rect(-10, -10, 820, 440, "#F6DFA8"), rect(290, 60, 220, 190, "#A5DAE0"), cloud(380, 140, .7), stroke("M290 60 H510 V250 H290Z M400 60 V250", "#FFFDF4", 11), path("M-20 420 H820 V640 H-20Z", "#C66A4A"), stroke("M0 470 H800 M100 420 L40 600 M300 420 L280 600 M500 420 L520 600 M700 420 L760 600", "#A9523A", 3),
     blossom(-6, 240, 1.1), path("M70 500 H730 L790 606 H10Z", "#E9D49A", True), figure(170, 560, 1.4, GRAN, "happy", ((-34, -76), (34, -76)), (.4, .8), pose="sit"), cake(170, 536, .8), stroke("M122 516 L142 520 M218 516 L198 520", "#EBD9A0", 5), ell(122, 516, 14, 14, SKIN), ell(218, 516, 14, 14, SKIN),
     figure(596, 560, 1.45, DAD, "talk", ((-50, -96), (40, -86)), (-.9, .5), pose="sit", front=group(-4, -90, .42, path("M-150 0 Q-80 -60 0 -56 Q90 -56 160 0 Q90 56 0 56 Q-80 56 -150 0Z", LEAF) + stroke("M-140 0 H150", LEAF_L, 6), shadow=False)),
     figure(392, 588, 1.05, BOY, "happy", ((-24, -78), (24, -78)), (0, .9), pose="sit"), group(392, 586, .8, ell(0, 0, 96, 22, LEAF) + path("M-44 -2 Q-40 -44 0 -46 Q40 -44 44 -2 Q0 12 -44 -2Z", RICE)), ell(366, 548, 11, 11, SKIN), ell(418, 548, 11, 11, SKIN), *[cake(752, y, .6) for y in (558, 496, 434, 372)]])

svg(21, "Beside the pot",
    "Late at night, Grandma sits by the steaming pot with one arm around the small boy, who leans on her with his eyes shut under a red blanket. The round moon shines above them.", NIGHT,
    [stars(), moon(560, 130, 62), torn("M-20 400 Q300 350 820 392 V640 H-20Z", "#27504F"), banana(780, 500, 1.2), torn("M-20 510 Q300 480 820 506 V640 H-20Z", "#3E5348"), pot(180, 584, 1.15), figure(560, 586, 1.65, GRAN, "smile", ((-84, -80), (40, -80)), (-.7, .7), pose="sit", tilt=-6),
     figure(424, 590, 1.15, BOY, "asleep", HOLD, (.2, .3), pose="sit", tilt=20), path("M344 592 Q340 500 392 478 Q430 470 470 482 Q512 520 508 592 Q430 606 344 592Z", RED, True), stroke("M372 578 Q372 520 402 496 M430 584 Q436 530 438 490", "#D8604C", 5), ell(494, 508, 16, 15, SKIN)])
