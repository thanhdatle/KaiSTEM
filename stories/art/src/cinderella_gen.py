#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "Cinderella".

Usage: python3 cinderella_gen.py <output-dir>

The cast is fixed: Ella = dark brown curls, russet work dress with a patched apron, or a gold gown over a
silver-green petticoat; Charlotte = violet gown, auburn hair; Margot = crimson gown, black hair; the godmother =
teal gown, mustard shawl, silver hair, spectacles; the Prince = rose coat, long black curls. The enchanted
animals: six mouse-grey horses, a coachman with rat's whiskers and six footmen in green with lizard tails.
"""
import math
import random
import sys
from dataclasses import dataclass
from functools import partial

from paper import CHEEK, INK, LIP, cloud, craft, ell, group, path, rect, stroke, sun, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "cinderella")
GOLD, GOLD_D, GOLD_L, SILVER = "#E9B44C", "#B97F28", "#FBE3A0", "#BFDCC6"
ROSE, ROSE_D, CREAM, WOOD, WOOD_D = "#D8948A", "#AE655F", "#FFF4DF", "#9A6B4A", "#694530"
GLASS, GLASS_D, MOUSE, MOUSE_D = "#D3F1F8", "#6FB3CC", "#A9A6B2", "#7E7A8A"
LIZ, LIZ_D, PINK = "#7DB356", "#4F8038", "#E5A0A0"
NIGHT = [(0, "#141C46"), (1, "#4C5796")]
DUSK = [(0, "#57508F"), (.6, "#D58E93"), (1, "#F6CFA0")]
MORNING = [(0, "#A9D3E6"), (1, "#FFE9CC")]


@dataclass(frozen=True)
class Who:
    """What somebody always wears. trim: petticoat or waistcoat."""
    skin: str
    gown: str
    dark: str
    trim: str
    hair: str
    style: str
    apron: bool = False


ELLA = Who("#DDA27C", "#B5674A", "#8A4A35", "#E4D9C4", "#4A2C20", "curls", True)
ELLA_BALL = Who("#DDA27C", GOLD, GOLD_D, SILVER, "#4A2C20", "curls")
CHARLOTTE = Who("#F3CBAA", "#7F569E", "#5C3B78", "#F0D9EA", "#A8522E", "tower")
MARGOT = Who("#EDBE98", "#C43A52", "#93263C", "#F8DDB0", "#2E2428", "tower")
FAIRY = Who("#A8704C", "#2C7277", "#1D5257", "#8CC0B4", "#E9E8EE", "puff")
PRINCE = Who("#D59C74", "#C9606C", "#963F4E", CREAM, "#2B2024", "wig")
COACHMAN = Who("#EFC0A0", "#7A2F48", "#571E33", GOLD, "#8D8794", "hat")
FOOTMAN = Who("#E6BC92", "#4F9560", "#357045", GOLD_L, "#F2EFE8", "wig")
DOWN, WIDE = ((-42, -84), (42, -84)), ((-66, -112), (66, -112))


# ---------------------------------------------------------------- people
def face(mood: str, look: float, brow: str) -> str:
    """A face centred on (0, 0). look: pupils left (-) or right (+)."""
    out = ell(-20, 10, 7, 5, CHEEK, .4) + ell(20, 10, 7, 5, CHEEK, .4)
    if mood in ("happy", "yawn"):
        out += stroke("M-18 -1 q6 -7 12 0 M6 -1 q6 -7 12 0", INK, 3.2)
    else:
        r = 9 if mood == "oh" else 7.6
        out += "".join(ell(a, -2, r, r, "#fff") + ell(a + look, -2, 4.6, 4.8, INK) + ell(a + look + 1.5, -4, 1.5, 1.5, "#fff") for a in (-12, 12))
    brows = {"sad": "M-20 -12 L-7 -17 M20 -12 L7 -17", "grump": "M-20 -17 L-6 -12 M20 -17 L6 -12", "oh": "M-19 -17 q6 -6 13 0 M6 -17 q6 -6 13 0"}
    out += stroke(brows.get(mood, "M-18 -14 q6 -4 12 0 M6 -14 q6 -4 12 0"), brow, 2.8) + path("M-4 5 Q0 11 4 5Z", "#8A4A35", flat=True)
    if mood in ("happy", "talk"):
        return out + path("M-10 14 Q0 16 10 14 Q8 25 0 25 Q-8 25 -10 14Z", LIP)
    if mood in ("oh", "yawn"):
        return out + ell(0, 20, 6 if mood == "oh" else 8, 7 if mood == "oh" else 9, LIP)
    return out + stroke("M-7 20 q7 -6 14 0" if mood in ("sad", "grump") else "M-8 15 q8 8 16 0", LIP, 2.8)


def balls(pts: list, r: float, col: str) -> str:
    return "".join(ell(a, b, r, r, col) for a, b in pts)


def hair(who: Who, front: bool) -> str:
    """The hair behind the head, or the part in front of it."""
    c, st = who.hair, who.style
    if not front:
        if st == "curls":
            return balls([(-34, -14), (34, -14), (-39, 8), (39, 8), (-37, 28), (37, 28), (-24, -34), (24, -34), (0, -40)], 15, c)
        if st == "tower":
            return path("M-32 0 Q-42 -60 -24 -84 Q0 -100 24 -84 Q42 -60 32 0Z", c) + balls([(-32, 18), (32, 18)], 9, c)
        if st == "puff":
            return balls([(-28, -18), (28, -18), (-14, -36), (14, -36), (0, -52)], 16, c)
        return balls([(-34, -10), (34, -10), (-39, 12), (39, 12), (-38, 34), (38, 34)], 14, c) if st == "wig" else ""
    if st == "curls":
        return balls([(-26, -20), (-14, -28), (0, -30), (14, -28), (26, -20)], 11, c) + stroke("M-34 -26 Q0 -52 34 -26", ROSE, 6)
    if st == "tower":
        lace = "".join(path(f"M0 -58 L{a - 11} -104 Q{a} -116 {a + 11} -104Z", CREAM) for a in (-30, 30, -11, 11))
        return path("M-32 0 Q-34 -34 0 -36 Q34 -34 32 0 Q24 -20 0 -20 Q-24 -20 -32 0Z", c) + stroke("M-28 -50 Q0 -62 28 -50 M-24 -68 Q0 -80 24 -68", "#fff", 3, .25) + lace + ell(0, -58, 8, 7, who.gown)
    if st == "hat":
        whisk = "".join(path(f"M{k * 5} 12 Q{k * 26} 2 {k * 52} {-2} Q{k * 40} 22 {k * 6} 20Z", c) for k in (-1, 1))
        return whisk + balls([(-32, 4), (32, 4)], 9, c) + path("M-52 -16 Q-30 -56 0 -54 Q30 -56 52 -16 Q0 -34 -52 -16Z", "#3A2636") + stroke("M-50 -17 Q0 -35 50 -17", GOLD, 5)
    return path("M-32 2 Q-36 -36 0 -37 Q36 -36 32 2 Q26 -18 0 -21 Q-26 -18 -32 2Z", c)


def head(who: Who, mood: str, look: float, tilt: float) -> str:
    out = hair(who, False) + ell(0, 0, 32, 32, who.skin) + hair(who, True) + face(mood, look, who.hair if who.style != "puff" else "#8F8A99")
    if who is FAIRY:
        out += "".join(f'<circle cx="{a}" cy="-2" r="11" fill="none" stroke="{GOLD}" stroke-width="2.6"/>' for a in (-13, 13)) + stroke("M-2 -3 h4", GOLD, 2.6)
    return f'<g transform="translate(0 -186) rotate({tilt:g} 0 30)">{out}</g>'


def arms_of(who: Who, hands: tuple, man: bool) -> tuple[str, str]:
    """(sleeves, hands), so that anything held can go between them."""
    sleeves, palms = "", ""
    for sgn, (hx, hy) in zip((-1, 1), hands):
        sx, sy = sgn * 23, -138
        gap = max(0.0, 78 - math.hypot(hx - sx, hy - sy))
        ex, ey = (sx + hx) / 2 + sgn * (6 + gap * .28), (sy + hy) / 2 + 6 + gap * .2
        sleeves += stroke(f"M{ex:.0f} {ey:.0f} L{hx} {hy}", who.gown if man else who.skin, 15 if man else 11)
        sleeves += stroke(f"M{sx} {sy} L{ex:.0f} {ey:.0f}", who.dark, 21) + stroke(f"M{sx} {sy} L{ex:.0f} {ey:.0f}", who.gown, 17)
        sleeves += ell((ex + hx * 2) / 3, (ey + hy * 2) / 3, 11, 9, CREAM) if man else ell(ex, ey, 11, 10, CREAM)
        palms += ell(hx, hy, 9, 9, who.skin)
    return sleeves, palms


def skirt(who: Who, pose: str, shoe: str) -> str:
    """Everything below a lady's waist. shoe: a colour, or "glass"."""
    col = GLASS if shoe == "glass" else shoe
    if pose == "sit":
        return ell(82, -8, 15, 8, col) + path("M-20 -44 Q-74 -40 -86 -6 Q0 6 80 -5 Q72 -42 20 -44Z", who.gown) + path("M-10 -42 Q-34 -24 -30 -2 Q10 3 42 -2 Q36 -30 10 -42Z", who.trim)
    if pose == "chair":
        return (ell(-12, -5, 15, 8, col) + stroke("M50 -44 L102 -32", CREAM, 14) + path("M-24 -64 Q-46 -40 -44 -10 Q-10 -2 18 -12 Q40 -22 76 -28 L80 -56 Q44 -76 22 -64Z", who.gown)
                + path("M-8 -60 Q-22 -34 -18 -8 Q4 -4 16 -11 Q34 -22 56 -26 Q48 -60 12 -62Z", who.trim))
    if pose == "run":
        legs = stroke("M-40 -30 L-84 -20 M34 -44 L62 -12", who.skin, 11) + ell(-92, -21, 8, 12, who.skin) + slipper(66, -6, .62)
        return legs + path("M-20 -104 Q-84 -78 -112 -34 Q-58 -14 -4 -26 Q32 -30 56 -44 Q44 -84 20 -104Z", who.gown) + path("M-2 -100 Q-22 -56 -30 -22 Q10 -26 38 -34 Q34 -76 12 -102Z", who.trim)
    out = "".join(ell(a, -7, 15, 9, col) + (stroke(f"M{a - 7} -11 q6 -4 12 -1", "#fff", 3) if shoe == "glass" else "") for a in (-17, 17))
    if who.apron:
        out += path("M-20 -106 Q-52 -62 -56 -16 Q0 -6 56 -16 Q52 -62 20 -106Z", who.gown) + path("M-16 -102 H16 L32 -24 Q0 -16 -32 -24Z", who.trim)
        return out + path("M2 -62 L22 -60 L20 -40 L0 -42Z", "#8FA3B8", flat=True) + stroke("M2 -62 L22 -60 L20 -40 L0 -42Z", "#5D7088", 2)
    out += path("M-20 -104 Q-50 -62 -54 -16 Q0 -4 54 -16 Q50 -62 20 -104Z", who.trim) + stroke("M-38 -30 Q0 -20 38 -30", who.dark, 3, .5)
    return out + "".join(path(f"M{k * 18} -108 Q{k * 66} -92 {k * 72} -20 Q{k * 54} -12 {k * 36} -18 Q{k * 36} -70 {k * 4} -102Z", who.gown) for k in (-1, 1))


DROP = {"sit": 60, "chair": 42, "kneel": 44}  # how far the body comes down in each pose


def lady(x: float, y: float, s: float, who: Who, mood: str = "smile", arms: tuple = DOWN, look: float = 0, front: str = "", pose: str = "stand",
         shoe: str = "#4B3530", tilt: float = 0, flip: bool = False, rot: float = 0, gems: bool = False) -> str:
    """A girl or woman facing us, about 225 units tall. arms and front: in standing coordinates, whatever the pose."""
    top = path("M-25 -148 Q-19 -124 -21 -102 Q0 -92 21 -102 Q19 -124 25 -148 Q0 -156 -25 -148Z", who.gown) + f'<rect x="-8" y="-164" width="16" height="20" fill="{who.skin}"/>'
    if who.apron:
        top += path("M-14 -148 Q0 -132 14 -148Z", who.skin) + stroke("M-20 -104 Q0 -98 20 -104", who.trim, 6)
    else:
        top += path("M-15 -148 L0 -92 L15 -148Z", who.trim) + stroke("M-7 -128 h14 M-5 -116 h10", who.dark, 3) + path("M-18 -149 Q0 -134 18 -149Z", who.skin) + stroke("M-18 -149 Q0 -132 18 -149", CREAM, 5)
    if who is FAIRY:
        top += path("M-30 -146 Q0 -162 30 -146 L36 -116 Q14 -132 0 -104 Q-14 -132 -36 -116Z", "#DDA63A")
    sleeves, palms = arms_of(who, arms, False)
    extra = balls([(-28, -40), (0, -36), (28, -40), (-14, -58), (14, -58), (-50, -44), (50, -44), (-46, -70), (46, -70)], 3.4, "#fff") if gems else ""
    return group(x, y, s, skirt(who, pose, shoe) + extra + f'<g transform="translate(0 {DROP.get(pose, 0)})">{top}{sleeves}{front}{palms}{head(who, mood, look, tilt)}</g>', flip, rot=rot)


def gent(x: float, y: float, s: float, who: Who, mood: str = "smile", arms: tuple = DOWN, look: float = 0, front: str = "", pose: str = "stand",
         tilt: float = 0, flip: bool = False, rot: float = 0, tail: str = "") -> str:
    """A man facing us in a long coat, breeches and white stockings. tail: a colour, for the enchanted servants."""
    out, w = "", 1.45 if who is COACHMAN else 1
    if tail:
        out += stroke("M20 -56 Q60 -50 62 -20 Q64 -4 84 -10", tail, 9 if who is FOOTMAN else 6)
    if pose == "kneel":
        out += stroke("M-10 -46 L-18 -12 L-58 -9", "#4A3038", 18) + ell(-64, -10, 9, 13, "#2E2024") + stroke("M8 -48 L46 -48 L46 -14", CREAM, 15) + stroke("M8 -48 L42 -48", "#4A3038", 19) + ell(54, -6, 17, 8, "#2E2024")
        out += path("M-26 -62 Q-54 -40 -50 -14 Q-20 -14 0 -34 Q22 -34 28 -62Z", who.gown)
    else:
        out += stroke("M-14 -56 V-14 M14 -56 V-14", CREAM, 13) + ell(-19, -6, 17, 8, "#2E2024") + ell(19, -6, 17, 8, "#2E2024") + stroke("M-22 -10 h7 M15 -10 h7", GOLD, 4)
        out += path(f"M{-22 * w:g} -112 Q{-46 * w:g} -80 {-50 * w:g} -46 Q0 -36 {50 * w:g} -46 Q{46 * w:g} -80 {22 * w:g} -112Z", who.gown)
        out += path(f"M{-9 * w:g} -112 Q{-20 * w:g} -80 {-17 * w:g} -48 Q0 -44 {17 * w:g} -48 Q{20 * w:g} -80 {9 * w:g} -112Z", who.trim)
    top = path(f"M-26 -150 Q{-30 * w * w:g} -124 {-24 * w:g} -100 Q0 -92 {24 * w:g} -100 Q{30 * w * w:g} -124 26 -150 Q0 -158 -26 -150Z", who.gown) + path("M-11 -150 H11 L10 -98 H-10Z", who.trim)
    top += balls([(0, -126), (0, -112), (0, -100)], 2.6, who.dark) + path("M-11 -158 H11 L15 -132 Q0 -124 -15 -132Z", "#fff")
    sleeves, palms = arms_of(who, arms, True)
    return group(x, y, s, out + f'<g transform="translate(0 {DROP.get(pose, 0)})">{top}{sleeves}{front}{palms}{head(who, mood, look, tilt)}</g>', flip, rot=rot)


# ---------------------------------------------------------------- creatures
def mouse(x: float, y: float, s: float = 1, flip: bool = False, col: str = MOUSE, rat: bool = False) -> str:
    """A mouse from the side, facing right; rat: longer nose, whiskers and beard."""
    out = stroke("M-26 -8 Q-48 -2 -54 -18 Q-58 -28 -68 -24", PINK, 4) + path("M-30 -2 Q-34 -34 -2 -34 Q16 -36 30 -20 Q42 -12 44 -8 Q36 0 20 0Z", col)
    out += ell(10, -34, 11, 11, col) + ell(10, -34, 6.5, 6.5, PINK) + ell(26, -18, 3.2, 3.2, INK) + ell(44, -9, 3.6, 3.2, "#C96A70") + stroke("M-14 -1 h10 M12 -1 h10", PINK, 5)
    if rat:
        out += stroke("M36 -10 L58 -22 M37 -8 L62 -8 M36 -6 L56 6", "#F4F0F4", 2.6) + path("M22 -3 Q30 18 40 -3Z", "#EDE8EE", flat=True)
    return group(x, y, s, out, flip)


def lizard(x: float, y: float, s: float = 1, flip: bool = False, rot: float = 0, asleep: bool = False) -> str:
    """A green lizard seen from the side and a little above, facing right."""
    out = stroke("M-14 -9 L-24 2 M12 -9 L4 2 M-10 -12 L-16 -22 M16 -12 L22 -22", LIZ_D, 4.5) + path("M-24 -14 Q-52 -18 -64 -4 Q-74 6 -84 -4 Q-74 0 -68 -10 Q-54 -30 -22 -20Z", LIZ)
    out += path("M-30 -10 Q-26 -24 0 -20 Q14 -19 24 -22 Q44 -26 48 -13 Q44 -4 28 -7 Q0 0 -30 -10Z", LIZ) + stroke("M-20 -15 h1 M-8 -15 h1 M4 -14 h1", GOLD_L, 5)
    return group(x, y, s, out + (stroke("M32 -17 q4 4 8 0", INK, 2.4) if asleep else ell(36, -17, 3, 3, INK) + stroke("M38 -9 q5 0 8 -3", INK, 2)), flip, rot=rot)


def horse(x: float, y: float, s: float, step: int = 0, tail: str = MOUSE_D) -> str:
    """A mouse-grey dapple horse trotting to the right."""
    far, near = ("M-46 -78 L-62 -40 L-52 -6 M40 -78 L66 -52 L58 -26", "M-34 -76 L-26 -40 L-40 -6 M46 -76 L42 -40 L46 -6")
    if step:
        far, near = "M-46 -78 L-44 -40 L-56 -6 M40 -78 L38 -40 L40 -6", "M-34 -76 L-50 -44 L-34 -14 M46 -76 L72 -60 L70 -32"
    out = stroke("M-60 -106 Q-92 -100 -88 -52", tail, 16) if tail != PINK else stroke("M-60 -100 Q-94 -96 -92 -60 Q-90 -36 -112 -40", PINK, 7)
    out += stroke(far, MOUSE_D, 14) + path("M-62 -92 Q-62 -128 -20 -124 Q14 -122 34 -132 Q50 -168 66 -190 L92 -178 Q78 -140 68 -102 Q60 -70 22 -68 Q-10 -62 -36 -68 Q-62 -70 -62 -92Z", MOUSE)
    out += stroke(near, MOUSE, 15) + path("M62 -182 Q64 -214 86 -208 Q108 -196 126 -172 Q126 -158 112 -158 Q94 -164 78 -164Z", MOUSE) + path("M70 -200 L66 -218 L84 -206Z", MOUSE_D)
    out += stroke("M64 -196 Q46 -176 36 -140", MOUSE_D, 13) + ell(92, -190, 3.8, 4, INK) + ell(118, -168, 2.4, 2.4, INK) + stroke("M106 -163 q8 3 14 -1", INK, 2.4)
    out += balls([(-40, -104), (-22, -112), (-28, -92), (-6, -100)], 5, "#C9C6D0") + stroke("M34 -130 Q46 -100 40 -72 M98 -206 Q96 -184 100 -164", GOLD, 5) + "".join(path(f"M80 -206 Q{a} {b} {c} {d} Q{e} {f} 80 -206Z", k) for a, b, c, d, e, f, k in ((40, -238, 44, -214, 58, -202, "#C43A52"), (56, -262, 72, -252, 84, -236, ROSE), (96, -252, 106, -236, 96, -218, GOLD_L)))
    return group(x, y, s, out)


# ---------------------------------------------------------------- things
def slipper(x: float, y: float, s: float = 1, flip: bool = False, rot: float = 0) -> str:
    """A glass slipper from the side, toe to the right."""
    shape = "M-30 -34 Q-14 -28 2 -14 Q30 -12 38 0 Q38 6 28 6 H8 Q-8 2 -16 -8 L-20 8 H-28 L-32 -12Z"
    return group(x, y, s, f'<path d="{shape}" fill="{GLASS}" stroke="{GLASS_D}" stroke-width="3" stroke-linejoin="round"/>' + stroke("M-24 -24 Q-10 -18 2 -7 M14 -6 Q24 -5 30 0", "#fff", 4) + ell(6, -12, 5, 5, "#fff"), flip, rot=rot)


def spark(x: float, y: float, r: float = 12, col: str = "#FFF0B0") -> str:
    k = r * .22
    return path(f"M{x} {y - r} L{x + k:g} {y - k:g} L{x + r} {y} L{x + k:g} {y + k:g} L{x} {y + r} L{x - k:g} {y + k:g} L{x - r} {y} L{x - k:g} {y - k:g}Z", col, flat=True)


def sparks(pts: list, col: str = "#FFF0B0") -> str:
    return "".join(spark(a, b, r, col) for a, b, r in pts)


def wand(x: float, y: float, dx: float, dy: float) -> str:
    """The wand from the hand at (x, y) to a star at its tip."""
    return stroke(f"M{x} {y} L{x + dx} {y + dy}", CREAM, 5) + spark(x + dx, y + dy, 20, "#FFD65C") + spark(x + dx, y + dy, 10, "#fff")


def broom(x: float, y: float, rot: float = 0, s: float = 1) -> str:
    return group(x, y, s, stroke("M0 -34 V-190", WOOD, 8) + path("M-12 -40 H12 L28 2 Q0 10 -28 2Z", "#D9B25E") + stroke("M-12 -34 H12", ROSE_D, 6) + stroke("M-10 -24 L-16 0 M0 -24 V2 M10 -24 L16 0", GOLD_D, 2.6), rot=rot)


def pumpkin(x: float, y: float, s: float = 1) -> str:
    ribs = "".join(ell(a, -30, rx, ry, c) for a, rx, ry, c in ((-30, 20, 26, "#D9762B"), (30, 20, 26, "#D9762B"), (-15, 20, 30, "#EA8B35"), (15, 20, 30, "#EA8B35"), (0, 15, 31, "#F5A048")))
    return group(x, y, s, ribs + stroke("M0 -58 Q-2 -72 10 -76", "#557A3A", 8) + stroke("M4 -64 q22 -10 30 4 q2 12 -8 8", "#557A3A", 3.4))


def can(x: float, y: float, s: float = 1) -> str:
    """The watering pot."""
    out = stroke("M-30 -58 Q-66 -50 -34 -14", "#4E7F93", 8) + stroke("M32 -20 L74 -62", "#4E7F93", 11) + path("M62 -72 L86 -50 L92 -72 L78 -84Z", "#6FA3B5") + path("M-36 -70 H36 L42 0 H-42Z", "#6FA3B5")
    return group(x, y, s, out + ell(0, -70, 36, 8, "#3F6878") + stroke("M-38 -46 H38", "#8FBFCE", 5))


def orange(x: float, y: float, r: float = 13) -> str:
    return ell(x, y, r, r, "#F2922E") + ell(x - r * .3, y - r * .35, r * .25, r * .2, "#FFD29A") + path(f"M{x} {y - r} q10 -12 18 -4 q-8 8 -18 4Z", LIZ_D, flat=True)


def wheel(x: float, y: float, r: float) -> str:
    spokes = " ".join(f"M{x} {y} L{x + r * math.cos(k * math.pi / 4):.0f} {y + r * math.sin(k * math.pi / 4):.0f}" for k in range(8))
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{GOLD_D}" stroke-width="9"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{GOLD_L}" stroke-width="3"/>' + stroke(spokes, GOLD, 5) + ell(x, y, 8, 8, GOLD_D)


def coach(x: float, y: float, s: float, inside: str = "", riders: str = "") -> str:
    """The pumpkin coach, front to the right. inside: a head at the window, centred on (0, -146). riders: drawn behind the body."""
    out = riders + stroke("M-124 -46 Q-60 -30 0 -46 T124 -62 L132 -104", GOLD_D, 11) + rect(108, -118, 48, 14, WOOD_D, 5)
    out += "".join(ell(a, -132, rx, ry, c) for a, rx, ry, c in ((-74, 34, 66, "#D69232"), (74, 34, 66, "#D69232"), (-44, 38, 78, GOLD), (44, 38, 78, GOLD), (0, 46, 84, "#F4C863")))
    out += path("M-34 -66 V-158 Q-34 -192 0 -192 Q34 -192 34 -158 V-66Z", "#E0A23E") + path("M-26 -112 V-156 Q-26 -184 0 -184 Q26 -184 26 -156 V-112Z", "#33396E") + inside + stroke("M-26 -112 V-156 Q-26 -184 0 -184 Q26 -184 26 -156 V-112Z", GOLD_L, 5)
    out += stroke("M0 -214 Q-6 -240 14 -248 M4 -226 q40 -22 52 2 q4 18 -12 14 M-2 -226 q-40 -18 -52 6 q-2 16 12 12", LIZ_D, 7) + ell(22, -92, 4, 4, CREAM)
    return group(x, y, s, out + wheel(-82, -36, 36) + wheel(88, -30, 30))


def chair(x: float, y: float, s: float, col: str = ROSE) -> str:
    return group(x, y, s, stroke("M-34 -40 V-4 M34 -40 V-4", WOOD_D, 9) + path("M-40 -50 V-150 Q0 -184 40 -150 V-50Z", WOOD) + path("M-28 -56 V-142 Q0 -166 28 -142 V-56Z", col) + rect(-46, -58, 92, 18, col, 8))


# ---------------------------------------------------------------- places
def stars(seed: int, n: int, depth: int = 300) -> str:
    rng = random.Random(seed)
    return "".join(ell(rng.randint(8, 792), rng.randint(8, depth), 1.4 + i % 3 * .8, 1.4 + i % 3 * .8, "#FFF7D6") for i in range(n))


def glow(x: float, y: float, r: float, strength: float = .6) -> str:
    """Soft warm light around a point."""
    return ('<radialGradient id="glow"><stop offset="0" stop-color="#FFDF94"/><stop offset="1" stop-color="#FFC96B" stop-opacity="0"/></radialGradient>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#glow)" opacity="{strength}"/>')


def moon(x: float, y: float, r: float = 42) -> str:
    return ell(x, y, r + 18, r + 18, "#FFF3C4", .18) + ell(x, y, r, r, "#FFF1C2") + ell(x - r * .3, y - r * .2, r * .18, r * .15, "#EBD79C", .8) + ell(x + r * .3, y + r * .3, r * .13, r * .11, "#EBD79C", .8)


def kitchen(fire: bool, glass: str = "#BFDDE8", hx: float = 0) -> list:
    """The ash-blue kitchen: window at the left, hearth at the right (moved by hx)."""
    out = [rect(-10, -10, 820, 480, "#7D8CA6" if not fire else "#59678A"), stroke("M-10 90 H810 M-10 200 H810 M-10 310 H810 M90 0 V90 M300 0 V90 M190 90 V200 M400 90 V200 M90 200 V310 M300 200 V310", "#93A1B8" if not fire else "#6A789A", 3)]
    out += [torn("M-20 452 Q200 444 420 454 T820 448 V640 H-20Z", "#8A7468" if not fire else "#6E5C62", "#D9D3CB"), stroke("M-10 510 H810 M-10 562 H810", "#6E5A52", 3, .6)]
    out += [rect(56, 100, 130, 140, WOOD_D, 6), rect(68, 112, 106, 116, glass, 4), stroke("M121 112 V228 M68 170 H174", WOOD_D, 7)]
    hearth = rect(466, -10, 270, 190, "#5B6880") + rect(440, 170, 322, 28, WOOD_D, 6) + rect(456, 198, 290, 276, "#6A7892") + path("M494 474 V300 Q600 212 708 300 V474Z", "#2B2638")
    hearth += ell(601, 470, 96, 16, "#A9A7AE") + (flames(601, 470) if fire else stroke("M556 462 L640 452 M566 450 L648 464", "#4A4048", 13) + ell(590, 446, 7, 5, "#F08A44"))
    return out + [f'<g transform="translate({hx} 0)">{hearth}</g>']


def flames(x: float, y: float) -> str:
    return (glow(x, y - 40, 230, .5) + stroke(f"M{x - 52} {y - 6} L{x + 48} {y - 18} M{x - 46} {y - 18} L{x + 52} {y - 6}", WOOD_D, 14)
            + path(f"M{x - 52} {y - 10} Q{x - 50} {y - 70} {x - 26} {y - 60} Q{x - 16} {y - 110} {x + 8} {y - 72} Q{x + 34} {y - 104} {x + 36} {y - 52} Q{x + 54} {y - 48} {x + 50} {y - 10}Z", "#E9743A")
            + path(f"M{x - 28} {y - 10} Q{x - 24} {y - 48} {x - 4} {y - 40} Q{x + 10} {y - 70} {x + 28} {y - 10}Z", "#FFD270"))


def parlour() -> list:
    """The sisters' room: rose paper on the wall, a tall window."""
    out = [rect(-10, -10, 820, 480, "#EBC0B2")] + [stroke(" ".join(f"M{a} 0 V440" for a in range(20, 800, 80)), "#E2AFA2", 14)]
    return out + [rect(-10, 418, 820, 30, CREAM), torn("M-20 446 Q240 440 460 448 T820 444 V640 H-20Z", "#B27F62", CREAM), path("M120 600 Q160 500 400 500 Q640 500 690 600Z", "#7A8FB0"), stroke("M146 592 Q190 514 400 514 Q610 514 664 592", CREAM, 4)]


def garden(night: bool = True, wall: bool = True) -> list:
    """Ella's garden behind the house: hills, a low wall and grass."""
    far, mid, near = ("#39477F", "#2F5B66", "#3F7360") if night else ("#A9C79A", "#8DBB74", "#A5CB74")
    out = [torn("M-20 372 Q160 306 340 352 Q560 296 820 356 V640 H-20Z", far)]
    if wall:
        out += [rect(-10, 392, 820, 70, "#7E7FA6" if night else "#D9C4B2"), stroke("M-10 426 H810 M80 394 V426 M240 394 V426 M400 394 V426 M560 394 V426 M720 394 V426 M160 426 V460 M320 426 V460 M480 426 V460 M640 426 V460", "#64668F" if night else "#BFA693", 3)]
    return out + [torn("M-20 446 Q220 420 430 442 Q640 462 820 436 V640 H-20Z", mid), torn("M-20 522 Q200 500 420 520 Q620 536 820 508 V640 H-20Z", near)]


def palace(x: float, y: float, s: float, hands: str = "M0 -170 V-190") -> str:
    """A French palace with steep blue roofs, lit windows and a clock (midnight unless told otherwise)."""
    lit = "#FFDC83"
    out = rect(-210, -130, 420, 130, "#D9A79E") + path("M-222 -128 L-196 -178 H196 L222 -128Z", "#4B5488")
    for a in (-190, 190):
        out += rect(a - 40, -166, 80, 166, "#E6B9AC") + path(f"M{a - 50} -162 L{a - 24} -240 H{a + 24} L{a + 50} -162Z", "#5A64A0") + rect(a - 14, -140, 28, 46, lit, 12) + rect(a - 14, -72, 28, 46, lit, 12)
    out += rect(-52, -214, 104, 214, "#F0CBBB") + path("M-64 -210 L-30 -300 H30 L64 -210Z", "#5A64A0") + stroke("M0 -300 V-334", GOLD, 6) + ell(0, -170, 33, 33, GOLD) + ell(0, -170, 26, 26, CREAM)
    out += "".join(rect(a - 12, b, 24, 40, lit, 10) for a in (-126, -84, 84, 126) for b in (-112, -56)) + path("M-26 0 V-70 Q0 -104 26 -70 V0Z", lit)
    return group(x, y, s, out + stroke(hands, INK, 4))


def ballroom() -> list:
    """Rose-gold wall with tall blue windows and a pale floor."""
    out = [rect(-10, -10, 820, 440, "#E2A892")]
    for a in (100, 300, 500, 700):
        out += [path(f"M{a - 56} 392 V150 Q{a} 76 {a + 56} 150 V392Z", GOLD), path(f"M{a - 44} 382 V156 Q{a} 94 {a + 44} 156 V382Z", "#28336E"), stroke(f"M{a} 124 V382 M{a - 44} 250 H{a + 44}", GOLD_L, 4), sparks([(a - 20, 190, 7), (a + 22, 220, 5), (a + 18, 310, 6)])]
    return out + [rect(-10, 386, 820, 22, CREAM), torn("M-20 410 Q240 402 460 412 T820 408 V640 H-20Z", "#F3D3AE")]


def chandelier(x: float, y: float, s: float = 1) -> str:
    out = stroke("M0 -200 V-40", GOLD_D, 6) + stroke("M-84 -10 Q-60 30 0 14 Q60 30 84 -10 M-44 -14 Q-30 14 0 14 Q30 14 44 -14 M0 14 V-40", GOLD, 8)
    return group(x, y, s, out + "".join(rect(a - 6, -44 if abs(a) > 50 else -48, 12, 32, CREAM, 3) + ell(a, -56, 18, 20, "#FFE58F", .35) + path(f"M{a} -68 Q{a + 9} -52 {a} -46 Q{a - 9} -52 {a} -68Z", "#FFD25A") for a in (-84, -44, 44, 84)))


def word(x: float, y: float, text: str, size: int = 44, col: str = "#7A2F4C", rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


def bust(who: Who, mood: str, look: float = 0) -> str:
    """Head and shoulders for the coach window."""
    return f'<g transform="translate(0 -138) scale(.52)">{path("M-34 50 Q-26 30 0 30 Q26 30 34 50Z", who.gown)}<g transform="translate(0 186)">{head(who, mood, look, 0)}</g></g>'


def footmen(xs: list, y: float, s: float) -> str:
    """Footmen in a row, each skipping a little differently."""
    poses = [DOWN, ((-34, -92), (34, -92)), ((-22, -96), (22, -96))]
    return "".join(gent(a, y - (i % 2) * 12, s, FOOTMAN, ("happy", "smile", "talk")[i % 3], poses[i % 3], tail=LIZ, rot=(-4, 4, 0)[i % 3]) for i, a in enumerate(xs))


# ---------------------------------------------------------------- pages
svg(1, "Cinderella",
    "Ella, with dark brown curls and a gold and silver-green gown, holds up a sparkling glass slipper. Behind her in the moonlight are a palace with a clock and a golden pumpkin coach.", NIGHT,
    [stars(3, 40), moon(90, 90), torn("M-20 400 Q200 340 420 380 Q640 330 820 380 V640 H-20Z", "#39477F"), palace(196, 420, .92), torn("M-20 460 Q220 420 460 450 Q660 470 820 430 V640 H-20Z", "#2F5B66"), coach(634, 540, 1.05),
     torn("M-20 548 Q200 530 420 546 Q640 560 820 536 V640 H-20Z", "#3F7360"), lady(384, 586, 2.05, ELLA_BALL, "happy", ((-58, -92), (56, -206)), front=slipper(60, -226, .85), shoe="glass", gems=True), sparks([(570, 60, 18), (470, 90, 10), (586, 150, 12), (300, 60, 9), (250, 180, 12)])])

svg(2, "Swish goes the broom",
    "In an ash-blue kitchen, Ella sweeps up a cloud of grey dust, wearing a russet dress and a patched apron. At the left her two stepsisters, in violet and crimson gowns, call out to her.", DUSK,
    kitchen(False) + [lady(100, 566, 1.35, CHARLOTTE, "talk", ((-38, -90), (62, -128)), 3), lady(246, 584, 1.35, MARGOT, "grump", ((-30, -96), (64, -140)), 3),
     lady(560, 582, 1.55, ELLA, "smile", ((-34, -118), (-6, -92)), -3, front=broom(-52, 0, 21), tilt=-4), *[ell(a, b, c, c * .7, "#C9CAD2", .8) for a, b, c in ((400, 572, 26), (366, 556, 18), (430, 548, 16), (350, 582, 14))],
     group(740, 590, 1, "".join(ell(0, -12 - i * 13, 44 - i * 2, 9, (CREAM, "#B9CBDD")[i % 2]) for i in range(7)), rot=3)])

svg(3, "In the cinders",
    "At night Ella sits on the floor by the glowing fire and holds out a crumb of bread. Three grey mice come to her, and the moon shines in at the window.", NIGHT,
    kitchen(True, "#24306A", -10) + [moon(132, 150, 18), lady(360, 578, 1.95, ELLA, "happy", ((-62, -100), (30, -96)), front=ell(-64, -110, 9, 7, "#E7C58E") + ell(38, -104, 15, 10, "#C98F4E"), pose="sit", tilt=-5),
     mouse(170, 560, 1.15), mouse(88, 584, 1.0), mouse(190, 494, .8)])

svg(4, "Hair up to the sky",
    "Ella stands on a stool and puts the last bow on top of Margot's very tall hair. Margot sits in a chair, and Charlotte reads out a letter with a red seal.", MORNING,
    parlour() + [rect(596, 80, 150, 210, GOLD, 60), rect(610, 94, 122, 182, "#CFE3EA", 50), stroke("M640 180 L690 124 M652 210 L710 144", "#fff", 6, .7),
     chair(400, 574, 1.5), lady(400, 584, 1.5, MARGOT, "happy", ((-30, -84), (30, -84)), pose="chair", shoe="#93263C"),
     path("M352 288 Q330 150 400 118 Q470 150 448 288Z", MARGOT.hair), stroke("M352 246 Q400 222 450 246 M352 202 Q400 180 448 202 M368 160 Q400 146 434 160", "#6B555C", 5), balls([(352, 262), (448, 262), (350, 218), (450, 218)], 10, CREAM),
     rect(150, 516, 120, 18, WOOD, 5), stroke("M168 534 V584 M252 534 V584", WOOD_D, 11), lady(212, 522, 1.42, ELLA, "smile", ((-34, -100), (106, -252)), 4, tilt=6),
     path("M396 116 L352 88 Q342 116 356 140Z M396 116 L440 88 Q452 116 436 140Z", ROSE_D), ell(396, 116, 12, 11, "#C43A52"),
     lady(650, 584, 1.5, CHARLOTTE, "talk", ((-36, -120), (36, -120)), 0, front=path("M-36 -140 H36 V-94 H-36Z", CREAM) + stroke("M-24 -128 H24 M-24 -118 H24 M-24 -108 H4", "#A99A88", 2.6) + ell(22, -102, 6, 6, "#C43A52"))])

svg(5, "Somebody at the wall",
    "At sunset Ella sits crying in the garden, while a small carriage drives away over the far hill. An old woman in a teal gown, a yellow shawl and spectacles holds out a white hanky to her. Pumpkins and a watering pot are on the grass.", DUSK,
    [cloud(560, 90, 1.0, "#F1B7A8", .8)] + garden() + [group(676, 352, .34, rect(-60, -110, 120, 76, "#4B3A5E", 14) + rect(-26, -98, 52, 34, GOLD_L) + wheel(-44, -22, 22) + wheel(44, -22, 22), shadow=False), horse(726, 352, .22),
     pumpkin(690, 520, 1.0), pumpkin(738, 580, 1.5), can(66, 594, .95),
     lady(294, 584, 1.75, ELLA, "sad", ((-28, -92), (28, -92)), 3, pose="sit", tilt=5), stroke("M272 388 v14 M318 388 v14", "#9AD4EC", 7), lady(540, 574, 1.55, FAIRY, "smile", ((-74, -118), (44, -90)), -3, front=path("M-74 -122 L-104 -104 L-92 -72 L-66 -92Z", "#fff"), tilt=-6)])

svg(6, "Swish! A coach",
    "In the dark garden the godmother waves a wand with a star at its tip. A great golden coach shaped like a pumpkin glows in the middle, and Ella throws up her arms.", NIGHT,
    [stars(5, 34)] + garden() + [glow(400, 380, 380, .85), coach(400, 560, 1.62), lady(108, 584, 1.3, FAIRY, "talk", ((-36, -92), (62, -176)), 4, front=wand(62, -176, 42, -52)),
     lady(700, 586, 1.35, ELLA, "oh", ((-76, -192), (70, -192)), -4), sparks([(262, 176, 14), (300, 120, 18), (380, 84, 11), (480, 70, 15), (570, 130, 18), (620, 220, 10), (640, 90, 9), (226, 250, 9)])])

svg(7, "Six grey horses",
    "Six mouse-grey horses with rose feathers trot along in two rows of three. The front one on the left has a long pink mouse's tail. Ella stands at the left holding an empty wire mouse-trap.", NIGHT,
    [stars(8, 30, 200), moon(700, 80, 36)] + garden() + [horse(330, 416, .82, 1), horse(500, 408, .82), horse(668, 416, .82, 1), horse(318, 588, .98, tail=PINK), horse(490, 580, .98, 1), horse(662, 588, .98),
     lady(94, 584, 1.4, ELLA, "happy", ((-22, -90), (40, -90)), 4, front=rect(-20, -110, 60, 40, "#6E5C4C", 5) + rect(-14, -105, 48, 30, "#3A3550", 3) + stroke("M-6 -104 V-76 M4 -104 V-76 M14 -104 V-76 M24 -104 V-76 M34 -110 L54 -128", "#D9D3CB", 3)), sparks([(200, 260, 14), (240, 330, 9), (168, 330, 8), (400, 190, 9), (590, 180, 12)])])

svg(8, "Whiskers and tails",
    "A round, jolly coachman with enormous grey whiskers and a rat's tail stands beside six footmen in green coats. Every footman has a green lizard tail. The watering pot is in front.", NIGHT,
    [stars(12, 34, 260), moon(400, 90, 36)] + garden() + [gent(132, 570, 1.7, COACHMAN, "happy", ((-58, -100), (52, -196)), tail=PINK), footmen([336, 498, 660], 432, .84), footmen([314, 476, 638], 590, .95), can(748, 592, .5), sparks([(270, 180, 13), (330, 210, 8), (560, 190, 12), (700, 200, 9)])])

rays = "".join(path(f"M440 330 L{440 + 760 * math.cos(k * math.pi / 9):.0f} {330 + 760 * math.sin(k * math.pi / 9):.0f} L{440 + 760 * math.cos((k + .5) * math.pi / 9):.0f} {330 + 760 * math.sin((k + .5) * math.pi / 9):.0f}Z", "#6A6FB4" if k % 2 else "#5A60A6", flat=True) for k in range(18))
svg(9, "The glass slippers",
    "Rays of light burst out around Ella, who looks delighted in her new gold gown and silver-green petticoat, with glass slippers on her feet. Her godmother stands smiling with her wand.", NIGHT,
    [rays, torn("M-20 530 Q200 506 420 526 Q620 540 820 512 V640 H-20Z", "#3F7360"), glow(460, 330, 330, .8), lady(460, 582, 2.35, ELLA_BALL, "happy", WIDE, shoe="glass", tilt=4),
     lady(130, 586, 1.3, FAIRY, "smile", ((-36, -92), (66, -150)), 4, front=wand(66, -150, 40, -34)), sparks([(300, 120, 16), (620, 110, 18), (680, 230, 11), (640, 420, 14), (290, 430, 12), (250, 330, 10), (720, 340, 14), (560, 50, 9)])])

svg(10, "Off to the ball",
    "A golden coach pulled by six grey horses drives along a moonlit road towards a glowing palace on a hill. Ella looks out of the window, a coachman drives, six footmen ride behind, and the godmother waves.", NIGHT,
    [stars(2, 44, 260), moon(120, 96, 46), torn("M-20 360 Q200 320 400 340 Q600 236 820 270 V640 H-20Z", "#39477F"), palace(648, 300, .68, "M0 -170 V-191 M0 -170 L-12 -163"), torn("M-20 430 Q240 392 500 420 Q700 372 820 390 V640 H-20Z", "#2F5B66"),
     path("M-20 566 Q260 530 500 552 Q700 566 820 530 V590 Q700 612 500 596 Q260 580 -20 612Z", "#C9A98C"), lady(446, 452, .68, FAIRY, "happy", ((-72, -190), (38, -90)), -5),
     *[horse(a, b, .46, i % 2) for i, (a, b) in enumerate(((492, 548), (596, 550), (700, 546), (474, 580), (580, 584), (686, 580)))], stroke("M390 520 Q560 512 740 506", GOLD_D, 4), gent(374, 512, .52, COACHMAN, "happy", ((-34, -100), (60, -112))),
     coach(272, 588, .88, bust(ELLA_BALL, "happy"), stroke("M-218 -48 H-90 M-218 -104 H-90 M-218 -48 V-150", GOLD_D, 7) + "".join(gent(a, -52 - b, .5, FOOTMAN, "smile", DOWN, tail=LIZ) for a, b in ((-196, 56), (-160, 56), (-124, 56), (-196, 0), (-160, 0), (-124, 0))))])

svg(11, "Everybody stops",
    "In a rose-gold ballroom, Ella stands at the top of the red-carpeted steps in her gold gown. The Prince, in a rose coat, looks up at her, and a violin player stops playing. The backs of the guests' heads fill the front.", DUSK,
    ballroom() + [chandelier(180, 110, .8), chandelier(620, 110, .8), *[rect(400 - w / 2, y, w, 34, "#F7E6D2") for w, y in ((250, 330), (320, 364), (390, 398), (460, 432))], path("M356 330 H444 L478 466 H322Z", "#B8455A"), stroke("M350 364 H450 M342 398 H458 M334 432 H466", "#93304A", 4),
     lady(400, 340, 1.12, ELLA_BALL, "smile", ((-60, -100), (60, -100)), shoe="glass"), gent(560, 540, 1.3, PRINCE, "oh", ((-62, -138), (40, -88)), -5, tilt=-6),
     gent(180, 530, 1.25, FOOTMAN, "oh", ((-40, -116), (30, -100)), 5, front=group(-14, -134, 1, ell(-14, 0, 17, 13, "#A2562C") + ell(8, -4, 13, 11, "#A2562C") + stroke("M14 -6 L-44 14", "#3A2620", 5), shadow=False) + stroke("M30 -100 L18 -168", WOOD_D, 4)).replace(FOOTMAN.gown, "#4C5B96").replace(FOOTMAN.dark, "#38447A"),
     *[group(a, 640, 1.25, path("M-60 0 Q-56 -52 0 -54 Q56 -52 60 0Z", g) + balls([(-24, -72), (24, -72), (-28, -96), (28, -96), (0, -112), (0, -80), (-14, -62), (14, -62)], 18, h)) for a, g, h in ((50, "#5C3B78", "#C9A66B"), (200, "#2C7277", "#E9E8EE"), (350, "#93263C", "#4B3630"), (500, "#4B5488", "#E9E8EE"), (650, "#8A6A2C", "#7A4B2C"), (780, "#5C3B78", "#2E2428"))]])

svg(12, "The lizard's tail",
    "On a balcony under the stars, Ella holds her hands apart to show how long something is, and the Prince laughs beside a dish of oranges. A paper bubble above them shows a green lizard.", NIGHT,
    [stars(7, 46, 420), moon(90, 90, 40), lady(270, 650, 2.05, ELLA_BALL, "talk", ((-58, -108), (52, -108)), 4, tilt=5), gent(560, 650, 2.05, PRINCE, "happy", ((-14, -92), (48, -84)), -4, tilt=-7),
     group(474, 104, 1, ell(-6, 0, 128, 66, CREAM) + ell(-78, 72, 12, 9, CREAM) + ell(-86, 92, 7, 5, CREAM)), lizard(498, 126, 1.8),
     rect(-20, 500, 840, 26, "#F0CBBB", 6), rect(-20, 578, 840, 40, "#F0CBBB", 6), *[path(f"M{a - 13} 526 Q{a - 26} 556 {a - 11} 578 H{a + 11} Q{a + 26} 556 {a + 13} 526Z", "#E0AFA0") for a in range(30, 800, 74)],
     orange(396, 470, 17), orange(434, 470, 17), orange(415, 444, 17), path("M360 480 H470 Q456 502 415 502 Q374 502 360 480Z", "#B9CBDD")])

svg(13, "The big fat yawn",
    "Back in the dark kitchen, Ella, in her russet dress, gives a huge yawn and holds a candle. Her stepsisters chatter to her, each holding an orange.", NIGHT,
    kitchen(True, "#24306A", 20) + [glow(424, 300, 200, .7), lady(130, 582, 1.55, CHARLOTTE, "talk", ((-52, -132), (38, -92)), 4, front=orange(-54, -146)), lady(312, 590, 1.55, MARGOT, "happy", ((-46, -140), (40, -100)), 4, front=orange(-48, -154)),
     lady(520, 584, 1.7, ELLA, "yawn", ((-58, -124), (22, -146)), front=rect(-64, -158, 12, 28, CREAM, 3) + path("M-58 -182 Q-48 -166 -58 -158 Q-68 -166 -58 -182Z", "#FFD25A") + ell(-58, -128, 15, 5, GOLD_D), tilt=7)])

svg(14, "Round and round",
    "Under a chandelier Ella and the Prince dance hand in hand, leaning back and laughing. Her gold gown is covered in tiny white jewels.", DUSK,
    ballroom() + [chandelier(400, 120, 1.25), ell(400, 566, 330, 44, "#FFE9C4"), ell(400, 566, 250, 30, "#F9DDB0"), lady(298, 580, 1.75, ELLA_BALL, "happy", ((-64, -120), (82, -134)), 4, shoe="glass", rot=-9, tilt=6, gems=True),
     gent(508, 580, 1.75, PRINCE, "happy", ((-84, -138), (60, -112)), -4, rot=9, tilt=-6), sparks([(60, 440, 12), (740, 450, 12), (120, 540, 9), (690, 545, 9)], "#fff")])

RUN = path("M-20 -100 Q-74 -74 -98 -30 Q-40 -14 44 -36 Q38 -80 18 -100 L22 -146 Q0 -154 -22 -146Z", "#141C46") + stroke("M-36 -26 L-70 -10 M30 -34 L56 -6 M-20 -136 L-60 -118 M20 -136 L62 -150", "#141C46", 12) + balls([(-26, -190), (0, -206), (26, -190), (-34, -168), (30, -168), (0, -180)], 18, "#141C46")
svg(15, "Bong!",
    "A huge palace clock shows midnight, with both hands pointing straight up. Twelve gold stars go round the clock face, one for each hour. Below it runs the small dark shape of Ella.", NIGHT,
    [stars(9, 50, 600), torn("M-20 60 Q80 20 160 -20 H640 Q720 20 820 60 V640 H-20Z", "#38427F", "#C9CCE6"), ell(400, 236, 226, 226, GOLD), ell(400, 236, 208, 208, ROSE), ell(400, 236, 196, 196, CREAM),
     *[spark(round(400 + 158 * math.sin(k * math.pi / 6)), round(236 - 158 * math.cos(k * math.pi / 6)), 30, "#D9982E") for k in range(12)], stroke("M400 236 V160", "#AE655F", 20) + stroke("M400 236 V122", "#28336E", 9), ell(400, 236, 18, 18, "#28336E"),
     word(100, 150, "BONG!", 50, rot=-12), word(704, 240, "BONG!", 50, rot=10), word(120, 420, "BONG!", 38, rot=8), rect(-20, 470, 840, 150, "#F0C27E"), rect(-20, 576, 840, 50, "#8A6A8E"), group(400, 584, .5, RUN, True)])

svg(16, "One slipper on the stairs",
    "Ella runs down the palace steps in the moonlight in her gold gown, with one foot bare. Her glass slipper sparkles on the steps behind her, and at the top the Prince reaches out.", NIGHT,
    [stars(6, 40, 300), moon(120, 90, 44), torn("M-20 420 Q160 380 330 400 V640 H-20Z", "#2F5B66"), rect(660, -10, 160, 260, "#D9A79E"), path("M690 250 V90 Q740 20 790 90 V250Z", "#FFDC83"),
     *[rect(520 - i * 78, 236 + i * 54, 400 + i * 80, 60, ("#F0CBBB", "#E3B8AB")[i % 2]) for i in range(7)], gent(650, 242, 1.02, PRINCE, "oh", ((-76, -130), (40, -92)), -5, rot=-4), slipper(402, 336, .95, True), sparks([(360, 290, 13), (440, 270, 9), (400, 262, 7)]),
     lady(226, 556, 1.6, ELLA_BALL, "oh", ((-58, -160), (62, -122)), 4, pose="run", flip=True, rot=-5, gems=True)])

svg(17, "Everybody back again",
    "On a moonlit road Ella, in her russet work dress again, holds up one glass slipper and smiles at it. Around her are a pumpkin, six grey mice, a big rat with white whiskers and six green lizards.", NIGHT,
    [stars(4, 44, 330), moon(640, 100, 54), torn("M-20 380 Q200 330 420 366 Q620 320 820 372 V640 H-20Z", "#39477F"), palace(110, 372, .38), torn("M-20 440 Q220 410 460 436 Q660 456 820 424 V640 H-20Z", "#2F5B66"), path("M-20 500 Q300 470 820 496 V640 H-20Z", "#B99B88"),
     pumpkin(566, 512, 1.4), lady(376, 556, 1.7, ELLA, "smile", ((-40, -90), (80, -178)), 5, front=slipper(90, -196, .8), tilt=6), mouse(702, 500, 1.1, True, rat=True), mouse(716, 544, .72, True), *[mouse(a, b, .72) for a, b in ((60, 492), (150, 486), (226, 500), (70, 540), (170, 542))],
     *[lizard(a, b, .78, f) for a, b, f in ((110, 586, False), (236, 588, False), (500, 590, True), (610, 584, True), (722, 592, True), (520, 548, True))], sparks([(560, 180, 12), (590, 250, 8), (490, 180, 7)])])

svg(18, "Push! Pull!",
    "Charlotte sits in a chair and tries to push her foot into the tiny glass slipper, but her heel sticks out. Margot tugs at her from behind, the Prince kneels in front, and Ella looks round the door.", MORNING,
    parlour() + [rect(30, 130, 150, 320, WOOD_D), rect(44, 144, 122, 306, "#59678A"), lady(112, 452, 1.15, ELLA, "smile", ((-20, -96), (32, -108)), 4, tilt=6), rect(18, 126, 66, 330, WOOD), ell(74, 300, 6, 6, GOLD),
     lady(262, 566, 1.4, MARGOT, "grump", ((-20, -110), (66, -112)), 4, rot=-8), chair(390, 580, 1.5, "#B9CBDD"), lady(390, 590, 1.5, CHARLOTTE, "grump", ((-44, -86), (44, -86)), 4, pose="chair", tilt=4),
     gent(684, 582, 1.45, PRINCE, "smile", ((-20, -64), (58, -62)), 4, pose="kneel", flip=True), ell(562, 528, 30, 16, CREAM), stroke("M544 520 l-12 -10 M556 508 l-4 -14", "#C43A52", 5), slipper(608, 546, .85)])

svg(19, "Something in her pocket",
    "In the kitchen Ella sits on a stool with a glass slipper on her foot and holds up the matching one from her pocket. The Prince kneels and laughs, and her stepsisters stare with open mouths.", MORNING,
    kitchen(False, "#FFE9B8", 130) + [glow(240, 330, 340, .6), lady(628, 556, 1.08, CHARLOTTE, "oh", ((-24, -126), (40, -92)), -5), lady(732, 566, 1.08, MARGOT, "oh", ((-62, -176), (56, -176)), -5), rect(150, 500, 130, 20, WOOD, 6), stroke("M170 520 V584 M262 520 V584", WOOD_D, 12),
     lady(216, 590, 1.75, ELLA, "happy", ((-58, -204), (30, -90)), front=slipper(-60, -224, .8), pose="chair", tilt=-4), gent(524, 594, 1.55, PRINCE, "happy", ((-20, -64), (54, -64)), 5, pose="kneel", tilt=6, flip=True), slipper(418, 534, .95), sparks([(56, 290, 13), (150, 210, 14), (60, 180, 9), (420, 480, 10)])])

svg(20, "A very squashy hug",
    "In the sunny morning garden Ella, wearing both glass slippers, hugs Charlotte and Margot, one in each arm. The godmother watches from behind the hill with her wand.", MORNING,
    [sun(110, 90, 40), cloud(330, 80, .9), lady(722, 482, 1.15, FAIRY, "happy", ((-36, -92), (48, -168)), front=wand(48, -168, 6, -52))] + garden(False) + [pumpkin(56, 590, 1.0), lady(212, 580, 1.55, CHARLOTTE, "happy", ((-40, -84), (60, -106)), rot=5, tilt=7), lady(588, 580, 1.55, MARGOT, "happy", ((-60, -106), (40, -84)), rot=-5, tilt=-7),
     lady(400, 588, 1.65, ELLA, "happy", ((-96, -128), (96, -128)), shoe="glass"), sparks([(690, 170, 12), (650, 210, 9), (740, 150, 8)]), can(728, 594, .7)])

svg(21, "Goodnight, lizards",
    "In the quiet palace garden at night, Ella and the Prince sit on the grass and look at the watering pot, where three lizards are asleep, with two more on the grass. The sixth lizard is asleep in one of the glass slippers.", NIGHT,
    [stars(11, 60, 330), moon(400, 90, 48), torn("M-20 380 Q200 330 420 360 Q620 320 820 372 V640 H-20Z", "#39477F"), palace(640, 384, .56), torn("M-20 450 Q240 420 460 444 Q660 460 820 436 V640 H-20Z", "#2F5B66"), torn("M-20 516 Q220 500 420 512 Q640 526 820 504 V640 H-20Z", "#3F7360"),
     gent(110, 556, 1.4, PRINCE, "smile", ((-30, -84), (32, -88)), 5, pose="kneel", tilt=6), lady(276, 562, 1.45, ELLA_BALL, "smile", ((-26, -88), (26, -88)), 5, pose="sit", shoe="#DDA27C", tilt=5), can(570, 566, 1.7),
     lizard(576, 450, .9, asleep=True), lizard(566, 516, .8, True, asleep=True), lizard(576, 564, .8, asleep=True), lizard(200, 592, .85, asleep=True), lizard(660, 594, .85, True, asleep=True), slipper(456, 590, 1.1), slipper(738, 560, 1.25, True), lizard(748, 540, .6, True, -14, True)])
