#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "Puss in Boots".

Usage: python3 puss_gen.py <output-dir>

The cast is fixed: the cat = slate tabby, red boots, plum hat with a gold feather (from page 4 on);
the boy = brown hair, patched green tunic, then a sky-blue suit; the King = plum robe, white beard;
the princess = coral dress, dark bun; eldest brother = rust, second brother = mustard, with the donkey.
The ogre wears a teal spotted neckerchief, and keeps it on as a lion and as a mouse.
"""
import math
import sys
from functools import partial

from paper import CHEEK, INK, LIP, beast, cloud, craft, ell, group, path, person, rect, stroke, sun, torn, tufts, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "puss")
FUR, FUR_D, FUR_L, EYE = "#8590A3", "#4C566B", "#F5EFE2", "#A9D65C"
RED, RED_D, PLUM, PLUM_D, GOLD, GOLD_D = "#D8382F", "#A02420", "#7B4A86", "#54305F", "#F2C04A", "#C08A22"
SKY, SKY_D, CORAL, CORAL_D, CREAM = "#4E9FD6", "#2F78AD", "#EE8272", "#C75F53", "#FFF6E2"
WOOD, WOOD_D, STONE, STONE_D = "#A8754A", "#6E4729", "#B9AFC4", "#8B7F9C"
STRAW, STRAW_D, GREEN, GREEN_D = "#EDC358", "#C79330", "#8DB65C", "#5F9160"
SKIN, TEAL, OGRE, OGRE_D = "#F0C19C", "#23A39C", "#A9BC78", "#7E9152"
DAY = [(0, "#7CC4EC"), (1, "#FFF3D2")]
GOLDEN = [(0, "#F3B15E"), (1, "#FFEBB8")]
DUSK = [(0, "#8A5B9C"), (.6, "#F0917A"), (1, "#FFD58E")]
NIGHT = [(0, "#1D2350"), (1, "#6A5A9A")]
Hands = tuple[tuple[float, float], tuple[float, float]]
DOWN, UP = ((-44, -84), (44, -84)), ((-66, -176), (66, -176))
P_DOWN, P_UP = ((-46, -88), (46, -88)), ((-58, -206), (58, -206))


# ---------------------------------------------------------------- the cat
def hat(x: float = 0, y: float = 0, s: float = 1, rot: float = 0) -> str:
    """The plum hat; at (0, 0) it sits on a head centred there."""
    out = path("M30 -44 Q58 -104 104 -82 Q84 -76 92 -62 Q72 -66 70 -48 Q52 -52 30 -36Z", GOLD) + stroke("M34 -42 Q60 -80 92 -80", GOLD_D, 3)
    out += path("M-36 -34 Q-34 -80 -2 -76 Q34 -80 36 -34Z", PLUM) + stroke("M-35 -40 Q0 -50 35 -40", GOLD, 8)
    return group(x, y, s, out + path("M-70 -36 Q-40 -46 0 -42 Q42 -46 70 -40 Q46 -18 0 -22 Q-46 -16 -70 -36Z", PLUM_D), shadow=False, rot=rot)


def cat_head(mood: str = "smug", look: tuple[float, float] = (0, 0), hatted: bool = False) -> str:
    """Moods: smug, happy, talk, oh, yawn, asleep. look: where the pupils go."""
    out = "".join(path(f"M{a * 46} -8 L{a * 47} -62 L{a * 10} -36Z", FUR) + path(f"M{a * 40} -22 L{a * 41} -50 L{a * 20} -36Z", "#E9A9A0", flat=True) for a in (-1, 1))
    out += path("M-46 -6 Q-44 -42 0 -42 Q44 -42 46 -6 L58 12 L48 14 L52 26 Q30 42 0 42 Q-30 42 -52 26 L-48 14 L-58 12Z", FUR)
    out += stroke("M0 -40 V-24 M-13 -38 L-9 -25 M13 -38 L9 -25 M-49 8 L-37 8 M-46 20 L-35 17 M49 8 L37 8 M46 20 L35 17", FUR_D, 5)
    out += ell(-11, 19, 17, 13, FUR_L) + ell(11, 19, 17, 13, FUR_L) + ell(-33, 14, 7, 5, CHEEK, .4) + ell(33, 14, 7, 5, CHEEK, .4)
    if mood in ("happy", "asleep", "yawn"):
        k = 8 if mood == "asleep" else -9
        out += stroke(f"M-29 -5 q9 {k} 18 0 M11 -5 q9 {k} 18 0", INK, 3.8)
    else:
        r = 13 if mood == "oh" else 11
        for a in (-20, 20):
            out += ell(a, -6, r + 1.5, r + 1.5, "#fff") + ell(a, -6, r, r, EYE) + ell(a + look[0], -6 + look[1], 5 if mood == "oh" else 5.4, r * .72, INK) + ell(a + look[0] + 2, -10 + look[1], 2, 2, "#fff")
            if mood == "smug":
                out += path(f"M{a - 14} -8 Q{a} -25 {a + 14} -8Z", FUR_D, flat=True)
    if mood == "oh":
        out += stroke("M-34 -25 L-14 -29 M34 -25 L14 -29", FUR_D, 4) + ell(0, 30, 8, 10, "#7A2630")
    elif mood == "yawn":
        out += ell(0, 32, 14, 15, "#7A2630") + ell(0, 39, 9, 6, "#E87A86")
    elif mood in ("talk", "happy"):
        out += path("M-14 21 Q0 26 14 21 Q11 40 0 40 Q-11 40 -14 21Z", "#7A2630", flat=True) + ell(0, 35, 6, 3.4, "#E87A86")
    else:
        out += stroke("M-14 20 q7 8 14 0 q7 8 14 0", INK, 3.2)
    out += path("M-7 8 H7 Q6 15 0 17 Q-6 15 -7 8Z", "#D9707A") + stroke("M-26 16 L-66 10 M-26 22 L-64 26 M26 16 L66 10 M26 22 L64 26", "#fff", 2.2)
    return out + (hat() if hatted else "")


def boot(x: float, y: float, rot: float = 0, d: int = 1, s: float = 1) -> str:
    """One red boot standing on (x, y), toe pointing right (d = 1) or left (d = -1)."""
    out = path("M-14 -48 H14 L14 -16 Q34 -14 36 0 H-14Z", RED) + rect(-15, -5, 52, 7, RED_D, 2) + path("M-20 -58 H20 L17 -38 H-17Z", RED_D)
    return group(x, y, s, out + ell(0, -47, 5, 5, GOLD), d < 0, shadow=False, rot=rot)


def cat(x: float, y: float, s: float, mood: str = "smug", arms: Hands = DOWN, feet: Hands = ((-20, 0), (20, 0)), toes: tuple[int, int] = (-1, 1), *, look: tuple[float, float] = (0, 0),
        hatted: bool = True, lean: float = 0, nod: float = 0, front: str = "", flip: bool = False, rot: float = 0) -> str:
    """The cat on two legs in his boots, facing us, about 215 tall without the hat. lean: bends him at the hips."""
    out = stroke("M8 -80 Q76 -70 84 -118 Q88 -150 70 -160", FUR, 17) + stroke("M66 -84 l10 9 M78 -112 l15 1 M73 -138 l14 -5", FUR_D, 5)
    for hx, (fx, fy), d in zip((-15, 15), feet, toes):
        out += stroke(f"M{hx} -78 L{hx * .4 + fx * .6:g} {-78 * .4 + (fy - 20) * .6:g}", FUR_D, 24) + boot(fx, fy, math.degrees(math.atan2(hx - fx, fy + 78)), d)
    up = path("M-24 -146 Q-44 -100 -36 -74 Q0 -56 36 -74 Q44 -100 24 -146Z", FUR) + ell(0, -98, 21, 32, FUR_L) + stroke("M-37 -98 l12 3 M-37 -82 l12 1 M37 -98 l-12 3 M37 -82 l-12 1", FUR_D, 5)
    up += front
    for sgn, (hx, hy) in zip((-1, 1), arms):
        d_ = f"M{sgn * 25} -132 Q{(sgn * 25 + hx) / 2 + sgn * 16:g} {(-132 + hy) / 2 + 8:g} {hx} {hy}"
        up += stroke(d_, FUR_D, 22) + stroke(d_, FUR, 17) + ell(hx, hy, 12, 11, FUR_L)
    up += path("M-26 -142 Q0 -154 26 -142 L18 -118 L8 -128 L0 -110 L-8 -128 L-18 -118Z", "#fff") + f'<g transform="translate(0 -176) rotate({nod:g})">{cat_head(mood, look, hatted)}</g>'
    return group(x, y, s, out + f'<g transform="rotate({lean:g} 0 -76)">{up}</g>', flip, rot=rot)


def cat_sit(x: float, y: float, s: float, mood: str = "smug", look: tuple[float, float] = (0, 0), flip: bool = False) -> str:
    """The cat before the boots: an ordinary sitting cat, about 170 tall."""
    out = stroke("M30 -14 Q84 -6 80 -50", FUR, 16) + stroke("M72 -20 l7 11 M73 -38 l15 -1", FUR_D, 5) + path("M-24 -104 Q-52 -34 -44 -4 Q0 6 44 -4 Q52 -34 24 -104Z", FUR) + ell(0, -56, 20, 34, FUR_L)
    out += stroke("M-45 -44 l14 2 M-47 -28 l14 1 M45 -44 l-14 2 M47 -28 l-14 1", FUR_D, 5) + stroke("M-13 -58 V-10 M13 -58 V-10", FUR, 18) + ell(-14, -6, 15, 9, FUR_L) + ell(14, -6, 15, 9, FUR_L)
    return group(x, y, s, out + f'<g transform="translate(0 -128)">{cat_head(mood, look)}</g>', flip)


# ---------------------------------------------------------------- people
def boy(x: float, y: float, s: float, mood: str = "smile", arms: Hands = P_DOWN, front: str = "", fine: bool = False) -> str:
    """The miller's youngest son: patched green tunic, or the King's sky-blue suit (fine)."""
    if fine:
        trim = stroke("M0 -146 V-78", GOLD, 5) + "".join(ell(10, b, 4, 4, GOLD) for b in (-128, -110, -92)) + path("M-28 -152 Q0 -162 28 -152 L22 -132 L10 -140 L0 -126 L-10 -140 L-22 -132Z", "#fff") + stroke("M-38 -80 Q0 -72 38 -80", GOLD, 6)
        return person(x, y, s, robe=SKY, robe_d=SKY_D, hair="#7A4A2A", mood=mood, arms=arms, front=trim + front, legs="#F5E7C8", shoes=PLUM_D)
    patch = path("M6 -112 L28 -114 L29 -92 L8 -90Z", STRAW, flat=True) + stroke("M4 -106 h7 M14 -116 v7 M25 -118 v7 M32 -104 h-7 M12 -86 v-7 M24 -88 v-7", WOOD_D, 2.2) + stroke("M-36 -84 Q0 -76 36 -84", WOOD_D, 6)
    return person(x, y, s, robe="#6FA06A", robe_d="#4D7B52", hair="#7A4A2A", mood=mood, arms=arms, front=patch + front, legs="#A98A68")


def crown(x: float = 0, y: float = 0, s: float = 1, rot: float = 0) -> str:
    return group(x, y, s, path("M-28 -24 L-34 -58 L-16 -42 L0 -66 L16 -42 L34 -58 L28 -24 Q0 -32 -28 -24Z", GOLD) + ell(0, -38, 5, 6, RED) + ell(-17, -34, 4, 4, SKY) + ell(17, -34, 4, 4, SKY), shadow=False, rot=rot)


def king(x: float, y: float, s: float, mood: str = "smile", arms: Hands = P_DOWN, front: str = "", crowned: bool = True) -> str:
    fur = stroke("M-46 -14 Q0 -4 46 -14", "#fff", 13) + stroke("M0 -146 V-20", "#fff", 13) + "".join(ell(0, b, 2.4, 4, INK) for b in (-96, -72, -48, -28))
    return person(x, y, s, robe=PLUM, robe_d=PLUM_D, hair="#F4F1EC", beard="#FFFFFF", mood=mood, arms=arms, front=fur + front, hat=crown() if crowned else "")


def princess(x: float, y: float, s: float, mood: str = "smile", arms: Hands = P_DOWN, front: str = "") -> str:
    lace = path("M-28 -152 Q0 -162 28 -152 Q18 -134 0 -132 Q-18 -134 -28 -152Z", "#fff") + stroke("M-32 -102 Q0 -94 32 -102", GOLD, 6) + stroke("M-47 -18 Q0 -8 47 -18", "#FBD9CF", 9)
    tiara = path("M-20 -30 L-10 -42 L0 -52 L10 -42 L20 -30 Q0 -38 -20 -30Z", GOLD)
    return person(x, y, s, robe=CORAL, robe_d=CORAL_D, hair="#4A2C2A", style="bun", skin="#E4AD84", mood=mood, arms=arms, front=lace + front, hat=tiara)


def eldest(x: float, y: float, s: float, mood: str = "smile", arms: Hands = P_DOWN) -> str:
    return person(x, y, s, robe="#B8603C", robe_d="#8C4429", hair=CREAM, style="cap", mood=mood, arms=arms, legs="#6B5A4E", apron=CREAM)


def second(x: float, y: float, s: float, mood: str = "smile", arms: Hands = P_DOWN) -> str:
    return person(x, y, s, robe="#D9A032", robe_d="#A87618", hair="#4E3324", mood=mood, arms=arms, legs="#5A6A84")


def reaper(i: int, x: float, y: float, s: float, mood: str = "happy", arms: Hands = P_DOWN, front: str = "") -> str:
    """One of the three people cutting the wheat, in a straw hat."""
    robe, dark, skin, hair = (("#C9574A", "#9C3D34", SKIN, "#5A3524"), ("#5E86B8", "#42658F", "#C98D60", "#2F2320"), ("#7FA562", "#5D8045", "#E4AD84", "#A8602E"))[i]
    brim = path("M-24 -22 Q-24 -54 0 -54 Q24 -54 24 -22Z", "#F6DA8C") + stroke("M-23 -28 Q0 -36 23 -28", robe, 6) + path("M-52 -16 Q0 -42 52 -16 Q0 -26 -52 -16Z", "#E3B85A")
    return person(x, y, s, robe=robe, robe_d=dark, hair=hair, skin=skin, mood=mood, arms=arms, front=front, legs="" if i == 2 else "#8A7358", apron=CREAM if i == 2 else "", hat=brim)


# ---------------------------------------------------------------- the ogre, three ways
def kerchief(x: float, y: float, s: float) -> str:
    return group(x, y, s, path("M-50 -14 Q0 8 50 -14 L42 10 Q22 20 14 20 L0 48 L-14 20 Q-22 20 -42 10Z", TEAL) + "".join(ell(a, b, 4.4, 4.4, "#FFE08A") for a, b in ((-32, 4), (-14, 9), (14, 9), (32, 4), (0, 28))), shadow=False)


def ogre_head(mood: str = "grump", look: tuple[float, float] = (0, 0)) -> str:
    """A big square-jawed head centred on (0, 0), about 150 wide. mood: grump or cross (shouting)."""
    out = path("M-60 -30 Q-84 -84 -44 -70 Q-40 -106 -8 -80 Q14 -112 34 -78 Q74 -94 60 -30Z", "#C4562F") + ell(-68, 0, 16, 20, OGRE_D) + ell(68, 0, 16, 20, OGRE_D)
    out += path("M-56 -44 Q0 -72 56 -44 Q66 0 72 34 Q60 76 0 76 Q-60 76 -72 34 Q-66 0 -56 -44Z", OGRE)
    out += "".join(ell(a, -10, 14, 13, "#fff") + ell(a + look[0], -10 + look[1], 6, 6, INK) + ell(a + look[0] + 2, -12 + look[1], 2, 2, "#fff") for a in (-26, 26))
    out += stroke("M-46 -34 L-12 -24 M46 -34 L12 -24", "#8E3B1E", 11) + ell(-46, 20, 10, 7, CHEEK, .4) + ell(46, 20, 10, 7, CHEEK, .4) + ell(0, 10, 19, 15, OGRE_D)
    if mood == "cross":
        return out + path("M-34 34 Q0 28 34 34 Q36 64 0 66 Q-36 64 -34 34Z", "#7A2630") + path("M-26 60 L-20 42 L-12 63Z M26 60 L20 42 L12 63Z", "#fff", flat=True)
    return out + stroke("M-32 50 Q0 36 32 50", INK, 4.4) + path("M-26 47 L-21 30 L-13 43Z M26 47 L21 30 L13 43Z", "#fff", flat=True)


def ogre(x: float, y: float, s: float, look: tuple[float, float]) -> str:
    """The whole ogre, hands on hips, about 330 tall."""
    out = stroke("M-36 -70 V-20 M36 -70 V-20", OGRE_D, 42) + ell(-42, -10, 40, 16, OGRE) + ell(42, -10, 40, 16, OGRE)
    out += path("M-56 -200 Q-104 -130 -92 -56 L-60 -66 L-30 -50 L0 -66 L30 -50 L60 -66 L92 -56 Q104 -130 56 -200Z", "#9A6B3E") + stroke("M-94 -98 Q0 -78 94 -98", WOOD_D, 15) + rect(-17, -106, 34, 28, GOLD)
    for a in (-1, 1):
        out += stroke(f"M{a * 60} -182 Q{a * 140} -150 {a * 84} -104", OGRE_D, 36) + stroke(f"M{a * 60} -182 Q{a * 140} -150 {a * 84} -104", OGRE, 29) + ell(a * 82, -102, 19, 17, OGRE)
    return group(x, y, s, out + kerchief(0, -190, 1.3) + f'<g transform="translate(0 -254)">{ogre_head("grump", look)}</g>')


def mouse(x: float, y: float, s: float, asleep: bool = False, look: float = 0, flip: bool = False) -> str:
    """The ogre as a tiny brown mouse sitting up, about 100 tall."""
    fur, dark = "#B98A62", "#8E633F"
    out = stroke("M18 -8 Q60 4 62 -26", "#D9A09A", 5) + ell(0, -26, 25, 27, fur) + ell(0, -22, 15, 18, "#F3DEC3") + ell(-12, -3, 11, 6, "#E9B0A6") + ell(12, -3, 11, 6, "#E9B0A6")
    out += "".join(ell(a * 27, -86, 19, 19, fur) + ell(a * 27, -86, 12, 12, "#EDB4AA") for a in (-1, 1)) + ell(0, -64, 29, 25, fur) + stroke("M-16 -84 L-7 -81 M16 -84 L7 -81", "#8E3B1E", 5)
    out += stroke("M-17 -67 q6 5 12 0 M5 -67 q6 5 12 0", INK, 3) if asleep else "".join(ell(a + look * .5, -68, 5, 5.6, INK) + ell(a + 1.6 + look * .5, -70, 1.7, 1.7, "#fff") for a in (-11, 11))
    out += ell(0, -57, 5, 4, "#D9707A") + stroke("M-6 -50 q6 5 12 0", INK, 2.4) + stroke("M-14 -57 l-20 -3 M-14 -53 l-19 4 M14 -57 l20 -3 M14 -53 l19 4", dark, 1.8) + kerchief(0, -40, .46)
    return group(x, y, s, out + stroke("M-19 -32 L-9 -22 M19 -32 L9 -22", dark, 7), flip)


# ---------------------------------------------------------------- animals, coach, buildings
def steed(x: float, y: float, s: float, horse: bool = True, flip: bool = False) -> str:
    """A white horse, or the grey donkey, side-on with its face turned to us, about 210 tall."""
    coat, dark, light = ("#FBF6EC", "#CDBFAE", "#F2D9C6") if horse else ("#A79C95", "#756A64", "#F0E6DA")
    out = stroke("M-62 -94 Q-94 -84 -84 -40", GOLD_D if horse else coat, 15 if horse else 8) + stroke("M-34 -60 V-8 M46 -60 V-8", dark, 15) + stroke("M-52 -60 V-7 M28 -60 V-7", coat, 16)
    out += stroke("M46 -94 L74 -134", coat, 38) + ell(-6, -84, 66, 35, coat) + stroke("M-57 -3 h10 M23 -3 h10 M-39 -3 h10 M41 -3 h10", INK, 7)
    if horse:
        out += stroke("M30 -112 Q36 -150 60 -170", GOLD_D, 15) + stroke("M22 -56 Q46 -76 48 -112", RED, 8)
    ear = 52 if horse else 80
    head = "".join(path(f"M{a * 6} -20 Q{a * 8} {-ear * .8:g} {a * 24} {-ear} Q{a * 36} {-ear * .6:g} {a * 25} -12Z", coat) + path(f"M{a * 13} -24 Q{a * 14} {-ear * .7:g} {a * 23} {-ear * .85:g} Q{a * 29} {-ear * .55:g} {a * 21} -20Z", "#E9B7A6", flat=True) for a in (-1, 1))
    head += ell(0, 0, 27, 32, coat) + path("M-12 -28 Q-2 -48 4 -34 Q14 -42 12 -20 Q0 -6 -12 -28Z", GOLD_D if horse else dark, flat=True) + ell(0, 28, 23, 18, light) + ell(-8, 25, 3, 4, dark) + ell(8, 25, 3, 4, dark)
    head += stroke("M-8 36 q8 6 16 0", INK, 2.8) + "".join(ell(a, -4, 5, 6, INK) + ell(a + 1.6, -6, 1.7, 1.7, "#fff") for a in (-13, 13))
    return group(x, y, s, out + f'<g transform="translate(80 -140)">{head}</g>', flip)


def coach(x: float, y: float, s: float, inside: str = "", flip: bool = False) -> str:
    """The King's plum and gold coach and its white horse, driving right. inside: figures seen at the window."""
    out = stroke("M100 -74 L196 -92", WOOD_D, 9) + rect(-112, -212, 224, 130, "#3E2447") + inside
    out += path("M-122 -132 H122 Q124 -70 84 -58 H-84 Q-124 -70 -122 -132Z", PLUM) + stroke("M-118 -130 H118", GOLD, 9) + stroke("M-108 -206 V-134 M108 -206 V-134", GOLD, 10)
    out += path("M-136 -204 Q-110 -246 0 -248 Q110 -246 136 -204Z", PLUM_D) + stroke("M-134 -205 H134", GOLD, 8) + crown(0, -218, .8) + path("M-26 -104 L0 -116 L26 -104 L20 -80 L0 -70 L-20 -80Z", GOLD)
    for a in (-78, 78):
        spokes = " ".join(f"M{a} -34 L{a + 30 * math.cos(k * math.pi / 4):.0f} {-34 + 30 * math.sin(k * math.pi / 4):.0f}" for k in range(8))
        out += f'<circle cx="{a}" cy="-34" r="33" fill="none" stroke="{GOLD_D}" stroke-width="9"/>' + stroke(spokes, GOLD, 5) + ell(a, -34, 8, 8, RED)
    return group(x, y, s, out, flip) + steed(x + (-1 if flip else 1) * 250 * s, y, s * .95, flip=flip)


def tower(x: float, y: float, w: float, h: float, wall: str, roof: str, lit: str) -> str:
    out = rect(x - w / 2, y - h, w, h, wall) + f'<rect x="{x + w * .2:g}" y="{y - h + 3:g}" width="{w * .3 - 2:g}" height="{h - 5:g}" fill="#2B2350" opacity=".12"/>'
    out += path(f"M{x - w * .7:g} {y - h + 4:g} L{x:g} {y - h - w * 1.5:g} L{x + w * .7:g} {y - h + 4:g}Z", roof) + path(f"M{x:g} {y - h - w * 1.5:g} L{x + w * .7:g} {y - h + 4:g} H{x + w * .12:g}Z", "#1B1B33", flat=True).replace("/>", ' opacity=".18"/>')
    return out + path(f"M{x - 8:g} {y - h + 52:g} V{y - h + 30:g} Q{x:g} {y - h + 16:g} {x + 8:g} {y - h + 30:g} V{y - h + 52:g}Z", lit, flat=True)


def castle(x: float, y: float, s: float, wall: str = STONE, roof: str = "#4A5E94", lit: str = "#54466B", gate: str = "#3B2A44") -> str:
    """Five towers and a gate, about 380 wide and 330 tall."""
    out = tower(-74, 0, 62, 210, wall, roof, lit) + tower(74, 0, 62, 210, wall, roof, lit) + tower(0, 0, 76, 230, wall, roof, lit)
    out += path("M-150 0 V-122 h22 v14 h22 v-14 h22 v14 h22 v-14 h22 v14 h22 v-14 h36 v14 h22 v-14 h22 v14 h22 v-14 h22 v14 h22 v-14 h22 V0Z", wall)
    out += tower(-154, 0, 66, 160, wall, roof, lit) + tower(154, 0, 66, 160, wall, roof, lit) + path("M-36 0 V-58 Q0 -104 36 -58 V0Z", gate) + stroke("M-36 0 V-58 Q0 -104 36 -58 V0", GOLD_D, 6)
    return group(x, y, s, out)


def mill(x: float, y: float, s: float) -> str:
    out = path("M-58 0 L-40 -190 H40 L58 0Z", "#F4E3C2") + path("M12 0 L10 -190 H40 L58 0Z", "#DCC49A", flat=True) + path("M-54 -186 Q0 -266 54 -186Z", "#B5603F") + path("M-20 0 V-52 Q0 -78 20 -52 V0Z", WOOD_D) + rect(-13, -140, 26, 30, SKY_D)
    sail = path("M6 -20 H36 V-124 H6Z", CREAM) + stroke("M6 -46 H36 M6 -72 H36 M6 -98 H36", WOOD, 3) + stroke("M4 0 V-128", WOOD_D, 7)
    return group(x, y, s, out + "".join(f'<g transform="translate(0 -196) rotate({r})">{sail}</g>' for r in (24, 114, 204, 294)) + ell(0, -196, 9, 9, GOLD))


# ---------------------------------------------------------------- things
def carrot(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    return group(x, y, s, stroke("M0 0 L-10 -24 M0 0 L0 -28 M0 0 L10 -24", "#4E8F45", 6) + path("M-11 0 Q0 -8 11 0 Q8 26 0 44 Q-8 26 -11 0Z", "#F0812F") + stroke("M-8 10 h8 M8 18 h-7", "#C65E17", 2.4), shadow=False, rot=rot)


def bag(x: float, y: float, s: float, filling: str = "") -> str:
    """The cat's bag, open at the top. The rim is at (0, -84)."""
    out = ell(0, -84, 38, 12, "#7D5B3A") + filling + path("M-40 -86 Q0 -66 40 -86 Q62 -20 40 -2 Q0 8 -40 -2 Q-62 -20 -40 -86Z", "#D3A873")
    return group(x, y, s, out + stroke("M-40 -76 Q0 -56 40 -76", RED_D, 6), shadow=False)


def rabbit_head(x: float, y: float, s: float) -> str:
    out = "".join(path(f"M{a * 4} -18 Q{a * 4} -70 {a * 18} -76 Q{a * 32} -60 {a * 20} -12Z", "#E8DCCB") + stroke(f"M{a * 13} -28 L{a * 17} -58", "#E9A9A0", 7) for a in (-1, 1))
    out += ell(0, 0, 30, 27, "#E8DCCB") + ell(-14, 10, 11, 9, "#fff") + ell(14, 10, 11, 9, "#fff") + stroke("M-18 -5 q6 -8 12 0 M6 -5 q6 -8 12 0", INK, 3.4) + ell(0, 5, 4.6, 3.6, "#D9707A")
    return group(x, y, s, out + ell(0, 13, 5, 4, LIP) + path("M-6 12 L6 12 L5 26 Q0 30 -5 26Z", "#F0812F", flat=True), shadow=False)


def pumpkin(x: float, y: float, r: float) -> str:
    out = ell(-r * .5, 0, r * .55, r * .82, "#E07B22") + ell(r * .5, 0, r * .55, r * .82, "#E07B22") + ell(0, 0, r * .55, r * .88, "#F3973A")
    return stroke(f"M{x} {y - r * .8:g} q4 -18 20 -22", "#5E7D3A", 12) + group(x, y, 1, out)


def strawberry(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M-14 -18 Q0 -26 14 -18 Q14 -4 0 6 Q-14 -4 -14 -18Z", "#E23B45") + stroke("M-5 -12 v2 M5 -12 v2 M0 -4 v2", "#FFE08A", 2.6) + path("M-13 -20 L-5 -17 L0 -28 L5 -17 L13 -20 Q0 -10 -13 -20Z", "#4E8F45"), shadow=False)


def cake_hat(x: float, y: float, s: float, rot: float = 0) -> str:
    """The King's spare hat: three layers, like a cake."""
    out = ell(0, 0, 50, 11, "#F2A9B8") + path("M-34 0 V-22 H34 V0 Q0 8 -34 0Z", CREAM) + path("M-26 -20 V-40 H26 V-20 Q0 -14 -26 -20Z", "#F2A9B8") + path("M-17 -38 V-56 H17 V-38 Q0 -34 -17 -38Z", CREAM)
    return group(x, y, s, out + stroke("M-32 -14 q8 9 16 0 q8 9 16 0 q8 9 16 0 q8 9 16 0", GOLD, 4) + ell(0, -62, 9, 9, RED), shadow=False, rot=rot)


def candle(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, ell(0, -56, 46, 46, "#FFE08A", .28) + rect(-7, -40, 14, 40, CREAM) + path("M0 -72 Q13 -52 0 -44 Q-13 -52 0 -72Z", "#FF9F3A") + path("M0 -62 Q6 -52 0 -47 Q-6 -52 0 -62Z", "#FFF0A8") + ell(0, 0, 20, 6, GOLD_D), shadow=False)


def word(x: float, y: float, text: str, size: int = 44, rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{RED_D}" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


# ---------------------------------------------------------------- places
def land(near: str = GREEN, far: str = STRAW, road: bool = True) -> list[str]:
    out = [torn("M-20 372 Q160 306 330 350 Q540 300 820 356 V640 H-20Z", far), torn("M-20 432 Q230 398 440 424 Q640 446 820 416 V640 H-20Z", near)]
    return out + ([path("M-20 552 Q220 506 420 532 Q620 556 820 522 V580 Q620 604 420 584 Q220 556 -20 604Z", "#F0DDB0")] if road else [])


def tree(x: float, y: float, s: float = 1, fruit: bool = False, col: str = "#5F9A5A") -> str:
    out = stroke("M0 0 V-80", WOOD_D, 18) + ell(-30, -100, 40, 36, col) + ell(30, -104, 40, 36, col) + ell(0, -136, 44, 40, col)
    return group(x, y, s, out + ("".join(ell(a, b, 8, 8, RED) for a, b in ((-40, -98), (-10, -146), (20, -120), (44, -98), (-8, -100))) if fruit else ""))


def wheat(y: float, x0: int = 0, x1: int = 800, step: int = 22, h: int = 64) -> str:
    """A standing row of wheat."""
    xs = range(x0, x1, step)
    return stroke(" ".join(f"M{x} {y} Q{x + 3} {y - h / 2:g} {x + (x * 7 % 11) - 5} {y - h}" for x in xs), STRAW_D, 4) + "".join(ell(x + (x * 7 % 11) - 5, y - h - 8, 6, 15, "#F8D878") for x in xs)


def arch(x: float, y: float, w: float, h: float, glass: str, view: str = "", frame: str = GOLD_D) -> str:
    """A round-topped window standing on (x, y)."""
    d = f"M{x - w / 2:g} {y:g} V{y - h + w / 2:g} Q{x - w / 2:g} {y - h:g} {x:g} {y - h:g} Q{x + w / 2:g} {y - h:g} {x + w / 2:g} {y - h + w / 2:g} V{y:g}Z"
    return path(d, glass) + view + stroke(d, frame, 11)


def hall(wall: str, dark: str, floor: str, tile: str) -> list[str]:
    """A great room: a panelled wall and a floor of big tiles running away from us."""
    lines = " ".join(f"M{400 + k * 70} 440 L{400 + k * 190} 600" for k in range(-6, 7))
    return [f'<rect width="800" height="446" fill="{wall}"/>', stroke("M0 330 H800", dark, 6) + stroke(" ".join(f"M{a} 336 V440" for a in range(40, 800, 90)), dark, 4), torn("M-20 446 H820 V640 H-20Z", floor), stroke(lines + " M0 486 H800 M0 540 H800", tile, 4)]


def cottage_room(wall: str = "#F1D9AC") -> list[str]:
    return [f'<rect width="800" height="470" fill="{wall}"/>', stroke("M0 40 H800", WOOD_D, 30) + stroke("M120 50 V470 M690 50 V470", WOOD, 24), torn("M-20 466 H820 V640 H-20Z", "#B98455"), stroke("M0 512 H800 M0 558 H800", "#8D5F39", 4)]


# ---------------------------------------------------------------- pages
svg(1, "Puss in Boots",
    "A slate-grey tabby cat stands proudly on two legs on a country road, one paw on his hip. He wears tall red boots and a plum hat with a gold feather. Behind him are gold fields, a windmill and a castle with blue roofs.", DAY,
    [sun(96, 84, 40), cloud(250, 70, .8), cloud(700, 66, .7)] + land() + [mill(140, 430, .95), castle(650, 420, .72), wheat(470, 6, 250), wheat(476, 560, 800),
     cat(400, 584, 2.05, "smug", ((-33, -86), (60, -122)), ((-24, 0), (28, 0)), look=(3, 0)), tufts([(60, 590), (180, 584), (640, 590), (750, 584)], GREEN_D)])

svg(2, "Mill, donkey, cat",
    "Three brothers stand in front of a windmill. The eldest, in a white cap and apron, waves beside the mill. The second has his hand on a grey donkey. The youngest, in a patched green tunic, holds a tabby cat in his arms and looks sad.", DAY,
    [sun(700, 80, 40), cloud(420, 80, .8)] + land() + [mill(150, 470, 1.5), eldest(222, 556, 1.05, "happy", ((-46, -88), (56, -196))), steed(442, 560, 1.0, False, True), second(536, 572, 1.05, "happy", ((-58, -112), (46, -88))),
     boy(696, 580, 1.12, "sad", ((-22, -78), (24, -78)), cat_sit(0, -66, .56, "smug", (-3, 0)))])

svg(3, "What can I do with a cat?",
    "At sunset the youngest son leans on a stone wall, looking sad. The tabby cat sits up very straight on the wall beside him and talks to him.", DUSK,
    [sun(430, 230, 46), cloud(180, 90, .9, "#FFE3CF")] + land("#7E9A5C", "#D99A4E", False) + [mill(96, 420, .7), boy(270, 640, 1.9, "sad", ((-62, -84), (62, -84))),
     group(0, 0, 1, rect(-20, 470, 840, 150, STONE) + stroke("M-10 520 H810 M-10 570 H810 M90 474 V518 M250 474 V518 M420 474 V518 M600 474 V518 M170 524 V568 M340 524 V568 M520 524 V568 M700 524 V568", STONE_D, 5)),
     ell(152, 474, 18, 14, SKIN) + ell(388, 474, 18, 14, SKIN), cat_sit(560, 472, 1.75, "talk", (-5, 0))])

svg(4, "Boots!",
    "In the cottage the cat struts across the floor on two legs in shiny red boots, one boot high in the air. He holds the brim of his new plum hat. The boy claps, and a flowerpot lies tipped over on the floor.", DAY,
    cottage_room() + [arch(265, 270, 130, 170, "#A8DBF0", cloud(262, 190, .5)), rect(500, 120, 150, 12, WOOD_D) + "".join(rect(a, 84, 26, 36, c) for a, c in ((516, SKY), (556, CORAL), (598, GREEN))),
     boy(196, 566, 1.35, "happy", ((-12, -124), (14, -124))), cat(486, 574, 1.55, "smug", ((-33, -86), (74, -204)), ((-14, 0), (62, -26)), (1, 1), look=(4, 0)),
     group(676, 566, 1, stroke("M0 -60 Q8 -84 -2 -98", "#4E8F45", 6) + ell(-2, -104, 14, 14, CORAL) + ell(-2, -104, 5, 5, GOLD) + path("M-28 -54 H28 L19 0 H-19Z", "#C4633C") + rect(-33, -66, 66, 17, "#A34E2C"), rot=78), word(706, 452, "Stomp!", 46, 8)])

svg(5, "That was not the plan",
    "In a vegetable garden the cat, in his hat and red boots, holds his bag open and stares into it. A fat rabbit sits inside, happily chewing a carrot. Five green carrot tops lie on the ground.", DAY,
    [sun(110, 90, 40), cloud(640, 80, .9)] + land("#9CBF62", "#7FB07A", False) + [stroke("M0 400 H800 M0 366 H800", CREAM, 10) + stroke(" ".join(f"M{a} 420 V340" for a in range(20, 800, 60)), CREAM, 14),
     torn("M-20 470 Q400 446 820 474 V640 H-20Z", "#8A5F3E"), *[ell(a, b - 14, 30, 24, "#5F9A5A") + ell(a, b - 16, 18, 16, "#9CCB7A") for a, b in ((60, 480), (150, 474), (650, 476), (740, 480))],
     cat(330, 574, 1.6, "oh", ((40, -116), (96, -116)), look=(5, 5)), bag(440, 556, 1.6, rabbit_head(0, -112, 1.0)), ell(388, 400, 17, 15, FUR_L) + ell(494, 400, 17, 15, FUR_L),
     *[stroke(f"M{a} {b} l-12 -22 M{a} {b} v-28 M{a} {b} l12 -22", "#79C257", 7) + ell(a, b, 9, 6, "#F0812F") for a, b in ((80, 566), (166, 582), (560, 586), (640, 560), (724, 584))]])

svg(6, "A great big bow",
    "In a palace room the cat bends low in a big bow, holding his plum hat up behind him. In front of him is a bag of carrots. The King, in a plum robe and gold crown, stands before his throne and looks surprised.", DAY,
    hall("#BFE0EE", "#8FBFD8", "#F6E7C4", "#DDC08A") + [arch(120, 300, 110, 200, "#FFF3D2"), arch(330, 300, 110, 200, "#FFF3D2"), path("M440 0 H800 V60 Q760 130 700 60 Q640 130 580 60 Q520 130 440 60Z", RED),
     group(622, 520, 1, rect(-120, -26, 240, 40, RED_D) + path("M-92 -20 V-330 Q0 -410 92 -330 V-20Z", GOLD) + path("M-70 -60 V-310 Q0 -370 70 -310 V-60Z", RED)), king(622, 512, 1.35, "oh", ((-62, -100), (62, -100))),
     cat(210, 570, 1.5, "smug", ((-86, -150), (74, -139)), ((-26, 0), (24, 0)), (1, 1), hatted=False, lean=52, nod=-34, look=(5, -4), front=hat(-92, -128, .9, -30)), bag(396, 588, 1.0, carrot(-14, -94, 1, 170) + carrot(4, -100, 1, 184) + carrot(22, -94, 1, 195))])

svg(7, "A pumpkin for the King",
    "At sunset the cat in his red boots pushes an enormous orange pumpkin up a steep green hill. At the top stands the King's white palace with gold roofs.", GOLDEN,
    [sun(130, 130, 50), cloud(360, 70, .8, "#FFF3D8"), torn("M-20 430 Q200 380 420 430 V640 H-20Z", "#D99A4E"), castle(664, 236, .62, CREAM, GOLD, "#C9A2C9", PLUM), torn("M-20 590 Q300 520 500 330 Q600 236 820 226 V640 H-20Z", GREEN),
     path("M60 640 Q330 560 520 374 Q610 280 664 236 L690 236 Q640 300 560 400 Q400 570 210 640Z", "#F0DDB0"), pumpkin(516, 344, 96), cat(300, 556, 1.2, "oh", ((92, -168), (92, -134)), ((-52, 6), (14, -4)), (1, 1), lean=20, look=(5, -3)),
     stroke("M210 300 l-20 -12 M222 272 l-14 -20", "#7FC4E8", 7)])

svg(8, "Who is the Marquis?",
    "At night, in a little bedroom, the boy sits up in bed under a patchwork blanket and looks surprised. The cat, in his hat and boots, stands beside the bed with one paw raised. A candle burns on a stool and stars shine at the window.", NIGHT,
    cottage_room("#8B7AA8") + [arch(400, 262, 150, 170, "#232B5E", "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in ((360, 170), (380, 220), (436, 210))) + ell(420, 158, 18, 18, "#FFF1BE"), WOOD_D),
     group(0, 0, 1, rect(40, 270, 30, 300, WOOD_D) + rect(60, 330, 130, 120, CREAM, 24)), boy(200, 560, 1.35, "oh", ((-50, -100), (50, -100))),
     group(0, 0, 1, path("M66 440 Q240 416 420 446 V556 H66Z", SKY) + "".join(rect(a, b, 58, 48, c) for a, b, c in ((82, 448, CORAL), (206, 446, GOLD), (330, 454, CORAL), (144, 498, GREEN), (268, 500, CREAM)))) + rect(60, 546, 352, 26, WOOD_D) + rect(408, 390, 26, 184, WOOD_D),
     group(494, 580, 1, rect(-42, -92, 84, 14, WOOD) + stroke("M-30 -80 L-36 0 M30 -80 L36 0", WOOD_D, 11)), candle(494, 488, 1.1), cat(650, 578, 1.45, "smug", ((-60, -164), (33, -86)), look=(-5, 0))])

svg(9, "Help! Help!",
    "The boy stands up to his chest in a blue river. On the bank the cat throws both arms in the air and shouts. A green sleeve sticks out from under a big stone, and the King's plum coach is coming along the road behind.", DAY,
    [cloud(120, 80, .8), cloud(480, 64, .7), sun(700, 80, 38), torn("M-20 330 Q220 280 420 316 Q620 280 820 320 V640 H-20Z", STRAW), torn("M-20 380 Q300 350 820 376 V640 H-20Z", GREEN), path("M-20 380 Q300 350 820 372 V412 Q300 392 -20 420Z", "#F0DDB0"),
     tree(52, 372, .9), coach(170, 394, .62, king(0, -64, .52, "oh")), word(300, 170, "Help! Help!", 54, -5), cat(586, 508, 1.3, "talk", UP, look=(-5, -1)),
     group(712, 484, 1, path("M-62 6 Q-70 -60 -20 -76 Q50 -84 66 -30 Q74 4 60 8Z", STONE) + stroke("M-40 -36 Q-20 -58 8 -58", "#DAD2E2", 6)), path("M684 478 Q712 466 736 480 L760 512 L732 526 L712 500 Q698 498 684 500Z", "#6FA06A") + stroke("M732 520 L756 508", "#4D7B52", 7),
     torn("M-20 496 Q200 470 400 508 Q600 540 820 532 V640 H-20Z", "#7CCBE6"), person(320, 690, 1.3, robe=SKIN, robe_d="#D9A27C", hair="#7A4A2A", mood="oh", arms=((-66, -122), (66, -122))),
     torn("M-20 548 Q200 526 400 546 Q600 566 820 556 V640 H-20Z", SKY), stroke("M120 572 h70 M330 584 h90 M560 580 h70", "#fff", 5, .8)])

svg(10, "A hat like a cake",
    "Beside the plum coach the boy wears a sky-blue suit with gold buttons and laughs. The princess, in a coral dress, holds out a tall pink and cream hat. The King claps his hands. Far away on the hill marches the cat.", DAY,
    [cloud(330, 70, .8), sun(560, 76, 36)] + land() + [group(100, 540, 1.35, rect(-112, -212, 224, 130, "#3E2447") + path("M-122 -132 H122 Q124 -70 84 -58 H-84 Q-124 -70 -122 -132Z", PLUM) + stroke("M-118 -130 H118", GOLD, 9) + stroke("M-108 -206 V-134 M108 -206 V-134", GOLD, 10) + path("M-136 -204 Q-110 -246 0 -248 Q110 -246 136 -204Z", PLUM_D) + stroke("M-134 -205 H134", GOLD, 8)
     + "".join(f'<circle cx="{a}" cy="-34" r="33" fill="none" stroke="{GOLD_D}" stroke-width="9"/>' + stroke(f"M{a - 30} -34 h60 M{a} -64 v60 M{a - 21} -55 l42 42 M{a + 21} -55 l-42 42", GOLD, 5) + ell(a, -34, 8, 8, RED) for a in (-78, 78))),
     cat(738, 364, .4, "smug", ((-33, -86), (50, -120)), ((-14, 0), (56, -22)), (1, 1)), king(212, 572, 1.2, "happy", ((-14, -112), (14, -112))), princess(388, 580, 1.2, "happy", ((-46, -88), (72, -138)), cake_hat(82, -146, .92)), boy(604, 582, 1.24, "happy", ((-58, -126), (46, -88)), fine=True)])

svg(11, "A dance in boots",
    "In a gold wheat field the cat dances on top of a round haystack, one red boot kicked out and both arms up. Three people in straw hats laugh and clap around him.", DAY,
    [sun(110, 84, 42), cloud(640, 80, .9), torn("M-20 330 Q300 270 820 330 V640 H-20Z", GREEN_D), torn("M-20 380 Q400 350 820 384 V640 H-20Z", STRAW), wheat(450, 4, 800, 20), torn("M-20 470 Q400 440 820 474 V640 H-20Z", "#F3D27E"),
     group(410, 530, 1, path("M-120 0 Q-124 -130 0 -146 Q124 -130 120 0 Q0 14 -120 0Z", "#E9B94A") + stroke("M-90 -20 L-70 -90 M-50 -10 L-36 -110 M0 -8 V-124 M50 -10 L36 -110 M90 -20 L70 -90", STRAW_D, 5) + stroke("M-116 -52 Q0 -30 116 -52", WOOD, 8)),
     cat(410, 392, 1.35, "happy", ((-72, -170), (68, -176)), ((-10, 0), (78, -40)), (-1, 1), rot=-4), reaper(0, 130, 572, 1.25, arms=((-12, -122), (14, -122))), reaper(1, 666, 578, 1.25, arms=((-14, -122), (12, -122))), reaper(2, 262, 592, 1.0, arms=((-52, -190), (52, -190))), tufts([(530, 586), (440, 580), (40, 590)], STRAW_D)])

svg(12, "Whose field is this?",
    "The King's plum coach rolls along the road. In its window sit the boy, whose cheeks are bright pink, the princess and the King. Behind it three people in straw hats wave from the gold wheat. Two white geese stand by the road.", DAY,
    [cloud(140, 70, .8), sun(700, 74, 36), torn("M-20 250 Q300 200 820 250 V640 H-20Z", GREEN)] + [tree(a, 268 + (a % 3) * 4, .62, True) for a in (40, 130, 680, 770)] + [torn("M-20 300 Q400 266 820 304 V640 H-20Z", STRAW),
     *[reaper(i, a, 372, .72, arms=P_UP) for i, a in ((0, 74), (1, 530), (2, 624))], wheat(404, 4, 800, 20, 70), torn("M-20 410 Q400 390 820 414 V640 H-20Z", GREEN), path("M-20 470 H820 V566 H-20Z", "#F0DDB0"),
     coach(276, 540, 1.38, king(-66, -66, .52, "happy") + princess(2, -66, .52, "happy") + boy(68, -66, .52, "smile", fine=True) + ell(57, -157, 6, 5, "#F0476B", .75) + ell(79, -157, 6, 5, "#F0476B", .75)),
     *[group(a, b, .8, stroke("M-6 -6 V8 M8 -6 V8", "#F0812F", 5) + path("M-44 -50 Q-20 -10 16 -8 Q40 -14 30 -44 Q0 -56 -44 -50Z", "#fff") + stroke("M24 -36 Q40 -60 30 -84", "#fff", 15) + ell(32, -88, 13, 11, "#fff") + path("M42 -92 L60 -86 L42 -82Z", "#F0812F") + ell(35, -91, 2.6, 2.6, INK)) for a, b in ((650, 588), (738, 592))]])

svg(13, "The ogre at the end of the road",
    "An enormous ogre with green skin, wild orange hair and a teal spotted neckerchief stands with his hands on his hips in front of his castle, frowning down. The cat, tiny beside him, holds his hat and looks up.", [(0, "#6E7FB5"), (1, "#F6CFA0")],
    [cloud(90, 80, .9, "#E8DDF0"), cloud(740, 60, .8, "#E8DDF0"), torn("M-20 400 Q200 360 820 396 V640 H-20Z", "#7C8F62"), castle(500, 480, 1.35, "#A79BB6", "#4D3E6E"), torn("M-20 486 Q300 460 820 490 V640 H-20Z", "#93A266"), path("M300 640 Q420 540 400 480 H620 Q640 560 760 640Z", "#DCC9A6"),
     ogre(520, 584, 1.62, (-7, 5)), cat(170, 578, .82, "oh", ((-33, -86), (56, -112)), look=(5, -5), hatted=False, front=hat(66, -88, .8, 12)), tufts([(60, 580), (260, 590), (760, 588)], "#6A7B45")])

svg(14, "ROAR!",
    "In the castle hall a huge lion with a rust-red mane and a teal spotted neckerchief rears up with both paws raised and roars. The cat leaps back with his arms in the air, and his plum hat flies off.", DAY,
    hall("#8C7CA6", "#6C5C88", "#CDBBA4", "#A8947C") + [arch(110, 290, 110, 210, "#FFE1A0"), path("M640 0 H730 V200 L685 160 L640 200Z", TEAL), beast("lion", 540, 584, 2.15, "roar", -4, paws="up").replace("M-78 -158 v-6 M-70 -161 v-6 M-62 -158 v-6 M78 -158 v-6 M70 -161 v-6 M62 -158 v-6", "M0 -120 v-6"), kerchief(540, 372, 1.7), group(540, 584, 2.15, "".join(stroke(f"M{a * 38} -86 Q{a * 78} -70 {a * 92} -104", "#E9AE4E", 25) + ell(a * 93, -110, 18, 16, "#E9AE4E") + stroke(f"M{a * 93 - 9} -121 v-9 M{a * 93} -124 v-9 M{a * 93 + 9} -121 v-9", "#FFF6E2", 4.5) for a in (-1, 1)), shadow=False),
     cat(170, 540, 1.25, "oh", UP, ((-46, -8), (40, -22)), look=(5, -2), hatted=False, rot=-12), hat(96, 246, 1.1, -32), word(330, 92, "ROAR!", 84, -6), stroke("M250 200 l-34 -10 M256 236 l-36 6 M264 164 l-28 -24", "#fff", 8)])

svg(15, "Boots are no good on a roof",
    "High up on a steep blue roof the cat clings to a chimney with both arms while his red boots slide away beneath him. Far below are gold fields and the King's tiny coach on the road.", GOLDEN,
    [sun(690, 96, 44), cloud(520, 180, .7, "#FFF6E0"), torn("M-20 420 Q300 350 820 380 V640 H-20Z", STRAW), torn("M-20 470 Q400 430 820 450 V640 H-20Z", GREEN), path("M420 640 Q560 560 700 520 Q770 500 820 492 V516 Q700 548 600 640Z", "#F0DDB0"), tree(560, 470, .4), tree(770, 460, .4), coach(676, 534, .3),
     group(0, 0, 1, rect(200, 70, 104, 320, "#B5603F") + rect(186, 56, 132, 26, "#8C4429") + stroke("M200 120 H304 M200 160 H304 M200 200 H304 M252 84 V118 M226 122 V158 M278 122 V158 M252 162 V198 M200 240 H304 M200 280 H304 M226 202 V238 M278 202 V238 M252 242 V278", "#E5B79A", 4)),
     group(0, 0, 1, path("M-30 150 L150 200 L560 640 H-30Z", "#4A5E94") + "".join(stroke(" ".join(f"M{a + r * 40 - 20 * (r % 2)} {b} q17 24 34 0" for a in range(-40 - r * 40, 140, 34)), "#7488BC", 5) for r, b in enumerate(range(230, 620, 42)))),
     cat(424, 494, 1.35, "oh", ((-92, -186), (-92, -146)), ((16, -14), (64, -34)), (1, 1), rot=-14, look=(4, 5)), stroke("M492 486 l26 26 M462 506 l24 28 M520 462 l26 26", "#fff", 7), word(650, 322, "Skid!", 50, 14)])

svg(16, "Impossible!",
    "The ogre leans over a table until his big cross face is almost touching the cat. The cat stands on the table in his hat and red boots, with one paw near his mouth, and gives a great yawn.", DAY,
    hall("#8C7CA6", "#6C5C88", "#CDBBA4", "#A8947C") + [arch(110, 280, 110, 200, "#FFD58A"), path("M330 0 H410 V170 L370 134 L330 170Z", TEAL), group(590, 640, 1, path("M-150 0 Q-190 -200 -90 -270 H110 Q230 -200 220 0Z", "#9A6B3E")), kerchief(566, 396, 2.6), group(560, 226, 2.15, ogre_head("cross", (-8, 3))),
     group(0, 0, 1, rect(-20, 506, 840, 34, WOOD) + rect(-20, 540, 840, 80, WOOD_D)), stroke("M770 420 Q790 470 730 494", OGRE_D, 54) + ell(716, 500, 40, 24, OGRE), cat(222, 508, 1.5, "yawn", ((-33, -86), (34, -140))), ell(268, 296, 19, 17, FUR_L)])

svg(17, "Pop!",
    "In a very big, empty room a tiny brown mouse in a teal spotted neckerchief sits in a patch of light on the floor. The cat bends over it on tiptoe, holding his plum hat out by the brim, ready to pop it over the mouse.", DAY,
    hall("#75658F", "#5C4D76", "#BCA993", "#9A8770") + [arch(230, 250, 130, 220, "#FFE9A8"), group(80, 520, 1, rect(-70, -400, 34, 400, WOOD_D) + rect(-50, -190, 170, 30, WOOD) + rect(86, -165, 30, 165, WOOD_D)), ell(330, 540, 190, 42, "#FFF0BE", .55), mouse(320, 556, .72, look=5),
     cat(610, 574, 1.55, "smug", ((-78, -168), (40, -92)), ((-30, 0), (26, 0)), (-1, -1), hatted=False, lean=-24, nod=8, look=(-6, 5), front=hat(-128, -168, 1.05, 14)), word(262, 462, "Pop!", 44, -8)])

svg(18, "Nose to nose",
    "The cat lies on his tummy on the floor with his chin on his paws, smiling at the tiny mouse in its teal spotted neckerchief. Three strawberries lie between them, and behind the mouse is a mouse hole in the wall.", DAY,
    hall("#9B86AE", "#7D6994", "#D9C5A6", "#B79F80") + [path("M56 446 V396 Q92 340 128 396 V446Z", "#33263F"), stroke("M56 444 V396 Q92 340 128 396 V444", WOOD_D, 8), arch(420, 270, 140, 210, "#FFE1A0"),
     group(512, 570, 1.75, stroke("M96 -30 Q140 -60 122 -104", FUR, 17) + stroke("M112 -48 l14 8 M120 -76 l15 -2", FUR_D, 5) + ell(44, -40, 74, 38, FUR) + stroke("M28 -76 v18 M52 -78 v18 M76 -72 v18", FUR_D, 6) + boot(100, -52, 24, 1, .9) + boot(66, -58, 8, 1, .9)
           + stroke("M-30 -20 H-66 M30 -20 H44", FUR_D, 24) + stroke("M-30 -20 H-66 M30 -20 H44", FUR, 19) + ell(-70, -14, 17, 12, FUR_L) + ell(38, -10, 17, 11, FUR_L) + f'<g transform="translate(-18 -56)">{cat_head("talk", (-6, 4), True)}</g>'),
     mouse(174, 566, 1.45, look=6), strawberry(278, 576, 1.3), strawberry(316, 584, 1.3), strawberry(298, 552, 1.3)])

svg(19, "I am a miller's boy",
    "In front of the castle gate the boy, in his sky-blue suit, holds the pink and cream hat against his chest and tells the King the truth. The King and the princess listen with surprised faces. At the side the cat hides his eyes behind his paws.", GOLDEN,
    [cloud(80, 70, .8, "#FFF6E0"), cloud(740, 90, .7, "#FFF6E0"), torn("M-20 420 Q300 380 820 414 V640 H-20Z", GREEN_D), castle(400, 490, 1.36), torn("M-20 484 Q300 466 820 488 V640 H-20Z", GREEN), path("M330 480 H470 L600 640 H200Z", WOOD) + stroke("M318 506 H482 M296 540 H506 M270 578 H532", WOOD_D, 5),
     king(652, 578, 1.25, "oh", ((-46, -88), (52, -110))), princess(494, 566, 1.12, "oh", ((-14, -128), (46, -88))), boy(302, 586, 1.25, "talk", ((-16, -112), (20, -112)), cake_hat(2, -110, .8), True), cat(120, 578, 1.1, "smug", ((-16, -182), (16, -182)))
     + group(120, 578, 1.1, ell(-19, -181, 15, 13, FUR_L) + ell(19, -181, 15, 13, FUR_L) + stroke("M-34 -150 Q-44 -168 -26 -180 M34 -150 Q44 -168 26 -180", FUR, 17), shadow=False)])

svg(20, "Supper for everybody",
    "At a long table by candlelight sit the eldest brother, the princess, the King, the boy, the cat and the second brother, all laughing. The King's gold crown has fallen into his soup, and the donkey looks in at the window.", NIGHT,
    hall("#A8668A", "#8A4E72", "#CDBBA4", "#A8947C") + [arch(660, 290, 190, 250, "#2A3268", "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in ((590, 130), (700, 90), (730, 160))) + f'<svg x="565" y="60" width="190" height="230" viewBox="565 60 190 230">{steed(584, 372, 1.0, False)}</svg>'),
     path("M0 0 H800 V34 Q700 84 600 34 Q500 84 400 34 Q300 84 200 34 Q100 84 0 34Z", GOLD), eldest(78, 600, 1.14, "happy", ((-40, -90), (40, -90))), princess(208, 600, 1.14, "happy", ((-40, -90), (40, -90))), king(344, 606, 1.26, "happy", ((-58, -190), (58, -190)), crowned=False),
     boy(484, 600, 1.14, "happy", ((-40, -90), (40, -90)), fine=True), cat(606, 604, 1.14, "happy", ((-34, -96), (34, -96))), second(726, 600, 1.14, "happy", ((-40, -90), (40, -90))), group(0, 0, 1, rect(-20, 508, 840, 112, CREAM) + stroke("M-10 540 " + "q20 26 40 0 " * 21, CORAL, 6)),
     *[group(a, 520, .95, path("M-36 -28 H36 Q32 0 0 0 Q-32 0 -36 -28Z", SKY) + ell(0, -28, 36, 9, "#F3A24A"), shadow=False) for a in (78, 208, 484, 606, 726)],
     group(344, 520, 1.2, ell(0, -28, 38, 10, "#F3A24A") + crown(0, -8, .8, 16) + path("M-38 -28 Q0 -12 38 -28 Q34 0 0 0 Q-34 0 -38 -28Z", SKY), shadow=False), candle(142, 512, .9), candle(420, 512, .9), candle(666, 512, .9)])

svg(21, "Pad, pad, pad",
    "In a moonlit room the cat lies curled up asleep on a big plum cushion, his paws bare. His plum hat hangs on a hook. Beside him stand his two red boots, and the tiny mouse is asleep in the top of one of them.", NIGHT,
    ['<rect width="800" height="470" fill="#3C3B70"/>', stroke("M0 340 H800", "#2E2D5A", 6), arch(230, 330, 230, 290, "#1D2350", "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in ((150, 180), (180, 110), (296, 210), (220, 270), (320, 280))) + ell(262, 140, 34, 34, "#FFF1BE"), "#6A5A9A"),
     torn("M-20 446 H820 V640 H-20Z", "#5A4A7C"), path("M120 470 H350 L440 600 H60Z", "#B9B4E8", flat=True).replace("/>", ' opacity=".2"/>'), rect(540, 112, 200, 14, "#6A5A9A") + ell(640, 119, 9, 9, GOLD), hat(640, 218, 1.25, 6) + stroke("M640 119 V136", GOLD, 6),
     group(300, 580, 1.0, path("M-230 -30 Q-250 -92 -180 -92 Q0 -70 180 -92 Q250 -92 230 -30 Q240 14 180 6 Q0 -10 -180 6 Q-240 14 -230 -30Z", PLUM) + ell(-228, 2, 11, 11, GOLD) + ell(228, 2, 11, 11, GOLD)),
     group(310, 520, 1.55, ell(16, -46, 92, 48, FUR) + stroke("M0 -92 v20 M28 -93 v20 M56 -86 v18 M82 -72 l-8 16", FUR_D, 7) + stroke("M96 -26 Q70 14 -4 4", FUR, 22) + stroke("M74 -10 l8 13 M46 -4 l3 15", FUR_D, 5) + f'<g transform="translate(-52 -36) rotate(-10)">{cat_head("asleep")}</g>' + ell(-34, 4, 17, 10, FUR_L) + ell(-4, 5, 17, 10, FUR_L)),
     boot(618, 580, 0, -1, 2.0), mouse(706, 492, .82, True), boot(706, 584, 0, 1, 2.0)])
