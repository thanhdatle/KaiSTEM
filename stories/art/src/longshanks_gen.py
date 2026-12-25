#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "Longshanks, Girth and Keen".

Usage: python3 longshanks_gen.py <output-dir>

The cast is fixed by CAST: prince = teal, gold circlet; Longshanks = moss green, tall pointed hat, red and
cream striped stockings; Girth = russet with spots, round cap; Keen = plum coat, red spotted handkerchief
over his eyes (bare=True pushes it up); princess = white, silver belt, pearl crown; wizard = dark robe, grey
beard, up to three iron bands. The castle sleepers (page 7) are the same figures as page 20, turned grey.
"""
import re
import sys
from functools import partial

from paper import CHEEK, INK, LIP, burst, cloud, craft, ell, group, path, rect, stroke, sun, torn, tufts, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "longshanks")
Pt = tuple[float, float]
Hands = tuple[Pt, Pt]
SKIN, CREAM, GOLD, GOLD_D, RED = "#F1C5A0", "#FBF1DC", "#F2B84B", "#C4832A", "#C8452F"
IRON, IRON_D, IRON_L, IRON_XL = "#625B7A", "#433D59", "#857DA0", "#B3ACC8"
MOSS, MOSS_D, MOSS_L, RUST, RUST_D, WOOD, WOOD_D = "#6F8C45", "#4C6632", "#9DB55F", "#BF5F31", "#8F4222", "#A06A42", "#6A432B"
SEA, SEA_D, SAND, WATER = "#2C7387", "#1D4F68", "#E5C792", "#5FB0C4"
NIGHT = [(0, "#1D1B40"), (1, "#5B4F86")]
DAWN = [(0, "#8E7FB5"), (.6, "#F3B08A"), (1, "#FCE0A8")]
DAY = [(0, "#8FC3D4"), (1, "#F8EBCB")]
DUSK = [(0, "#5A4A80"), (.55, "#D97B54"), (1, "#F8C873")]
DOWN: Hands = ((-46, 62), (46, 62))
UP: Hands = ((-62, -62), (62, -62))
OUT: Hands = ((-78, 10), (78, 10))
OH_NO: Hands = ((-42, -34), (42, -34))
CAST: dict[str, dict] = {
    "prince": dict(col="#2F8593", dark="#1F6270", legs="#4A4468", hair="#7A4526", leg=62, torso=84, sw=24, hw=38),
    "long": dict(col=MOSS, dark=MOSS_D, legs="stripe", hair="#D9783A", leg=112, torso=90, sw=22, hw=30),
    "girth": dict(col=RUST, dark=RUST_D, legs="#4F5B3A", hair="#3E2A22", leg=36, torso=112, sw=50, hw=74),
    "keen": dict(col="#8A4470", dark="#65304F", legs="#4B3F3A", hair="#2F2734", leg=46, torso=96, sw=26, hw=44),
    "princess": dict(col="#FFFDF8", dark="#D9D6E4", legs="", hair="#4B2B26", leg=8, torso=142, sw=22, hw=64),
    "wizard": dict(col="#3A2C4C", dark="#271D36", legs="", hair="#B9B5BF", leg=6, torso=150, sw=30, hw=80),
    "cook": dict(col="#EFE6D2", dark="#CDBFA0", legs="#7A6A5C", hair="#8A5A34", leg=50, torso=92, sw=28, hw=48),
    "knight": dict(col="#7FA0B4", dark="#587A90", legs="#8FA9B8", hair="#C58B3E", leg=62, torso=84, sw=28, hw=38),
    "maid": dict(col="#D9A03A", dark="#AC7822", legs="", hair="#A24E2A", leg=8, torso=136, sw=22, hw=56),
}


# ---------------------------------------------------------------- faces
def eyes(mood: str, look: Pt, brow: str) -> str:
    """Eyes and brows around (0, 0). look: how far the pupils move, up to about 4."""
    if mood in ("happy", "asleep"):
        k = -9 if mood == "happy" else 7
        out = stroke(f"M-20 -2 q7 {k} 14 0 M6 -2 q7 {k} 14 0", INK, 3.2)
    else:
        r = 10 if mood == "oh" else 8.5
        out = "".join(ell(a, -3, r, r, "#fff") + ell(a + look[0], -3 + look[1], 5, 5, INK) + ell(a + look[0] + 1.6, -5 + look[1], 1.6, 1.6, "#fff") for a in (-13, 13))
    brows = {"grump": "M-24 -20 L-6 -12 M24 -20 L6 -12", "worry": "M-22 -14 L-8 -20 M22 -14 L8 -20", "oh": "M-21 -19 q8 -6 15 0 M6 -19 q8 -6 15 0"}
    return out + stroke(brows.get(mood, "M-20 -16 q7 -5 13 0 M7 -16 q7 -5 13 0"), brow, 3.2)


def mouth(mood: str) -> str:
    if mood in ("happy", "talk"):
        return path("M-12 17 Q0 20 12 17 Q10 31 0 31 Q-10 31 -12 17Z", LIP, flat=True)
    if mood in ("oh", "asleep"):
        return ell(0, 24, 5.5, 7 if mood == "oh" else 4.5, LIP)
    return stroke("M-8 24 q8 -7 16 0" if mood in ("grump", "worry") else "M-9 19 q9 9 18 0", LIP, 3)


def crown_of(who: str) -> tuple[str, str]:
    """(what goes behind the head, what goes on top of it) for each person."""
    hair = CAST[who]["hair"]
    fringe = path("M-36 0 Q-40 -40 0 -41 Q40 -40 36 0 Q28 -20 6 -23 Q-22 -24 -36 0Z", hair)
    if who == "prince":
        return "", fringe + stroke("M-35 -17 Q0 -36 35 -17", GOLD, 8) + ell(0, -28, 5, 5, RED)
    if who == "long":
        hat = path("M-37 -13 Q-22 -56 6 -96 Q24 -54 37 -13 Q0 -29 -37 -13Z", MOSS_D) + path("M6 -96 Q24 -54 37 -13 Q20 -22 8 -22Z", MOSS, flat=True)
        return "", fringe + hat + stroke("M-36 -14 Q0 -30 36 -14", GOLD, 7) + path("M22 -28 Q30 -66 62 -72 Q58 -40 30 -20Z", RED)
    if who == "girth":
        beard = path("M-35 6 Q-34 44 0 46 Q34 44 35 6 Q22 16 10 10 Q0 6 -10 10 Q-22 16 -35 6Z", hair)
        return beard, fringe + path("M-35 -16 Q-32 -52 0 -52 Q32 -52 35 -16 Q0 -32 -35 -16Z", MOSS_D) + ell(0, -52, 7, 6, GOLD)
    if who == "keen":
        return path("M-38 -8 Q-44 -42 0 -42 Q44 -42 38 -8 L42 30 H-42Z", hair), path("M-37 -4 Q-40 -42 0 -42 Q40 -42 37 -4 Q32 -24 0 -24 Q-32 -24 -37 -4Z", hair)
    if who == "princess":
        pearls = "".join(ell(a, b, 5.5, 5.5, "#fff") + ell(a - 1.5, b - 1.5, 2, 2, "#D8D3E8") for a, b in ((-28, -35), (-15, -47), (0, -53), (15, -47), (28, -35)))
        return path("M-38 -4 Q-46 -44 0 -44 Q46 -44 38 -4 Q40 44 54 78 Q34 88 0 60 Q-34 88 -54 78 Q-40 44 -38 -4Z", hair), fringe + stroke("M-33 -26 Q0 -48 33 -26", "#B9BBD0", 8) + pearls
    if who == "wizard":
        return "", path("M-36 -4 Q-52 0 -46 22 Q-36 20 -33 8Z M36 -4 Q52 0 46 22 Q36 20 33 8Z", hair, flat=True) + ell(-10, -26, 8, 4, "#fff", .5)
    if who == "cook":
        return "", fringe + ell(-20, -52, 18, 17, "#fff") + ell(20, -52, 18, 17, "#fff") + ell(0, -60, 21, 19, "#fff") + rect(-31, -46, 62, 22, "#fff")
    if who == "knight":
        return "", path("M-38 6 Q-42 -44 0 -46 Q42 -44 38 6 L28 6 Q30 -18 0 -20 Q-30 -18 -28 6Z", "#A9BCC8") + path("M0 -44 Q-8 -76 -40 -70 Q-34 -46 0 -44Z", RED)
    return path("M-40 -4 Q-44 -44 0 -44 Q44 -44 40 -4 Q42 30 30 36 H-30 Q-42 30 -40 -4Z", "#E9DFF0"), fringe + stroke("M-37 0 Q-40 -40 0 -41 Q40 -40 37 0", "#E9DFF0", 10)


def head(who: str, mood: str = "smile", look: Pt = (0, 0), bare: bool = False) -> str:
    """A head centred on (0, 0), about 72 wide. bare: Keen with his handkerchief pushed up."""
    back, top = crown_of(who)
    brow = "#5B4A40" if who in ("knight", "maid") else CAST[who]["hair"]
    out = back + ell(-35, 2, 7, 9, SKIN) + ell(35, 2, 7, 9, SKIN) + ell(0, 0, 36, 35, SKIN) + ell(-23, 13, 8, 6, CHEEK, .45) + ell(23, 13, 8, 6, CHEEK, .45)
    if who == "wizard":
        out += path("M-33 8 Q-40 60 -20 104 Q0 134 20 104 Q40 60 33 8 Q18 20 0 14 Q-18 20 -33 8Z", brow) + stroke("M-12 44 Q-14 70 -6 96 M12 44 Q14 70 6 96", "#96919F", 3)
    if who == "girth":
        out += ell(0, 25, 17, 11, SKIN)
    drop = 6 if who in ("long", "wizard") else 0
    out += f'<g transform="translate(0 {drop})">{mouth(mood)}</g>' + top
    if who == "keen":
        lift = -24 if bare else 0
        if bare and mood != "asleep":
            out += "".join(ell(a, 1, 21, 21, "#FFE27A", .45) + ell(a, 1, 13, 13, "#FFF6C8") + ell(a + look[0], 1 + look[1], 8, 8, "#E9961E") + ell(a + look[0], 1 + look[1], 4, 4, INK) for a in (-14, 14))
        elif bare:
            out += eyes("asleep", look, brow)
        out += path(f"M35 {lift - 4} L62 {lift - 14} L58 {lift + 2} L66 {lift + 14} L36 {lift + 6}Z", "#A63422") + path(f"M-38 {lift - 12} Q0 {lift - 20} 38 {lift - 12} L37 {lift + 8} Q0 {lift + 3} -37 {lift + 8}Z", RED)
        return out + "".join(ell(a, lift - 5, 3, 3, "#fff") for a in (-26, -13, 0, 13, 26)) + ell(0, 11, 5, 4, "#D99A78")
    noses = {"girth": ell(0, 10, 9, 8, "#E58F78"), "long": path("M-5 0 Q-3 20 5 20 Q15 14 5 0Z", "#DDA07C"), "wizard": path("M-4 0 Q-16 20 2 19 Q10 15 4 0Z", "#D99A78")}
    return out + eyes(mood, look, brow) + noses.get(who, ell(0, 8, 4, 3, "#D99A78"))


# ---------------------------------------------------------------- bodies
def stocking(d: str, w: float = 22) -> str:
    """A leg in red and cream stripes, as long as you like."""
    return stroke(d, CREAM, w) + f'<path d="{d}" stroke="{RED}" stroke-width="{w}" fill="none" stroke-dasharray="15 15"/>'


def band(y: float, half: float) -> str:
    """One of the wizard's iron bands."""
    return stroke(f"M{-half} {y} Q0 {y + 16} {half} {y}", "#8E94A6", 14) + stroke(f"M{-half} {y - 3} Q0 {y + 13} {half} {y - 3}", "#C6CBD8", 3) + "".join(ell(a * half, y + 8 - 8 * a * a, 3, 3, "#4B5062") for a in (-.8, -.4, 0, .4, .8))


def fig(who: str, x: float, y: float, s: float = 1, mood: str = "smile", arms: Hands = DOWN, look: Pt = (0, 0), *, leg: float = 0, feet: tuple = (), front: str = "",
        tilt: float = 0, bare: bool = False, bands: int = 0, puff: float = 1, rot: float = 0) -> str:
    """A person facing us; (x, y) is the ground between the feet. arms and front are measured from the middle of
    the shoulders. leg: leg length; feet: where the two feet go; puff: how far Girth has swelled."""
    c = CAST[who]
    leg, sw, hw = leg or c["leg"], c["sw"], c["hw"]
    top = -leg - c["torso"]
    out = ""
    if c["legs"]:
        a = hw * .42
        for sgn, (fx, fy) in zip((-1, 1), feet or ((-a, 0), (a, 0))):
            d = f"M{sgn * a:g} {-leg - 8} L{fx:g} {fy - 12:g}"
            out += (stocking(d) if c["legs"] == "stripe" else stroke(d, c["legs"], 22)) + ell(fx + sgn * 5, fy - 6, 18, 9, WOOD_D)
    else:
        out += ell(-18, -4, 16, 8, WOOD_D) + ell(18, -4, 16, 8, WOOD_D)
    if who == "girth":
        rx, ry, cy = 72 * puff, 60 * (1 + (puff - 1) * .75), -leg - 52
        cy -= ry - 60
        top, sw = cy - ry + 6, 46 * puff
        out += ell(0, cy, rx, ry, c["col"]) + "".join(ell(a * rx, cy + b * ry, 5 * puff ** .5, 5 * puff ** .5, "#E59A5E") for a, b in ((-.6, -.3), (-.25, -.5), (.25, -.5), (.6, -.3), (-.42, 0), (0, -.15), (.42, 0), (-.72, .15), (.72, .15)))
        out += path(f"M{-rx * .93:g} {cy + ry * .34:g} Q0 {cy + ry * .62:g} {rx * .93:g} {cy + ry * .34:g} Q{rx * .7:g} {cy + ry:g} 0 {cy + ry:g} Q{-rx * .7:g} {cy + ry:g} {-rx * .93:g} {cy + ry * .34:g}Z", c["legs"])
    elif who == "wizard":
        out += path(f"M-30 {top} Q-82 {top + 34} -72 -76 Q-68 -34 -86 -8 Q0 6 86 -8 Q68 -34 72 -76 Q82 {top + 34} 30 {top} Q0 {top - 10} -30 {top}Z", c["col"])
    else:
        hem = -8 if not c["legs"] else -leg
        out += path(f"M{-sw} {top} Q{-sw - 8} {(top + hem) / 2:g} {-hw} {hem} Q0 {hem + 10} {hw} {hem} Q{sw + 8} {(top + hem) / 2:g} {sw} {top} Q0 {top - 10} {-sw} {top}Z", c["col"])
        out += path(f"M{-sw} {top} Q{-sw - 8} {(top + hem) / 2:g} {-hw} {hem} L{-hw * .5:g} {hem + 6} Q{-sw + 6} {(top + hem) / 2:g} {-sw * .45:g} {top - 4}Z", c["dark"], flat=True)
        belt = {"princess": "#B9BBD0", "prince": GOLD, "long": WOOD_D, "knight": RED}.get(who)
        if belt:
            out += stroke(f"M{-sw - 7} {top + 58} Q0 {top + 66} {sw + 7} {top + 58}", belt, 8)
        out += path(f"M-15 {top - 4} L0 {top + 18} L15 {top - 4}Z", CREAM, flat=True) if who in ("prince", "long", "keen") else ""
        if who == "keen":
            out += "".join(ell(4, top + b, 4, 4, GOLD) for b in (32, 52, 72))
        if who == "cook":
            out += path(f"M-22 {top + 40} H22 L34 {hem - 4} H-34Z", "#fff")
    sleeves = ""
    for sgn, (hx, hy) in zip((-1, 1), arms):
        px = sgn * sw * .9
        d = f"M{px:g} {top + 14:g} Q{(px + hx) / 2 + sgn * 12:g} {top + (14 + hy) / 2 + 8:g} {hx} {top + hy:g}"
        sleeves += stroke(d, c["dark"], 21) + stroke(d, c["col"], 16)
    belly = "".join(band(b, 72) for b in (-96, -70, -44)[:bands]) if who == "wizard" else ""
    skull = f'<g transform="translate(0 {top - 29:g}) rotate({tilt})">{head(who, mood, look, bare)}</g>'
    held = f'<g transform="translate(0 {top:g})">{front}</g>' if front else ""
    hands = "".join(ell(hx, top + hy, 11.5, 11.5, "#D79F7B") + ell(hx, top + hy, 10, 10, SKIN) for hx, hy in arms)
    order = skull + belly + sleeves + held + hands if who == "wizard" else rect(-9, top - 12, 18, 16, SKIN, 3) + sleeves + held + skull + hands
    return group(x, y, s, out + order, rot=rot)


def greyed(svg_text: str) -> str:
    """The same figure, fast asleep under the spell: every colour turned to violet-grey."""
    def tone(m: re.Match) -> str:
        if m.group(1) == "1B1B33":  # the shadows stay as they are
            return m.group(0)
        r, g, b = (int(m.group(1)[i:i + 2], 16) for i in (0, 2, 4))
        v = .3 * r + .59 * g + .11 * b
        return "#%02X%02X%02X" % (int(62 + v * .56), int(56 + v * .56), int(82 + v * .57))
    return re.sub(r"#([0-9A-Fa-f]{6})", tone, svg_text.replace('"#fff"', '"#FFFFFF"'))


def horse(x: float, y: float, s: float = 1, mood: str = "smile", rider: str = "", run: bool = False, flip: bool = False) -> str:
    """A cream horse facing right, about 190 tall; rider sits on its back."""
    coat, dark, mane = "#EFE0C4", "#CDB78F", "#A4633A"
    far, near = ("M-44 -70 L-86 -22 M44 -70 L92 -34", "M-34 -66 L-64 -8 M36 -66 L66 -10") if run else ("M-34 -70 V-8 M46 -70 V-8", "M-50 -66 V-6 M30 -66 V-6")
    out = stroke("M-62 -100 Q-100 -96 -94 -44", mane, 16) + stroke(far, dark, 15)
    out += ell(0, -88, 68, 34, coat) + stroke(near, coat, 17) + path("M28 -104 Q48 -140 62 -176 L96 -160 Q84 -112 62 -76Z", coat)
    out += path("M56 -178 Q66 -200 72 -178 L80 -184 Q84 -176 82 -168Z", coat) + path("M54 -184 Q84 -196 104 -168 L126 -142 Q126 -124 108 -128 Q82 -132 62 -152Z", coat)
    out += stroke("M58 -180 Q36 -146 24 -112", mane, 15) + ell(116, -139, 3, 3, dark)
    out += stroke("M82 -162 q6 6 12 1", INK, 3) if mood == "asleep" else ell(88, -163, 7, 7, "#fff") + ell(90, -162, 4, 4, INK)
    out += stroke("M106 -132 q6 2 10 -2", INK, 2.6) + stroke("M96 -178 L88 -132 M66 -150 Q40 -120 14 -118", RUST_D, 4)
    saddle = path("M-34 -122 Q-6 -110 26 -122 L22 -84 Q-6 -78 -30 -84Z", RUST)
    return group(x, y, s, out + saddle + rider, flip)


def riding(mood: str = "smile", look: Pt = (0, 0), arms: Hands = ((14, 44), (40, 46))) -> str:
    """The prince in the saddle, to pass to horse(rider=...)."""
    return fig("prince", -6, -96, .88, mood, arms, look, leg=14) + stroke("M0 -112 Q16 -92 8 -58", CAST["prince"]["legs"], 20) + ell(14, -52, 15, 8, WOOD_D)


# ---------------------------------------------------------------- things and places
def small_crown(x: float, y: float, s: float = 1) -> str:
    """The tiny pearl crown that every hidden shape of the princess wears."""
    pts = ((-13, -7), (0, -13), (13, -7))
    return group(x, y, s, stroke("M-13 2 Q0 -5 13 2 M-13 1 V-5 M0 -2 V-10 M13 1 V-5", "#9FA2C0", 4) + "".join(ell(a, b, 5, 5, "#fff") for a, b in pts), shadow=False)


def oak_leaf(x: float, y: float, s: float = 1, col: str = MOSS, rot: float = 0) -> str:
    d = "M0 0 Q-14 -6 -12 -18 Q-30 -20 -22 -36 Q-36 -46 -20 -58 Q-22 -74 0 -80 Q22 -74 20 -58 Q36 -46 22 -36 Q30 -20 12 -18 Q14 -6 0 0Z"
    return group(x, y, s, path(d, col) + stroke("M0 14 V-66 M0 -24 L-12 -32 M0 -24 L12 -32 M0 -44 L-11 -52 M0 -44 L11 -52", MOSS_D, 3), rot=rot, shadow=False)


def acorn(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M-17 -4 Q-16 26 0 36 Q16 26 17 -4Z", "#D59A45") + path("M-21 -2 Q-20 -22 0 -22 Q20 -22 21 -2 Q0 6 -21 -2Z", WOOD_D) + stroke("M0 -22 V-32", WOOD_D, 5) + ell(-6, 8, 3, 7, "#fff", .5), shadow=False)


def gem(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M-24 -8 L-12 -24 H12 L24 -8 L0 24Z", "#E8447A") + path("M-24 -8 H24 L0 24Z", "#C42A62", flat=True) + path("M-9 -8 H9 L0 24Z", "#F583A8", flat=True) + path("M-12 -24 H12 L9 -8 H-9Z", "#FFC1D4", flat=True), shadow=False)


def shell(x: float, y: float, s: float = 1, col: str = "#F0B7A0") -> str:
    return group(x, y, s, path("M0 0 Q-38 -8 -34 -34 Q-20 -58 0 -56 Q20 -58 34 -34 Q38 -8 0 0Z", col) + stroke("M0 -4 V-48 M-4 -5 L-18 -44 M4 -5 L18 -44", "#B9705F", 3), shadow=False)


def ring(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, stroke("M-15 0 a15 15 0 1 0 30 0 a15 15 0 1 0 -30 0", GOLD_D, 9) + stroke("M-15 -1 a15 15 0 1 0 30 0 a15 15 0 1 0 -30 0", "#FFD564", 5), shadow=False)


def pebble(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M-26 0 Q-32 -24 -8 -28 Q22 -32 28 -10 Q28 0 18 2 Q-14 6 -26 0Z", "#A7A3B8") + ell(-6, -17, 8, 4, "#fff", .5), shadow=False)


def fir(x: float, y: float, s: float = 1, col: str = "#3F6B4F", dark: str = "#2F5440") -> str:
    out = stroke("M0 0 V-40", WOOD_D, 18)
    for w, top, base in ((70, -150, -30), (56, -206, -96), (40, -260, -160)):
        out += path(f"M0 {top} L{w} {base} Q0 {base + 14} {-w} {base}Z", col) + path(f"M0 {top} L{w} {base} Q{w // 2} {base + 8} 0 {base + 7}Z", dark, flat=True)
    return group(x, y, s, out)


def tower(x: float, y: float, w: float, h: float, lit: str = GOLD, col: str = IRON) -> str:
    """One riveted iron tower with a pointed roof; (x, y) is the middle of its foot."""
    out = rect(x - w / 2, y - h, w, h, col) + path(f"M{x:g} {y - h + 3:g} H{x + w / 2 - 2:g} V{y - 2:g} H{x:g}Z", "#554E6C" if col == IRON else IRON_D, flat=True)
    out += path(f"M{x - w * .68:g} {y - h + 4:g} L{x:g} {y - h - w * 1.15:g} L{x + w * .68:g} {y - h + 4:g}Z", IRON_D) + path(f"M{x:g} {y - h - w * 1.15:g} L{x + w * .68:g} {y - h + 4:g} H{x:g}Z", "#322C47", flat=True)
    out += "".join(ell(x + a * w * .38, y - h + b, 2.4, 2.4, IRON_XL) for a in (-1, 1) for b in range(18, int(h) - 6, 26))
    return out + path(f"M{x - w * .15:g} {y - h * .5:g} V{y - h * .72:g} Q{x:g} {y - h * .72 - w * .24:g} {x + w * .15:g} {y - h * .72:g} V{y - h * .5:g}Z", lit, flat=True)


def castle(x: float, y: float, s: float = 1, lit: str = GOLD) -> str:
    out = tower(-86, 0, 50, 150, lit) + tower(86, 0, 50, 168, lit) + tower(-34, 0, 60, 210, lit) + tower(38, 0, 56, 184, lit) + rect(-120, -92, 240, 92, IRON_L)
    out += path("M-122 -86 V-108 H-100 V-94 H-78 V-108 H-56 V-94 H-34 V-108 H-12 V-94 H12 V-108 H34 V-94 H56 V-108 H78 V-94 H100 V-108 H122 V-86Z", IRON_L)
    return group(x, y, s, out + path("M-26 0 V-44 Q0 -74 26 -44 V0Z", "#2A243C") + stroke("M-13 0 V-52 M0 0 V-58 M13 0 V-52 M-25 -20 H25 M-25 -40 H25", IRON, 4))


def arch_window(x: float, y: float, w: float, h: float, glass: str, inside: str = "", frame: str = IRON_D) -> str:
    d = f"M{x} {y + h} V{y + w * .5:g} Q{x} {y} {x + w / 2:g} {y} Q{x + w} {y} {x + w} {y + w * .5:g} V{y + h}Z"
    return path(d, glass) + inside + stroke(d, frame, 11) + stroke(f"M{x + w / 2:g} {y} V{y + h} M{x} {y + h * .55:g} H{x + w}", frame, 5)


def lantern(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, ell(0, 26, 62, 62, "#FFD777", .22) + stroke("M0 -40 V0", IRON_D, 4) + path("M-18 4 L0 -10 L18 4Z", IRON_D) + rect(-15, 4, 30, 40, "#FFDB7D") + stroke("M-15 4 V44 H15 V4 M0 4 V44", IRON_D, 4) + ell(0, 28, 5, 9, "#EE8A2E"), shadow=False)


def hall(wall: str = IRON, floor: str = "#4A3F55") -> list:
    """The banquet hall: riveted iron plates and a stone floor."""
    seams = stroke("M0 120 H800 M0 300 H800 M130 0 V120 M400 0 V120 M670 0 V120 M260 120 V300 M540 120 V300 M130 300 V460 M400 300 V460 M670 300 V460", IRON_D, 4, .55)
    rivets = "".join(ell(a, b, 3, 3, IRON_XL, .7) for a in range(20, 800, 40) for b in (110, 290))
    return [rect(-10, -10, 820, 490, wall, 0), seams, rivets, path("M-20 452 H820 V640 H-20Z", floor), stroke("M0 500 H800 M0 552 H800 M150 452 L90 600 M400 452 V600 M650 452 L710 600", "#33293F", 3, .6)]


def chair(x: float, y: float, s: float = 1, on: str = "") -> str:
    """The princess's tall chair; on: what lies on the seat, measured from the middle of the seat."""
    out = stroke("M-42 -90 V-4 M42 -90 V-4", WOOD_D, 14) + path("M-52 -90 V-210 Q-46 -252 0 -258 Q46 -252 52 -210 V-90Z", WOOD) + path("M-36 -96 V-204 Q-30 -234 0 -238 Q30 -234 36 -204 V-96Z", "#8E3550")
    return group(x, y, s, out + path("M-60 -104 H60 L66 -78 H-66Z", "#A9465F") + stroke("M-62 -74 H62", WOOD_D, 12) + (f'<g transform="translate(0 -96)">{on}</g>' if on else ""))


def word(x: float, y: float, text: str, size: int = 44, rot: float = 0, col: str = "#8E2F22") -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="{CREAM}" stroke-width="8" paint-order="stroke" stroke-linejoin="round">{text}</text>')


def stars(seed: int = 0, n: int = 26, low: int = 260) -> str:
    return "".join(ell((i * 173 + seed * 61) % 790 + 5, (i * 97 + seed * 37) % low + 12, r, r, "#FFF3CF") for i, r in ((i, 1.6 + i % 3 * .8) for i in range(n)))


def moon(x: float, y: float, r: float = 40) -> str:
    return ell(x, y, r + 16, r + 16, "#FFF3CF", .18) + ell(x, y, r, r, "#FBEBBB") + ell(x - r * .3, y - r * .2, r * .16, r * .14, "#E9D292") + ell(x + r * .25, y + r * .3, r * .12, r * .1, "#E9D292")


def flowers(pts: list) -> str:
    cols = ("#F4F0E2", "#F2B84B", "#D8607A", "#8E6BB8")
    return "".join(stroke(f"M{a} {b} v-14", MOSS_D, 3) + "".join(ell(a + c, b - 18 + d, 4.5, 4.5, cols[i % 4]) for c, d in ((-5, 0), (5, 0), (0, -5), (0, 5))) + ell(a, b - 18, 3, 3, "#B8622A") for i, (a, b) in enumerate(pts))


def bang(x: float, y: float) -> str:
    """An iron band flying off in two pieces."""
    bits = stroke(f"M{x - 106} {y + 32} Q{x - 146} {y - 8} {x - 92} {y - 48}", "#747B90", 20) + stroke(f"M{x + 106} {y + 32} Q{x + 146} {y - 8} {x + 92} {y - 48}", "#747B90", 20)
    bits += stroke(f"M{x - 110} {y + 26} Q{x - 142} {y - 8} {x - 96} {y - 42} M{x + 110} {y + 26} Q{x + 142} {y - 8} {x + 96} {y - 42}", "#C6CBD8", 4)
    return bits + burst(x - 124, y - 8, 36, "#FFE08A", 6) + burst(x + 118, y - 8, 36, "#FFE08A", 6)


# ---------------------------------------------------------------- pages
svg(1, "Longshanks, Girth and Keen",
    "In front of an iron castle at sunset stand three friends: Longshanks, enormously tall in striped stockings and a green pointed hat, Girth, round as a barrel in a spotted russet shirt, and Keen, in a plum coat, with a red handkerchief pushed up above his big golden eyes. The prince, in teal, looks up at them.", DUSK,
    [sun(610, 150, 46), cloud(120, 110, .9, "#F4C9A0"), torn("M-20 330 Q180 250 400 310 Q620 260 820 320 V640 H-20Z", "#7C5E86"), castle(640, 390, 1.05), torn("M-20 420 Q220 360 460 400 Q660 420 820 380 V640 H-20Z", MOSS_D),
     torn("M-20 520 Q240 490 480 506 Q680 516 820 496 V640 H-20Z", MOSS), fir(40, 470, .8),
     fig("long", 400, 576, 1.15, "happy", ((-74, 40), (74, 34)), (-2, 3), leg=236, feet=((-34, 0), (34, 0))),
     fig("girth", 190, 580, 1.32, "happy", ((-100, 20), (90, 12)), (3, -2), puff=1.18), fig("keen", 664, 582, 1.3, "smile", ((-54, 40), (34, -36)), (-2, 0), bare=True), fig("prince", 520, 588, .8, "happy", UP, (-3, -3)), tufts([(40, 580), (330, 590), (470, 560), (760, 580)], MOSS_D)])

WIN = [("#D9783A", "#6FA08B"), ("#3E2A22", "#D8A03C"), ("#E2BD6A", "#B65A6E"), ("#7A4526", "#5F86B0"), ("#2F2734", "#C97B45"), ("#C99A4A", "#7F6AA8"), ("#5B3724", "#8FAE5A"), ("#A24E2A", "#4F8E9C"), ("#2B2320", "#C9617E"), ("#D9A85A", "#5E7F4C"), ("#6B4A34", "#C9963A")]
WINPOS = [(x, y) for y in (92, 282) for x in (24, 118, 212)] + [(x, 92) for x in (502, 596, 690)] + [(596, 282), (690, 282)]


def lady_window(i: int, x: float, y: float) -> str:
    """One small tower window with a princess in it."""
    hair, dress = WIN[i]
    who = ell(43, 74, 26, 30, hair) + path("M10 160 Q14 104 43 102 Q72 104 76 160Z", dress) + ell(43, 74, 18, 19, SKIN) + path("M24 68 Q28 52 43 52 Q58 52 62 68 Q50 60 43 60 Q34 60 24 68Z", hair)
    who += path("M28 54 L25 36 L35 45 L43 33 L51 45 L61 36 L58 54 Q43 48 28 54Z", GOLD) + stroke("M34 74 q3 -4 6 0 M46 74 q3 -4 6 0", INK, 2.2) + stroke("M37 83 q6 6 12 0", LIP, 2.4)
    if i % 4 == 1:
        who += stroke("M66 122 Q80 108 74 92", dress, 9) + ell(74, 89, 6, 6, SKIN)
    return arch_window(x, y, 86, 160, "#BFE0E2", f'<g transform="translate({x} {y})">{who}</g>', GOLD_D).split(f'<path d="M{x + 43:g} {y} V')[0]


svg(2, "Twelve tall windows",
    "At the top of a round tower with silver stars on its ceiling, the prince, in teal, pulls back a white curtain. Behind it a sad princess in white, with a crown of pearls, looks out of the biggest window. Eleven smaller windows show eleven smiling princesses in gold crowns.", [(0, "#EBDDBD"), (1, "#D9C295")],
    [path("M-20 -20 H820 V60 Q400 100 -20 60Z", "#26366E"), "".join(ell(30 + i * 57, 22 + (i * 29) % 34, 3, 3, "#E6EBFA") for i in range(14)), torn("M-20 480 Q400 450 820 480 V640 H-20Z", MOSS)]
    + [lady_window(i, x, y) for i, (x, y) in enumerate(WINPOS)]
    + [arch_window(314, 92, 172, 356, "#8FA3CC", "", GOLD_D), group(400, 474, 1.32, f'<g transform="translate(0 -152)">{head("princess", "worry", (3, 1))}</g>', shadow=False),
     path("M326 446 Q330 344 372 330 Q400 346 428 330 Q470 344 474 446Z", "#FFFDF8"), stroke("M348 404 Q400 416 452 404", "#B9BBD0", 9), path("M474 96 Q440 130 446 230 Q452 330 494 446 L516 446 V96Z", "#F4EEE0"), stroke("M478 120 Q462 220 494 430 M494 110 V420", "#CFC5AE", 4), stroke("M296 88 H512", GOLD_D, 10),
     fig("prince", 548, 584, 1.3, "oh", ((-54, -24), (48, 60)), (-4, -2))])

svg(3, "Up, up, up",
    "In a deep forest, Longshanks has stretched until his head is above the tallest fir trees. His legs in red and cream stripes go on and on. He points the way out. Far below, the prince sits on his cream horse and looks up with his mouth open.", [(0, "#A9D0CC"), (1, "#E9E6BE")],
    [cloud(140, 90, .8), fir(60, 470, 1.15, "#5F8F78", "#4B7864"), fir(760, 470, 1.22, "#5F8F78", "#4B7864"), fir(640, 470, 1.15, "#5F8F78", "#4B7864"), fir(300, 460, 1.1, "#5F8F78", "#4B7864"), torn("M-20 460 Q200 430 420 450 Q640 470 820 440 V640 H-20Z", MOSS_L),
     fig("long", 460, 578, 1.12, "happy", ((-58, 62), (128, -14)), (-3, 4), leg=276, feet=((-30, 0), (34, 0))), fir(20, 590, 1.36), fir(700, 596, 1.42), stroke("M676 214 h48", WOOD_D, 13), ell(700, 200, 15, 12, "#5F86B0"), ell(686, 190, 9, 9, "#5F86B0"), path("M678 188 l-12 4 l12 4Z", GOLD), ell(684, 188, 2.4, 2.4, INK),
     torn("M-20 560 Q240 540 480 562 Q680 570 820 556 V640 H-20Z", MOSS), horse(210, 584, 1.02, rider=riding("oh", (3, -4)))])

svg(4, "Girth gets bigger",
    "Girth has puffed himself up as big as a hill and fills the whole field, laughing. A sheep stands on his spotted tummy. In front of him the prince gallops away on his horse and Longshanks runs too.", DAY,
    [cloud(90, 90, .8), cloud(720, 70, .7), torn("M-20 400 Q300 360 820 390 V640 H-20Z", MOSS_L), stroke("M232 300 Q130 250 86 176", RUST_D, 66), stroke("M232 300 Q130 250 86 176", RUST, 56), stroke("M668 300 Q736 260 752 188", RUST_D, 66), stroke("M668 300 Q736 260 752 188", RUST, 56), ell(82, 158, 32, 32, SKIN), ell(754, 170, 32, 32, SKIN),
     ell(450, 500, 330, 296, RUST), "".join(ell(a, b, 13, 13, "#E59A5E") for a, b in ((250, 380), (330, 310), (450, 290), (570, 310), (650, 380), (380, 400), (520, 400), (200, 470), (700, 470))),
     group(450, 158, 2.1, head("girth", "happy")), group(610, 292, .9, stroke("M-20 -10 V8 M18 -10 V8", INK, 7) + "".join(ell(a, b, 18, 16, "#FBF6EA") for a, b in ((-22, -26), (0, -36), (22, -26), (0, -20))) + ell(42, -36, 13, 15, "#4A4048") + ell(46, -40, 3, 3, "#fff"), rot=18),
     torn("M-20 500 Q240 470 480 496 Q680 512 820 484 V640 H-20Z", MOSS), horse(560, 588, 1.0, rider=riding("oh", (2, -1)), run=True), fig("long", 250, 592, .98, "oh", ((-76, 24), (70, -10)), (3, 0), feet=((-66, -26), (50, 0)), rot=6),
     tufts([(60, 560), (380, 580), (740, 590)], MOSS_D)])

svg(5, "Keen looks at a rock",
    "Keen, in a plum coat, has pushed up his red handkerchief. Golden light shines from his big golden eyes on to a tall grey rock, which is crumbling into sand. A lump of gold gleams in the sand. The prince and Girth watch from behind him.", [(0, "#B9C7DA"), (1, "#F3E2C4")],
    [torn("M-20 300 Q120 180 260 250 Q420 150 560 230 Q700 160 820 240 V640 H-20Z", "#A9A3BC"), torn("M-20 470 Q240 440 460 462 Q660 474 820 450 V640 H-20Z", SAND),
     path("M560 520 L548 330 L590 200 L650 150 L720 190 L760 330 L770 520Z", IRON_L), path("M650 150 L720 190 L760 330 L770 520 H680 L664 320Z", IRON, flat=True), stroke("M600 210 L640 300 L610 380 L660 450 M690 200 L676 290", IRON_D, 5), "".join(path(f"M{a} {b} l22 -8 l10 18 l-20 12Z", c) for a, b, c in ((520, 300, IRON_L), (500, 390, IRON), (540, 440, IRON_L), (730, 130, IRON), (574, 150, IRON_L), (770, 220, IRON_L))),
     path("M360 262 L650 170 L650 400Z", "#FFE58F", flat=True).replace("/>", ' opacity=".5"/>'), path("M480 584 Q560 500 660 494 Q760 504 830 584Z", "#F2DDAF"), path("M600 556 L616 528 L650 524 L668 548 L650 570 L614 572Z", GOLD), path("M616 528 L650 524 L640 546Z", "#FFE9A6", flat=True), burst(634, 548, 40, "#fff", 4),
     fig("prince", 72, 560, 1.0, "oh", DOWN, (4, 0)), fig("girth", 180, 540, .9, "happy", ((-74, 40), (74, 40)), (4, 0)), fig("keen", 330, 592, 1.72, "smile", ((-44, 70), (40, -34)), (4, 0), bare=True)])

svg(6, "Three hills at a step",
    "At sunset Longshanks, as tall as the mountains, steps over the hills. Keen stands on his shoulders with the red handkerchief over his eyes and points. On one hand stands Girth. On the other stands the cream horse, eyes shut, with the prince on its back. A small iron castle is far away.", DUSK,
    [sun(110, 150, 40), torn("M-20 330 Q90 210 200 290 Q330 180 480 300 Q640 210 820 300 V640 H-20Z", "#8A6A92"), castle(712, 330, .5), torn("M-20 420 Q160 360 330 400 Q560 440 820 370 V640 H-20Z", "#6B6A78"),
     fig("keen", 376, 312, .95, "happy", ((-40, 56), (92, 16)), leg=85), fig("long", 376, 640, 1.45, "happy", ((-126, 14), (126, 14)), (3, -3), leg=118, feet=((-110, -40), (110, -20))),
     ell(192, 364, 36, 15, SKIN), ell(560, 364, 36, 15, SKIN), fig("girth", 192, 360, .74, "happy", UP, (3, 0)), horse(548, 360, .66, "asleep", rider=riding("talk", (4, 1))),
     torn("M-20 540 Q100 500 260 540 Q420 600 520 570 Q660 520 820 550 V640 H-20Z", MOSS_D), fir(60, 570, .42), fir(110, 580, .36), fir(660, 566, .42), fir(720, 566, .34), fir(400, 604, .3)])


def sleepers(awake: bool) -> str:
    """The cook, the knight, the maid and the dog of the castle yard: stopped (page 7) or going again (page 20)."""
    mood, (tx, ty) = ("happy", (50, -18)) if awake else ("asleep", (64, -34))
    ladle = stroke(f"M76 22 L{tx} {ty}", "#8A8FA3", 7) + ell(tx - 4, ty - 2, 15, 9, "#8A8FA3") + ell(tx - 4, ty - 4, 10, 5, "#F2C879")
    out = [fig("cook", 96, 520, .92, mood, ((-34, 70), (76, 22)), front=ladle + path("M-62 62 H-8 Q-10 90 -35 90 Q-60 90 -62 62Z", "#C98A4B")),
           fig("knight", 622, 492, .95, "oh" if awake else mood, ((-56, 44), (4, -17)) if awake else ((-66, 0), (66, -8)), leg=62, feet=() if awake else ((-20, 0), (52, -34)), rot=0 if awake else 7),
           fig("maid", 742, 572, .95, mood, ((-42, 40), (50, -10)), front=stroke("M-42 -60 V120", WOOD, 7) + path("M-58 112 H-26 L-18 146 H-66Z", "#E3BC5A"))]
    dog = stroke("M-30 -20 V-4 M24 -20 V-4", "#8E5F38", 13) + ell(0, -32, 44, 21, "#C98A4B") + stroke("M-42 -38 Q-66 -50 -58 -72", "#C98A4B", 11) + ell(46, -52, 23, 21, "#C98A4B") + path("M32 -68 Q14 -60 22 -36 Q36 -44 40 -66Z", "#8E5F38") + ell(66, -48, 7, 6, INK)
    dog += ell(52, -56, 4, 4, INK) if awake else stroke("M46 -56 q6 5 11 0", INK, 3)
    joined = "".join(out) + group(212, 586, .95, dog)
    return joined if awake else greyed(joined)


def yard(wall: str, dark: str) -> list:
    """The castle yard, seen from inside, with the gate in the middle."""
    out = [tower(60, 420, 130, 330, "#F2B84B" if wall == IRON else "#CFE6EA", wall), tower(740, 420, 130, 300, "#F2B84B" if wall == IRON else "#CFE6EA", wall), rect(100, 190, 600, 240, wall), path("M96 200 V166 H140 V186 H184 V166 H228 V186 H272 V166 H316 V186 H360 V166 H404 V186 H448 V166 H492 V186 H536 V166 H580 V186 H624 V166 H704 V200Z", wall)]
    return out + ["".join(ell(a, b, 3, 3, IRON_XL) for a in range(130, 700, 30) for b in (212, 410)), path("M290 432 V310 Q400 190 510 310 V432Z", dark)]


svg(7, "Everybody is asleep",
    "At dusk, inside the iron castle yard, the gate is shut. A cook with a ladle, a knight with one foot in the air, a maid with a broom and a dog are all fast asleep and all grey. The prince, Longshanks, Girth and Keen tiptoe in and stare.", [(0, "#3A3160"), (1, "#C77A63")],
    yard(IRON, "#2A243C") + [stroke("M330 432 V270 M365 432 V250 M400 432 V244 M435 432 V250 M470 432 V270 M296 320 H504 M292 376 H508", IRON_XL, 7), torn("M-20 440 Q200 420 420 432 Q640 440 820 424 V640 H-20Z", "#7A6F86"), sleepers(False),
     fig("girth", 226, 500, .78, "oh", OH_NO, (-4, 0)), fig("long", 446, 516, .86, "oh", ((-40, 60), (44, 50)), (4, 0)), fig("prince", 344, 562, .98, "oh", ((-50, 40), (50, 40)), (-4, -1)), fig("keen", 530, 588, .9, "oh", ((-46, 40), (40, 40)))])

svg(8, "The wizard and his three iron bands",
    "In the iron hall stands a grumpy old wizard with a bald head and a grey beard down to his knees. Three iron bands go round his middle. Beside him the princess, in white with a crown of pearls, holds up her hand and whispers to the worried prince.", [(0, IRON), (1, IRON_D)],
    hall() + [rect(460, 60, 270, 404, "#241D36"), stroke("M460 464 V60 H730 V464", IRON_XL, 12), lantern(90, 70, 1.2), lantern(390, 70, 1.2), fig("wizard", 596, 580, 1.9, "grump", ((-80, 54), (90, -20)), (-4, 1), bands=3),
     fig("prince", 126, 588, 1.36, "worry", ((-46, 50), (62, 20)), (4, -1)), fig("princess", 318, 588, 1.42, "talk", ((-46, 66), (44, -26)), (-4, 0))])

svg(9, "The first night",
    "Night in the iron hall. Longshanks lies stretched all the way round the wall in his long striped stockings, Girth fills the doorway like a cork, Keen leans on a big pillar and the prince sits on the floor. All four are fast asleep. Only the princess, by her chair, is awake, holding an oak leaf.", NIGHT,
    hall("#4B456A", "#3B3450") + [arch_window(64, 150, 100, 170, "#232B5E", moon(114, 220, 22), "#322C47"), lantern(330, 150, .9),
     stocking("M250 440 Q40 440 34 330 Q24 60 120 60 H650 Q716 60 716 100 V140", 30), ell(724, 156, 26, 16, WOOD_D), rect(514, 130, 84, 334, "#6B648A"), rect(500, 112, 112, 26, "#857DA0"), rect(500, 446, 112, 26, "#857DA0"),
     stroke("M396 440 H262", MOSS_D, 58), stroke("M396 440 H262", MOSS, 50), stroke("M372 428 Q400 480 446 476", MOSS_D, 18), ell(450, 476, 11, 11, SKIN), group(430, 424, .98, head("long", "asleep"), rot=68),
     rect(620, 214, 166, 250, "#241D36"), fig("girth", 703, 462, .98, "asleep", ((-70, 74), (70, 74)), puff=1.32, tilt=8), stroke("M614 464 V208 H790 V464", IRON_XL, 13),
     fig("keen", 556, 578, 1.0, "asleep", ((-26, 60), (26, 60)), tilt=-10), chair(192, 566, 1.0), fig("princess", 86, 586, 1.12, "smile", ((-40, 66), (60, 24)), (4, 2), front=oak_leaf(66, 30, .7, rot=20)), fig("prince", 318, 588, .96, "asleep", ((-30, 70), (30, 70)), leg=24, feet=((-46, 0), (46, 0)), tilt=14),
     word(430, 340, "Zzz", 38, -8, "#5B4F86"), word(650, 196, "Zzz", 34, 6, "#5B4F86")])

svg(10, "Where is she?",
    "Early morning in the iron hall. The princess's tall red chair is empty except for a green oak leaf on the seat. The prince holds his head in his hands. At the window Keen has pushed up his handkerchief and stares outside with his golden eyes.", DAWN,
    hall("#81779B", "#5C5068") + [arch_window(520, 90, 216, 300, "#F6BE8E", path("M524 340 Q590 270 640 310 Q690 260 732 320 V388 H524Z", "#8E7FB5", flat=True) + ell(690, 210, 26, 26, "#FFE6A0")), chair(330, 580, 1.72, on=oak_leaf(26, 0, .95, rot=-68)), fig("prince", 126, 588, 1.42, "oh", ((-44, -30), (44, -30)), (4, 1)), fig("keen", 580, 588, 1.4, "oh", ((-46, 60), (62, -56)), (4, -3), bare=True)])

LEAVES = [(200 + (i * 83) % 500, 70 + (i * 137) % 300) for i in range(120)]
OAK = [(330, 210, 110), (450, 130, 120), (590, 150, 115), (690, 240, 100), (560, 290, 120), (420, 300, 110)]
svg(11, "Find the acorn",
    "Sunrise in a forest. A huge old oak fills the page. Longshanks stretches his arm up to it, with Keen on his shoulders. High among the leaves hangs one acorn wearing a tiny crown of pearls. A red squirrel sits on a branch and looks at it.", DAWN,
    [torn("M-20 400 Q200 350 420 380 Q640 400 820 360 V640 H-20Z", "#7E9A86"), torn("M-20 520 Q240 490 480 510 Q680 520 820 496 V640 H-20Z", MOSS), path("M470 580 Q520 460 500 300 L450 200 L480 190 L540 280 L600 180 L628 196 L576 310 Q572 460 630 580Z", WOOD), stroke("M520 560 Q540 440 528 330 M560 540 Q556 440 552 340", WOOD_D, 5)]
    + [ell(a, b, r, r * .86, MOSS_D if i % 2 else "#5C7A3C") for i, (a, b, r) in enumerate(OAK)]
    + [oak_leaf(a, b + 30, .5, (MOSS, MOSS_L, "#839F4E", "#C9A548")[i % 4], (i * 47) % 360) for i, (a, b) in enumerate(LEAVES) if any((a - c) ** 2 + (b - d) ** 2 < (r * .95) ** 2 for c, d, r in OAK) and not (330 < a < 430 and 90 < b < 200)]
    + [acorn(384, 160, .95), small_crown(384, 140, .9), stroke("M560 214 H680", WOOD_D, 13), group(620, 208, .95, stroke("M26 -10 Q64 -20 50 -60 Q44 -80 62 -84", "#B9512A", 20) + ell(4, -22, 22, 24, "#C9602F") + ell(-14, -52, 18, 16, "#C9602F") + path("M-10 -64 l4 -18 l8 16Z", "#C9602F") + ell(0, -16, 10, 15, CREAM) + ell(-20, -54, 3.6, 3.6, INK) + ell(-31, -49, 3.5, 3, INK)),
       fig("keen", 170, 290, .92, "happy", ((-34, 60), (76, 0)), (4, 2), leg=85, bare=True), fig("long", 170, 590, 1.25, "smile", ((-44, 70), (152, -72)), (4, -4), leg=146), fir(750, 560, .6), flowers([(60, 580), (300, 586), (700, 590)])])

svg(12, "Crack! goes the first band",
    "Bright morning in the hall. The princess has popped back, arms in the air, with golden rays around her, and the prince cheers. The wizard stares as one of his iron bands flies off in two pieces. Two bands are left.", [(0, "#A79BC0"), (1, "#C9BCD2")],
    hall("#9A8FB4", "#6E617C") + [ell(236, 330, 190, 210, "#FFE9A6", .5), stroke(" ".join(f"M{236 + a * 150} {340 + b * 170} L{236 + a * 200} {340 + b * 222}" for a, b in ((-1, 0), (-.8, -.7), (0, -1), (.8, -.7), (1, 0))), GOLD, 9),
     fig("princess", 236, 584, 1.55, "happy", UP), fig("prince", 420, 592, 1.1, "happy", ((-52, -40), (52, -40)), (-4, -1)), fig("wizard", 640, 586, 1.6, "oh", ((-84, 6), (84, 6)), (-3, 4), bands=0), group(640, 586, 1.6, band(-70, 72) + band(-44, 72), shadow=False), bang(640, 220), word(610, 90, "CRACK!", 74, -5)])

TUB = path("M-52 -44 H52 L42 0 H-42Z", "#8E94A6") + stroke("M-50 -34 H50", "#C6CBD8", 5)
svg(13, "How not to fall asleep",
    "Before sunrise all four friends are asleep standing up. The prince stands in a tub of cold water, Longshanks has a knot in his long striped legs, Girth balances a bowl on his cap, and Keen has his fingers up by his eyes, which are shut. A grey pebble lies on the empty chair.", [(0, "#3C3868"), (1, "#8E6E90")],
    hall("#5E5780", "#453C58") + [arch_window(60, 70, 110, 190, "#5C5796", moon(114, 150, 20), "#322C47"), arch_window(620, 70, 110, 190, "#5C5796", "", "#322C47"), chair(736, 574, .9, on=pebble(0, 2, .8)),
     fig("prince", 104, 574, 1.28, "asleep", ((-40, 66), (40, 66)), tilt=-12), group(104, 590, 1.35, ell(0, -44, 52, 9, WATER) + TUB),
     fig("long", 282, 588, 1.12, "asleep", ((-46, 60), (46, 60)), leg=150, tilt=10), group(282, 508, 1.1, stocking("M-14 -30 Q-50 0 -10 14 Q40 24 34 -8 Q24 -34 -16 -8 Q-30 10 14 36", 22)),
     fig("girth", 448, 586, 1.18, "asleep", ((-80, 26), (80, 26)), tilt=-6), group(440, 350, 1.0, path("M-44 -28 H44 Q38 8 0 8 Q-38 8 -44 -28Z", "#5F86B0") + ell(0, -28, 44, 8, "#E9D9B0"), rot=-6),
     fig("keen", 604, 588, 1.16, "asleep", ((-38, -24), (38, -24)), bare=True, tilt=6), word(212, 230, "Zzz", 38, -8, "#5B4F86"), word(534, 270, "Zzz", 38, 6, "#5B4F86")])

ROCKS = [(300 + (i * 67) % 440, 330 + (i * 53) % 220, .6 + i % 4 * .28, i) for i in range(34)]
svg(14, "Find the precious stone",
    "A grey mountain has cracked wide open and stones are tumbling out. Keen, on Longshanks's shoulders, shines his golden eyes at it. Among all the grey stones is one pink jewel wearing a tiny crown of pearls.", [(0, "#7FB0CB"), (1, "#F6E3BE")],
    [cloud(120, 80, .9), torn("M-20 400 Q160 300 340 380 Q560 330 820 380 V640 H-20Z", "#A79BC0"), path("M250 600 L330 330 L420 160 L480 90 L500 200 L470 330 L500 600Z", IRON_L), path("M800 600 L760 360 L680 210 L590 80 L548 190 L580 320 L540 600Z", IRON), path("M420 160 L480 90 L494 160 L462 146 L446 176Z", "#fff"), path("M680 210 L590 80 L566 148 L604 142 L634 184Z", "#fff"),
     path("M170 88 L520 200 L560 440Z", "#FFE58F", flat=True).replace("/>", ' opacity=".5"/>'), path("M240 610 Q360 420 520 410 Q700 420 830 610Z", "#8C85A2")]
    + [group(a, b + 40, k, path("M-26 0 L-30 -20 L-8 -34 L22 -28 L30 -6 L12 6Z", ("#A7A3B8", "#76708C", "#C2BDCE", "#8F88A6")[i % 4]) + path("M-8 -34 L22 -28 L4 -16Z", "#D8D4E2", flat=True), rot=(i * 40) % 90) for a, b, k, i in ROCKS if not (560 < a < 660 and 420 < b < 520)]
    + [gem(610, 510, 1.15), small_crown(610, 478, 1.0), fig("keen", 150, 296, .96, "happy", ((-36, 60), (76, 10)), (4, 2), leg=85, bare=True), fig("long", 150, 600, 1.35, "oh", ((-42, 64), (72, 20)), (4, 1), leg=130)])

svg(15, "Round and round the table",
    "The third night. Around a table with one lantern on it walk Keen, Longshanks, Girth and the prince, all with their eyes shut. The wizard, with only one iron band left, peeps round the door and grins. A pink seashell lies on the empty chair.", NIGHT,
    hall("#3F3960", "#332C48") + [ell(400, 340, 330, 230, "#FFD777", .13), rect(24, 96, 150, 366, "#1D172E"), fig("wizard", 104, 470, 1.05, "smile", ((-60, 60), (66, 20)), (4, 2), bands=0), group(104, 470, 1.05, band(-44, 72), shadow=False), stroke("M24 464 V92 H174 V464", IRON_XL, 11),
     chair(734, 500, .95, on=shell(0, 4, .8)), fig("long", 316, 470, 1.0, "asleep", ((-60, 44), (60, 20)), tilt=-10, feet=((-34, 0), (30, -14))), fig("girth", 488, 474, .98, "asleep", ((-84, 20), (70, 40)), tilt=8, feet=((-34, -10), (34, 0))),
     path("M250 440 Q400 410 556 440 Q590 470 556 486 Q400 506 250 486 Q216 470 250 440Z", WOOD), stroke("M286 494 V560 M520 494 V560", WOOD_D, 16), lantern(402, 412, .95), "".join(ell(a, 462, 22, 8, "#D9D5E4") for a in (300, 502)),
     fig("keen", 254, 592, 1.12, "asleep", ((-58, 40), (58, 40)), tilt=12, feet=((-30, -14), (22, 0))), fig("prince", 610, 592, 1.12, "asleep", ((-60, 40), (56, 20)), tilt=-12, feet=((-22, 0), (34, -14))), word(410, 130, "Zzz", 50, -5, "#5B4F86")])


def fish(x: float, y: float, s: float, col: str, flip: bool = False) -> str:
    return group(x, y, s, path("M-24 0 L-48 -16 V16Z", col) + ell(0, 0, 30, 17, col) + ell(14, -4, 5, 5, "#fff") + ell(15, -4, 2.6, 2.6, INK), flip, shadow=False)


svg(16, "Find the ring",
    "At dawn, a deep dark sea, cut open so we can see to the bottom. Longshanks stands in the shallows and reaches down, but his hand stops far above the sea bed. Shells lie on the bottom. One is open, with a gold ring in it, and the ring wears a tiny crown of pearls. On the beach Keen, golden eyes shining, points at it, and Girth stares.", DAWN,
    [sun(640, 90, 30), torn("M-20 190 Q200 176 420 188 Q620 180 820 190 V640 H-20Z", SEA), path("M-20 330 Q300 310 820 340 V640 H-20Z", SEA_D), path("M-20 214 Q150 200 230 260 Q340 330 350 430 Q360 526 440 540 Q620 520 820 548 V640 H-20Z", SAND),
     fig("girth", 62, 236, .74, "oh", OH_NO, (4, 2)), fig("keen", 158, 252, .78, "worry", ((-40, 60), (62, 44)), (4, 3), bare=True), fig("long", 270, 312, .96, "worry", ((-40, 66), (218, 250)), (4, 4), leg=74),
     fish(600, 270, .9, "#EE8A2E"), fish(700, 330, .7, "#F2B84B", True), fish(640, 400, .7, "#D8607A", True), group(730, 480, .9, ell(0, -40, 32, 32, "#9A6BB0") + stroke("M-24 -14 Q-40 10 -52 4 M-10 -8 Q-14 16 -28 20 M10 -8 Q14 16 28 20 M24 -14 Q40 10 52 4", "#9A6BB0", 13) + ell(-10, -44, 7, 7, "#fff") + ell(10, -44, 7, 7, "#fff") + ell(-12, -42, 3, 3, INK) + ell(8, -42, 3, 3, INK) + stroke("M-7 -28 q7 5 14 0", LIP, 3)),
     "".join(stroke(f"M{a} 556 Q{a - 14} 520 {a} 490 Q{a + 14} 460 {a} 430", "#3E8E6E", 9) for a in (440, 466, 790)), shell(500, 584, .8, "#E9D9B0"), shell(410, 586, .6), shell(690, 588, .8, "#C9A5CF"), shell(770, 580, .6, "#E9D9B0"),
     group(598, 584, 1.15, path("M-42 -10 Q-46 -62 0 -68 Q46 -62 42 -10Z", "#F0B7A0") + stroke("M0 -14 V-60 M-10 -14 L-26 -54 M10 -14 L26 -54", "#B9705F", 3) + path("M-46 -10 Q0 -26 46 -10 Q36 12 0 12 Q-36 12 -46 -10Z", "#E59A86")), ring(598, 556, 1.05), small_crown(598, 538, .8), "".join(ell(a, b, 5, 5, "#CBE8EE", .7) for a, b in ((500, 440), (512, 412), (520, 380), (626, 480), (634, 450)))])

svg(17, "Girth drinks the sea",
    "Girth, swollen as big as a hill, sits on the beach and drinks the sea in one great blue stream. The water has gone right down. Longshanks bends over the wet sand and holds up the shell with the gold ring in it. Fish wait in the puddles.", [(0, "#9CC9D6"), (1, "#FBE3B6")],
    [cloud(560, 80, .8), torn("M-20 250 Q300 230 820 260 V640 H-20Z", SEA), torn("M-20 330 Q240 320 480 350 Q660 330 820 350 V640 H-20Z", "#CDAE7B"), torn("M-20 480 Q200 450 420 520 Q640 560 820 530 V640 H-20Z", SAND),
     fig("girth", 214, 592, 1.5, "oh", ((-120, 90), (120, 80)), (4, 2), puff=1.7), stroke("M224 272 C300 256 420 240 474 324 Q500 360 560 374", "#3F93A8", 34), stroke("M232 266 C306 250 420 236 478 318 Q504 352 556 366", "#A9DCE6", 9), path("M470 372 Q560 340 690 366 Q720 390 640 402 Q520 408 470 372Z", "#3F93A8"), "".join(ell(a, b, 5, 7, WATER) for a, b in ((420, 222), (470, 260), (370, 226), (300, 300))),
     path("M400 566 Q470 546 540 566 Q500 590 420 584Z", WATER), fish(470, 566, .7, "#EE8A2E"), path("M700 440 Q750 424 800 440 Q770 460 710 456Z", WATER), fish(752, 440, .5, "#F2B84B", True),
     fig("long", 650, 588, 1.28, "happy", ((-64, -10), (50, 64)), (-4, 1), leg=120, front=shell(-64, -10, .8) + ring(-64, -34, .7) + small_crown(-64, -48, .6))])

svg(18, "Upside down",
    "Just before sunrise Longshanks holds round Girth upside down by his feet, and sea water pours out of his mouth into a brand new lake. A surprised duck floats on it. Keen, on Longshanks's shoulders, points at the first bit of the sun.", DAWN,
    [ell(722, 330, 60, 60, "#FFE6A0", .5), ell(722, 330, 38, 38, "#FFD564"), torn("M-20 340 Q180 270 380 330 Q580 290 820 340 V640 H-20Z", "#7E6D9C"), torn("M-20 440 Q240 410 480 430 Q680 440 820 420 V640 H-20Z", MOSS_D), torn("M-20 500 Q200 480 420 500 Q560 520 640 560 L700 640 H-20Z", WATER),
     stroke("M170 548 q40 -16 80 0 q40 16 80 0 M60 584 q30 -10 60 0 M340 590 q30 -10 60 0", "#E4F6F8", 6),
     fig("keen", 520, 272, .92, "oh", ((-36, 60), (80, 30)), (4, 2), leg=85, bare=True), fig("girth", 264, 116, 1.12, "oh", ((-92, -10), (92, -10)), (0, 0), puff=1.12, rot=180), stroke("M254 284 Q180 280 176 370 V548", "#3F93A8", 34), stroke("M246 278 Q170 280 168 380 V536", "#CBEAF0", 7), fig("long", 520, 590, 1.3, "worry", ((-210, -112), (-184, -108)), (-4, -2), leg=150),
     group(76, 540, .8, path("M-40 -14 Q-20 -2 0 -4 Q34 -4 40 -30 Q20 -24 0 -26 L-16 -30Z", CREAM) + ell(-26, -44, 17, 16, CREAM) + path("M-40 -46 L-62 -40 L-40 -36Z", "#EE8A2E") + ell(-30, -48, 3.4, 3.4, INK)), flowers([(700, 580), (770, 560)])])

svg(19, "Crash! Crack! Caw!",
    "The window has a hole in it as the gold ring flies in, and there stands the princess with her arms up, next to the happy prince. The last iron band lies broken on the wizard's empty robe. Above it flies a cross black crow with a grey beard.", DAWN,
    hall("#9A8FB4", "#6E617C") + [arch_window(296, 60, 210, 300, "#FBD79A", ell(400, 270, 34, 34, "#FFF0B8")), path("M400 116 L418 150 L456 140 L440 176 L470 204 L432 210 L426 248 L400 220 L370 246 L368 208 L330 200 L362 176 L346 138 L384 150Z", "#7FB6CC"), ring(400, 184, 1.1), small_crown(400, 164, .9), "".join(path(f"M{a} {b} l14 -10 l4 18Z", "#D9EEF2") for a, b in ((330, 270), (470, 260), (300, 330), (500, 320), (440, 390))),
     fig("princess", 250, 586, 1.42, "happy", UP, (3, 0)), fig("prince", 92, 590, 1.24, "happy", ((-40, 56), (58, -30)), (4, -1)),
     path("M520 590 Q540 540 600 536 Q640 500 700 534 Q760 540 780 590Z", "#3A2C4C"), stroke("M570 572 Q650 540 740 574", "#271D36", 5), stroke("M560 548 Q566 520 604 514 M690 512 Q730 516 738 546", "#8E94A6", 14),
     group(634, 300, 1.42, path("M-20 -10 Q-70 -90 -110 -60 Q-90 -50 -96 -36 Q-76 -34 -78 -20 Q-50 -16 -30 14Z", "#2E2A3A") + path("M20 -10 Q70 -90 110 -60 Q90 -50 96 -36 Q76 -34 78 -20 Q50 -16 30 14Z", "#2E2A3A") + path("M-16 40 L-26 84 L0 72 L26 84 L16 40Z", "#1F1C2A") + ell(0, 14, 34, 40, "#2E2A3A") + ell(0, -30, 30, 27, "#2E2A3A")
           + "".join(ell(a, -34, 8, 8, "#fff") + ell(a - 3, -32, 4, 4, INK) for a in (-11, 11)) + stroke("M-22 -48 L-5 -42 M22 -48 L5 -42", "#B9B5BF", 5) + path("M-20 -18 Q-20 22 0 40 Q20 22 20 -18Z", "#B9B5BF") + path("M-10 -26 H10 L0 -6Z", GOLD)),
     word(640, 100, "CAW!", 58, 5, "#3A2C4C"), word(500, 470, "CRACK!", 58, -5)])

svg(20, "Everybody wakes up",
    "The same castle yard in the morning sun, with the gate open, flowers in the grass and a green tree outside. The cook, the knight holding his nose, the maid and the dog are awake and in full colour. In the middle the prince and the princess laugh together, and a lark sings overhead.", DAY,
    [sun(600, 90, 34)] + yard("#A79BC0", "#CFE6EA") + [path("M296 430 V380 Q400 340 504 380 V430Z", MOSS_L, flat=True), fir(400, 424, .46, MOSS, MOSS_D), torn("M-20 440 Q200 420 420 432 Q640 440 820 424 V640 H-20Z", MOSS_L), sleepers(True), flowers([(30, 590), (150, 480), (290, 596), (400, 594), (560, 590), (640, 588), (560, 470), (280, 470), (796, 480)]),
     fig("prince", 344, 566, 1.08, "happy", ((-56, -20), (48, 50)), (4, 0)), fig("princess", 474, 566, 1.12, "happy", ((-52, 50), (62, -34)), (-4, 0)), group(250, 96, .9, ell(0, 0, 24, 15, WOOD) + path("M-6 -6 Q-20 -44 -44 -40 Q-34 -10 -6 4Z", WOOD_D) + path("M6 -6 Q14 -40 34 -44 Q30 -12 12 2Z", WOOD_D) + ell(24, -8, 12, 11, WOOD) + path("M34 -12 L48 -8 L34 -4Z", GOLD) + ell(27, -10, 2.6, 2.6, INK)), word(390, 80, "tirra-lirra!", 26, -8)])

svg(21, "Off they go again",
    "Night. Under a big moon Longshanks, Girth and Keen walk along a pale road between dark hills. Longshanks carries a lantern and Girth a big round loaf. Far behind them, on the castle wall, stand the prince and the princess, waving.", NIGHT,
    [stars(4, 44, 300), moon(610, 110, 52), torn("M-20 330 Q200 270 420 320 Q640 280 820 330 V640 H-20Z", "#4D4678"), castle(180, 350, .92), group(140, 266, .26, fig("prince", 0, 0, 1, "happy", ((-46, 60), (62, -62)))), group(212, 266, .26, fig("princess", 0, 0, 1, "happy", ((-62, -62), (46, 60)))),
     torn("M-20 400 Q240 350 480 390 Q680 410 820 370 V640 H-20Z", "#35445A"), path("M196 372 Q330 410 300 450 Q240 520 300 620 H760 Q560 520 470 450 Q400 400 214 366Z", "#A99BB8"), torn("M-20 520 Q100 490 200 540 Q250 570 270 640 H-20Z", "#2A3A44"), fir(740, 520, 1.0, "#2F4E50", "#243F44"), fir(60, 560, .9, "#2F4E50", "#243F44"),
     fig("long", 430, 574, 1.2, "happy", ((-50, 60), (74, -30)), (-3, 3), leg=150, feet=((-26, 0), (30, -12)), front=lantern(74, 6, .8)), fig("girth", 290, 588, 1.05, "smile", ((-36, 50), (36, 50)), (3, -3), front=ell(0, 44, 42, 28, "#D59A4E") + stroke("M-20 32 l10 14 M0 28 l10 16 M20 30 l8 12", "#A66A2C", 4)), fig("keen", 590, 590, 1.05, "smile", ((-46, 56), (46, 56)))])
