#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "The Weaver Girl and the Cowherd".

Usage: python3 weaver_gen.py <output-dir>

The cast is fixed (CAST): Weaver Girl = red robe, lilac skirt and scarf, two loops of black hair, silver star pin;
Cowherd = green tunic, straw-coloured trousers, topknot; their girl = orange, two buns; their boy = sky blue, one
tuft; the Ruler of Heaven = purple robe, flat-topped crown with bead strings, white beard. The Cow is golden, with a red cord and a bell.
Robes close left over right (a "y" to the viewer), so people are never flipped: `look` turns their faces instead.
Hands (L, R) are given as page coordinates, so they can be put exactly on the thing they hold.
"""
import math
import random
import sys
from functools import partial
from typing import Optional

from paper import CHEEK, INK, burst, craft, ell, group, human_face, path, rect, stroke, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "weaver")
Point = Optional[tuple]
SKIN, HAIR, SILVER, SILVER_D = "#F3C9A5", "#2A2230", "#E3E9F5", "#93A0BF"
GOLD, GOLD_D, CREAM, WOOD, WOOD_D = "#E5A93F", "#B9782A", "#FFF3DA", "#A06A45", "#6B432E"
RED, LILAC, RICE, RICE_D = "#D8435A", "#CBB8EC", "#7DB56A", "#5A9460"
NIGHT = [(0, "#141A47"), (.6, "#2E3580"), (1, "#6A5CA6")]
DEEP = [(0, "#0F1439"), (1, "#343C88")]
DAWN = [(0, "#8E86D0"), (.5, "#F3A9B8"), (1, "#FFE0C2")]
DAY = [(0, "#79C3E0"), (1, "#F4F1D6")]
DUSK = [(0, "#6C66B4"), (.55, "#EE9C8C"), (1, "#FBD9A2")]
DRY = [(0, "#F3B24E"), (1, "#FCE8B4")]
RAIN = [(0, "#66799F"), (1, "#BCCBD6")]


# ---------------------------------------------------------------- people
def pin(x: float, y: float, s: float = 1) -> str:
    """The silver star on a hairpin."""
    return sparkle(x, y, 11 * s, SILVER) + ell(x, y, 3 * s, 3 * s, "#8FB4F0")


def hair_weaver() -> tuple:
    loops = "M-12 -34 Q-40 -76 -22 -80 Q-4 -78 -8 -36 M12 -34 Q40 -76 22 -80 Q4 -78 8 -36"
    back = stroke(loops, "#8A82B0", 12) + stroke(loops, HAIR, 9) + path("M-35 -4 Q-50 40 -40 84 Q0 96 40 84 Q50 40 35 -4Z", HAIR)
    return back, path("M-34 6 Q-40 -39 0 -39 Q40 -39 34 6 Q30 -16 0 -27 Q-30 -16 -34 6Z", HAIR) + pin(0, -36)


def hair_cowherd() -> tuple:
    return ell(0, -48, 14, 15, HAIR) + stroke("M-10 -37 H10", "#E8893A", 7), path("M-33 0 Q-37 -38 0 -38 Q37 -38 33 0 Q26 -18 8 -23 L2 -16 L-6 -23 Q-26 -18 -33 0Z", HAIR)


def hair_girl() -> tuple:
    back = ell(-29, -30, 15, 15, HAIR) + ell(29, -30, 15, 15, HAIR) + stroke("M-24 -20 l-8 -5 M24 -20 l8 -5", RED, 6)
    return back, path("M-33 0 Q-37 -38 0 -38 Q37 -38 33 0 Q28 -17 0 -17 Q-28 -17 -33 0Z", HAIR)


def hair_boy() -> tuple:
    return stroke("M0 -34 Q-4 -54 -14 -58 M0 -34 Q4 -56 16 -56", HAIR, 8), path("M-27 -17 Q-20 -38 0 -38 Q20 -38 27 -17 Q10 -27 0 -18 Q-10 -27 -27 -17Z", HAIR) + stroke("M-6 -38 H6", RED, 6)


def hair_ruler() -> tuple:
    beads = "".join(ell(x, y, 3, 3, RED if j % 2 else "#FBFAFF") for x in (-44, -34, 34, 44) for j, y in enumerate((-50, -42, -34, -26)))
    crown = path("M-28 -24 L-26 -58 H26 L28 -24 Q0 -34 -28 -24Z", "#2F2A4A") + stroke("M-29 -27 Q0 -37 29 -27", "#F3C24B", 6) + ell(0, -44, 6, 6, RED) + path("M-52 -66 H52 L48 -54 H-48Z", "#F3C24B") + beads
    beard = path("M-27 12 Q-32 72 0 92 Q32 72 27 12 Q14 30 0 28 Q-14 30 -27 12Z", "#FBFAFF") + stroke("M-10 42 Q-10 60 -4 72 M10 42 Q10 60 4 72", "#D9DAEC", 3)
    return "", stroke("M-32 0 Q-34 -14 -28 -22 M32 0 Q34 -14 28 -22", "#FBFAFF", 9) + crown + beard


# robe, dark, collar, sash, lower half, wide sleeves, shoulder height, hair
CAST = {
    "weaver": (RED, "#A82C48", "#FFF6F0", "#8E7BD0", LILAC, True, 150, hair_weaver),
    "cowherd": ("#3FA083", "#2A7761", CREAM, "#E8893A", "#E6CC8E", False, 150, hair_cowherd),
    "girl": ("#F2963A", "#C76F1D", CREAM, RED, "#F2963A", False, 88, hair_girl),
    "boy": ("#5FB4E6", "#3A86BA", CREAM, "#F3C24B", "#FBE7B8", False, 88, hair_boy),
    "ruler": ("#7A4FA8", "#573583", "#F3C24B", "#F3C24B", "#7A4FA8", True, 150, hair_ruler),
}


def sleeve(sx: float, sy: float, hx: float, hy: float, col: str, dark: str, wide: bool) -> str:
    """An arm in its sleeve, from shoulder to wrist; wide sleeves hang down from the wrist."""
    side = 1 if sx > 0 else -1
    mx, my = (sx + hx) / 2 + side * 7, (sy + hy) / 2 + 12
    if not wide:
        return stroke(f"M{sx:g} {sy:g} Q{mx:g} {my:g} {hx:g} {hy:g}", dark, 22) + stroke(f"M{sx:g} {sy:g} Q{mx:g} {my:g} {hx:g} {hy:g}", col, 17)
    dx, dy = hx - sx, hy - sy
    ln = math.hypot(dx, dy) or 1
    nx, ny = (-dy / ln, dx / ln) if dx > 0 else (dy / ln, -dx / ln)
    a, b = (hx - nx * 9, hy - ny * 9), (hx + nx * 27 - dx * .12, hy + ny * 27 - dy * .12 + 8)
    out = path(f"M{sx:g} {sy - 9:g} Q{mx:g} {my - 12:g} {a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f} Q{mx + nx * 14:.0f} {my + ny * 14:.0f} {sx - side * 5:g} {sy + 26:g}Z", col)
    return out + stroke(f"M{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f}", dark, 6)


def figure(who: str, x: float, y: float, s: float, mood: str = "smile", L: Point = None, R: Point = None, look: tuple = (0, 0), pose: str = "stand", front: str = "", scarf: bool = True) -> str:
    """One of the cast. L, R: page points for the left and right hand as we see them. pose: stand, sit, ride. front: drawn under the hands."""
    robe, dark, collar, sash, low, wide, h, hair = CAST[who]
    kid = h < 100
    if pose != "stand":
        h -= 28 if kid else 52
    hands = [((p[0] - x) / s, (p[1] - y) / s) if p else (sgn * 44, -h + 62) for p, sgn in ((L, -1), (R, 1))]
    waist, out = -h + (40 if kid else 58), ""
    back, top = hair()
    at = f'<g transform="translate({look[0] * 4:g} {-h - 39}) scale(1.18)">'
    out += f"{at}{back}</g>"
    if who == "weaver" and scarf:
        out += stroke(f"M-30 {-h + 14} Q-96 {-h + 30} -84 {-h + 84} Q-74 {-h + 116} -104 {-h + 132} M30 {-h + 14} Q96 {-h + 30} 84 {-h + 84} Q76 {-h + 116} 106 {-h + 126}", "#B6A5E6", 13)
    if wide:
        hem = 74 if pose != "stand" else 54
        out += ell(-15, -3, 14, 7, dark) + ell(15, -3, 14, 7, dark) if pose == "stand" else ""
        out += path(f"M-24 {waist - 6} Q-36 {waist / 2:g} {-hem} -8 Q0 4 {hem} -8 Q36 {waist / 2:g} 24 {waist - 6}Z", low)
        out += stroke(f"M-10 {waist + 8} Q-14 {waist / 2:g} -24 -12 M10 {waist + 8} Q14 {waist / 2:g} 24 -12", dark if who == "ruler" else "#A994D8", 3)
    elif pose == "stand":
        out += stroke(f"M-13 {waist + 10} V-12 M13 {waist + 10} V-12", low, 20) + ell(-15, -4, 14, 7, WOOD_D) + ell(15, -4, 14, 7, WOOD_D)
    elif pose == "sit":
        out += stroke("M20 -24 Q58 -30 46 -10 Q10 -4 -26 -8", low, 20) + stroke("M-20 -24 Q-58 -30 -46 -10 Q-10 -4 26 -8", low, 20)
    else:
        out += stroke("M4 -24 Q34 -22 30 8 L30 28", low, 21) + ell(37, 38, 15, 8, WOOD_D)
    skirt = waist + (6 if wide else 32 if kid else 44)
    out += path(f"M-25 {-h} Q-33 {waist} -36 {skirt} Q0 {skirt + 7} 36 {skirt} Q33 {waist} 25 {-h} Q0 {-h - 9} -25 {-h}Z", robe)
    out += path(f"M-9 {-h - 8} L9 {-h - 8} L4 {-h + 12} L-4 {-h + 12}Z", SKIN, flat=True)
    out += stroke(f"M-13 {-h - 4} L8 {-h + 24}", collar, 8) + stroke(f"M13 {-h - 4} L-26 {waist - 4}", dark, 11) + stroke(f"M13 {-h - 4} L-26 {waist - 4}", collar, 8)
    out += stroke(f"M-31 {waist} Q0 {waist + 5} 31 {waist}", sash, 11) + stroke(f"M8 {waist + 4} l4 24 M13 {waist + 4} l10 20", sash, 5)
    for sgn, (hx, hy) in zip((-1, 1), hands):
        out += sleeve(sgn * 23, -h + 13, hx, hy, robe, dark, wide)
    out += front + "".join(ell(hx, hy, 9.5, 9.5, SKIN) for hx, hy in hands)
    head = ell(-32, 4, 6, 8, SKIN) + ell(32, 4, 6, 8, SKIN) + ell(0, 0, 33, 33, SKIN)
    face = f'<g transform="translate({look[0] * 8:g} {look[1] * 6:g})">{human_face(mood, "#C9C6D8" if who == "ruler" else HAIR)}</g>'
    if mood == "sad":
        face += path("M-16 8 q-7 11 0 14 q7 -3 0 -14Z", "#79C4F2", flat=True)
    head += top + face
    return group(x, y, s, f"{out}{at}{head}</g>")


# ---------------------------------------------------------------- the Cow and the magpies
def cow_head(mood: str, look: tuple) -> str:
    out = path("M-28 -44 Q-62 -50 -56 -86 Q-44 -66 -14 -58Z M28 -44 Q62 -50 56 -86 Q44 -66 14 -58Z", CREAM)
    out += path("M-40 -32 Q-86 -46 -86 -20 Q-70 -4 -38 -10Z M40 -32 Q86 -46 86 -20 Q70 -4 38 -10Z", GOLD_D)
    out += path("M-46 -42 Q0 -72 46 -42 Q54 4 36 38 H-36 Q-54 4 -46 -42Z", GOLD) + path("M-18 -58 Q-12 -30 -20 -20 Q-6 -26 0 -14 Q8 -26 20 -22 Q12 -34 18 -58 Q0 -66 -18 -58Z", "#F7CF72")
    ex, ey = look[0] * 4, look[1] * 4
    if mood == "happy":
        out += stroke("M-34 -8 q9 -10 18 0 M16 -8 q9 -10 18 0", INK, 4)
    else:
        r = 13 if mood == "oh" else 11
        out += "".join(ell(a, -8, r, r, "#fff") + ell(a + ex, -8 + ey, 7, 7, INK) + ell(a + ex + 2, -11 + ey, 2.3, 2.3, "#fff") for a in (-25, 25))
        out += stroke("M-35 -27 q10 -7 20 -1 M15 -28 q10 -6 20 1", GOLD_D, 4)
    out += ell(-40, 14, 8, 6, CHEEK, .4) + ell(40, 14, 8, 6, CHEEK, .4) + ell(0, 36, 43, 27, CREAM) + ell(-15, 28, 5, 6.5, "#A9695A") + ell(15, 28, 5, 6.5, "#A9695A")
    if mood == "tired":
        return out + stroke("M-14 46 Q0 50 14 46", "#8E3B33", 4) + path("M0 48 H18 Q22 74 10 76 Q-1 74 0 48Z", "#EE8C96")
    if mood in ("talk", "happy"):
        return out + path("M-17 43 Q0 47 17 43 Q12 60 0 60 Q-12 60 -17 43Z", "#8E3B33")
    return out + (ell(0, 50, 7, 8, "#8E3B33") if mood == "oh" else stroke("M-14 45 q14 10 28 0", "#8E3B33", 4))


def cow(x: float, y: float, s: float = 1, mood: str = "smile", look: tuple = (0, 0), flip: bool = False, pose: str = "stand", head: tuple = (122, -176), hat: str = "", rot: float = 0) -> str:
    """The golden Cow, about 330 long, facing right (flip: left). pose: stand, fly (clouds at her hooves) or lie."""
    out, drop = "", 52 if pose == "lie" else 0
    if pose == "fly":
        legs = ((-60, -80, -112, -40), (-88, -84, -150, -62), (62, -78, 104, -34), (84, -84, 146, -56))
        out += "".join(scroll(c - 6, d + 12, .42, "#FFFFFF") for _, _, c, d in legs)
        out += "".join(stroke(f"M{a} {b} L{c} {d}", GOLD_D if i % 2 else GOLD, 25) + ell(c, d, 13, 11, WOOD_D) for i, (a, b, c, d) in enumerate(legs))
    elif pose == "stand":
        out += stroke("M-58 -80 V-14 M58 -80 V-14", GOLD_D, 25) + stroke("M-60 -6 h4 M56 -6 h4", WOOD_D, 13)
        out += stroke("M-90 -84 V-14 M88 -84 V-14", GOLD, 27) + stroke("M-93 -6 h6 M85 -6 h6", WOOD_D, 13)
    body = stroke("M-112 -134 Q-146 -120 -138 -70", GOLD, 9) + path("M-146 -74 Q-154 -42 -136 -38 Q-122 -46 -130 -74Z", WOOD_D)
    body += path("M-116 -106 Q-122 -162 -56 -160 Q10 -152 66 -168 Q122 -166 120 -104 Q112 -62 30 -60 Q-50 -52 -96 -66 Q-114 -78 -116 -106Z", GOLD) + path("M-92 -72 Q-20 -88 82 -74 Q30 -52 -40 -58 Q-80 -60 -92 -72Z", "#F6D58B", flat=True)
    if pose == "lie":
        body += stroke("M-70 -64 Q-30 -56 -8 -62 M98 -72 Q120 -56 140 -62", GOLD_D, 23) + ell(-2, -62, 12, 10, WOOD_D) + ell(146, -62, 12, 10, WOOD_D)
    hx, hy = head
    body += path(f"M60 -160 L{hx - 36} {hy + 6} L{hx + 24} {hy + 34} L112 -88Z", GOLD) + stroke(f"M{hx - 34} {hy + 44} Q{hx} {hy + 82} {hx + 34} {hy + 44}", RED, 8)
    body += path(f"M{hx - 13} {hy + 86} Q{hx - 11} {hy + 66} {hx} {hy + 66} Q{hx + 11} {hy + 66} {hx + 13} {hy + 86}Z", "#F7D04E", flat=True) + ell(hx, hy + 88, 4, 4, WOOD_D)
    out += f'<g transform="translate(0 {drop})">{body}<g transform="translate({hx} {hy})">{cow_head(mood, look)}{hat}</g></g>'
    return group(x, y, s, out, flip, rot=rot)


def magpie(x: float, y: float, s: float = 1, wing: str = "up", flip: bool = False, rot: float = 0) -> str:
    """A magpie, about 130 long, facing right (flip: left): black and white, with blue wings and tail. wing: up, down, fold."""
    black, blue = "#20222E", "#2F6FC4"
    out = path("M-16 -6 L-86 -14 L-92 0 L-84 8 L-14 12Z", "#1F4E94") + stroke("M-20 2 L-84 -2", "#4FA3D8", 3)
    out += path("M-28 0 Q-20 -22 14 -20 Q40 -14 34 6 Q18 24 -8 20 Q-24 14 -28 0Z", black) + path("M-20 7 Q4 2 26 9 Q12 24 -8 20 Q-17 16 -20 7Z", "#fff", flat=True)
    out += path("M42 -20 L64 -12 L42 -6Z", "#3A3D4C", flat=True) + ell(32, -14, 16, 15, black) + ell(37, -17, 4.6, 4.6, "#fff") + ell(38, -17, 2.4, 2.4, INK)
    shapes = {"up": "M-14 -10 Q-34 -50 -66 -70 Q-10 -78 18 -10Z", "down": "M-14 -6 Q-24 30 -50 48 Q4 46 18 -4Z", "fold": "M-46 2 Q-20 -22 16 -12 Q10 8 -46 2Z"}
    patch = {"up": "M-8 -12 Q-18 -36 -28 -44 Q6 -40 14 -12Z", "down": "M-8 -4 Q-10 14 -20 24 Q6 20 14 -4Z", "fold": "M-10 -8 Q4 -16 15 -11 Q10 0 -8 -1Z"}
    return group(x, y, s, out + path(shapes[wing], blue) + path(patch[wing], "#fff", flat=True), flip, shadow=wing == "up", rot=rot)


def bridge(x0: float, x1: float, y: float, rise: float, n: int, s: float) -> str:
    """Magpies tucked wing over wing into an arch from (x0, y) to (x1, y), its middle `rise` higher."""
    out = ""
    for row in (0, 1):
        for i in sorted(range(n), key=lambda k: -abs(k - n / 2 + .5)):
            t = (i + .5) / n + (0 if row else .28 / n * (1 if i < n / 2 else -1))
            slope = -4 * rise * (1 - 2 * t) / (x1 - x0)
            out += magpie(x0 + (x1 - x0) * t, y - 4 * rise * t * (1 - t) + row * 30 * s, s, "down" if row else "fold", t > .5, math.degrees(math.atan(slope)))
    return out


# ---------------------------------------------------------------- sky
def sparkle(x: float, y: float, r: float, col: str = "#FFF7D6") -> str:
    k = r * .24
    return path(f"M{x:g} {y - r:g} L{x + k:g} {y - k:g} L{x + r:g} {y:g} L{x + k:g} {y + k:g} L{x:g} {y + r:g} L{x - k:g} {y + k:g} L{x - r:g} {y:g} L{x - k:g} {y - k:g}Z", col, flat=True)


def stars(seed: int, n: int, y1: int = 600, y0: int = 10) -> str:
    rnd = random.Random(seed)
    return "".join(sparkle(rnd.randint(10, 790), rnd.randint(y0, y1), rnd.choice((4, 5, 7, 10))) for _ in range(n))


def moon(x: float, y: float, r: float) -> str:
    return ell(x, y, r + 18, r + 18, "#FFF3C4", .18) + ell(x, y, r, r, "#FFF0BE") + ell(x - r * .3, y + r * .2, r * .16, r * .13, "#F0D99A") + ell(x + r * .32, y - r * .25, r * .1, r * .08, "#F0D99A")


def scroll(x: float, y: float, s: float = 1, col: str = "#FFFFFF", line: str = "#A9B4DE", flip: bool = False) -> str:
    """A curling cloud, as on old Chinese robes and roofs; about 190 wide."""
    out = path("M-92 22 Q-100 -8 -66 -10 Q-62 -44 -26 -38 Q-2 -66 30 -42 Q64 -42 62 -10 Q98 -8 94 22 Q60 30 0 26 Q-60 30 -92 22Z", col)
    out += stroke("M-70 14 Q-84 0 -66 -2 Q-54 2 -62 10 M-34 14 Q-50 -26 -20 -26 Q0 -22 -8 -8 Q-18 -4 -20 -12 M20 14 Q8 -34 36 -30 Q54 -22 42 -10 Q32 -8 32 -16 M58 14 Q84 12 78 0", line, 4)
    return group(x, y, s, out, flip, shadow=s > .5)


def bank(d: str, col: str, line: str, curls: list) -> str:
    """A big torn bank of cloud, with printed curls at the given points."""
    out = torn(d, col)
    return out + stroke(" ".join(f"M{x} {y} q-6 -34 26 -30 q24 6 14 24 q-14 8 -16 -8 M{x - 40} {y + 4} q50 14 104 0" for x, y in curls), line, 4)


def river(d: str, flow: str, gems: list) -> str:
    """The Silver River: a torn band of pale paper, with currents and stars in it."""
    return torn(d, "#A9BCEB") + stroke(flow, "#DCE7FC", 9, .85) + "".join(sparkle(x, y, r, "#FFFFFF") for x, y, r in gems)


def rainfall(seed: int, n: int, y0: int = 120) -> str:
    rnd = random.Random(seed)
    return stroke(" ".join(f"M{rnd.randint(0, 800)} {rnd.randint(y0, 560)} l-5 22" for _ in range(n)), "#E4F0FA", 3, .7)


# ---------------------------------------------------------------- things
def shuttle(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    """The silver weaving shuttle, a little boat with thread in its middle."""
    return group(x, y, s, path("M-46 0 Q0 -26 46 0 Q0 26 -46 0Z", SILVER) + ell(0, 0, 21, 8, SILVER_D) + stroke("M-12 -5 V5 M-6 -6 V6 M0 -7 V7 M6 -6 V6 M12 -5 V5", "#F29AB4", 4), rot=rot)


def loom(x: float, y: float, s: float = 1, cloth: tuple = ("#F7A8BC", "#FFFFFF", "#F9C7A8")) -> str:
    """An upright loom, 220 wide and 290 tall; the cloth on it is woven cloud."""
    out = rect(-96, -276, 192, 254, "#FFFDF6", 2) + stroke(" ".join(f"M{a} -272 V-120" for a in range(-88, 92, 11)), "#9FA8D2", 2.4)
    for i in range(7):
        out += path(f"M-92 {-140 + i * 17} q23 -12 46 0 t46 0 t46 0 t46 0 V{-122 + i * 17} H-92Z", cloth[i % 3])
    out += stroke("M-104 0 V-290 M104 0 V-290", WOOD_D, 17) + stroke("M-122 -282 H122 M-112 -20 H112", WOOD, 17) + stroke("M-100 -196 H100", WOOD, 9)
    return group(x, y, s, out)


def bowl(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    return group(x, y, s, path("M-30 -22 H30 Q26 2 0 2 Q-26 2 -30 -22Z", "#4C74C4") + ell(0, -22, 30, 8, CREAM) + stroke("M-24 -12 Q0 -4 24 -12", "#fff", 3), shadow=False, rot=rot)


def basket(x: float, y: float, s: float, who: str, mood: str, look: tuple = (0, 0), L: Point = None, R: Point = None) -> str:
    """A carrying basket on ropes with a child looking out; (x, y) is the bottom of the basket, the pole is 178 above it."""
    out = stroke("M-40 -54 L0 -178 L40 -54", "#D9B36A", 5)
    weave = path("M-46 -56 H46 L36 0 H-36Z", "#C98F4A") + stroke("M-42 -40 H42 M-40 -24 H40 M-37 -9 H37", "#8F5E2B", 4) + stroke("M-24 -52 L-20 -4 M0 -52 V-4 M24 -52 L20 -4", "#E8BC78", 4) + stroke("M-46 -57 H46", "#8F5E2B", 9)
    return group(x, y, s, out, shadow=False) + figure(who, x, y - 8 * s, s * .82, mood, L or (x - 32 * s, y - 60 * s), R or (x + 32 * s, y - 60 * s), look) + group(x, y, s, weave) + "".join(ell(x + a * 32 * s, y - 60 * s, 8 * s, 7 * s, SKIN) for a, p in ((-1, L), (1, R)) if not p)


def hut(x: float, y: float, s: float = 1, lit: bool = False) -> str:
    """The cowherd's little house: pale walls and a thatched roof with turned-up corners."""
    out = rect(-100, -110, 200, 110, "#EBD3A6") + stroke("M-94 -108 V0 M94 -108 V0 M-100 -60 H-34 M34 -60 H100", WOOD, 8) + rect(-30, -82, 60, 82, WOOD_D)
    out += rect(46, -84, 38, 36, "#FFD66E" if lit else "#7E6A5E") + stroke("M65 -84 V-48 M46 -66 H84", WOOD, 4)
    out += path("M-146 -104 Q-112 -112 -76 -190 Q0 -204 76 -190 Q112 -112 146 -104 Q132 -84 104 -96 Q0 -80 -104 -96 Q-132 -84 -146 -104Z", "#C9A04E")
    return group(x, y, s, out + stroke("M-70 -184 Q-84 -140 -106 -108 M-26 -190 L-38 -96 M26 -190 L38 -96 M70 -184 Q84 -140 106 -108", "#97722E", 4) + stroke("M-76 -190 Q0 -204 76 -190", "#97722E", 11))


def lantern(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, stroke("M0 -48 V-26 M0 24 V44", "#F3C24B", 4) + ell(0, 0, 27, 24, "#E2463C") + stroke("M-12 -21 Q-22 0 -12 21 M12 -21 Q22 0 12 21 M0 -23 V23", "#B52E2C", 3) + stroke("M-11 -25 H11 M-11 25 H11", "#F3C24B", 6))


def hills(col: str = "#8CC07A", far: str = "#74AFA0", y: int = 400) -> list:
    return [torn(f"M-20 {y} Q90 {y - 110} 210 {y - 40} Q330 {y - 150} 470 {y - 40} Q610 {y - 130} 820 {y - 30} V640 H-20Z", far),
            torn(f"M-20 {y + 60} Q200 {y + 14} 420 {y + 46} Q640 {y + 70} 820 {y + 26} V640 H-20Z", col)]


def rice(pts: list, col: str = "#4E9A5B", droop: bool = False) -> str:
    leaf = "q-14 -8 -20 8 M{0} {1} q2 -22 16 -8 M{0} {1} q-4 -16 -8 -20" if droop else "l-9 -26 M{0} {1} l0 -34 M{0} {1} l9 -26"
    return stroke(" ".join(f"M{a} {b} " + leaf.format(a, b) for a, b in pts), col, 4)


def flower(x: float, y: float, col: str = "#F48FA8") -> str:
    return stroke(f"M{x} {y} v-16", "#4E8A4A", 3) + "".join(ell(x + a, y - 20 + b, 5, 5, col) for a, b in ((-5, -2), (5, -2), (-3, 5), (3, 5), (0, -7))) + ell(x, y - 20, 3, 3, "#FFE48A")


def willow(x: float, y: float) -> str:
    """The talking willow: a face in its trunk, long green strands all round."""
    out = path("M-58 0 Q-34 -40 -40 -150 Q-44 -250 -86 -300 H96 Q44 -250 44 -150 Q38 -40 66 0Z", "#94704F") + "".join(ell(a, b, 74, 54, "#7DB668") for a, b in ((-120, -330), (-40, -380), (60, -384), (140, -330), (10, -330)))
    out += stroke(" ".join(f"M{a} {-330 + abs(a) // 6} Q{a * 1.15:g} -230 {a * 1.12:g} {-150 + (i % 3) * 28}" for i, a in enumerate(range(-180, 200, 24)) if abs(a) > 60), "#5F9C55", 8)
    out += stroke(" ".join(f"M{a} {-350 + abs(a) // 6} Q{a * 1.1:g} -260 {a * 1.08:g} {-190 + (i % 3) * 30}" for i, a in enumerate(range(-170, 190, 24)) if abs(a) > 56), "#97CC78", 6)
    out += stroke("M-24 -170 q9 -10 18 0 M8 -170 q9 -10 18 0", INK, 4) + ell(-26, -152, 8, 6, CHEEK, .5) + ell(30, -152, 8, 6, CHEEK, .5) + path("M-14 -146 Q2 -142 18 -146 Q14 -124 2 -124 Q-10 -124 -14 -146Z", "#5A3324", flat=True)
    return group(x, y, 1, out)


def word(x: float, y: float, text: str, size: int = 44, col: str = "#A82C48", rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


# ---------------------------------------------------------------- pages
svg(1, "The Weaver Girl and the Cowherd",
    "Under a big moon, black, white and blue magpies make a bridge over a river of stars. The Weaver Girl in her red robe and the Cowherd in his green tunic reach for each other on top of it, and the golden Cow watches from a cloud.", NIGHT,
    [stars(3, 40, 420), moon(400, 150, 92), river("M220 640 Q330 520 260 420 Q340 380 540 420 Q480 520 580 640Z", "M330 450 Q370 520 320 600 M420 440 Q400 520 450 600 M480 470 Q470 530 520 600", [(380, 540, 12), (440, 570, 9), (350, 580, 8)]),
     bank("M-20 450 Q90 420 190 460 Q290 500 300 640 H-20Z", "#7F74C2", "#B8AEE6", [(90, 560), (200, 596)]), bank("M820 430 Q690 410 610 460 Q520 510 510 640 H820Z", "#7F74C2", "#B8AEE6", [(590, 600)]),
     bridge(90, 710, 500, 90, 7, .95), figure("weaver", 310, 420, 1.05, "happy", (246, 332), (394, 326), (.9, 0)), figure("cowherd", 482, 420, 1.05, "happy", (408, 326), (546, 326), (-.9, 0)), cow(704, 590, .66, "happy", (-1, 0), True)])

svg(2, "The Cowherd and his Cow",
    "On a sunny green hillside, the Cowherd in his green tunic brushes the back of a big golden Cow. She wears a bell on a red cord. A little thatched house stands behind.", DAY,
    [ell(700, 90, 60, 60, "#FFE9A8", .6), ell(700, 90, 44, 44, "#FFD05A"), scroll(170, 110, .9), scroll(470, 80, .6)] + hills() + [hut(120, 440, .8), rice([(300, 440), (350, 446), (400, 440), (690, 440), (740, 446)]),
     cow(500, 572, 1.35, "happy"), figure("cowherd", 246, 580, 1.4, "happy", None, (374, 368), (.9, 0), front=group(94, -154, 1, rect(-24, 2, 48, 12, WOOD_D) + stroke("M-18 16 v7 M-9 16 v7 M0 16 v7 M9 16 v7 M18 16 v7", CREAM, 3), shadow=False)),
     flower(60, 580), flower(700, 588, "#fff"), flower(764, 560)])

svg(3, "More hay, please",
    "Inside the little house at night, the golden Cow leans in with her mouth open, talking. The Cowherd sits on the floor with wide eyes and his hands up, and his bowl of noodles tips over.", [(0, "#5B3B3A"), (1, "#8A5A45")],
    [rect(0, 0, 800, 450, "#A8744F", 0), stroke("M0 90 H800 M0 200 H800 M0 310 H800", "#8D5D3E", 5), rect(70, 70, 150, 140, "#1E2660", 6), moon(168, 120, 24), sparkle(110, 170, 9), sparkle(100, 105, 6), stroke("M70 70 H220 V210 H70Z M145 70 V210", WOOD_D, 10),
     torn("M-20 450 Q300 436 820 452 V640 H-20Z", "#D9AE63"), stroke("M390 0 V60", WOOD_D, 5), ell(390, 110, 130, 120, "#FFD36B", .2), lantern(390, 108, 1.2),
     cow(650, 600, 1.7, "talk", (1, .3), True), figure("cowherd", 200, 590, 1.55, "oh", (106, 380), (296, 384), (.9, -.2), "sit"),
     bowl(352, 540, 1.3, 58), stroke("M372 536 q26 -14 34 6 q6 18 28 10 M374 546 q14 0 20 14 q14 12 30 2 M370 552 q0 18 24 22", CREAM, 6)])

svg(4, "The Weaver Girl",
    "High among pink clouds at sunrise, the Weaver Girl in a red robe sits at a tall wooden loom with a silver shuttle in her hand. Pink, white and peach cloud cloth grows on the loom, and new clouds float away.", DAWN,
    [bank("M-20 380 Q120 310 260 360 Q420 290 560 350 Q700 300 820 350 V640 H-20Z", "#F6B9C6", "#FCE0E4", [(80, 440), (330, 420), (720, 420)]), scroll(110, 110, .9, "#FFF3EE", "#EFA3B5"), scroll(300, 60, .55, "#FBD0C6", "#EFA3B5"), scroll(90, 260, .6, "#FFD9C9", "#EFA3B5"),
     bank("M-20 500 Q160 450 330 490 Q520 440 820 500 V640 H-20Z", "#FFF1EC", "#F1B4C0", [(80, 580), (700, 586)]), loom(300, 560, 1.4), figure("weaver", 596, 580, 1.55, "happy", (464, 366), None, (-.9, .1), "sit"), shuttle(448, 366, .95, -14), ell(468, 370, 13, 13, SKIN)])

svg(5, "Down, down, down",
    "The Weaver Girl leans over the edge of a high cloud and reaches down. Her silver shuttle is falling through the sky, trailing a pink thread. Far below are green hills, a tiny house and a tiny golden Cow.", DAY,
    hills(y=520) + [hut(600, 560, .36), cow(470, 578, .26), rice([(300, 570), (330, 576), (680, 570), (710, 576)]), scroll(640, 120, .8), scroll(560, 330, .55, flip=True),
     figure("weaver", 262, 310, 1.3, "oh", (150, 272), (404, 276), (.7, .9), "sit"), bank("M-20 276 Q90 254 190 286 Q290 262 366 296 Q400 330 340 356 Q200 380 110 360 Q30 380 -20 360Z", "#FFF4F2", "#E3B4C6", [(60, 338), (210, 344)]),
     stroke("M404 282 Q470 320 424 364 Q396 396 452 424", "#F29AB4", 5), shuttle(466, 432, 1.0, 52), stroke("M426 470 l-8 -24 M508 398 l-10 -22 M450 480 l-6 -14", "#fff", 5)])

svg(6, "BONK!",
    "In the meadow, the silver shuttle bounces off the golden Cow's head with a bonk. She looks up in surprise. The Cowherd beside her throws up his hands.", DAY,
    [scroll(130, 100, .8)] + hills("#9CCB78", "#6FAE9B", 430) + [cow(610, 640, 1.9, "oh", (0, -1), True), figure("cowherd", 118, 590, 1.35, "oh", (40, 340), (200, 340), (.9, .1)),
     shuttle(378, 128, 1.1, -24), burst(376, 128, 62, "#FFD24A", 8), stroke("M378 0 V44 M348 0 V26 M408 0 V26", "#F29AB4", 5), word(610, 130, "BONK!", 78, rot=6), flower(60, 590), flower(752, 590, "#fff")])

svg(7, "Is this yours?",
    "The Weaver Girl floats down on a curly cloud. The Cowherd holds out the silver shuttle and she takes it with a smile. In the sky above them is a cloud shaped like a rabbit.", DAY,
    [group(560, 130, 1.1, ell(-10, 14, 72, 36, "#fff") + ell(70, -10, 32, 29, "#fff") + ell(56, -56, 11, 30, "#fff") + ell(84, -56, 11, 30, "#fff") + ell(-84, 4, 17, 17, "#fff") + ell(80, -12, 3.6, 3.6, "#8AA6C8") + stroke("M96 0 q-4 6 -10 4", "#8AA6C8", 3))] + hills("#A5CF7C", "#7DB9A6") +
    [stroke("M-20 60 Q120 120 60 260 Q30 380 150 500", "#FFF1F2", 44), stroke("M-20 60 Q120 120 60 260 Q30 380 150 500", "#F5B9C8", 5), figure("weaver", 240, 530, 1.4, "happy", None, (374, 386), (.9, .1), scarf=False), scroll(230, 546, 1.35, "#FFF6F4", "#EFA3B5"),
     shuttle(410, 388, 1.0), figure("cowherd", 560, 580, 1.4, "smile", (446, 392), None, (-.9, 0)), ell(374, 390, 13, 13, SKIN), flower(700, 584), flower(740, 566, "#fff"), rice([(660, 452), (700, 446), (740, 452)])])

svg(8, "A very knotty blanket",
    "The Cowherd sits tangled up in pink thread, holding out his hands. The Weaver Girl laughs beside him, and the golden Cow behind them wears a lumpy pink knot on her horns.", [(0, "#8FD0D6"), (1, "#FBE9C8")],
    hills("#B4D07A", "#86BE98", 380) + [scroll(120, 90, .7), cow(420, 480, 1.15, "smile", (0, -1), head=(0, -200), hat=group(0, -80, 1, ell(-22, 4, 25, 20, "#F29AB4") + ell(22, 2, 25, 20, "#F7B7C8") + ell(0, -14, 26, 21, "#F29AB4") + stroke("M-36 6 Q0 -30 34 6 M-20 16 Q10 -10 14 -30 M-14 -26 Q-10 10 26 14", "#C95A80", 5))),
     figure("weaver", 180, 584, 1.4, "happy", (150, 474), (228, 474), (.8, 0), "sit"), figure("cowherd", 600, 584, 1.45, "oh", (482, 440), (718, 440), (-.6, .4), "sit"),
     stroke("M482 440 Q540 520 600 470 Q660 420 718 440 M486 446 Q560 400 640 500 Q690 530 716 446 M530 520 Q600 560 670 510 Q640 470 560 500 Q520 540 600 548 M556 356 Q600 330 646 352 M670 540 Q560 580 440 560 Q380 548 330 572", "#E0668C", 6), shuttle(322, 574, .75, 10), flower(60, 588)])

svg(9, "Ask the willow tree",
    "A willow tree with a smiling face in its trunk is hung with two red lanterns. In front of it the Weaver Girl and the Cowherd hold hands, and the golden Cow looks on proudly.", [(0, "#F7C98A"), (1, "#FFF0D2")],
    hills("#A9CB74", "#C4B86C", 420) + [willow(360, 520), lantern(180, 296), lantern(440, 212), cow(140, 584, .82, "happy", head=(122, -196)),
     figure("weaver", 510, 584, 1.15, "happy", None, (608, 476), (.8, 0), scarf=False), figure("cowherd", 704, 584, 1.15, "happy", (608, 476), None, (-.8, 0)), *[ell(a, b, 5, 4, "#F48FA8") for a, b in ((320, 560), (350, 588), (420, 566), (380, 550), (30, 590))]])

DUMPLINGS = [(328, 440), (376, 440), (424, 440), (472, 440), (352, 418), (400, 416), (448, 418)]
svg(10, "Seven dumplings",
    "At sunset the family sits round a low table outside their house: the Weaver Girl, a little girl in orange, a little boy in blue, and the Cowherd. Seven dumplings are piled on a plate, and the golden Cow peeps over from behind.", DUSK,
    hills("#8DB56C", "#8E86A8", 380) + [hut(120, 400, .95, True), cow(400, 470, 1.15, "smile", (0, 1), head=(0, -216)), figure("weaver", 110, 566, 1.25, "happy", None, (196, 470), (.8, .1), "sit", scarf=False), figure("cowherd", 690, 566, 1.25, "happy", (604, 470), None, (-.8, .1), "sit"),
     figure("girl", 254, 530, 1.2, "happy", (218, 470), (300, 452), (.7, .3)), figure("boy", 548, 530, 1.2, "oh", (500, 452), (584, 470), (-.7, .3)), rect(180, 474, 440, 28, WOOD, 8, True), rect(210, 502, 26, 70, WOOD_D), rect(564, 502, 26, 70, WOOD_D),
     ell(400, 462, 118, 17, "#4C74C4"), ell(400, 457, 104, 12, "#F2F5FB"), *[path(f"M{a - 26} {b + 12} Q{a - 20} {b - 18} {a} {b - 20} Q{a + 20} {b - 18} {a + 26} {b + 12} Q{a} {b + 18} {a - 26} {b + 12}Z", "#FFF6E2") + stroke(f"M{a - 12} {b - 10} l4 8 M{a} {b - 14} v9 M{a + 12} {b - 10} l-4 8", "#D8BF94", 3) for a, b in DUMPLINGS]])

svg(11, "Where are the clouds?",
    "A huge hot sun blazes in a yellow sky with no clouds at all. The ground is cracked and the rice droops. The golden Cow lies down with her tongue out, and the Weaver Girl looks up with her hands spread and her mouth open.", DRY,
    [ell(230, 150, 150, 150, "#FFE08A", .5), ell(230, 150, 100, 100, "#FF9B3D"), stroke(" ".join(f"M{230 + math.cos(k * .524) * 124:.0f} {150 + math.sin(k * .524) * 124:.0f} L{230 + math.cos(k * .524) * 168:.0f} {150 + math.sin(k * .524) * 168:.0f}" for k in range(12)), "#FFB84A", 13),
     torn("M-20 400 Q200 350 420 392 Q620 350 820 384 V640 H-20Z", "#D8A860"), torn("M-20 470 Q260 440 520 466 Q680 480 820 456 V640 H-20Z", "#E9C684"), stroke("M40 520 l50 22 l-14 36 M90 542 l60 -10 l36 30 M420 600 l24 -34 l54 -8 M444 566 l-40 -20 M740 520 l-40 20 l12 40 M700 540 l-44 -8", "#AE7B3E", 5),
     rice([(60, 470), (120, 464), (180, 470), (470, 480), (520, 474), (760, 480)], "#A8903C", True), cow(230, 590, 1.25, "tired", (1, -1), pose="lie"), figure("weaver", 620, 584, 1.5, "oh", (520, 440), (720, 440), (-.6, -1), scarf=False)])

svg(12, "The sky needs you",
    "The Ruler of Heaven, with a flat-topped crown hung with beads and a white beard, looks out of the evening clouds. The Weaver Girl rises toward him on a small cloud and looks back, waving. Below, the Cowherd, the little girl and the little boy wave goodbye.", DUSK,
    [figure("ruler", 170, 330, 1.18, "talk", (84, 226), (276, 190), (.8, .5)), bank("M-20 220 Q60 190 130 232 Q230 200 330 246 Q360 300 280 320 Q120 350 -20 330Z", "#F7C2B4", "#FFF0E4", [(70, 300), (220, 302)]), scroll(700, 90, .7, "#FBCDB8", "#E08F92")] + hills("#7FA86A", "#7D78A6", 460) +
    [figure("weaver", 450, 320, 1.0, "sad", None, (530, 176), (.7, .8)), scroll(450, 332, .95, "#FFF6F0", "#EFA3B5"), figure("cowherd", 690, 588, 1.1, "sad", (606, 370), None, (-.7, -.7)), figure("girl", 540, 592, 1.1, "sad", (478, 446), None, (-.5, -.9)), figure("boy", 370, 594, 1.1, "sad", None, (434, 452), (.5, -.9)), hut(110, 560, .8, True)])

svg(13, "Climb up!",
    "Soft rain falls on green rice. The Cowherd carries a pole across his shoulders, and in the two baskets that hang from it sit the little girl and the little boy. Small clouds puff out from under the golden Cow's hooves.", RAIN,
    [scroll(130, 70, 1.1, "#E3E9F2", "#9DAAC6"), scroll(400, 50, .9, "#F1F4F8", "#9DAAC6"), scroll(680, 76, 1.2, "#E3E9F2", "#9DAAC6")] + hills("#6FB06A", "#5B9490", 400) + [rice([(a, 470 + (a // 40) % 2 * 10) for a in range(30, 800, 48)], "#4B9A54"), rainfall(5, 60),
     cow(616, 560, 1.2, "talk", (1, 0), True), *[scroll(a, 566, .4) for a in (508, 556, 672, 736)], figure("cowherd", 226, 588, 1.35, "smile", (132, 402), (320, 402), (.9, -.1)), basket(82, 588, 1.05, "girl", "happy", (.8, 0)), basket(370, 588, 1.05, "boy", "oh", (.8, 0)),
     stroke("M56 402 H396", WOOD_D, 11), ell(132, 402, 13, 13, SKIN), ell(320, 402, 13, 13, SKIN)])

svg(14, "Up into the sky",
    "The golden Cow gallops through the night sky with clouds at her hooves, right across a huge full moon. The Cowherd rides on her back with his pole, and a child looks out of the basket at each end. The hills are far below.", DEEP,
    [stars(8, 46, 480), moon(400, 250, 210), torn("M-20 560 Q120 500 260 540 Q420 490 560 540 Q700 500 820 540 V640 H-20Z", "#2E4A6E"), hut(660, 566, .28, True), cow(400, 520, 1.2, "happy", pose="fly", rot=-6),
     figure("cowherd", 366, 350, 1.12, "happy", (266, 250), (466, 250), (.8, 0), "ride"), basket(180, 428, 1.0, "girl", "happy", (.8, 0)), basket(640, 428, 1.0, "boy", "happy", (.6, -.3)), stroke("M156 250 H664", WOOD_D, 10), ell(266, 250, 11, 11, SKIN), ell(466, 250, 11, 11, SKIN),
     stroke("M40 330 H110 M20 380 H90 M50 470 H140", "#C9D3F6", 6, .8)])

svg(15, "A line across the sky",
    "The Ruler of Heaven leans out of a cloud and draws with a long silver hairpin. Where it has passed, a wide river of stars pours across the sky. The Weaver Girl is on one side of it, and the Cowherd, the Cow and the children are on the other.", NIGHT,
    [stars(12, 36), river("M300 180 Q400 130 500 170 Q440 330 480 430 Q510 520 540 640 H200 Q290 500 290 400 Q260 280 300 180Z", "M360 200 Q330 320 360 420 Q360 520 300 610 M420 190 Q390 320 420 440 Q430 520 420 610 M460 230 Q430 330 460 450", [(385, 280, 13), (330, 460, 10), (400, 380, 9), (460, 560, 13), (370, 570, 8)]),
     figure("ruler", 612, 250, .9, "talk", (506, 160), None, (-.8, .4), front=stroke("M-112 -108 L-166 -46", SILVER, 9) + pin(-106, -116, 1.7)), bank("M500 180 Q580 160 660 188 Q740 160 820 186 V262 Q700 286 600 256 Q520 270 500 226Z", "#9C8FD6", "#D5CCF4", [(600, 246), (740, 250)]),
     bank("M-20 520 Q70 490 170 520 Q250 550 230 640 H-20Z", "#7F74C2", "#B8AEE6", [(80, 596)]), bank("M820 410 Q700 390 610 430 Q490 500 500 640 H820Z", "#7F74C2", "#B8AEE6", [(740, 570)]), figure("weaver", 126, 530, 1.25, "oh", (50, 330), (244, 384), (.9, 0)),
     cow(700, 436, .6, "oh", (1, 0), True), figure("cowherd", 650, 584, .72, "oh", (600, 476), (700, 476), (-.9, 0)), basket(564, 586, .62, "girl", "oh", (-.8, 0)), basket(736, 586, .62, "boy", "oh", (-.8, 0)), stroke("M548 476 H752", WOOD_D, 7), ell(600, 476, 7, 7, SKIN), ell(700, 476, 7, 7, SKIN)])

svg(16, "Scoop, scoop, scoop",
    "On the bank of the starry river, the Cowherd scoops with a bucket, the little girl with a bowl and the little boy with a spoon. The golden Cow has drunk some and hiccups out a star. Far away on the other bank, the Weaver Girl waves.", DEEP,
    [stars(21, 26, 180), bank("M-20 170 Q160 130 330 166 Q560 130 820 170 V260 H-20Z", "#5E58A8", "#9A92D6", [(560, 196)]), figure("weaver", 190, 200, .62, "smile", (146, 66), None, (.4, .6)),
     river("M-20 236 Q200 206 420 236 Q640 210 820 234 V640 H-20Z", "M20 290 Q160 260 300 290 T560 286 T800 290 M-10 360 Q140 330 260 356 T520 350 T810 356 M60 420 Q200 400 330 420", [(120, 330, 12), (300, 320, 9), (390, 280, 12), (60, 400, 9), (640, 270, 8)]),
     bank("M-20 520 Q150 460 330 486 Q560 440 820 470 V640 H-20Z", "#7F74C2", "#B8AEE6", [(160, 588), (480, 590)]), cow(680, 580, 1.05, "oh", (0, -1), True), word(560, 250, "Hic!", 50, rot=-8), sparkle(476, 322, 24, "#FFE27A"), sparkle(494, 268, 14, "#FFE27A"),
     figure("cowherd", 284, 574, 1.2, "talk", (182, 452), (234, 420), (-.8, .4), front=group(-66, -94, 1, path("M-30 -30 L30 -30 L22 26 H-22Z", WOOD) + stroke("M-27 -14 H27 M-24 10 H24", WOOD_D, 5) + ell(0, -30, 30, 9, "#DCE7FC") + stroke("M-28 -30 Q10 -74 28 -30", WOOD_D, 5), shadow=False)),
     figure("girl", 96, 590, 1.1, "happy", (30, 500), (62, 506), (-.7, .4)), bowl(46, 510, 1.0), figure("boy", 420, 594, 1.15, "oh", (376, 508), None, (-.6, .3), front=stroke("M-30 -84 L-56 -46", WOOD, 7) + ell(-59, -40, 13, 11, WOOD))])

svg(17, "So far away",
    "A quiet, wide river of stars. On the left bank the Weaver Girl sits with one hand up and a tear on her cheek. On the right bank sit the Cowherd and the two children, with their hands up too. A small magpie watches from a rock in the water.", [(0, "#1A2458"), (1, "#4B5CA4")],
    [stars(30, 34, 300), rainfall(31, 26, 60), river("M-20 330 Q200 310 400 330 Q620 308 820 328 V640 H-20Z", "M180 390 Q300 370 420 390 T640 386 M220 470 Q340 450 440 468 T600 462 M240 550 Q340 534 430 550 T570 546", [(300, 420, 12), (460, 430, 10), (400, 520, 14), (320, 500, 8), (500, 360, 8), (260, 350, 8)]),
     bank("M-20 440 Q90 410 200 450 Q270 500 240 640 H-20Z", "#6E65B4", "#AAA0E0", [(90, 590)]), bank("M820 420 Q660 410 560 460 Q500 520 540 640 H820Z", "#6E65B4", "#AAA0E0", [(690, 610)]), figure("weaver", 120, 540, 1.25, "sad", None, (216, 358), (.9, 0), "sit"),
     figure("cowherd", 664, 500, 1.15, "sad", (556, 352), None, (-.9, 0), "sit"), figure("girl", 580, 588, .98, "sad", (524, 476), None, (-.9, 0), "sit"), figure("boy", 734, 588, .98, "smile", (680, 476), None, (-.9, 0), "sit"), path("M350 480 Q360 444 392 448 Q428 446 434 480Z", "#535A86"), stroke("M330 486 Q390 474 456 486", "#DCE7FC", 8), magpie(392, 428, .75, "fold")])

BIRDS = [(150, 130, .95, 0, "up"), (310, 80, .85, 0, "down"), (480, 130, 1.0, 1, "up"), (650, 90, .9, 1, "down"), (230, 260, 1.05, 0, "up"), (425, 232, .9, 0, "down"), (620, 230, 1.1, 1, "up")]
svg(18, "Seven magpies",
    "Seven magpies, black and white with blue wings, fly across a moonlit violet sky. Below them the little girl, the little boy and the Cowherd look up and point.", [(0, "#4A3F92"), (1, "#C98FB8")],
    [moon(720, 330, 60), bank("M-20 480 Q160 430 360 470 Q560 430 820 480 V640 H-20Z", "#8A7CCB", "#C6BBEE", [(90, 570), (690, 580)]), figure("girl", 250, 580, 1.2, "happy", (172, 410), None, (.2, -1)), figure("cowherd", 400, 590, 1.05, "oh", None, (470, 356), (.2, -1)), figure("boy", 550, 584, 1.2, "happy", None, (634, 414), (0, -1)),
     *[magpie(x, y, s, w, bool(f), -8 if w == "up" else 6) for x, y, s, f, w in BIRDS]])

svg(19, "Over the bridge",
    "In the middle of the magpie bridge, the Weaver Girl hugs her little girl and little boy, and the Cowherd puts his arms round them all. High on a cloud the Ruler of Heaven smiles.", [(0, "#2A2A70"), (.6, "#8D62A8"), (1, "#F0A0A8")],
    [stars(40, 34, 420), figure("ruler", 690, 222, .78, "happy", (620, 156), (756, 156), (-.7, .6)), bank("M590 160 Q650 142 700 166 Q760 144 820 166 V240 Q700 260 610 234 Q570 206 590 160Z", "#B79ADB", "#EADBF8", [(650, 228), (760, 228)]), scroll(120, 130, .9, "#D9B6E0", "#9E78BE"),
     torn("M-20 560 Q200 540 400 556 Q600 540 820 560 V640 H-20Z", "#A9BCEB"), bridge(-40, 840, 590, 80, 9, 1.3), figure("weaver", 290, 510, 1.45, "happy", (320, 430), None, (.7, .3)), figure("cowherd", 506, 510, 1.45, "happy", None, (482, 430), (-.7, .3)),
     figure("girl", 352, 520, 1.12, "happy", (300, 420), (394, 446), (-.3, -.6)), figure("boy", 450, 520, 1.12, "happy", (404, 452), (498, 420), (.3, -.6)), ell(320, 430, 13, 13, SKIN), ell(482, 430, 13, 13, SKIN), sparkle(400, 160, 20), sparkle(330, 90, 13), sparkle(470, 100, 13)])

svg(20, "See you on the seventh day",
    "In the pink morning the Weaver Girl sits at her loom on one bank of the river and waves. Seven gold stars are sewn along the top of her cloth. Small and far on the other bank, the Cowherd, the two children and the Cow wave back.", DAWN,
    [scroll(620, 80, .8, "#FFF3EE", "#EFA3B5"), bank("M-20 280 Q160 240 360 270 Q520 230 640 262 Q740 236 820 256 V350 H-20Z", "#D9A6CC", "#F6DDEE", [(600, 306)]), cow(728, 290, .42, "happy", (0, 0), True), figure("cowherd", 610, 290, .5, "happy", (572, 176), None, (-.7, .2)), figure("girl", 540, 292, .5, "happy", (512, 224), None, (-.7, .2)), figure("boy", 480, 294, .5, "happy", (452, 226), None, (-.7, .2)),
     river("M-20 340 Q300 310 500 336 Q680 316 820 330 V640 H-20Z", "M380 390 Q500 370 600 390 T820 386 M420 460 Q540 440 640 458 T820 454", [(560, 420, 12), (700, 400, 9), (740, 480, 12)]), bank("M-20 470 Q240 430 480 480 Q640 520 700 640 H-20Z", "#FFF1EC", "#F1B4C0", [(60, 590), (560, 600)]),
     loom(180, 566, 1.35, ("#C9B6EE", "#FFFFFF", "#F7A8BC")), *[sparkle(72 + i * 36, 250, 15, "#E9A72E") for i in range(7)], figure("weaver", 460, 586, 1.25, "happy", (342, 440), (562, 404), (.6, -.4), "sit"), shuttle(326, 440, .8, -8), ell(344, 442, 12, 12, SKIN)])

svg(21, "Two bright stars",
    "Night over dark hills. A grown-up and a child stand hand in hand, looking up, and the child points. The pale river of stars crosses the sky, with one big bright star on each side of it and two tiny stars beside the lower one.", DEEP,
    [stars(55, 40, 400), group(0, 0, 1, path("M470 -20 Q420 120 330 220 Q240 330 200 470 H400 Q420 340 500 240 Q590 120 620 -20Z", "#8FA3DE", flat=True) + stroke("M530 -10 Q470 140 390 250 Q320 350 300 460", "#C9D7F8", 34, .5), shadow=False), *[sparkle(a, b, r, "#fff") for a, b, r in ((510, 60, 9), (460, 150, 7), (520, 130, 6), (400, 210, 9), (430, 270, 6), (340, 300, 8), (290, 390, 7), (360, 370, 9), (570, 30, 6))],
     ell(270, 120, 44, 44, "#CFE0FF", .22), sparkle(270, 120, 42, "#F4F8FF"), ell(610, 270, 44, 44, "#FFE7A8", .22), sparkle(610, 270, 40, "#FFF0BE"), ell(556, 322, 20, 20, "#FFE7A8", .3), sparkle(556, 322, 17, "#FFD98A"), ell(664, 218, 20, 20, "#FFE7A8", .3), sparkle(664, 218, 17, "#FFD98A"),
     torn("M-20 450 Q160 380 340 430 Q560 370 820 440 V640 H-20Z", "#26356B"), torn("M-20 530 Q200 450 420 496 Q620 520 820 490 V640 H-20Z", "#182250"), hut(120, 500, .62, True),
     group(440, 540, 1.25, stroke("M-10 -20 V-6 M10 -20 V-6", "#4A4468", 14) + path("M-20 -106 Q-30 -50 -25 -14 H25 Q30 -50 20 -106Z", "#2C6A74") + stroke("M18 -96 Q38 -72 48 -50", "#2C6A74", 15) + ell(0, -128, 23, 24, "#1C1830") + ell(-23, -124, 4, 6, "#C99A86") + ell(23, -124, 4, 6, "#C99A86")
      + stroke("M62 -14 V-6 M76 -14 V-6", "#4A4468", 12) + path("M54 -58 Q48 -30 50 -10 H88 Q90 -30 84 -58Z", "#C96A3A") + stroke("M58 -52 L48 -48 M82 -52 L106 -90", "#C96A3A", 13) + ell(48, -48, 6, 6, "#C99A86") + ell(108, -94, 6, 6, "#C99A86") + ell(69, -76, 19, 20, "#1C1830") + ell(50, -72, 4, 5, "#C99A86") + ell(88, -72, 4, 5, "#C99A86"))])
