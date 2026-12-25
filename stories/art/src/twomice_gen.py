#!/usr/bin/env python3
"""Generates the 18 flip-book SVGs for "The Town Mouse and the Country Mouse".

Usage: python3 twomice_gen.py <output-dir>

The cast is fixed: Country Mouse = brown fur, poppy-red scarf; Town Mouse = grey fur, blue waistcoat.
The country is barley gold, poppies and sky; the town is deep teal, brass and candlelight.
"""
import sys
from functools import partial

from paper import CHEEK, INK, LIP, burst, cloud, craft, ell, group, path, rect, stroke, sun, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "twomice")
FUR = {"country": ("#B07A48", "#855631", "#F0D9B5"), "town": ("#9AA3B5", "#6C758A", "#E9ECF2")}  # coat, dark, light
PINK, PINK_D = "#F2B3A8", "#D98A80"
RED, RED_D, BLUE, BLUE_D = "#D8412F", "#A92C22", "#2F62A8", "#214A84"
GOLD, GOLD_D, STRAW, LEAF, LEAF_D = "#E5B347", "#B27F22", "#F0CF76", "#7FA650", "#557A38"
TEAL, TEAL_D, TEAL_L, BRASS, BRASS_D = "#1F5F6B", "#143F4A", "#2F7C86", "#DDA83F", "#A87622"
WOOD, WOOD_D, CREAM, STONE = "#8A5636", "#5C3622", "#FFF1D2", "#C9C1B2"
FIG, FIG_D, DATE, DATE_D, HONEY = "#76456F", "#532E50", "#A0572B", "#70391A", "#F0A62E"
EARTH, EARTH_D = "#8B5E3E", "#64412B"
DAY = [(0, "#79C3E6"), (1, "#FBF2CF")]
GLOW = [(0, "#F0935A"), (.6, "#F9CF85"), (1, "#FCE9B8")]
DAWN = [(0, "#8E9BCB"), (.55, "#F2B0A8"), (1, "#FBDDB4")]
DUSK = [(0, "#2B4B78"), (.6, "#B77C93"), (1, "#F2B07E")]
NIGHT = [(0, "#152449"), (1, "#4A5C94")]
ROOM = [(0, TEAL_D), (1, TEAL)]
Hands = tuple[tuple[float, float], tuple[float, float]]
DOWN, HOLD = ((-46, -52), (46, -52)), ((-18, -66), (18, -66))


# ---------------------------------------------------------------- the mice
def mouse_head(who: str, mood: str = "smile", look: float = 0) -> str:
    """A head facing us, centred on (0, 0). look: -1 (turned left) to 1 (turned right).
    mood: smile, happy, oh, yuck, worry, asleep, peep (one eye open)."""
    coat, dark, light = FUR[who]
    f = look * 9
    out = "".join(ell(a * 43 - f * .4, -38, 29, 29, coat) + ell(a * 43 - f * .4, -36, 18, 18, PINK) for a in (-1, 1))
    out += path("M-50 -4 Q-48 -44 0 -44 Q48 -44 50 -4 Q46 40 0 42 Q-46 40 -50 -4Z", coat)
    out += ell(f * 1.4, 19, 27, 20, light) + ell(-33 + f, 14, 8, 6, CHEEK, .5) + ell(33 + f, 14, 8, 6, CHEEK, .5)
    if mood == "happy":
        out += stroke(f"M{-27 + f} -8 q8 -10 16 0 M{11 + f} -8 q8 -10 16 0", INK, 3.8)
    elif mood == "asleep":
        out += stroke(f"M{-27 + f} -10 q8 7 16 0 M{11 + f} -10 q8 7 16 0", INK, 3.8)
    else:
        r = 12.5 if mood in ("oh", "worry") else 9.5
        for a in (-19, 19):
            if mood == "peep" and a > 0:
                out += stroke(f"M{11 + f} -10 q8 7 16 0", INK, 3.8)
                continue
            out += ell(a + f, -10, r, r, "#fff") + ell(a + f + look * 3.5, -10, 6.4, 6.4, INK) + ell(a + f + look * 3.5 + 2, -12.4, 2, 2, "#fff")
    if mood in ("worry", "yuck"):
        out += stroke(f"M{-31 + f} -25 L{-13 + f} -31 M{31 + f} -25 L{13 + f} -31", dark, 3.6)
    m = f * 1.7
    out += stroke(f"M{m - 20} 17 l-32 -7 M{m - 20} 23 l-33 4 M{m + 20} 17 l32 -7 M{m + 20} 23 l33 4", dark, 2)
    if mood in ("oh", "worry"):
        out += ell(m, 29, 6, 7.5, LIP)
    elif mood == "yuck":
        out += stroke(f"M{m - 13} 28 q6 -7 12 0 q6 6 13 -2", LIP, 3.4)
    elif mood == "happy":
        out += path(f"M{m - 13} 20 Q{m} 24 {m + 13} 20 Q{m + 10} 37 {m} 37 Q{m - 10} 37 {m - 13} 20Z", LIP) + f'<rect x="{m - 5:g}" y="21.500" width="10" height="7" rx="1.500" fill="#fff"/>'
    else:
        out += stroke(f"M{m - 10} 24 q5 7 10 1 q5 6 10 -1", LIP, 3)
    return out + ell(m, 10, 8.5, 6.5, "#C65B62") + ell(m - 2, 8, 2.4, 1.6, "#fff", .7)


def arm(sgn: int, hx: float, hy: float, col: str, dark: str) -> str:
    d = f"M{sgn * 30} -88 Q{(sgn * 30 + hx) / 2 + sgn * 9:g} {(-88 + hy) / 2 + 9:g} {hx} {hy}"
    return stroke(d, dark, 18) + stroke(d, col, 14)


def mouse(x: float, y: float, s: float, who: str, mood: str = "smile", arms: Hands = DOWN, look: float = 0,
          front: str = "", flip: bool = False, rot: float = 0, tilt: float = 0) -> str:
    """A mouse standing up, about 200 units tall. front: things held, drawn under the paws. tilt: head angle.
    Paws raised above -150 go over the ears."""
    coat, dark, light = FUR[who]
    out = stroke("M34 -20 Q86 -2 92 -40 Q94 -66 112 -62", PINK_D, 7)
    out += ell(-20, -6, 22, 9, PINK) + ell(20, -6, 22, 9, PINK)
    out += path("M-28 -104 Q-54 -50 -44 -20 Q0 -2 44 -20 Q54 -50 28 -104Z", coat) + ell(0, -48, 27, 34, light)
    if who == "town":
        out += path("M-29 -104 Q-54 -58 -48 -34 L-7 -26 L-4 -76Z", BLUE) + path("M29 -104 Q54 -58 48 -34 L7 -26 L4 -76Z", BLUE)
        out += "".join(ell(12, b, 3.6, 3.6, BRASS) for b in (-66, -52, -38))
    out += "".join(arm(sgn, hx, hy, coat, dark) for sgn, (hx, hy) in zip((-1, 1), arms))
    if who == "country":
        out += path("M-36 -106 Q0 -86 36 -106 L34 -88 Q0 -68 -34 -88Z", RED) + path("M12 -88 L30 -90 L38 -50 L19 -48Z", RED_D)
    out += front + "".join(ell(hx, hy, 9, 9, PINK) for hx, hy in arms)
    return group(x, y, s, out + f'<g transform="translate(0 -138) rotate({tilt:g})">{mouse_head(who, mood, look)}</g>' + "".join(ell(hx, hy, 15, 14, PINK) for hx, hy in arms if hy < -150), flip, rot=rot)


def mouse_run(x: float, y: float, s: float, who: str, mood: str = "oh", flip: bool = False, rot: float = 0) -> str:
    """A mouse running on all fours to the right (flip: left), tail streaming."""
    coat, dark, light = FUR[who]
    out = stroke("M-54 -56 Q-92 -84 -118 -62 Q-134 -48 -152 -60", PINK_D, 7)
    out += stroke("M-34 -34 L-66 -14 M34 -34 L68 -22", dark, 18) + stroke("M-20 -30 L-38 -6 M24 -30 L48 -6", coat, 18)
    out += "".join(ell(a, b, 11, 6, PINK) for a, b in ((-70, -11), (74, -18), (-42, -3), (54, -3)))
    out += path("M-62 -46 Q-60 -96 0 -96 Q56 -98 58 -56 Q44 -22 0 -22 Q-56 -20 -62 -46Z", coat) + ell(6, -38, 38, 14, light)
    if who == "town":
        out += path("M-28 -92 Q10 -102 48 -86 L50 -44 Q10 -34 -30 -40 Q-40 -66 -28 -92Z", BLUE) + stroke("M-28 -44 Q10 -38 48 -48", BLUE_D, 4)
    else:
        out += path("M36 -96 Q0 -124 -44 -112 L-34 -100 L-50 -90 Q-4 -98 30 -72Z", RED)
    return group(x, y, s, out + f'<g transform="translate(56 -92) scale(.9)">{mouse_head(who, mood, .6)}</g>', flip, rot=rot)


def abed(x: float, y: float, s: float, who: str, mood: str, look: float, quilt: str, flip: bool = False) -> str:
    """A mouse tucked up in a heap of straw, head on the left (flip: right)."""
    out = path("M-122 0 Q-132 -44 -84 -52 Q20 -30 130 -46 Q164 -36 156 0Z", STRAW)
    out += stroke("M-116 -10 l-22 -12 M-96 -30 l-30 -18 M140 -12 l28 -10 M130 -34 l30 -16 M-60 -8 l30 -8 M0 -6 l36 -8 M60 -8 l34 -6", GOLD_D, 4)
    out += f'<g transform="translate(-58 -78) rotate(-10)">{mouse_head(who, mood, look)}</g>'
    out += path("M-28 -36 Q-12 -84 44 -86 Q118 -84 136 -26 Q60 -10 -28 -36Z", quilt) + stroke("M0 -56 Q50 -34 118 -46 M50 -84 Q56 -50 48 -24", CREAM, 3, .7)
    return group(x, y, s, out + ell(-18, -46, 10, 8, PINK), flip)


# ---------------------------------------------------------------- food and small things
def grain(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    return group(x, y, s, path("M0 -18 Q15 -6 9 12 Q0 22 -9 12 Q-15 -6 0 -18Z", GOLD) + stroke("M0 -12 V12", GOLD_D, 2.6), rot=rot, shadow=False)


def root(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    """A fat, muddy, purple-topped root with leaves; its base is at (0, 0) and its leaves point up."""
    out = stroke("M0 -74 Q-26 -98 -34 -128 M0 -74 V-136 M0 -74 Q26 -98 36 -124", LEAF_D, 7)
    out += "".join(path(f"M{a} {b} q-20 -26 0 -46 q20 20 0 46Z", LEAF) for a, b in ((-32, -112), (0, -122), (34, -110)))
    out += path("M-48 -48 Q-46 -84 0 -84 Q46 -84 48 -48 Q42 -14 8 -4 Q2 4 0 16 Q-4 4 -8 -4 Q-42 -14 -48 -48Z", "#F3E3C6")
    out += path("M-48 -50 Q-46 -84 0 -84 Q46 -84 48 -50 Q24 -40 0 -50 Q-24 -40 -48 -50Z", "#A9557E", flat=True)
    return group(x, y, s, out + ell(-18, -26, 7, 4, EARTH, .8) + ell(18, -30, 9, 4, EARTH, .8) + ell(4, -14, 5, 3, EARTH, .8), rot=rot)


def fig(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    out = path("M-4 -62 Q-10 -46 -28 -32 Q-42 0 0 2 Q42 0 28 -32 Q10 -46 4 -62Z", FIG) + stroke("M-16 -30 Q-22 -14 -12 -4 M0 -46 V-4 M16 -30 Q22 -14 12 -4", FIG_D, 2.6)
    return group(x, y, s, out, rot=rot)


def date(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    return group(x, y, s, ell(0, -14, 30, 15, DATE) + stroke("M-18 -18 q18 -7 34 -1 M-14 -9 q14 -4 28 0", DATE_D, 2.6), rot=rot)


def honey(x: float, y: float, s: float = 1) -> str:
    out = path("M-46 -96 Q-62 -60 -46 -6 Q0 6 46 -6 Q62 -60 46 -96Z", HONEY) + path("M-44 -90 Q-56 -60 -44 -14 L-30 -10 Q-40 -56 -28 -90Z", "#FFD37A", flat=True)
    out += rect(-52, -114, 104, 22, CREAM, 8) + path("M20 -96 Q40 -96 38 -66 Q32 -54 26 -66 Q28 -82 20 -96Z", "#FFC34F", flat=True)
    return group(x, y, s, out)


def sack(x: float, y: float, s: float, col: str, fill: str) -> str:
    """An open sack with its top rolled down and something heaped in it."""
    out = path("M-58 -104 Q-30 -146 0 -142 Q32 -146 58 -104Z", fill) + path("M-60 -106 Q-78 -40 -62 -4 Q0 6 62 -4 Q78 -40 60 -106Z", col)
    return group(x, y, s, out + rect(-68, -116, 136, 22, CREAM, 10) + stroke("M-40 -84 Q-50 -44 -42 -14 M42 -84 Q50 -44 40 -14", INK, 2.4, .25))


def dish(x: float, y: float, s: float, what: str) -> str:
    """A brass dish piled with figs or dates."""
    if what == "figs":
        top = fig(-52, -36, .9, -16) + fig(52, -36, .9, 16) + fig(0, -36, 1) + fig(-26, -72, .85, -8) + fig(28, -72, .85, 8)
    else:
        top = "".join(date(a, b, 1, r) for a, b, r in ((-60, -34, 12), (0, -34, 0), (60, -34, -12), (-32, -54, -8), (32, -54, 8), (0, -74, 4)))
    return group(x, y, s, top + path("M-104 -38 H104 Q86 -6 34 -6 V0 H-34 V-6 Q-86 -6 -104 -38Z", BRASS) + stroke("M-94 -30 H94", BRASS_D, 4))


def suitcase(x: float, y: float) -> str:
    return group(x, y, 1, stroke("M-14 -48 v-14 h28 v14", WOOD_D, 6) + rect(-42, -50, 84, 50, "#B4723C", 7) + stroke("M-24 -48 V-2 M24 -48 V-2", BRASS, 6), shadow=False)


def parcel(x: float, y: float, s: float, what: str) -> str:
    """An open parcel, its paper folded back, full of figs or barleycorns."""
    top = fig(-34, -58, .8, -12) + fig(34, -58, .8, 12) + fig(0, -62, .9) if what == "figs" else "".join(grain(a, b, 1.1, r) for a, b, r in ((-40, -70, -20), (-14, -74, 10), (14, -72, -12), (40, -70, 24), (-26, -92, 30), (0, -96, 0), (26, -92, -28)))
    out = path("M-66 -60 L-92 -92 L-30 -70Z M66 -60 L92 -92 L30 -70Z", "#E2BE8A") + top + rect(-66, -64, 132, 64, "#CFA167", 5)
    return group(x, y, s, out + stroke("M0 -62 V-2 M-64 -30 H64", RED if what == "barley" else BLUE, 6))


# ---------------------------------------------------------------- the country
def barley(x: float, y: float, h: float, lean: float = 0, s: float = 1) -> str:
    """One giant stalk of ripe barley, h tall, its bearded ear nodding by lean."""
    tx, ty = x + lean, y - h
    out = stroke(f"M{x} {y} Q{x} {y - h * .6:g} {tx:g} {ty:g}", GOLD_D, 7 * s) + path(f"M{x} {y - h * .3:g} q{34 * s:g} {-60 * s:g} {74 * s:g} {-40 * s:g} q{-44 * s:g} {4 * s:g} {-74 * s:g} {62 * s:g}Z", "#C9B04E")
    ear = stroke(" ".join(f"M{a * 8} {-b} L{a * 30} {-b - 62}" for b in range(6, 100, 22) for a in (-1, 1)) + " M0 -100 V-168", GOLD_D, 2.4)
    ear += "".join(group(a * 10, -b, .92, path("M0 -20 Q13 -6 8 10 Q0 18 -8 10 Q-13 -6 0 -20Z", c), rot=a * 22, shadow=False) for b in range(4, 104, 20) for a, c in ((-1, GOLD), (1, "#F2C964")))
    return out + group(tx, ty + 6, s, ear, rot=lean * .35)


def field(pts: list) -> str:
    return "".join(barley(x, y, h, ln, s) for x, y, h, ln, s in pts)


def poppy(x: float, y: float, h: float, s: float = 1) -> str:
    out = path("M-32 -6 Q-36 -36 -8 -30 Q0 -44 14 -30 Q38 -34 32 -4 Q0 22 -32 -6Z", RED) + path("M-20 0 Q0 -22 20 0 Q0 16 -20 0Z", RED_D, flat=True) + ell(0, 0, 7, 6, INK)
    return stroke(f"M{x} {y} Q{x - 8} {y - h * .5:g} {x} {y - h}", LEAF_D, 5) + group(x, y - h, s, out)


def hills(near: str = "#C8B24C", far: str = "#E9C665") -> list:
    return [torn("M-20 356 Q180 300 380 346 Q600 296 820 350 V640 H-20Z", far), torn("M-20 452 Q220 416 440 446 Q640 470 820 436 V640 H-20Z", near)]


def burrow(x: float, y: float, s: float = 1, lit: bool = False) -> str:
    """A grassy bank with a small round door."""
    out = path("M-190 0 Q-170 -190 0 -200 Q170 -190 190 0Z", LEAF) + path("M-190 0 Q-170 -190 0 -200 Q-110 -150 -130 0Z", LEAF_D, flat=True)
    out += ell(0, -62, 68, 68, STONE) + ell(0, -62, 54, 54, "#FFD977" if lit else "#B5522F")
    out += stroke("M0 -114 V-10", RED_D, 3) + ell(26, -58, 6, 6, BRASS) if not lit else ""
    return group(x, y, s, out)


def slab(x: float, y: float, w: float) -> str:
    return group(x, y, 1, rect(-w * .36, 20, 44, 60, "#9E9688", 8) + rect(w * .36 - 44, 20, 44, 60, "#9E9688", 8) + path(f"M{-w / 2} 4 Q{-w / 2 + 10} -10 {-w / 2 + 40} -8 H{w / 2 - 30} Q{w / 2 + 4} -8 {w / 2} 10 Q{w / 2 - 10} 30 {w / 2 - 50} 28 H{-w / 2 + 40} Q{-w / 2 - 6} 28 {-w / 2} 4Z", STONE))


def stars(pts: list) -> str:
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in pts)


# ---------------------------------------------------------------- the town
def house(x: float, y: float, w: float, h: float, col: str, roof: str, lit: bool = True) -> str:
    """A tall narrow town house with a stepped row of windows."""
    glass = "#FFD774" if lit else "#BBD8DD"
    out = rect(-w / 2, -h, w, h, col) + path(f"M{-w / 2 - 12:g} {-h + 4:g} L0 {-h - w * .72:g} L{w / 2 + 12:g} {-h + 4:g}Z", roof)
    for r in range(int((h - 30) // 74)):
        out += "".join(rect(a * w * .23 - 13, -h + 26 + r * 74, 26, 40, glass, 6) for a in (-1, 1))
    return group(x, y, 1, out)


def skyline(y: float, lit: bool = True) -> str:
    rows = ((60, 100, 250, "#C9775A", "#6E3A3A"), (166, 92, 320, "#D9A45C", "#4C5B76"), (640, 100, 300, "#B96A63", "#54465F"), (744, 96, 240, "#D3A76B", "#7A3F3B"))
    return "".join(house(x, y, w, h, c, r, lit) for x, w, h, c, r in rows)


def wheel(x: float, y: float, r: float) -> str:
    spokes = " ".join(f"M{x} {y} L{x + a * r * .86:.0f} {y + b * r * .86:.0f}" for a, b in ((1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7)))
    return f'<g filter="url(#p)"><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{WOOD_D}" stroke-width="{r * .17:g}"/><circle cx="{x}" cy="{y}" r="{r * .93:g}" fill="none" stroke="#A9754C" stroke-width="4"/>{stroke(spokes, WOOD, r * .1)}{ell(x, y, r * .2, r * .2, BRASS)}</g>'


def candle(x: float, y: float, s: float = 1) -> str:
    out = ell(0, -112, 74, 74, "#FFE08A", .2) + ell(0, -112, 44, 44, "#FFE08A", .3) + rect(-11, -84, 22, 76, CREAM, 4) + path("M0 -132 Q17 -106 0 -92 Q-17 -106 0 -132Z", HONEY)
    return group(x, y, s, out + path("M-36 -12 H36 Q30 0 0 0 Q-30 0 -36 -12Z", BRASS), shadow=False)


def boards(y: float) -> str:
    """A polished floor with the skirting board above it."""
    out = f'<rect y="{y}" width="800" height="{600 - y}" fill="#A8683C"/>' + stroke(" ".join(f"M{400 + a * 60} {y} L{400 + a * 150} 600" for a in range(-7, 8)), "#7C4726", 3.4)
    return out + rect(-10, y - 54, 820, 54, TEAL_L, 2, True) + stroke(f"M0 {y - 42} H800", TEAL_D, 3)


def shoe(x: float, y: float, s: float, flip: bool = False) -> str:
    """An enormous buckled shoe with a striped stocking going up out of sight."""
    leg = rect(-44, -640, 76, 570, "#F4E4C6") + stroke(" ".join(f"M-42 {b} H30" for b in range(-620, -80, 34)), "#C9574A", 11)
    out = leg + path("M-58 -92 Q0 -104 44 -88 Q64 -52 128 -46 Q152 -36 148 -8 H-58Z", "#2E2B38") + rect(-62, -12, 214, 14, "#15131C", 5)
    return group(x, y, s, out + rect(14, -84, 38, 32, BRASS, 5) + rect(23, -76, 20, 16, "#2E2B38", 2), flip)


def cat_top(x: float, y: float, s: float) -> str:
    """The top of a big ginger cat's head and two paws, coming up over an edge at y."""
    out = "".join(path(f"M{a * 128} -70 L{a * 124} -214 L{a * 34} -140Z", "#D9813A") + path(f"M{a * 112} -96 L{a * 110} -178 L{a * 56} -136Z", PINK) for a in (-1, 1))
    out += path("M-140 0 Q-150 -152 0 -156 Q150 -152 140 0Z", "#E8954A")
    out += path("M-12 -154 H12 L6 -104 H-6Z M-48 -148 L-28 -152 L-30 -112 L-40 -112Z M48 -148 L28 -152 L30 -112 L40 -112Z", "#B8612A", flat=True)
    for a in (-1, 1):
        out += ell(a * 56, -66, 31, 29, "#A9D65C") + ell(a * 56, -64, 8, 24, INK) + ell(a * 56 + 6, -78, 5, 5, "#fff")
    out += ell(0, -10, 50, 24, CREAM) + path("M-15 -30 H15 L0 -14Z", "#C65B62") + stroke("M-44 -14 l-70 -10 M-44 -4 l-72 6 M44 -14 l70 -10 M44 -4 l72 6", CREAM, 3)
    return group(x, y, s, out)


def cat_paws(x: float, y: float, s: float) -> str:
    return group(x, y, s, "".join(ell(a * 108, 0, 36, 24, "#E8954A") + stroke(f"M{a * 108 - 12} 4 v14 M{a * 108 + 12} 4 v14", "#B8612A", 4) for a in (-1, 1)))


def shelf(y: float) -> str:
    return rect(-10, y, 820, 26, WOOD, 3, True) + stroke(f"M0 {y + 13} H800", WOOD_D, 2.6, .6)


def word(x: float, y: float, text: str, size: int = 44, col: str = "#7A2F1C", rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


# ---------------------------------------------------------------- pages
svg(1, "The Town Mouse and the Country Mouse",
    "On the left, in a sunny barley field, a brown mouse in a red scarf holds a barleycorn. On the right, in front of tall town houses at night, a grey mouse in a blue waistcoat holds a purple fig. They smile at each other.", DAY,
    [sun(84, 84, 40), cloud(250, 90, .7)] + hills() + [field([(40, 560, 330, -14, 1.1), (110, 540, 270, 10, .9), (330, 520, 260, -20, .9)]),
     torn("M430 -20 Q392 140 424 300 Q382 460 412 640 H840 V-20Z", "#1D3563"), stars([(480, 60), (560, 110), (610, 40), (760, 70), (460, 180)]), ell(690, 84, 34, 34, "#FFF3C4"),
     house(500, 560, 96, 260, "#C9775A", "#6E3A3A"), house(604, 560, 100, 340, TEAL_L, "#4C5B76"), house(716, 560, 108, 280, "#D9A45C", "#7A3F3B"), torn("M400 536 Q600 520 830 534 V640 H408Z", "#51607F"),
     poppy(40, 590, 90, .9), poppy(110, 596, 56, .7),
     mouse(216, 582, 1.55, "country", "smile", ((-46, -52), (50, -78)), .9, grain(52, -98, 1.5, 12)), mouse(580, 582, 1.55, "town", "smile", ((-50, -78), (46, -52)), -.9, fig(-52, -80, .85))])

svg(2, "A letter on a petal",
    "Under giant stalks of golden barley, a brown mouse in a red scarf stands by the small round door of his grassy home. He is writing on a red poppy petal with a twig.", DAY,
    [sun(690, 92, 46), cloud(480, 90, .8)] + hills() + [field([(60, 500, 400, 20, 1.2), (150, 480, 330, -12, 1.0), (420, 480, 330, 24, 1.0), (770, 540, 330, -26, 1.1)]), burrow(240, 548, 1.25), torn("M-20 548 Q300 524 820 546 V640 H-20Z", LEAF),
     mouse(560, 580, 1.35, "country", "smile", ((-34, -70), (34, -84)), -.4, path("M-62 -58 Q-66 -112 -26 -114 Q8 -116 10 -82 Q4 -48 -30 -46 Q-52 -46 -62 -58Z", RED) + stroke("M-48 -92 h36 M-50 -80 h30", CREAM, 3) + stroke("M50 -122 L6 -66", CREAM, 6)),
     poppy(706, 590, 130, 1.1), poppy(30, 592, 90, 1), poppy(420, 594, 60, .8)])

svg(3, "My friend!",
    "On a path through the fields, the brown mouse in the red scarf throws his arms wide. A grey mouse in a blue waistcoat walks up to him, waving, with a brown suitcase in one paw.", DAY,
    [cloud(160, 90, 1), cloud(560, 70, .8)] + hills("#A9BC5A", "#DDBB58") + [path("M-20 640 Q200 520 420 510 Q640 500 700 440 L724 446 Q700 540 500 566 Q360 590 330 640Z", "#F0DCA6"), house(690, 372, 26, 40, "#C9775A", "#6E3A3A"), house(722, 370, 24, 56, "#D9A45C", "#4C5B76"),
     field([(50, 560, 380, 16, 1.2), (780, 600, 360, -20, 1.1)]), mouse(250, 574, 1.6, "country", "happy", ((-74, -96), (74, -96)), .7), mouse(560, 574, 1.6, "town", "happy", ((-62, -122), (56, -52)), -.7, suitcase(58, 6)), poppy(120, 594, 80, 1), poppy(408, 480, 50, .6)])

svg(4, "The best root",
    "At a flat stone table with a heap of barleycorns and a big purple-topped root, the brown mouse nibbles a barleycorn happily. The grey mouse holds a bitten piece of root and pulls a face.", DAY,
    [cloud(620, 80, .9)] + hills() + [field([(30, 500, 360, 14, 1.1), (400, 460, 330, -10, 1.0), (770, 500, 370, -18, 1.1)]), mouse(176, 560, 1.75, "country", "happy", ((-14, -78), (14, -78)), .6, grain(0, -80, 1.2)),
     mouse(622, 560, 1.75, "town", "yuck", ((-26, -62), (26, -62)), -.5, path("M-26 -48 Q-30 -90 0 -92 Q12 -78 26 -88 Q32 -52 0 -40Z", "#F3E3C6") + path("M-28 -70 Q-26 -90 0 -92 Q12 -78 26 -88 L28 -72 Q0 -62 -28 -70Z", "#A9557E", flat=True)),
     slab(400, 500, 700), root(400, 486, 1.15), "".join(grain(a, b, .95, r) for a, b, r in ((210, 480, 80), (240, 484, 100), (268, 480, 70), (226, 462, 95), (254, 462, 84), (240, 446, 90), (540, 482, 80), (572, 484, 100)))])

svg(5, "Plip!",
    "A single barleycorn has dropped onto the ground. The grey mouse peeps out wide-eyed from behind a huge turnip, while the brown mouse points calmly down at the barleycorn.", DAY,
    [sun(110, 90, 42)] + hills("#A9BC5A") + [field([(70, 520, 400, 60, 1.3), (300, 470, 300, -14, .9)]), mouse(652, 548, 1.4, "town", "worry", ((-46, -52), (46, -52)), -.8, rot=9), root(520, 556, 2.4),
     mouse(196, 576, 1.5, "country", "smile", ((-76, -56), (46, -52)), -.7, flip=True), grain(352, 556, 1.7, 70), burst(352, 556, 34, CREAM, 5), word(364, 470, "plip!", 32), poppy(40, 592, 80, .9)])

svg(6, "Beds of straw",
    "Night, with the ground cut away to show a round burrow. The two mice lie in straw beds head to head: the grey mouse is wide awake, and the brown mouse has one eye open.", NIGHT,
    [stars([(60, 50), (180, 30), (330, 70), (520, 34), (620, 76)]), ell(716, 62, 34, 34, "#FFF3C4"), field([(80, 170, 90, 8, .45), (130, 170, 70, -6, .4), (420, 160, 90, 10, .45), (560, 164, 80, -8, .4)]), torn("M-20 160 Q200 130 420 156 Q620 170 820 146 V640 H-20Z", LEAF_D), torn("M-20 206 Q240 184 460 200 Q640 210 820 194 V640 H-20Z", EARTH_D),
     path("M50 500 Q40 260 400 248 Q760 260 750 500 Q740 570 400 574 Q60 570 50 500Z", "#C68F5C", True), path("M80 480 Q90 290 400 276 Q710 290 720 480 Q700 540 400 544 Q100 540 80 480Z", "#DDAF78", flat=True),
     stroke("M180 262 q10 30 -6 54 M610 262 q-8 26 8 46 M330 248 q4 20 -4 34", EARTH, 6), candle(400, 420, .75), rect(360, 420, 80, 60, WOOD, 8),
     abed(576, 540, 1.12, "country", "peep", .7, "#CF6B4A"), abed(226, 540, 1.12, "town", "oh", .7, "#4C78A8", True), ell(60, 420, 16, 12, STONE), ell(746, 380, 18, 14, STONE)])

svg(7, "Bumpety-bump!",
    "Seen from behind, a wooden hay cart with two big wheels rolls along a road toward a town of tall houses. The two mice peep out of the hay, and the driver's straw hat shows over the top.", DAWN,
    [cloud(130, 80, .8, "#FFF1E4")] + ["".join(house(a, 330, 36, h, c, r) for a, h, c, r in ((560, 70, "#C9775A", "#6E3A3A"), (600, 98, "#D9A45C", "#4C5B76"), (640, 84, TEAL_L, "#54465F"), (680, 100, "#B96A63", "#4C5B76"), (720, 80, "#D3A76B", "#7A3F3B")))] + hills("#A9BC5A", "#D9B95C")
    + [path("M250 640 Q330 470 520 410 Q620 376 640 330 L664 330 Q660 400 610 440 Q560 500 600 640Z", "#F0DCA6"), field([(40, 580, 330, 14, 1.0), (110, 600, 260, -10, .9)]),
     group(400, 196, 1, ell(0, 0, 74, 17, "#E8BE5E") + path("M-38 -4 Q-36 -50 0 -50 Q36 -50 38 -4Z", STRAW) + stroke("M-37 -10 Q0 2 37 -10", RED, 8)),
     path("M196 430 Q176 320 260 262 Q330 186 410 206 Q500 190 548 268 Q628 324 606 430Z", STRAW, True), stroke("M240 330 l-40 -16 M280 262 l-26 -22 M520 252 l30 -22 M580 340 l36 -14 M330 250 l30 20 M470 250 l-24 22 M390 300 l24 30", GOLD_D, 5),
     wheel(186, 480, 92), wheel(614, 480, 92), group(312, 386, 1.2, mouse_head("country", "oh", .6)), group(484, 386, 1.2, mouse_head("town", "happy", -.5)),
     rect(212, 436, 376, 34, WOOD, 5, True), rect(212, 476, 376, 34, "#9C6440", 5, True), stroke("M290 440 V506 M510 440 V506", WOOD_D, 12), "".join(ell(a, 438, 12, 10, PINK) for a in (272, 350, 446, 524))])

svg(8, "Rumble! Clatter! Ding, dong!",
    "A street of tall town houses at dusk, with a clock tower and a street lamp. An enormous cart wheel rolls by. Down on the cobbles the brown mouse covers his ears, and the grey mouse spreads his arms and beams.", DUSK,
    [skyline(480), group(400, 480, 1, rect(-56, -330, 112, 330, "#A9AFC0") + path("M-70 -326 L0 -440 L70 -326Z", TEAL) + ell(0, -260, 40, 40, CREAM) + stroke("M0 -260 V-286 M0 -260 L18 -250", INK, 5) + path("M-24 -90 V-130 Q0 -166 24 -130 V-90Z", "#FFD774")),
     torn("M-20 470 Q300 454 820 468 V640 H-20Z", "#6E7391"), stroke(" ".join(f"M{a + (b % 40)} {b} q22 -10 44 0" for b in range(510, 600, 30) for a in range(-30, 800, 74)), "#4E5474", 4),
     stroke("M276 500 V250", "#1E2A3E", 10), ell(276, 232, 46, 46, "#FFE08A", .35), path("M258 250 L250 210 H302 L294 250Z", "#FFD774"), stroke("M248 208 L276 188 L304 208", "#1E2A3E", 8), wheel(634, 422, 148), stroke("M500 576 q-20 -14 -34 0 M488 550 q-26 -14 -44 0", CREAM, 6),
     mouse(150, 584, 1.05, "country", "worry", ((-48, -172), (52, -172)), .5), mouse(346, 584, 1.05, "town", "happy", ((-70, -100), (70, -100)), -.6), word(664, 226, "RUMBLE!", 46, rot=-6), word(250, 90, "Ding, dong!", 38, "#214A84", -5)])

svg(9, "A strange forest",
    "In a dark teal room lit by a candle, giant chair and table legs tower like trees. Two tiny mice tiptoe across the shiny floor between them, the grey one leading and the brown one gazing up.", ROOM,
    [stroke(" ".join(f"M{a} 0 V400" for a in range(40, 800, 90)), TEAL_L, 5, .5), group(660, 200, 1, rect(-70, -100, 140, 170, BRASS, 6) + rect(-54, -84, 108, 138, "#8FB7A8", 3) + path("M-54 54 V10 Q-20 -20 10 14 Q36 -10 54 8 V54Z", LEAF_D)), boards(430), path("M150 600 Q220 470 470 470 Q720 480 760 600Z", "#E9B867", flat=True),
     rect(-20, 60, 480, 46, WOOD, 4, True), "".join(path(f"M{a} 100 H{a + 56} Q{a + 34} 180 {a + 46} 260 Q{a + 60} 330 {a + 42} 420 L{a + 48} {b} H{a + 6} L{a + 14} 420 Q{a - 4} 330 {a + 10} 260 Q{a + 22} 180 {a} 100Z", c, True) for a, b, c in ((40, 530, WOOD), (372, 500, "#774628"))),
     rect(520, 236, 300, 40, "#A04A3A", 10, True), rect(530, 272, 280, 22, WOOD, 3, True), stroke("M560 294 L550 540 M764 294 L776 566", WOOD, 32), stroke("M556 420 L770 432", WOOD_D, 16), candle(250, 62, .4),
     mouse(300, 566, .8, "town", "smile", ((-34, -92), (40, -74)), .6, rot=5), mouse(188, 572, .8, "country", "oh", ((-30, -88), (30, -88)), .3, tilt=-14)])

svg(10, "The larder",
    "Shelves of food: a sack of flour, a sack of oatmeal and a pot of honey above, and brass dishes of figs and dates below. The grey mouse raises a paw proudly, and the brown mouse stares with his mouth open.", [(0, "#24707B"), (1, "#17505B")],
    [stroke("M0 60 H800 M0 330 H800", TEAL_D, 4, .5), sack(150, 236, 1.2, "#E9DDC6", "#FFFFFF"), sack(400, 236, 1.2, "#C79A62", "#EBD2A0"), honey(640, 236, 1.5), shelf(236), dish(130, 580, 1.05, "figs"), dish(668, 580, 1.05, "dates"),
     shelf(574), mouse(494, 578, 1.3, "town", "happy", ((-56, -136), (46, -52)), .5, flip=True), mouse(312, 578, 1.3, "country", "oh", ((-34, -84), (34, -84)), -.3, tilt=-8)])

svg(11, "Creeeak!",
    "A door stands open with bright light behind it, and two enormous buckled black shoes with striped stockings step in. The two mice run away across the floor, and a date rolls behind them.", ROOM,
    [boards(440), path("M60 440 V-20 H400 V440Z", "#FFE39A"), path("M60 440 H400 L700 640 H-40Z", "#FFDC8A", flat=True), stroke("M50 440 V-10 M410 440 V-10", BRASS_D, 22), path("M410 -20 L520 -20 V500 L410 442Z", WOOD, True), stroke("M434 40 L496 40 V210 L434 200Z M434 250 L496 262 V440 L434 412Z", WOOD_D, 6), ell(502, 240, 13, 13, BRASS),
     shoe(130, 452, .95), shoe(250, 520, 1.05), date(420, 566, .9, -20), stroke("M352 560 q14 -10 26 0 M346 578 q16 -10 30 0", CREAM, 4),
     mouse_run(546, 490, .85, "country"), mouse_run(660, 588, .95, "town"), word(620, 150, "CREEEAK!", 50, rot=-6)])

svg(12, "A one-mouse hole",
    "Close up on a small hole in a teal wall. Both mice are squashed inside it, cheek to cheek, with their paws on the edge: the brown one worried, the grey one smiling.", ROOM,
    [stroke(" ".join(f"M{a} 0 V170" for a in range(30, 800, 74)), TEAL_L, 6, .6), rect(-10, 110, 820, 400, TEAL_L, 2, True), stroke("M0 146 H800 M0 476 H800", TEAL_D, 6), f'<rect y="508" width="800" height="92" fill="#A8683C"/>', stroke("M0 556 H800", "#7C4726", 4),
     path("M214 510 V330 Q230 164 400 160 Q572 164 588 330 V510Z", BRASS_D, True), path("M234 510 V334 Q248 184 400 180 Q554 184 568 334 V510Z", "#1B1A26", flat=True),
     group(318, 508, 1.5, path("M-50 0 Q-56 -70 -20 -84 H20 Q56 -70 44 0Z", FUR["country"][0]) + path("M-34 -84 Q0 -66 40 -84 L36 -58 Q0 -44 -36 -60Z", RED), shadow=False), group(484, 508, 1.5, path("M-46 0 Q-56 -70 -20 -84 H20 Q56 -70 48 0Z", FUR["town"][0]) + path("M-46 0 Q-54 -66 -20 -84 L0 -50 V0Z M48 0 Q54 -66 20 -84 L4 -50 V0Z", BLUE), shadow=False),
     group(328, 350, 1.42, mouse_head("country", "worry", .7), rot=-9), group(480, 338, 1.42, mouse_head("town", "smile", -.7), rot=11), "".join(ell(a, 504, 17, 13, PINK) for a in (268, 356, 446, 536)), date(690, 574, 1.2, 10)])

svg(13, "Freeze!",
    "Two pointed ears, two round green eyes and two paws of a big ginger cat rise over the edge of the shelf. On either side of it the two mice stand stock still, each holding a fig.", ROOM,
    [stroke("M0 70 H800", TEAL_D, 4), rect(-10, 60, 820, 22, WOOD, 3, True), honey(80, 60, .5), sack(690, 62, .4, "#E9DDC6", "#fff"), ell(400, 330, 250, 230, "#FFE08A", .14), cat_top(400, 474, 1.35), shelf(470), rect(-10, 494, 820, 120, TEAL_D, 2), cat_paws(400, 474, 1.35),
     mouse(112, 474, 1.2, "country", "oh", HOLD, -.9, fig(0, -42, .8), flip=True), mouse(676, 474, 1.12, "town", "oh", HOLD, -.9, fig(0, -42, .8))])

svg(14, "A big green eye",
    "Seen from inside the dark hole, a huge green cat's eye fills the opening. The two mice press themselves flat against the wall, one on each side.", [(0, "#1A1826"), (1, "#2C2536")],
    [torn("M-20 520 Q300 500 820 516 V640 H-20Z", "#453A4C"), path("M250 530 V300 Q264 120 400 116 Q538 120 552 300 V530Z", BRASS_D, True), path("M268 530 V304 Q280 138 400 134 Q522 138 534 304 V530Z", "#E8954A", flat=True),
     path("M276 340 Q400 190 526 340 Q400 480 276 340Z", "#A9D65C"), ell(400, 338, 24, 66, INK), ell(420, 300, 11, 13, "#fff"), stroke("M280 262 Q400 160 520 262", "#B8612A", 11), stroke("M300 470 l30 -14 M360 498 l10 -20 M500 470 l-28 -14 M440 498 l-10 -20", "#B8612A", 8),
     mouse(152, 566, 1.4, "country", "worry", ((-58, -70), (62, -84)), -.9, flip=True), mouse(646, 566, 1.35, "town", "oh", ((-58, -70), (62, -84)), -.9)])

svg(15, "A long, squashy hug",
    "Under a pink dawn sky, on the doorstep of a town house, the brown mouse and the grey mouse hug with their eyes shut, smiling. A spotted bundle on a stick lies beside them.", DAWN,
    [house(80, 470, 110, 260, "#C9775A", "#6E3A3A", False), house(720, 470, 120, 310, "#D9A45C", "#4C5B76", False), rect(210, -10, 390, 500, TEAL_L, 3, True), rect(290, 60, 230, 430, BRASS_D, 6), rect(306, 76, 198, 414, TEAL_D, 5), stroke("M330 110 H480 V250 H330Z M330 290 H480 V440 H330Z", TEAL_L, 7), ell(486, 270, 11, 11, BRASS),
     torn("M-20 480 Q300 466 820 478 V640 H-20Z", "#A79BB5"), rect(180, 484, 450, 56, "#D9CFC4", 6, True), rect(140, 536, 530, 70, "#C2B6AE", 6, True),
     mouse(316, 542, 1.45, "country", "happy", ((-64, -62), (40, -54)), -.7, flip=True, rot=4), mouse(480, 542, 1.45, "town", "happy", ((-74, -84), (40, -54)), -.7, rot=-4), group(316, 542, 1.45, arm(1, 84, -56, *FUR["country"][:2]) + ell(84, -56, 9, 9, PINK), shadow=False),
     stroke("M590 580 L726 548", WOOD_D, 8), group(604, 574, 1, path("M-10 -34 L-32 -56 L-2 -46 L22 -60 L12 -34Z", RED_D) + ell(0, -6, 40, 32, RED) + "".join(ell(a, b, 5, 5, CREAM) for a, b in ((-18, -14), (4, -20), (20, -4), (-6, 6), (-24, 6))))])

svg(16, "Nobody came",
    "A huge orange sun sets behind the barley. The brown mouse sits alone at his flat stone, holding a muddy root and smiling with his eyes shut. A barleycorn lies on the ground nearby.", GLOW,
    [ell(270, 330, 190, 190, "#FFE9A8", .5), ell(270, 330, 140, 140, "#FFD05A")] + hills("#B08A3C", "#DB9A48") + [field([(40, 540, 420, 24, 1.3), (130, 500, 340, -16, 1.0), (640, 500, 380, 18, 1.1), (740, 560, 470, -34, 1.4)]),
     mouse(440, 548, 1.5, "country", "happy", ((-28, -76), (28, -76)), -.3, root(0, -46, .62)), slab(440, 504, 330), grain(660, 578, 1.4, 74), poppy(120, 596, 90, 1.1), poppy(210, 598, 60, .8)])

svg(17, "Two parcels",
    "Two scenes side by side. On the left, by his round door, the brown mouse opens a parcel of figs; on the right, by a hole in a teal wall, the grey mouse opens a parcel of barleycorns.", DAY,
    [cloud(120, 80, .8)] + hills() + [field([(40, 480, 340, 14, 1.0), (350, 480, 320, -14, 1.0)]), burrow(236, 530, 1.05), torn("M-20 536 Q200 520 440 534 V640 H-20Z", LEAF),
     path("M416 -20 H820 V640 H404 Q420 420 408 300 Q424 140 416 -20Z", "#FFFDF6", True), path("M426 -20 H820 V640 H414 Q430 420 418 300 Q434 140 426 -20Z", TEAL, flat=True), stroke("M500 0 V400 M590 0 V400 M680 0 V400 M770 0 V400", TEAL_L, 5, .6),
     path("M420 430 H820 V524 H420Z", TEAL_L), path("M416 524 H820 V640 H414Z", "#A8683C"), path("M690 524 V440 Q730 376 770 440 V524Z", "#1B1A26"), candle(470, 430, .8),
     mouse(126, 584, 1.35, "country", "happy", ((-58, -128), (48, -70)), .6), parcel(292, 586, 1.05, "figs"), mouse(640, 584, 1.35, "town", "happy", ((-34, -70), (54, -128)), -.6), parcel(500, 586, 1.05, "barley")])

svg(18, "One moon",
    "Night, with one big moon in the middle of the sky. On the left the brown mouse stands by his glowing round door in the barley; far to the right the grey mouse looks out of a lit window in a tall town house.", NIGHT,
    [stars([(60, 60), (150, 130), (250, 50), (300, 170), (520, 60), (560, 180), (640, 40), (770, 90)]), ell(410, 130, 86, 86, "#FFF3C4", .2), ell(410, 130, 58, 58, "#FFF3C4"), torn("M-20 400 Q200 340 420 390 Q620 420 820 380 V640 H-20Z", "#3C5578"),
     house(566, 500, 84, 200, "#54507E", "#2D3055"), house(764, 500, 90, 210, "#5B5583", "#2D3055"), group(664, 510, 1, rect(-66, -330, 132, 330, "#6D6796") + path("M-82 -326 L0 -420 L82 -326Z", "#33365F") + rect(-46, -296, 92, 104, BRASS, 6) + rect(-38, -288, 76, 88, "#FFD774", 3) + "".join(rect(a, -150, 30, 46, "#FFD774", 5) for a in (-44, 14)) + rect(-20, -70, 40, 70, TEAL_D, 8)),
     group(664, 256, .58, mouse_head("town", "happy", -.4), shadow=False), rect(612, 288, 104, 14, BRASS, 4), "".join(ell(a, 290, 7, 6, PINK) for a in (640, 688)),
     field([(40, 500, 280, 16, .9), (330, 490, 220, 14, .8), (400, 510, 190, -10, .7)]), burrow(180, 540, 1.0, True), torn("M-20 530 Q300 490 480 520 Q640 540 820 504 V640 H-20Z", "#2C4A4C"), mouse(292, 570, .85, "country", "happy", DOWN, .6)])
