#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "The Golden Goose".

Usage: python3 goldengoose_gen.py <output-dir>

The cast is fixed: Till = holly-green tunic, red scarf; eldest brother = plum; second brother = slate blue;
the little old man = grey coat, tall grey hat with a holly sprig. The chain, in order: eldest sister = rose, bun;
second sister = teal, braids; youngest sister = lilac, bob; parson = black gown, white bands; bell-ringer = navy,
brass bell; first worker = orange shirt; second worker = pale green shirt (both in straw hats).
"""
import random
import sys
from functools import partial
from typing import NamedTuple

from paper import CHEEK, INK, LIP, cloud, craft, ell, group, path, rect, stroke, sun, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "goldengoose")
GOLD, GOLD_D, GOLD_L, BEAK = "#F7C531", "#D08E1C", "#FFE993", "#E8702A"
HOLLY, HOLLY_D, RUSSET, AMBER, RED, RED_D = "#2F7352", "#1F5440", "#B9512B", "#DD9134", "#CE3B32", "#9A2825"
WOOD, WOOD_D, CREAM, STONE, STONE_D = "#A06C43", "#64412A", "#FFF3DC", "#E3C9B6", "#BD9C8B"
DAY = [(0, "#79BFC9"), (1, "#FBF0D2")]
MIST = [(0, "#A9CFC0"), (1, "#F8EFCB")]
SUNSET = [(0, "#C8506A"), (.55, "#F29A58"), (1, "#FFE09A")]
NIGHT = [(0, "#1B2750"), (1, "#5C5A92")]
Pt = tuple[float, float]
Hands = tuple[Pt, Pt]
DOWN: Hands = ((-42, -82), (42, -82))


class Who(NamedTuple):
    """What somebody looks like on every page. legs: trouser colour, or "" for a skirt or gown."""
    coat: str
    dark: str
    hair: str
    style: str
    skin: str = "#F0C19C"
    legs: str = ""
    hat: str = ""
    extra: str = ""


TILL = Who("#3C8A5F", HOLLY_D, "#B5602C", "mop", legs="#7A5A44", extra="scarf")
ELDEST = Who("#7D4A7C", "#5A3159", "#4A2F24", "short", legs="#4B3F50")
SECOND = Who("#54789E", "#3A5777", "#6B4227", "short", legs="#4A4440")
MOTHER = Who("#B4593C", "#8A3F2B", "#8A5533", "bun", extra="apron")
OLD = Who("#8E949B", "#656C75", "#D9DCDF", "short", "#EDBB98", legs="#565A66", hat="tall", extra="beard")
ROSE = Who("#DE5D74", "#B23E57", "#5A3424", "bun", extra="apron")
TEAL = Who("#2C9A9C", "#1D7074", "#D79A3E", "braids", extra="apron")
LILAC = Who("#A98AD0", "#7F61AA", "#2F2530", "bob", "#D9A27A", extra="apron")
PARSON = Who("#3B3A45", "#26252E", "#C9C4BE", "short", hat="flat", extra="bands")
RINGER = Who("#34518F", "#233A6B", "#7A4A2C", "short", "#C98F66", legs="#6A6470", extra="buttons")
WORKER1 = Who("#E5873A", "#B9641F", "#3B2A22", "short", "#B87B55", legs="#5E4B3E", hat="straw")
WORKER2 = Who("#A9C47C", "#7F9C54", "#C77B3B", "short", legs="#5A5C70", hat="straw")
KING = Who("#A52F3F", "#7A1F2E", "#F4EFE8", "short", hat="crown", extra="ermine")
PRINCESS = Who("#F3B6A6", "#D98C7E", "#33222A", "long", "#C98F66", hat="tiara", extra="sash")
CHAIN = [ROSE, TEAL, LILAC, PARSON, RINGER, WORKER1, WORKER2]


# ---------------------------------------------------------------- people
def face(mood: str, look: float, brow: str) -> str:
    """Features on a head of radius 36, slid sideways by look (-1 left .. 1 right)."""
    out = ell(-22, 11, 8, 6, CHEEK, .45) + ell(22, 11, 8, 6, CHEEK, .45)
    if mood in ("happy", "laugh"):
        out += stroke("M-20 -2 q7 -9 14 0 M6 -2 q7 -9 14 0", INK, 3.4)
    elif mood == "asleep":
        out += stroke("M-20 -3 q7 7 14 0 M6 -3 q7 7 14 0", INK, 3.2)
    else:
        r = 6.4 if mood == "oh" else 5
        out += "".join(ell(a, -3, r, r, INK) + ell(a + 1.8, -5, 1.9, 1.9, "#fff") for a in (-13, 13))
        if mood == "flat":
            out += stroke("M-20 -9 H-6 M6 -9 H20", brow, 3.2)
    brows = {"grump": "M-21 -17 L-7 -11 M21 -17 L7 -11", "sad": "M-21 -11 L-8 -17 M21 -11 L8 -17", "oh": "M-20 -18 q7 -5 13 0 M7 -18 q7 -5 13 0", "flat": ""}
    out += stroke(brows.get(mood, "M-20 -14 q7 -5 13 0 M7 -14 q7 -5 13 0"), brow, 3)
    out += ell(0, 7, 4.4, 3.6, "#A5512F", .45)
    if mood == "laugh":
        out += path("M-16 13 Q0 16 16 13 Q14 34 0 34 Q-14 34 -16 13Z", LIP) + ell(0, 28, 8, 4, "#EE8D8D")
    elif mood == "happy":
        out += path("M-11 14 Q0 17 11 14 Q9 26 0 26 Q-9 26 -11 14Z", LIP)
    elif mood == "oh":
        out += ell(0, 21, 6, 7.5, LIP)
    elif mood in ("grump", "sad"):
        out += stroke("M-8 22 q8 -7 16 0", LIP, 3.2)
    elif mood == "flat":
        out += stroke("M-8 20 H8", LIP, 3.2)
    else:
        out += stroke("M-9 16 q9 8 18 0", LIP, 3.2)
    return f'<g transform="translate({look * 8:g} 0)">{out}</g>'


def crown(x: float, y: float, s: float) -> str:
    return group(x, y, s, path("M-26 0 L-32 -30 L-14 -14 L0 -38 L14 -14 L32 -30 L26 0Z", GOLD) + ell(0, -9, 4.5, 5, RED) + ell(-15, -8, 3.4, 4, "#2C9A9C") + ell(15, -8, 3.4, 4, "#2C9A9C"), shadow=False)


def hat_on(kind: str) -> str:
    if kind == "tall":
        return path("M-30 -24 Q-14 -84 22 -96 Q14 -60 30 -24Z", "#737A84") + path("M22 -96 Q14 -60 30 -24 H8 Q2 -64 22 -96Z", "#5B626C") + stroke("M-44 -22 Q0 -34 44 -22", "#5B626C", 11) + holly(-12, -36, .5)
    if kind == "flat":
        return path("M-24 -26 Q-24 -54 0 -54 Q24 -54 24 -26Z", "#26252E") + stroke("M-50 -23 Q0 -36 50 -23", "#26252E", 10)
    if kind == "straw":
        return path("M-26 -22 Q-26 -56 0 -56 Q26 -56 26 -22Z", "#E9C878") + stroke("M-26 -29 Q0 -38 26 -29", RUSSET, 6) + stroke("M-48 -20 Q0 -34 48 -20", "#D9B25C", 9)
    if kind == "crown":
        return crown(0, -26, 1)
    return crown(0, -32, .55) if kind == "tiara" else ""


def head(who: Who, mood: str = "smile", look: float = 0) -> str:
    """A head centred on (0, 0), radius 36."""
    h = who.hair
    out = {"bun": ell(-look * 8, -42, 17, 15, h), "braids": stroke("M-32 8 Q-42 30 -36 54 M32 8 Q42 30 36 54", h, 14) + stroke("M-39 44 h8 M31 44 h8", RED, 5),
           "bob": path("M-40 -4 Q-42 -42 0 -42 Q42 -42 40 -4 L42 28 Q0 38 -42 28Z", h), "long": path("M-40 -4 Q-42 -42 0 -42 Q42 -42 40 -4 L50 62 Q0 74 -50 62Z", h)}.get(who.style, "")
    out += ell(-35, 3, 7, 9, who.skin) + ell(35, 3, 7, 9, who.skin) + ell(0, 0, 36, 36, who.skin)
    if who.style == "mop":
        out += path("M-37 0 Q-46 -40 -16 -44 Q-10 -54 4 -46 Q42 -46 38 0 Q32 -14 24 -20 L16 -12 L6 -22 L-6 -12 L-14 -22 L-26 -12Z", h)
    else:
        out += path(f"M-37 0 Q-42 -42 0 -42 Q42 -42 37 0 Q30 -22 {look * 14 + 4:g} -25 Q-26 -24 -37 0Z", h)
    if who.extra == "beard":
        out += path("M-31 10 Q-36 60 0 92 Q36 60 31 10 Q18 26 0 22 Q-18 26 -31 10Z", "#ECEDEE")
    elif who is KING:
        out += path("M-32 8 Q-32 54 0 58 Q32 54 32 8 Q18 24 0 20 Q-18 24 -32 8Z", who.hair)
    if who in (OLD, KING):  # a moustache above the mouth
        out += f'<g transform="translate({look * 8:g} 0)">' + stroke("M-14 13 q7 -5 14 0 q7 -5 14 0", "#C3C6CB", 5) + "</g>"
    return out + face(mood, look, "#7D7F86" if who in (OLD, KING, PARSON) else h) + hat_on(who.hat)


def shoe(x: float, y: float, rot: float = 0, d: int = 1) -> str:
    return f'<g transform="translate({x:g} {y:g}) rotate({rot:g})">{ell(6 * d, 0, 15, 8, "#4A3428")}</g>'


def lower(who: Who, pose: str, step: int) -> str:
    """Legs, or a skirt with feet. pose: stand, run (to the right), sit."""
    skin_legs = who.legs or "#EBD9C2"
    if pose == "run":
        legs, feet = [("M-8 -70 L-20 -38 L-52 -34 M8 -70 L36 -48 L30 -14", shoe(-57, -34, 70) + shoe(31, -8)),
                      ("M-8 -70 L-22 -38 L-46 -14 M8 -70 L40 -60 L52 -28", shoe(-49, -9, 40) + shoe(55, -23, -28))][step % 2]
        out = stroke(legs, skin_legs, 20 if who.legs else 14) + feet
        return out if who.legs else out + path("M-20 -108 Q-44 -66 -66 -34 Q-16 -14 42 -30 Q36 -74 26 -108Z", who.coat) + path("M-20 -108 Q-44 -66 -66 -34 Q-48 -26 -28 -24 Q-10 -70 -4 -108Z", who.dark)
    if pose == "sit":
        out = stroke("M-21 -46 V-12 M21 -46 V-12", skin_legs, 21) + shoe(-24, -5, 0, -1) + shoe(24, -5)
        if who.legs:
            return out
        return out + path("M-24 -76 Q-62 -70 -58 -22 Q0 -8 58 -22 Q62 -70 24 -76Z", who.coat) + path("M-24 -76 Q-62 -70 -58 -22 Q-44 -17 -30 -16 Q-34 -60 -8 -76Z", who.dark)
    out = stroke("M-13 -72 V-14 M13 -72 V-14", skin_legs, 21) + shoe(-15, -5, 0, -1) + shoe(15, -5)
    return out if who.legs else out + path("M-24 -108 Q-42 -60 -52 -12 Q0 0 52 -12 Q42 -60 24 -108Z", who.coat) + path("M-24 -108 Q-42 -60 -52 -12 Q-36 -6 -22 -5 Q-16 -60 -8 -108Z", who.dark)


def outfit(who: Who, run: bool) -> str:
    """The printed bits on the front of the clothes, about the body's own middle."""
    e = who.extra
    if e == "apron":
        return path("M-14 -104 H16 Q26 -70 30 -38 Q0 -28 -28 -36 Q-24 -70 -14 -104Z" if run else "M-16 -104 H16 L30 -22 Q0 -12 -30 -22Z", CREAM) + stroke("M-23 -106 H24", CREAM, 6)
    if e == "bands":
        return path("M-13 -146 H13 L16 -112 H2 L0 -128 L-2 -112 H-16Z", "#fff")
    if e == "buttons":
        return "".join(ell(0, y, 4, 4, GOLD) for y in (-124, -106, -88)) + stroke("M-34 -72 H34", "#233A6B", 7)
    if e == "ermine":
        return path("M-10 -146 H10 L14 -10 Q0 -6 -14 -10Z", "#fff") + "".join(ell(0, y, 3, 5, INK) for y in (-116, -92, -68, -44)) + stroke("M-46 -14 Q0 0 46 -14", "#fff", 11)
    if e == "sash":
        return stroke("M-24 -104 Q0 -98 24 -104", "#2C9A9C", 9) + stroke("M-48 -20 Q0 -8 48 -20", CREAM, 5)
    return stroke("M-33 -86 Q0 -78 33 -86", who.dark if who is not OLD else "#4D535C", 7)


def folk(who: Who, x: float, y: float, s: float, mood: str = "smile", hands: Hands = DOWN, look: float = 0, *, pose: str = "stand", step: int = 0, lean: float = 0,
         front: str = "", held: str = "") -> str:
    """Somebody about 225 units tall, standing on (x, y). hands: left and right, in the body's own units
    (sitting lowers the whole body by 30).
    front: drawn over the body but under the arms; held: drawn under the hands only."""
    out = ""
    hip = -64 if who.legs else -100
    top = path(f"M-27 -146 Q-36 -110 {-36 if who.legs else -25} {hip} Q0 {hip + 8} {36 if who.legs else 25} {hip} Q36 -110 27 -146 Q0 -154 -27 -146Z", who.coat)
    top += path(f"M-27 -146 Q-36 -110 {-36 if who.legs else -25} {hip} Q-20 {hip + 5} -10 {hip + 6} Q-14 -110 -10 -149Z", who.dark, flat=True)
    out += top + outfit(who, pose == "run") + front
    if pose == "sit" and who.legs:  # knees, towards us
        out += ell(-21, -76, 16, 14, who.legs) + ell(21, -76, 16, 14, who.legs)
    for sgn, (hx, hy) in zip((-1, 1), hands):
        sx = sgn * 24 + lean * .4
        d = f"M{sx:g} -134 Q{(sx + hx) / 2 + sgn * 6:g} {(-134 + hy) / 2 + 12:g} {hx:g} {hy:g}"
        out += stroke(d, who.dark, 20) + stroke(d, who.coat, 15)
    neck = path("M-24 -152 Q0 -136 24 -152 L26 -138 Q0 -122 -26 -138Z M-22 -142 L-38 -106 L-20 -104 L-10 -136Z", RED, flat=True) if who.extra == "scarf" else ""
    out += held + "".join(ell(hx, hy, 10, 10, who.skin) for hx, hy in hands)
    out += neck + f'<g transform="translate({lean:g} -180)">{head(who, mood, look)}</g>'
    return group(x, y, s, lower(who, pose, step) + (f'<g transform="translate(0 30)">{out}</g>' if pose == "sit" else out))


# ---------------------------------------------------------------- the goose, and the parade
def goose(x: float, y: float, s: float, flip: bool = False, mood: str = "smile", feet: bool = True, asleep: bool = False) -> str:
    """The golden goose facing right; (x, y) is the ground under her, 155 units tall."""
    out = stroke("M-8 -26 V-4 M14 -26 V-4 M-10 -3 h16 M12 -3 h16", BEAK, 7) if feet else ""
    if not asleep:
        out += stroke("M32 -58 Q60 -86 48 -128", GOLD, 21)
    out += path("M-78 -84 Q-54 -72 -36 -76 Q10 -92 44 -72 Q66 -50 42 -28 Q10 -10 -28 -22 Q-60 -38 -78 -84Z", GOLD)
    out += path("M-78 -84 Q-62 -44 -28 -22 Q-40 -44 -36 -76 Q-54 -72 -78 -84Z", GOLD_D)
    if asleep:
        out += ell(16, -78, 23, 19, GOLD) + stroke("M12 -80 q6 6 12 0", INK, 3) + ell(27, -71, 5, 3.6, CHEEK, .5)
    else:
        bill = "M70 -142 L98 -132 L70 -123Z" if mood != "honk" else "M68 -146 L98 -148 L76 -134 L96 -122 L68 -124Z"
        out += ell(52, -134, 22, 20, GOLD) + path(bill, BEAK) + ell(50, -126, 6, 4, CHEEK, .5)
        out += stroke("M52 -138 q6 -8 12 0", INK, 3.2) if mood == "happy" else ell(59, -139, 4.6, 5, INK) + ell(60.6, -141, 1.6, 1.6, "#fff")
    out += path("M34 -62 Q6 -80 -26 -66 Q-46 -58 -60 -62 Q-46 -26 -10 -30 Q26 -34 34 -62Z", GOLD_L) + stroke("M-42 -52 Q-32 -40 -16 -38 M-26 -56 Q-14 -44 2 -42 M-8 -60 Q4 -50 18 -50", GOLD_D, 3.4)
    return group(x, y, s, out, flip)


def spark(pts: list, col: str = "#FFF6C9") -> str:
    """Four-pointed gleams at (x, y, r)."""
    return "".join(path(f"M{x} {y - r} Q{x} {y} {x + r} {y} Q{x} {y} {x} {y + r} Q{x} {y} {x - r} {y} Q{x} {y} {x} {y - r}Z", col, flat=True) for x, y, r in pts)


def glow(x: float, y: float, r: float) -> str:
    return "".join(ell(x, y, r * k, r * k, "#FFF0A8", .16) for k in (1, .8, .6))


def bell(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, stroke("M0 0 V-16", WOOD_D, 8) + ell(0, 36, 6, 6, GOLD_D) + path("M-9 0 H9 Q12 22 23 32 H-23 Q-12 22 -9 0Z", "#E0B040"), shadow=False)


def carrier(x: float, y: float, s: float, mood: str, look: float = 0, pose: str = "run", step: int = 0, goose_mood: str = "smile") -> str:
    """Till hugging the goose; her tail and wing stick out behind him."""
    bird = goose(28, -34, .85, False, goose_mood, feet=False)
    return folk(TILL, x, y, s, mood, ((-8, -66), (58, -66)), look, pose=pose, step=step, lean=6 if pose == "run" else 0, front=bird)


def parade(spots: list, till: str = "happy", till_look: float = 1, goose_mood: str = "smile") -> str:
    """Till, then everybody stuck behind him, running to the right. spots: (x, y, scale, mood) with Till first."""
    x0, y0, s0, _ = spots[0]
    out = [carrier(x0, y0, s0, till, till_look, goose_mood=goose_mood)]
    for i, (x, y, s, mood) in enumerate(spots[1:]):
        px, py, ps, _ = spots[i]
        grab = [(px - 36 * ps, py - 92 * ps), (px - 22 * ps, py - 112 * ps), (px - 22 * ps, py - 112 * ps), (px - 50 * ps, py - 96 * ps)][min(i, 3)] if i < 4 else (px - 26 * ps, py - 116 * ps)
        back, held = [((-40, -92), ""), ((-40, -92), ""), ((-50, -96), ""), ((-42, -204), ""), ((-46, -84), bell(-46, -76, 1)), ((-40, -92), ""), ((-56, -160), "")][i]
        out.append(folk(CHAIN[i], x, y, s, mood, (back, ((grab[0] - x) / s, (grab[1] - y) / s)), .8, pose="run", step=i + 1, lean=6, held=held))
    return "".join(out)


def mirror(inner: str) -> str:
    return f'<g transform="translate(800 0) scale(-1 1)">{inner}</g>'


# ---------------------------------------------------------------- props
def holly(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    leaf = "M0 0 Q8 -14 14 -8 Q22 -22 30 -12 Q40 -18 50 -4 Q42 8 32 4 Q24 16 16 6 Q8 12 0 0Z"
    out = "".join(f'<g transform="rotate({a})">{path(leaf, c, flat=True)}{stroke("M4 -1 L42 -3", "#8FBF92", 2)}</g>' for a, c in ((-30, HOLLY), (200, HOLLY_D), (90, HOLLY)))
    return group(x, y, s, out + ell(-4, -4, 7, 7, RED) + ell(8, -3, 7, 7, RED) + ell(1, 7, 7, 7, RED), rot=rot, shadow=False)


def holly_bush(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, ell(-44, -34, 46, 40, HOLLY_D) + ell(44, -36, 48, 42, HOLLY_D) + ell(0, -60, 54, 54, HOLLY) + "".join(holly(a, b, .8, r) for a, b, r in ((-52, -40, 0), (-4, -78, 40), (48, -44, 90), (0, -26, 150))))


def axe(x: float, y: float, rot: float = 0, s: float = 1) -> str:
    return group(x, y, s, stroke("M0 50 V-60", WOOD, 10) + path("M-6 -66 H12 L44 -78 Q54 -52 44 -28 L12 -40 H-6Z", "#B8C2CA") + path("M34 -74 L44 -78 Q54 -52 44 -28 L34 -32 Q42 -52 34 -74Z", "#E9EEF1", flat=True), rot=rot)


def bottle(x: float, y: float, s: float = 1, col: str = "#D98A2B") -> str:
    return group(x, y, s, path("M-7 -62 H7 V-44 Q18 -38 18 -26 V0 H-18 V-26 Q-18 -38 -7 -44Z", col) + stroke("M-9 -20 V-8", "#fff", 4, .6) + rect(-7, -72, 14, 12, WOOD))


def cake(x: float, y: float, s: float = 1, tiers: int = 1) -> str:
    """A honey-gold cake with cherries, one to three tiers."""
    out = ell(0, 0, 76, 12, CREAM)
    for i in range(tiers):
        w, b = 58 - i * 16, -i * 38
        out += path(f"M{-w} {b - 38} H{w} V{b - 4} Q0 {b + 8} {-w} {b - 4}Z", "#E9A848") + path(f"M{-w} {b - 38} Q0 {b - 52} {w} {b - 38} V{b - 24} q{-w / 6:g} 12 {-w / 3:g} 0 q{-w / 6:g} 12 {-w / 3:g} 0 q{-w / 6:g} 12 {-w / 3:g} 0 q{-w / 6:g} 12 {-w / 3:g} 0 q{-w / 6:g} 12 {-w / 3:g} 0 q{-w / 6:g} 12 {-w / 3:g} 0Z", CREAM)
    t = -tiers * 38 - 8
    return group(x, y, s, out + "".join(ell(a, t, 7, 7, RED) for a in ((-18, 0, 18) if tiers > 1 else (-36, -12, 12, 36))))


def ash_cake(x: float, y: float) -> str:
    """Flat, grey and cracked."""
    return group(x, y, 1, path("M-38 0 Q-36 -16 0 -17 Q36 -16 38 0 Q34 12 0 13 Q-34 12 -38 0Z", "#A39C92") + stroke("M-20 -8 l10 6 l-4 8 M8 -10 l6 8 l12 0", "#6F6860", 3), shadow=False)


def loaf(x: float, y: float, col: str = "#D2904A") -> str:
    return ell(x, y, 36, 21, col) + stroke(f"M{x - 16} {y - 9} l8 12 M{x - 1} {y - 11} l8 12 M{x + 14} {y - 9} l7 11", "#F6D9A0", 4)


def feather(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    return group(x, y, s, path("M0 0 Q-16 -30 0 -62 Q18 -30 0 0Z", GOLD) + stroke("M0 12 V-50", GOLD_D, 3), rot=rot)


# ---------------------------------------------------------------- scenery
def leaves(seed: int, n: int, y0: int = 20, y1: int = 580) -> str:
    """Loose autumn leaves, falling or lying."""
    r = random.Random(seed)
    return "".join(f'<g transform="translate({r.randint(10, 790)} {r.randint(y0, y1)}) rotate({r.randint(0, 359)})">{path("M0 0 Q8 -10 20 0 Q8 10 0 0Z", r.choice((RUSSET, AMBER, RED, "#E9B94A")), flat=True)}</g>' for _ in range(n))


def tree(x: float, y: float, s: float = 1, col: str = RUSSET) -> str:
    fold = "M0 -196 Q58 -186 60 -128 Q56 -84 0 -78Z"
    return group(x, y, s, stroke("M0 0 V-96", WOOD_D, 18) + path("M0 -196 Q-58 -186 -60 -128 Q-56 -84 0 -78 Q56 -84 60 -128 Q58 -186 0 -196Z", col) + f'<path d="{fold}" fill="#2B1510" opacity=".16"/>' + stroke("M0 -180 V-80 M0 -110 L-28 -136 M0 -126 L26 -150", WOOD_D, 4, .5))


def pine(x: float, y: float, s: float = 1, col: str = HOLLY) -> str:
    out = stroke("M0 0 V-40", WOOD_D, 18)
    for b, w, h in ((-28, 74, 84), (-82, 58, 74), (-132, 42, 66)):
        out += path(f"M{-w} {b} L0 {b - h} L{w} {b}Z", col) + f'<path d="M0 {b - h} L{w} {b} H0Z" fill="#0E2A22" opacity=".2"/>'
    return group(x, y, s, out)


def trunk(x: float, w: float, base: float, col: str = "#7E5638") -> str:
    """A tall near tree whose top is out of the picture."""
    return group(0, 0, 1, path(f"M{x - w / 2} -20 H{x + w / 2} Q{x + w / 2 - 4} {base - 80} {x + w * .9} {base} Q{x} {base - 16} {x - w * .9} {base} Q{x - w / 2 + 4} {base - 80} {x - w / 2} -20Z", col) + stroke(f"M{x - w * .2} 60 v90 M{x + w * .15} 170 v110 M{x - w * .1} 330 v60", "#5A3A26", 4))


def land(near: str = "#A8AE52", far: str = "#D79B45", y: float = 420) -> list:
    return [torn(f"M-20 {y - 50} Q180 {y - 120} 380 {y - 62} Q590 {y - 124} 820 {y - 56} V640 H-20Z", far), torn(f"M-20 {y + 6} Q240 {y - 36} 460 {y} Q660 {y + 26} 820 {y - 12} V640 H-20Z", near)]


def lane(y: float) -> str:
    return path(f"M-10 {y} Q220 {y - 36} 420 {y - 10} Q620 {y + 14} 810 {y - 16} V{y + 38} Q620 {y + 66} 420 {y + 42} Q220 {y + 16} -10 {y + 52}Z", "#EBD3A0")


def stars(seed: int, n: int, y1: int = 260) -> str:
    r = random.Random(seed)
    return "".join(ell(r.randint(20, 780), r.randint(16, y1), k, k, "#FFF3C9") for k in (2, 2.6, 3.2) for _ in range(n // 3))


def moon(x: float, y: float, r: float = 40) -> str:
    return ell(x, y, r + 16, r + 16, "#FFF3C4", .18) + ell(x, y, r, r, "#FFF3C4")


def castle(x: float, y: float, s: float, wall: str = STONE, roof: str = "#2C7A80", lit: str = "#5B3A48") -> str:
    out = ""
    for a, w, h in ((-150, 60, 170), (150, 60, 170), (-82, 62, 240), (82, 62, 240), (0, 84, 300)):
        out += rect(a - w / 2, -h, w, h, wall) + rect(a, -h, w / 2, h, STONE_D if wall == STONE else wall) + path(f"M{a - w / 2 - 10} {-h} L{a} {-h - 92} L{a + w / 2 + 10} {-h}Z", roof) + path(f"M{a - 9} {-h + 62} V{-h + 38} Q{a} {-h + 24} {a + 9} {-h + 38} V{-h + 62}Z", lit)
    return group(x, y, s, out + rect(-176, -96, 352, 96, wall) + path("M-34 0 V-54 Q0 -92 34 -54 V0Z", lit))


def room(wall: str, floor: str, y: float = 440) -> list:
    return [rect(-10, -10, 820, y + 20, wall), stroke(f"M0 {y - 96} H800", "#5A3526", 5, .35), torn(f"M-20 {y} H820 V640 H-20Z", floor), stroke(f"M0 {y + 52} H800 M0 {y + 108} H800", "#4A2D20", 3, .35)]


def window(x: float, y: float, w: float, h: float, glass: str, view: str = "") -> str:
    return rect(x, y, w, h, glass) + view + stroke(f"M{x} {y} H{x + w} V{y + h} H{x}Z M{x + w / 2} {y} V{y + h}", WOOD_D, 11)


def hearth(x: float, y: float) -> str:
    out = rect(-110, -230, 220, 230, "#A65A42") + stroke("M-108 -190 H108 M-108 -150 H-72 M72 -150 H108 M-108 -110 H-72 M72 -110 H108 M-108 -70 H-72 M72 -70 H108", "#D9A387", 4) + path("M-72 0 V-118 Q0 -176 72 -118 V0Z", "#33201C") + rect(-126, -246, 252, 22, WOOD_D)
    return group(x, y, 1, out + path("M-44 -6 Q-46 -60 -22 -46 Q-12 -98 8 -62 Q22 -90 28 -44 Q48 -54 44 -6Z", "#EE7F2F") + path("M-20 -6 Q-18 -40 -4 -30 Q6 -58 14 -30 Q26 -28 22 -6Z", "#FFD562") + stroke("M-50 -4 L50 -10 M-46 -12 L48 -2", WOOD_D, 11))


def table(x: float, y: float, w: float, h: float) -> str:
    return group(x, y, 1, stroke(f"M{-w / 2 + 24} -{h - 10} V-6 M{w / 2 - 24} -{h - 10} V-6", WOOD_D, 16) + rect(-w / 2, -h, w, 20, WOOD))


def word(x: float, y: float, text: str, size: int = 44, col: str = RED_D, rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF6E2" stroke-width="8" stroke-linejoin="round" paint-order="stroke">{text}</text>')


# ---------------------------------------------------------------- pages
svg(1, "The Golden Goose",
    "A boy in a green tunic and red scarf runs down a hill with a shining golden goose under his arm. Seven people run behind him in a long curving line, every one stuck to the one in front.", DAY,
    [sun(110, 96, 42), cloud(300, 80, .9), cloud(560, 56, .7)] + land(y=330) + [castle(738, 292, .34), pine(40, 400, .8), tree(330, 296, .6, AMBER), tree(420, 288, .5, RED),
     path("M-20 420 Q260 300 520 400 Q700 470 820 600 V640 H470 Q420 500 230 440 Q90 410 -20 470Z", "#EBD3A0"), holly_bush(110, 610, .9), leaves(3, 26, 420), glow(690, 450, 150),
     parade([(634, 584, 1.4, "x"), (500, 520, 1.08, "oh"), (410, 478, .92, "oh"), (322, 446, .8, "oh"), (246, 424, .7, "oh"), (180, 412, .62, "happy"), (120, 408, .55, "oh"), (68, 408, .49, "happy")], till_look=.5), spark([(764, 330, 16), (560, 575, 13), (560, 240, 13)])])

svg(2, "Three brothers",
    "In a farm kitchen, a mother in a rust-red dress gives a cake with cherries to her eldest son, who has an axe on his shoulder. The second brother watches, and the youngest, Till, in green with a red scarf, sits on a stool.", DAY,
    room("#EFC98E", "#B77F50") + [window(330, 90, 150, 130, "#A9D8DA", tree(440, 226, .5, AMBER)), stroke("M60 60 H250", WOOD_D, 9), *[holly(a, 74, .7) for a in (90, 155, 220)],
     folk(ELDEST, 296, 566, 1.32, "happy", ((-44, -96), (40, -168)), -1, front=axe(52, -168, 24, .9)), folk(MOTHER, 124, 572, 1.26, "smile", ((-20, -82), (74, -92)), 1, held=cake(66, -96, .62)),
     folk(SECOND, 484, 566, 1.24, "smile", ((-20, -96), (22, -100)), -1), group(670, 580, 1, stroke("M-34 -60 L-42 -6 M34 -60 L42 -6", WOOD_D, 13) + rect(-52, -76, 104, 18, WOOD)), folk(TILL, 670, 576, 1.14, "smile", ((-24, -70), (24, -70)), -1, pose="sit")])

svg(3, "May I have a bite?",
    "In the autumn wood a little old man with a long beard and a tall grey hat holds out his hand. The eldest brother, in plum, turns his face away and holds his cake out of reach. A holly bush grows beside him.", MIST,
    land("#B98B45", "#86A06A") + [tree(300, 380, .9, AMBER), tree(420, 366, .75, RED), trunk(66, 74, 520), trunk(560, 60, 470, "#8E6443"), holly_bush(712, 520, 1.25), leaves(5, 44, 60),
     folk(OLD, 226, 566, 1.0, "sad", ((-34, -84), (78, -124)), 1), folk(ELDEST, 500, 580, 1.55, "grump", ((-20, -88), (86, -150)), 1, held=cake(82, -154, .56))])

svg(4, "Bonk, bonk, bonk",
    "Pine cones rain down from the fir trees on the second brother, in blue, who runs off with his hands over his head. The little old man peeps out from behind a trunk.", MIST,
    land("#7E9A58", "#5E8F72") + [pine(90, 420, 1.3), pine(250, 400, 1.0, HOLLY_D), pine(410, 410, 1.25), pine(730, 400, 1.1, HOLLY_D), folk(OLD, 640, 540, .95, "smile", ((-46, -96), (30, -80)), -1), trunk(730, 96, 580),
     axe(520, 560, 78, .9), mirror(folk(SECOND, 500, 578, 1.5, "oh", ((-34, -214), (40, -214)), .8, pose="run", step=1, lean=8)),
     *[group(a, b, k, ell(0, 0, 17, 23, "#8A5A34") + stroke("M-13 -8 L0 2 L13 -8 M-14 4 L0 14 L14 4", "#5C3820", 4), rot=r) for a, b, k, r in ((290, 110, 1, 20), (372, 60, 1.1, -30), (210, 190, 1, 60), (430, 170, 1.1, 10), (150, 70, .9, -15), (560, 90, 1, 45), (120, 566, 1, 80), (520, 260, 1, 20))], word(120, 250, "Bonk!", 48, rot=-10)])

svg(5, "Please, please, please?",
    "By the fire, Till clasps his hands and looks up at his mother, who holds a flat grey ash-cake. The second brother sits with a wet cloth on his head, and the eldest stands beside him with a holly leaf stuck to his trousers.", DAY,
    room("#C98A5E", "#8A5A3E") + [hearth(400, 470), window(40, 90, 120, 130, "#F2A765"), folk(ELDEST, 700, 556, 1.2, "sad", ((-50, -84), (44, -72)), -1), holly(738, 470, .42),
     group(560, 566, 1, stroke("M-34 -62 L-42 -6 M34 -62 L42 -6", WOOD_D, 13) + rect(-52, -78, 104, 18, WOOD)), folk(SECOND, 560, 566, 1.12, "sad", ((-24, -70), (26, -206)), -1, pose="sit"), group(560, 372, 1.12, path("M-34 -8 Q-30 -34 0 -34 Q32 -34 36 -4 Q10 -16 -34 -8Z", "#BFE0E6") + stroke("M-22 4 v8 M-36 2 v6", "#7FC4D8", 5)),
     folk(MOTHER, 130, 576, 1.36, "smile", ((-30, -88), (66, -100)), 1, held=ash_cake(70, -112)), folk(TILL, 312, 580, 1.12, "sad", ((-8, -108), (10, -108)), -1)])

svg(6, "Half for you",
    "Till and the little old man sit side by side on a mossy log in the wood. Till has broken the flat grey ash-cake in two and holds out the bigger piece.", MIST,
    land("#C08E48", "#8FA66C", 400) + [trunk(40, 90, 500), tree(230, 360, 1.0, RED), tree(610, 350, .9, AMBER), trunk(770, 70, 480, "#8E6443"), leaves(8, 40, 40),
     group(400, 520, 1, path("M-290 -92 H290 Q318 -60 290 -26 H-290 Q-320 -60 -290 -92Z", "#7E5638") + ell(290, -59, 22, 33, "#D9B07A") + ell(290, -59, 12, 17, "#B98A55") + path("M-250 -92 Q-190 -112 -130 -92 Q-150 -76 -190 -80 Q-230 -72 -250 -92Z", "#7FA05A")),
     folk(TILL, 266, 578, 1.72, "smile", ((-26, -88), (56, -112)), 1, pose="sit", held=path("M30 -122 L74 -126 L82 -112 L70 -104 L34 -106Z", "#9A948C") + path("M-40 -98 L-14 -98 L-10 -84 L-38 -82Z", "#9A948C")), folk(OLD, 540, 578, 1.42, "smile", ((-62, -124), (30, -74)), -1, pose="sit"), bottle(404, 582, 1.1, "#B9DCE2")])

svg(7, "Honey cake!",
    "A tall golden cake covered in cherries shines on a tree stump, with a bottle of apple juice beside it. Till stares at it in surprise, and the little old man laughs on the other side.", DAY,
    [path(" ".join(f"M400 330 L{a} -20 L{a + 80} -20Z" for a in (-60, 140, 330, 520, 720)), "#FFF3B8", flat=True)] + land("#B99A48", "#D08040", 440) + [pine(70, 440, 1.2), pine(740, 440, 1.2, HOLLY_D), glow(400, 340, 250),
     group(400, 590, 1.3, path("M-96 -110 Q-88 -30 -120 0 H120 Q88 -30 96 -110Z", "#7E5638") + ell(0, -110, 98, 22, "#D9B07A") + stroke("M-60 -110 a60 12 0 0 0 120 0 M-30 -110 a30 6 0 0 0 60 0", "#B98A55", 3)), cake(374, 448, 1.5, 3), bottle(500, 458, 1.25),
     folk(TILL, 150, 590, 1.7, "oh", ((-50, -150), (54, -150)), 1), folk(OLD, 662, 590, 1.36, "laugh", ((-26, -96), (28, -92)), -1), spark([(280, 180, 20), (480, 220, 16), (400, 130, 22), (520, 320, 12), (268, 330, 12)])])

svg(8, "In the roots",
    "The old tree has fallen, and a goose with feathers of gold sits shining among its roots. Till crouches in front of her with his axe beside him, his hands held out in wonder.", MIST,
    land("#8E9A4C", "#C98A44", 380) + [pine(60, 380, 1.0, HOLLY_D), tree(200, 366, .8, AMBER), leaves(11, 40, 40),
     group(0, 0, 1, path("M560 400 Q700 372 830 380 V520 Q700 520 560 510Z", "#7E5638") + stroke("M620 420 H780 M650 462 H800", "#5A3A26", 5)), glow(520, 420, 210),
     group(0, 0, 1, stroke("M590 460 Q560 330 480 306 M590 440 Q600 320 560 268 M600 460 Q650 330 640 280 M580 500 Q470 520 400 556 M590 510 Q540 560 470 588 M600 500 Q640 560 690 580", "#6B4630", 27) + stroke("M480 306 Q450 300 436 316 M560 268 Q552 246 530 240 M640 280 Q650 256 676 252", "#6B4630", 15)),
     ell(600, 460, 54, 84, "#5A3A26"), goose(520, 540, 1.7, True, "smile"), axe(110, 566, 82), folk(TILL, 236, 590, 1.6, "oh", ((40, -92), (66, -122)), 1, pose="sit"), spark([(400, 300, 16), (690, 380, 15), (430, 230, 12), (620, 210, 16)])])

svg(9, "Three sisters at the window",
    "At night Till stands outside an inn with the golden goose under his arm. Three sisters lean out of one lit window and stare at her: one in rose, one in teal and one in lilac.", NIGHT,
    [stars(4, 36), moon(120, 100, 38)] + land("#3F5F56", "#34506A", 460) + [group(560, 560, 1, rect(-190, -330, 400, 330, "#E9CFA2") + stroke("M-186 -330 V0 M206 -330 V0 M-186 -166 H206 M-186 -20 L-120 -160 M206 -20 L140 -160", WOOD_D, 14) + path("M-230 -316 L-150 -470 H170 L250 -316Z", "#A8452F") + path("M10 -470 H170 L250 -316 H10Z", "#000", flat=True).replace('fill="#000"', 'fill="#3A1020" opacity=".18"') + path("M-60 0 V-100 Q-10 -140 40 -100 V0Z", WOOD) + ell(22, -56, 5, 5, GOLD)),
     rect(424, 252, 290, 118, "#FFD976"), *[group(a, 330, .92, path("M-40 60 Q-36 30 0 30 Q36 30 40 60Z", w.coat) + head(w, m, -.9), shadow=False) for a, w, m in ((478, ROSE, "oh"), (569, TEAL, "happy"), (660, LILAC, "oh"))],
     stroke("M424 252 H714 V376 H424Z", WOOD_D, 11), rect(412, 370, 314, 18, WOOD), glow(200, 450, 140), carrier(158, 578, 1.36, "smile", 1, pose="stand"), spark([(50, 380, 13), (330, 540, 12)])])

svg(10, "Stuck!",
    "In a moonlit room the goose sits on a cushion. The eldest sister, in rose, is stuck to her wing, the second, in teal, is stuck to the eldest, and the youngest, in lilac, is stuck to the second.", NIGHT,
    room("#4A4C80", "#5B4468", 450) + [window(60, 70, 150, 170, "#1B2750", stars(9, 0) + moon(150, 140, 26)), path("M66 240 L204 240 L470 600 H180Z", "#FFF3C4", flat=True).replace("/>", ' opacity=".13"/>'),
     glow(650, 440, 190), ell(664, 566, 116, 30, "#A8364A"), goose(650, 562, 1.5, False, "honk", feet=False),
     folk(ROSE, 470, 580, 1.4, "oh", ((-40, -98), (100, -92)), 1), folk(TEAL, 300, 582, 1.3, "oh", ((-44, -92), (104, -112)), 1), folk(LILAC, 136, 584, 1.2, "oh", ((-50, -150), (110, -110)), 1), word(420, 170, "Stuck!", 66, rot=-5)])

svg(11, "Left and right",
    "Early in the morning Till strolls down a zigzag lane with the goose under his arm, smiling to himself. Three sisters, in rose, teal and lilac, are pulled along behind him in a row.", [(0, "#F6B99A"), (1, "#FFF2CF")],
    [sun(660, 90, 40), cloud(480, 80, .7, "#FFF6E8")] + land("#9FAF56", "#D79B45", 250) + [group(250, 236, .8, rect(-50, -56, 100, 56, "#E9CFA2") + path("M-64 -52 L-40 -100 H40 L64 -52Z", "#A8452F")),
     path("M250 240 Q300 262 470 278 Q650 300 560 350 Q470 390 200 410 Q20 440 140 520 Q300 590 560 640 H820 V600 Q560 540 330 500 Q190 466 330 440 Q640 410 700 340 Q730 270 500 256 Q360 246 280 236Z", "#EBD3A0"), tree(80, 330, .75, RED), pine(760, 420, .9), tree(420, 380, .55, AMBER), holly_bush(700, 470, .7), leaves(6, 18, 300),
     glow(550, 480, 110), parade([(620, 584, 1.2, "x"), (466, 560, 1.08, "oh"), (326, 530, 1.0, "grump"), (200, 500, .92, "oh")], till_look=.6)])

svg(12, "Four",
    "In a stubble field the parson, in a black gown and hat, has caught the youngest sister by the hand and is stuck too. Till runs ahead with the goose, then come three sisters, then the parson, four people in the chain.", DAY,
    [cloud(160, 90, 1), cloud(610, 70, .8)] + land("#E0B552", "#A9AE58", 400) + [group(452, 366, .8, rect(-46, -80, 92, 80, CREAM) + path("M-58 -76 L0 -124 L58 -76Z", RUSSET) + rect(-98, -140, 52, 140, CREAM) + path("M-106 -138 L-72 -220 L-38 -138Z", "#4F6B7A")), tree(70, 372, .8, RUSSET), tree(250, 358, .6, RED),
     stroke(" ".join(f"M{a} {b} l-5 -16 M{a} {b} l6 -15" for b in (440, 590) for a in range(20, 800, 46)), "#B98A34", 4), glow(630, 440, 120),
     parade([(660, 572, 1.22, "x"), (520, 572, 1.18, "oh"), (390, 574, 1.14, "grump"), (264, 574, 1.1, "sad"), (120, 574, 1.22, "oh")])])

svg(13, "Five",
    "The chain runs over a stone bridge. Till leads with the goose, then the three sisters and the parson, and last the bell-ringer, in navy blue, holds the parson by the sleeve with his brass bell in his other hand.", DAY,
    [sun(560, 80, 38), cloud(300, 80, .9)] + land("#8FA653", "#C98A44", 340) + [pine(60, 330, .8), tree(740, 330, .8, RED), tree(640, 316, .55, AMBER), torn("M-20 440 Q200 430 400 444 T820 436 V640 H-20Z", "#3E94A0"), stroke("M60 570 h70 M330 588 h80 M620 566 h80 M380 540 h50", "#BFE6E4", 5),
     group(0, 0, 1, path("M-20 436 Q400 350 820 436 V560 H700 Q680 470 590 470 Q500 470 484 560 H316 Q300 470 210 470 Q120 470 100 560 H-20Z", STONE) + stroke("M-20 452 Q400 366 820 452", STONE_D, 9) + stroke("M340 440 h40 M420 470 h44 M350 500 h50 M20 490 h40 M740 490 h40 M400 530 h40", STONE_D, 4)),
     mirror(glow(620, 300, 100) + parade([(676, 420, 1.04, "x"), (558, 407, 1.0, "oh"), (446, 400, .98, "grump"), (340, 400, .95, "oh"), (222, 406, 1.04, "sad"), (100, 422, 1.0, "oh")])), leaves(12, 14, 480), word(690, 176, "Ding-dong!", 34, rot=6)])

svg(14, "Six and seven",
    "Two workers in straw hats, one in an orange shirt and one in a green shirt, have joined the end of the chain. Now seven people run behind Till and the goose: three sisters, the parson, the bell-ringer and the two workers. Two hoes lie on the grass.", MIST,
    [cloud(120, 100, .9), cloud(420, 70, 1.1), cloud(700, 120, .8)] + land("#A8AE52", "#8C6A48", 390) + [stroke("M-10 366 Q180 316 380 360 M400 366 Q590 306 810 356 M-10 384 Q180 340 380 380", "#6E4F36", 5, .6), pine(740, 366, .7), lane(520), group(0, 0, 1, stroke("M40 588 L170 566 M210 590 L330 574", WOOD, 9) + path("M168 552 L190 560 L184 584 L166 574Z M328 560 L350 568 L344 592 L326 582Z", "#9AA7B0")), glow(690, 440, 90),
     parade([(702, 540, .86, "x"), (612, 536, .84, "oh"), (526, 530, .82, "grump"), (442, 524, .8, "sad"), (354, 522, .84, "oh"), (262, 526, .82, "oh"), (170, 532, .84, "oh"), (76, 540, .84, "oh")], goose_mood="honk")])

HEAP = [(ROSE, 250, 330, "grump", 1), (TEAL, 356, 300, "oh", 1), (LILAC, 170, 420, "oh", 1), (PARSON, 480, 330, "sad", -1), (RINGER, 296, 440, "happy", 0), (WORKER1, 436, 436, "laugh", -1), (WORKER2, 566, 420, "oh", -1)]
svg(15, "In the haystack",
    "Eight heads stick out of a big yellow haystack: Till low down at the right, and the seven stuck people above him, some cross and some giggling. The golden goose sits on the very top.", DAY,
    [sun(90, 90, 38), cloud(660, 90, .9)] + land("#A8AE52", "#D07F3E", 420) + [tree(60, 420, .8, RED), pine(760, 420, .9), glow(400, 130, 130),
     group(400, 580, 1, path("M-330 0 Q-320 -190 -190 -290 Q-80 -400 0 -404 Q90 -396 190 -290 Q320 -180 340 0 Q0 20 -330 0Z", "#E9C04F") + stroke("M-280 -40 l30 -60 M-200 -20 l20 -60 M-60 -14 l14 -50 M70 -20 l-10 -56 M190 -16 l-20 -60 M280 -30 l-26 -60 M-20 -350 l10 -36 M110 -320 l-20 -30 M-120 -310 l22 -30 M-250 -120 l24 -40 M260 -140 l-22 -40 M0 -190 l8 -40", "#B98A2C", 5)),
     *[group(a, b, 1.12, head(w, m, k) + stroke("M-44 40 L-28 28 M-22 46 L-12 30 M4 46 L2 32 M26 46 L16 30 M46 38 L32 26", "#F6D674", 7)) for w, a, b, m, k in HEAP],
     group(578, 526, 1.12, head(TILL, "oh", -1) + stroke("M-44 40 L-28 28 M-22 46 L-12 30 M4 46 L2 32 M26 46 L16 30 M46 38 L32 26", "#F6D674", 7)), goose(400, 192, 1.15, True, "honk"),
     stroke("M640 170 l40 -16 M600 120 l30 -30 M180 170 l-40 -20 M220 110 l-24 -34 M700 250 l40 0 M90 260 l-36 4", "#E9C04F", 7)])

DUSK_FILTER = '<filter id="dusk" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB"><feColorMatrix values="0 0 0 0 .22  0 0 0 0 .13  0 0 0 0 .25  0 0 0 1 0"/></filter>'
WALK = [(604, 392, .73, "x"), (524, 382, .71, "x"), (446, 376, .7, "x"), (372, 373, .68, "x"), (292, 374, .73, "x"), (214, 379, .71, "x"), (138, 388, .72, "x"), (62, 400, .72, "x")]
svg(16, "Over the hill",
    "The big red sun goes down behind a dark hill. Along the top run eight dark shapes in a line, Till first and seven people behind him, and only the goose still gleams gold. A castle stands far away.", SUNSET,
    [ell(330, 270, 190, 190, "#FFE7A0", .45), ell(330, 270, 140, 140, "#FF8B4A"), cloud(620, 90, .9, "#F7B98C"), cloud(120, 70, .7, "#F7B98C"), castle(738, 336, .3, "#8A4A6B", "#6B3560", "#FFE08A"), torn("M-20 350 Q300 290 560 326 Q700 336 820 318 V640 H-20Z", "#A8496A"),
     glow(645, 330, 80), DUSK_FILTER, f'<g filter="url(#dusk)">{parade(WALK)}</g>', goose(604 + 20.4, 392 - 24.8, .62, feet=False), torn("M-20 412 Q200 366 400 374 Q620 384 820 440 V640 H-20Z", "#4A2A4A"), torn("M-20 520 Q240 480 480 520 Q660 540 820 510 V640 H-20Z", "#33203E")])

svg(17, "The princess who never laughed",
    "In a castle room a princess in a peach dress stands with folded hands and a perfectly serious face. In front of her the King, in red with a gold crown, balances on one side with a silver spoon hanging from his nose.", NIGHT,
    room("#2F6E74", "#8E4A50", 460) + [group(400, 0, 1, path("M-440 -10 H440 V40 Q330 96 220 40 Q110 96 0 40 Q-110 96 -220 40 Q-330 96 -440 40Z", "#C84B4B")), window(336, 130, 130, 190, "#6A3F6E", moon(430, 190, 18)), rect(230, 566, 350, 16, "#D9A03C"),
     folk(PRINCESS, 210, 574, 1.6, "flat", ((-14, -100), (14, -98)), 1), group(596, 578, 1.0, folk(KING, 0, 0, 1.6, "oh", ((-78, -176), (78, -150)), -1), rot=7, shadow=False),
     group(616, 312, 1.0, rect(-4, 8, 8, 58, "#B9C6CE") + ell(0, 0, 12, 17, "#DDE5EA") + ell(-3, -4, 4, 7, "#fff", .8), rot=9)])

svg(18, "The laugh",
    "From her balcony the princess throws back her arms and laughs out loud. Down in the courtyard runs Till with the goose, and behind him seven people, all stuck together in a row.", [(0, "#F0A070"), (1, "#FFECC0")],
    [cloud(420, 70, .8, "#FFF3DE"), castle(640, 330, .8)] + [torn("M-20 330 Q300 306 820 330 V640 H-20Z", "#C9A978"), stroke("M330 380 h60 M460 356 h50 M600 380 h60 M740 360 h40 M300 570 h60 M700 580 h50 M560 590 h50", "#A98658", 5),
     glow(300, 480, 80),
     mirror(parade([(474, 560, .66, "x"), (408, 556, .63, "oh"), (347, 554, .61, "oh"), (288, 553, .6, "grump"), (226, 554, .62, "sad"), (167, 556, .6, "oh"), (110, 558, .62, "oh"), (55, 560, .6, "happy")], goose_mood="honk")),
     group(0, 0, 1, rect(-20, -20, 210, 660, STONE) + stroke("M20 60 h50 M120 120 h50 M10 560 h60 M110 590 h50 M130 40 h40", STONE_D, 5) + path("M10 420 V150 Q95 60 180 150 V420Z", "#5B3A48")),
     folk(PRINCESS, 122, 474, 1.36, "laugh", ((-70, -196), (84, -190)), .8), group(0, 0, 1, rect(-20, 384, 264, 20, STONE_D) + "".join(rect(a, 404, 18, 74, STONE) for a in range(0, 230, 38)) + rect(-20, 476, 264, 24, STONE_D)), word(410, 190, "Ha ha ha!", 64, rot=-6)])

POPS = [(ROSE, 262, 330, "laugh", 0), (TEAL, 372, 292, "laugh", 1), (LILAC, 482, 330, "laugh", 0), (PARSON, 596, 300, "laugh", 1), (RINGER, 300, 566, "laugh", 1), (WORKER1, 560, 572, "laugh", 0), (WORKER2, 690, 566, "laugh", 1)]
svg(19, "Pop, pop, pop!",
    "Seven people jump apart with their hands in the air, laughing: three sisters, the parson, the bell-ringer and two workers. Till sits in the middle with the goose in his arms, and the princess laughs at the left.", [(0, "#F0A070"), (1, "#FFECC0")],
    [torn("M-20 350 Q300 320 820 346 V640 H-20Z", "#C9A978"), torn("M-20 480 Q300 456 820 484 V640 H-20Z", "#DDBE8C"), *[stroke(" ".join(f"M{a + c * 74:.0f} {b - 110 + d * 74:.0f} l{c * 20:.0f} {d * 20:.0f}" for c, d in ((-1, -.3), (1, -.3), (-.9, .5), (.9, .5))), "#fff", 6) for _, a, b, _, _ in POPS],
     *[folk(w, a, b, .86, m, ((-58, -196), (58, -196)), 0, pose="run", step=t, held=bell(58, -196) if w is RINGER else "") for w, a, b, m, t in POPS], folk(PRINCESS, 112, 566, 1.2, "laugh", ((-16, -96), (20, -92)), .8), glow(432, 500, 90),
     folk(TILL, 432, 584, .98, "laugh", ((-34, -72), (34, -72)), 0, pose="sit", front=goose(-6, -48, .85, False, "happy", feet=False)), word(178, 90, "Pop!", 48, rot=-8), word(420, 74, "Pop!", 54), word(690, 100, "Pop!", 46, rot=8)])

LOAVES = [(290 + i * 24 + j * 62 + (i % 2) * 6, 510 - i * 32) for i in range(12) for j in range(7 - i * 7 // 12)]
svg(20, "A mountain of bread",
    "A mountain of golden loaves is stacked up in the castle yard, with a big bite gone from one side. The little old man in the grey hat holds up a loaf in front of it, smiling. The King stares with his mouth open, and Till smiles.", DAY,
    [cloud(300, 90, .8), castle(130, 370, .55)] + land("#C9A978", "#8FA653", 420) + [group(0, 0, 1, "".join(loaf(a, b, ("#D2904A", "#C27E3C", "#DDA25A")[k * 7 % 3]) for k, (a, b) in enumerate(LOAVES) if (a - 330) ** 2 + (b - 330) ** 2 > 105 ** 2)),
     folk(OLD, 330, 588, 1.2, "happy", ((-46, -90), (62, -142)), .6, front=ell(0, -92, 46, 38, "#8E949B") + stroke("M-6 -100 v2 M-6 -80 v2", GOLD, 7), held=group(66, -156, .85, loaf(0, 0), shadow=False)), folk(KING, 690, 584, 1.25, "oh", ((-62, -150), (62, -150)), -1), folk(TILL, 120, 584, 1.2, "happy", ((-34, -90), (46, -110)), 1),
     *[ell(a, b, 4, 3, "#B9742F") for a, b in ((270, 590), (290, 578), (386, 592), (400, 580), (420, 590), (250, 580))]])

svg(21, "Goodnight, goose",
    "By moonlight in the castle garden, Till and the princess sit on the grass with the golden goose asleep between them. Behind, the brothers hand a slice of cake to the little old man, and three sisters each hold one gold feather.", NIGHT,
    [stars(21, 42), moon(400, 90, 36), torn("M-20 330 Q300 280 820 322 V640 H-20Z", "#3D5A62"), torn("M-20 440 Q300 410 820 446 V640 H-20Z", "#2C4A4C"), castle(486, 316, .32, "#5F5A8A", "#3A3F72", "#FFDF8A")] + [
     table(180, 404, 190, 74), cake(190, 330, .8, 2), folk(ELDEST, 60, 402, .8, "smile", ((-34, -84), (44, -110)), 1), folk(SECOND, 324, 402, .8, "smile", ((-34, -84), (52, -112)), 1, held=path("M36 -118 L74 -122 L70 -104 L40 -102Z", "#E9A848")), folk(OLD, 412, 402, .66, "happy", ((-50, -128), (32, -80)), -1),
     *[folk(w, a, 400, .7, "happy", ((-34, -84), (60, -146)), 0, held=feather(60, -146, 1.1, 8)) for w, a in ((ROSE, 576), (TEAL, 656), (LILAC, 736))],
     glow(400, 530, 130), goose(400, 588, 1.3, False, feet=False, asleep=True), folk(TILL, 256, 596, 1.12, "asleep", ((-26, -72), (62, -62)), .6, pose="sit"), folk(PRINCESS, 548, 596, 1.12, "smile", ((-60, -62), (26, -72)), -.8, pose="sit")])
