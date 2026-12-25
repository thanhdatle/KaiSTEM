#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "The Turtle and the Monkey".

Usage: python3 turtlemonkey_gen.py <output-dir>

The cast is fixed: Monkey = grey-brown long-tailed macaque with a pale face and a pointed tuft;
Turtle = green river turtle with yellow cheek stripes and a brown shell with an orange rim. No clothes.
"""
import sys
from functools import partial

from paper import CHEEK, INK, LIP, burst, cloud, craft, ell, group, path, stroke, sun, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "turtlemonkey")
FUR, FUR_D, FUR_L, FACE = "#9A8471", "#6F5B4C", "#D9CBB6", "#F3CDB4"
SKIN, SKIN_D, SHELL, SHELL_D, RIM, BELLY = "#7DB65A", "#558C3F", "#8A5A35", "#63391F", "#E08A3C", "#F6DF9C"
STEM, STEM_D, LEAF, LEAF_D, VEIN = "#B9CC6C", "#86A045", "#4FA656", "#2F8049", "#D3E88F"
DRY, DRY_D, DRY_V = "#B98A4E", "#8E6433", "#E5C58C"
YEL, YEL_D, GREEN_B, CREAM = "#FFD23F", "#D99A1E", "#8CBF45", "#FFF5D6"
MUD, MUD_D, MUD_L, BARK, BARK_D = "#8A5638", "#64391F", "#B07A50", "#8B6248", "#61402D"
PINK, MANGO, WATER, WATER_D = "#EC4F86", "#F79A34", "#48B3BE", "#2489A0"
PEARL = [(0, "#A9DDE0"), (.6, "#F7EFE0"), (1, "#FBD9CF")]
DAY = [(0, "#6CC9DA"), (1, "#F9F3D5")]
DAWN = [(0, "#F9B7A8"), (1, "#FFF0C2")]
STORM = [(0, "#6F8FA8"), (1, "#E2E4CF")]
GOLD = [(0, "#F9B44E"), (1, "#FFEDB5")]
DUSK = [(0, "#7F5B9C"), (.55, "#F08C7E"), (1, "#FFD59A")]
NIGHT = [(0, "#17244F"), (1, "#3F6C8E")]
Hands = tuple[tuple[float, float], tuple[float, float]]


# ---------------------------------------------------------------- faces
def eyes(mood: str, gap: float, y: float, look: float, down: float) -> str:
    """Two eyes and brows. look: pupils left/right; down: pupils up (-) or down (+)."""
    if mood in ("happy", "asleep"):
        k = -9 if mood == "happy" else 8
        return stroke(f"M{-gap - 8} {y} q8 {k} 16 0 M{gap - 8} {y} q8 {k} 16 0", INK, 3.6)
    r, p = (12, 5) if mood == "oh" else (9.5, 5.6)
    out = "".join(ell(a, y, r, r, "#fff") + ell(a + look, y + down, p, p, INK) + ell(a + look + 1.8, y + down - 2, 1.7, 1.7, "#fff") for a in (-gap, gap))
    brow = {"grump": (-16, -10), "sad": (-11, -17), "oh": (-19, -21)}.get(mood)
    if brow:
        out += stroke(f"M{-gap - 9} {y + brow[0]} L{-gap + 7} {y + brow[1]} M{gap + 9} {y + brow[0]} L{gap - 7} {y + brow[1]}", INK, 3.4)
    return out


def mouth(mood: str, y: float, w: float = 11) -> str:
    if mood == "oh":
        return ell(0, y + 4, 7, 8.5, LIP)
    if mood in ("happy", "talk"):
        return path(f"M{-w} {y - 3} Q0 {y + 2} {w} {y - 3} Q{w - 2} {y + 13} 0 {y + 13} Q{2 - w} {y + 13} {-w} {y - 3}Z", LIP, flat=True)
    if mood in ("sad", "grump"):
        return stroke(f"M{-w + 2} {y + 6} q{w - 2} -8 {2 * w - 4} 0", LIP, 3.4)
    return stroke(f"M{-w} {y} q{w} 9 {2 * w} 0", LIP, 3.4)


def monkey_head(mood: str, look: float, down: float, full: bool) -> str:
    out = path("M-17 -34 Q-16 -48 -8 -53 L-4 -47 Q0 -56 9 -59 L8 -49 L17 -50 Q18 -42 17 -34Z", FUR_D)
    out += "".join(ell(a * 43, 0, 15, 17, FUR) + ell(a * 44, 1, 8, 10, FACE) for a in (-1, 1))
    out += ell(0, 0, 43, 41, FUR) + path("M-41 6 L-50 22 L-38 24 L-38 36 L-22 34 H22 L38 36 L38 24 L50 22 L41 6Z", FUR_L)
    out += path("M0 -20 Q-14 -32 -29 -20 Q-39 -4 -26 8 Q-30 34 0 36 Q30 34 26 8 Q39 -4 29 -20 Q14 -32 0 -20Z", FACE)
    out += ell(-25, 13, 8, 6, CHEEK, .45) + ell(25, 13, 8, 6, CHEEK, .45)
    if full:
        out += ell(-29, 19, 20, 17, FACE) + ell(29, 19, 20, 17, FACE)
    return out + eyes(mood, 14, -7, look, down) + stroke("M-4 6 l2 3 M4 6 l-2 3", "#9B5F4C", 3) + mouth(mood, 19)


def turtle_head(mood: str, look: float, down: float) -> str:
    out = ell(0, 0, 41, 35, SKIN) + path("M-22 -28 Q0 -40 22 -28 Q12 -16 0 -18 Q-12 -16 -22 -28Z", SKIN_D, flat=True)
    out += stroke("M-39 2 Q-32 8 -30 18 M39 2 Q32 8 30 18 M-35 -10 l6 3 M35 -10 l-6 3", "#F5D65A", 4.5)
    out += ell(-23, 13, 7, 5, CHEEK, .5) + ell(23, 13, 7, 5, CHEEK, .5)
    return out + eyes(mood, 16, -6, look, down) + stroke("M-3 7 v1 M3 7 v1", SKIN_D, 3) + mouth(mood, 16, 13)


# ---------------------------------------------------------------- the two friends
def monkey(x: float, y: float, s: float, mood: str = "smile", hands: Hands = ((-40, -50), (40, -50)), legs: str = "stand", front: str = "",
           look: float = 0, down: float = 0, tail: str = "M26 -26 C90 -10 104 -70 84 -128", rot: float = 0, full: bool = False, lean: float = 0) -> str:
    """Monkey facing us, about 235 tall. legs: stand, sit (on the ground) or dangle (seat at y=0, feet below it)."""
    out = stroke(tail, FUR_D, 11)
    limb, feet = {"stand": ("M-16 -46 Q-28 -26 -20 -8 M16 -46 Q28 -26 20 -8", ((-24, -5), (24, -5))),
                  "sit": ("M-20 -26 Q-60 -44 -48 -10 M20 -26 Q60 -44 48 -10", ((-52, -7), (52, -7))),
                  "dangle": ("M-18 -20 Q-44 -16 -36 32 M18 -20 Q44 -16 36 32", ((-40, 38), (40, 38)))}[legs]
    lift = 0 if legs == "stand" else 22
    body = path(f"M-24 -140 Q-52 -80 -36 {-34 + lift} Q0 {-18 + lift} 36 {-34 + lift} Q52 -80 24 -140Z", FUR) + ell(0, -78 + lift / 2, 25, 38, FUR_L)
    legs_art = stroke(limb, FUR_D, 21) + "".join(ell(a, b, 18, 9, FACE) for a, b in feet)
    out += legs_art + body if legs == "stand" else body + legs_art
    for sgn, (hx, hy) in zip((-1, 1), hands):
        out += stroke(f"M{sgn * 24} -122 Q{(sgn * 24 + hx) / 2 + sgn * 16:g} {(-122 + hy) / 2 + 12:g} {hx} {hy}", FUR, 17)
    out += f'<g transform="translate(0 -166) rotate({lean})">{monkey_head(mood, look, down, full)}</g>'
    return group(x, y, s, out + front + "".join(ell(hx, hy, 11, 10, FACE) for hx, hy in hands), rot=rot)


def turtle(x: float, y: float, s: float, mood: str = "smile", hands: Hands = ((-56, -60), (56, -60)), front: str = "",
           look: float = 0, down: float = 0, rot: float = 0, lean: float = 0) -> str:
    """Turtle standing up and facing us, about 185 tall, his shell on his back."""
    out = ell(0, -70, 66, 66, RIM) + ell(0, -70, 58, 58, SHELL_D)
    out += stroke("M-57 -98 l13 6 M-65 -66 h14 M-55 -34 l12 -6 M57 -98 l-13 6 M65 -66 h-14 M55 -34 l-12 -6", SHELL_D, 4)
    out += stroke("M-24 -28 L-30 -10 M24 -28 L30 -10", SKIN, 23) + ell(-33, -6, 19, 9, SKIN_D) + ell(33, -6, 19, 9, SKIN_D)
    out += stroke("M0 -110 V-136", SKIN, 32) + ell(0, -66, 43, 50, BELLY) + stroke("M0 -112 V-20 M-39 -84 Q0 -74 39 -84 M-41 -52 Q0 -42 41 -52", "#D6B665", 3.4)
    for sgn, (hx, hy) in zip((-1, 1), hands):
        out += stroke(f"M{sgn * 36} -98 Q{(sgn * 36 + hx) / 2 + sgn * 10:g} {(-98 + hy) / 2 + 10:g} {hx} {hy}", SKIN, 20)
    out += f'<g transform="translate(0 -156) rotate({lean})">{turtle_head(mood, look, down)}</g>'
    return group(x, y, s, out + front + "".join(ell(hx, hy, 13, 11, SKIN_D) for hx, hy in hands), rot=rot)


def swimmer(x: float, y: float, s: float, mood: str = "happy", flip: bool = False) -> str:
    """Turtle swimming to the right (flip: left), the waterline at y=0."""
    out = stroke("M-44 -8 L-84 12 M34 -4 L70 20", SKIN_D, 22) + path("M-86 0 Q-78 -78 0 -84 Q74 -78 84 0Z", SHELL)
    out += path("M-28 -30 L-16 -62 H20 L32 -30 L16 -8 H-14Z", "#A87245") + stroke("M-28 -30 L-78 -28 M32 -30 L76 -30 M-16 -62 L-32 -74 M20 -62 L34 -74", SHELL_D, 4)
    out += path("M-92 -8 H92 L84 8 H-84Z", RIM) + stroke("M70 -14 L100 -36", SKIN, 30)
    head = f'<g transform="translate(112 -56) scale(.95)">{turtle_head(mood, 3, 0)}</g>'
    return group(x, y, s, out + head, flip)


# ---------------------------------------------------------------- bananas
def leaf(ln: float, rot: float, dry: bool = False, x: float = 0, y: float = 0) -> str:
    """A banana leaf growing up from (x, y), folded along its rib, with split edges."""
    a, b, v = (DRY, DRY_D, DRY_V) if dry else (LEAF, LEAF_D, VEIN)
    w = ln * .2
    out = path(f"M0 {-ln * .1:g} Q{-w * 1.5:g} {-ln * .3:g} {-w:g} {-ln * .7:g} Q{-w * .7:g} {-ln * .9:g} 0 {-ln:g}Z", a)
    out += path(f"M0 {-ln * .1:g} Q{w * 1.5:g} {-ln * .3:g} {w:g} {-ln * .7:g} Q{w * .7:g} {-ln * .9:g} 0 {-ln:g}Z", b)
    cuts = " ".join(f"M{sg * w * .3:g} {-ln * k:g} L{sg * w * e:g} {-ln * (k + .06):g}" for k, e in ((.26, .98), (.4, .98), (.55, .86), (.68, .72)) for sg in (-1, 1))
    return f'<g transform="translate({x:g} {y:g}) rotate({rot:g})">{out}{stroke(cuts, v, 2.4, .7)}{stroke(f"M0 0 V{-ln * .95:g}", v, 5)}</g>'


def crown(ln: float, rots: tuple, dry: bool = False) -> str:
    return "".join(leaf(ln * (1 - .12 * (i % 2)), r, dry) for i, r in enumerate(rots))


FAN = (-108, 108, -76, 76, -44, 44, -14, 16)


def banana(x: float, y: float, s: float = 1, rot: float = 0, col: str = YEL) -> str:
    tip = "#5C7A2B" if col == GREEN_B else "#6B4A22"
    inner = path("M-36 -14 Q-2 16 34 -16 L42 -10 Q8 42 -40 -4Z", col) + stroke("M-32 -4 Q2 24 36 -9", "#5F8A2E" if col == GREEN_B else YEL_D, 2.6) + stroke("M37 -14 l6 -8 M-38 -9 l-2 -1", tip, 5)
    return group(x, y, s, inner, rot=rot, shadow=False)


def peeled(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    """A half-peeled banana held at (x, y), pointing up."""
    out = path("M-10 -8 Q-12 -56 2 -64 Q14 -54 11 -8Z", CREAM) + path("M-12 24 L-13 -14 L12 -14 L11 24Z", YEL)
    return group(x, y, s, out + path("M-11 -16 Q-34 -18 -32 14 Q-20 2 -10 4Z M11 -16 Q34 -18 32 14 Q20 2 10 4Z", YEL_D), rot=rot, shadow=False)


def skin(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    """An empty banana skin, flopped open."""
    out = path("M-7 -26 H7 L12 -8 Q46 -8 50 26 Q34 14 18 14 Q18 34 2 46 Q-8 30 -14 14 Q-34 14 -50 28 Q-46 -6 -12 -8Z", YEL)
    return group(x, y, s, out + stroke("M0 -8 V30 M10 -2 Q30 0 40 14 M-10 -2 Q-30 0 -40 14", YEL_D, 3) + stroke("M0 -26 v-6", "#6B4A22", 9), rot=rot)


def bunch(x: float, y: float, s: float = 1, rows: int = 4, bare: bool = False) -> str:
    """Bananas hanging on their stalk, with the purple flower at the end. bare: all eaten."""
    end = rows * 30 + 26
    out = stroke(f"M0 -26 V{end}", STEM_D, 9)
    if not bare:
        out += "".join(banana(sg * 25, 6 + i * 30, .86, sg * -38) for i in range(rows) for sg in (-1, 1)) + "".join(banana(0, 14 + i * 30, .7, -82) for i in range(rows))
    out += path(f"M0 {end - 8} Q-24 {end + 18} 0 {end + 50} Q24 {end + 18} 0 {end - 8}Z", "#8E3565") + stroke(f"M0 {end} Q-8 {end + 20} 0 {end + 42}", "#C4608F", 3)
    return group(x, y, s, out)


def stem(h: float, w: float = 24) -> str:
    out = path(f"M{-w * 1.25:g} 0 Q{-w:g} {-h / 2:g} {-w * .8:g} {-h:g} H{w * .8:g} Q{w:g} {-h / 2:g} {w * 1.25:g} 0Z", STEM)
    return out + stroke(f"M{-w * .3:g} 0 Q{w * .3:g} {-h / 2:g} {-w * .2:g} {-h + 6:g} M{w * .7:g} 0 Q{w * .7:g} {-h * .3:g} {w * .3:g} {-h * .55:g}", STEM_D, 4)


def plant(x: float, y: float, h: float, ln: float, s: float = 1, rots: tuple = FAN, w: float = 24) -> str:
    """A banana plant: h = height of the trunk, ln = length of the leaves."""
    return group(x, y, s, stem(h, w) + f'<g transform="translate(0 {-h + 6:g})">{crown(ln, rots)}</g>')


def roots(s: float = 1) -> str:
    """The muddy end: a round bulb with wiggly roots, hanging below (0, 0)."""
    d = "M-26 14 q-24 8 -30 34 M-14 24 q-16 18 -8 44 M0 26 q8 22 -2 50 M14 24 q18 16 10 44 M26 14 q24 8 32 32"
    return f'<g transform="scale({s})">{stroke(d, "#EBD3A2", 6)}{path("M-32 0 Q-36 28 0 32 Q36 28 32 0Z", MUD_L)}</g>'


def rooty(x: float, y: float, s: float = 1, curl: bool = False, rot: float = 0, shadow: bool = True) -> str:
    """Turtle's half: a short stem over its roots; y=0 is where the mud goes. curl: one new leaf."""
    out = roots() + stem(74, 25) + ell(0, -74, 20, 6, "#E8EDB4")
    return group(x, y, s, out + (leaf(78, 14, y=-70) if curl else ""), rot=rot, shadow=shadow)


def leafy(x: float, y: float, s: float = 1, dry: bool = False, rot: float = 0) -> str:
    """Monkey's half: the cut top with its leaves. dry: brown and drooping."""
    rots = (-150, 150, -122, 124, -96, 100) if dry else (-80, 80, -48, 48, -16, 18)
    return group(x, y, s, stem(56, 17) + f'<g transform="translate(0 -52)">{crown(150, rots, dry)}</g>', rot=rot)


def shoot(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    return group(x, y, s, roots(.62) + stem(46, 13) + leaf(84, -24, y=-40) + leaf(92, 20, y=-40), rot=rot)


# ---------------------------------------------------------------- scenery and props
def hibiscus(x: float, y: float, s: float = 1) -> str:
    petals = "".join(f'<g transform="rotate({a})">{ell(0, -17, 13, 17, PINK)}</g>' for a in range(0, 360, 72))
    return group(x, y, s, leaf(56, -100) + leaf(56, 110) + petals + ell(0, 0, 7, 7, "#A81F56") + stroke("M0 0 Q12 -10 16 -24", "#FFD75E", 5))


def palm(x: float, y: float, s: float = 1, flip: bool = False) -> str:
    out = stroke("M0 0 Q12 -100 40 -180", BARK, 15)
    for a in (-115, -75, -35, 10, 50, 90, 122):
        out += f'<g transform="translate(40 -182) rotate({a})">{path("M0 4 Q-26 -50 4 -104 Q16 -50 0 4Z", LEAF_D if a % 2 else LEAF)}</g>'
    return group(x, y, s, out + ell(32, -170, 10, 11, BARK_D) + ell(50, -168, 10, 11, BARK_D), flip)


def hut(x: float, y: float, s: float = 1, lit: bool = False) -> str:
    """A small nipa hut: woven walls on bamboo stilts, under a thatched roof."""
    out = stroke("M-50 0 V-50 M0 0 V-50 M50 0 V-50 M62 0 L40 -48", "#A98445", 8) + path("M-60 -46 H60 V-112 H-60Z", "#E3BE79")
    out += stroke("M-58 -62 H58 M-58 -80 H58 M-58 -98 H58", "#C0954C", 3) + path("M-20 -60 H20 V-98 H-20Z", "#FFDF7A" if lit else "#5B3D26")
    return group(x, y, s, out + path("M-86 -100 L-34 -176 H34 L86 -100Z", "#A9793F") + stroke("M-58 -108 L-22 -168 M-20 -108 L-6 -168 M20 -108 L6 -168 M58 -108 L22 -168", "#7F5627", 4))


def hills(y: float, far: str = "#9CCFB0", mid: str = "#6DB58A") -> str:
    return torn(f"M-20 {y - 20} Q130 {y - 110} 300 {y - 30} Q520 {y - 130} 820 {y - 40} V640 H-20Z", far) + torn(f"M-20 {y + 14} Q240 {y - 34} 460 {y + 10} Q660 {y + 30} 820 {y - 10} V640 H-20Z", mid)


def ripples(pts: list, op: float = .7) -> str:
    return stroke(" ".join(f"M{a} {b} q14 -8 28 0 t28 0" for a, b in pts), "#fff", 4, op)


def river(y: float, col: str = WATER, deep: str = WATER_D) -> str:
    return torn(f"M-20 {y} Q200 {y - 12} 400 {y + 4} T820 {y - 4} V640 H-20Z", col) + torn(f"M-20 {y + 56} Q240 {y + 70} 460 {y + 54} T820 {y + 60} V640 H-20Z", deep)


def ground(y: float, col: str = "#8CC65A") -> str:
    return torn(f"M-20 {y + 8} Q200 {y - 16} 420 {y + 4} T820 {y - 6} V640 H-20Z", col)


def soil(y: float) -> str:
    """The ground cut open, so we can see under the grass."""
    out = ground(y) + torn(f"M-20 {y + 44} Q200 {y + 30} 420 {y + 42} T820 {y + 36} V640 H-20Z", MUD, "#D9B48C")
    return out + "".join(ell(a, b, 12, 8, MUD_L) for a, b in ((50, 570), (150, 520), (640, 575), (750, 520), (380, 582)))


def tree(foliage: str = "#3E9160") -> str:
    """The big tree Monkey climbs: a fork at (330, 330) and a seat along the right-hand branch at y=340."""
    out = "".join(ell(a, b, r, r * .8, foliage) for a, b, r in ((60, 40, 120), (250, 6, 130), (470, -6, 130), (690, 30, 130), (20, 170, 80), (780, 170, 80)))
    return out + stroke("M330 620 Q318 480 330 370 M330 380 Q250 330 110 250 M330 390 Q420 352 730 356", BARK, 50) + stroke("M322 600 Q314 500 322 410 M346 590 q-6 -60 0 -110 M470 356 q70 -8 130 0", BARK_D, 4)


def scoop(x: float, y: float, rot: float = 0, s: float = 1) -> str:
    """Half a coconut shell for carrying water, centred on its rim."""
    return group(x, y, s, path("M-32 0 Q-32 36 0 36 Q32 36 32 0Z", BARK_D) + ell(0, 0, 32, 8, "#8FD8E2"), rot=rot, shadow=False)


def drops(pts: list, col: str = "#8FDDEB", s: float = 1) -> str:
    return "".join(path(f"M{a} {b - 13 * s:g} Q{a + 11 * s:g} {b + 3 * s:g} {a} {b + 8 * s:g} Q{a - 11 * s:g} {b + 3 * s:g} {a} {b - 13 * s:g}Z", col) for a, b in pts)


def mango(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    return group(x, y, s, path("M-24 -30 Q0 -44 20 -26 Q34 -8 30 14 Q26 40 4 42 Q-10 40 -18 26 Q-38 -6 -24 -30Z", MANGO) + path("M20 -26 Q34 -8 30 14 Q26 40 4 42 Q22 14 20 -26Z", "#E8604A", flat=True) + ell(-14, -14, 7, 10, "#FFD06B", .8) + stroke("M-6 -36 l2 -10", BARK_D, 5), rot=rot, shadow=False)


def moon(x: float, y: float, r: float = 44) -> str:
    return ell(x, y, r + 18, r + 18, "#FFF3C4", .25) + ell(x, y, r, r, "#FFF3C4")


def stars(pts: list) -> str:
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in pts)


def word(x: float, y: float, text: str, size: int = 50, col: str = "#8E2F55", rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF9E6" stroke-width="8" paint-order="stroke">{text}</text>')


def heap(x: float, y: float, s: float = 1) -> str:
    pts = ((-110, -14, -8), (-50, -10, 10), (20, -14, -6), (90, -12, 8), (-80, -44, 14), (-14, -48, -10), (56, -46, 6), (14, -78, 4), (-44, -74, -14))
    return group(x, y, s, "".join(skin(a, b, .95, r) for a, b, r in pts))


# ---------------------------------------------------------------- pages
svg(1, "The Turtle and the Monkey",
    "Monkey sits at the top of a tall banana plant with a peeled banana in his hand. Below him on the grass, Turtle looks up and holds out both arms.", PEARL,
    [sun(110, 100, 44), hills(420), hut(120, 420, .8), palm(706, 430, 1.0), ground(480), plant(450, 580, 320, 270, w=32), bunch(560, 306, 1.05, 4),
     monkey(450, 268, 1.12, "happy", ((-66, -120), (44, -44)), "dangle", front=peeled(-66, -128, 1), look=-3, down=3, tail="M-24 -14 C-80 0 -100 60 -70 100"),
     turtle(210, 582, 1.2, "talk", ((-66, -150), (70, -150)), look=4, down=-3, lean=8), hibiscus(700, 560, 1.1), hibiscus(56, 574, .8)])

svg(2, "Two hungry friends",
    "Beside a wide blue river, Monkey sits on the grass holding his tummy and looks sad. Turtle stands next to him and looks at him kindly. Across the water is a little hut on stilts.", PEARL,
    [sun(640, 96, 40), cloud(300, 90, .9), hills(300), hut(200, 316, .85), palm(330, 316, .8), palm(74, 318, .8, True), river(340), ripples([(80, 390), (560, 376), (360, 420)]), ground(470),
     monkey(530, 566, 1.35, "sad", ((-16, -60), (18, -56)), "sit", look=-4), turtle(260, 570, 1.25, "smile", ((-56, -60), (74, -84)), look=5), hibiscus(730, 556, 1.0)])

svg(3, "Three fat mangoes",
    "Monkey, very big and very pleased, hugs three orange mangoes in his arms. Little Turtle stands beside him, holds out a hand and looks up.", DAY,
    [torn("M-20 210 Q200 120 420 190 T820 150 V640 H-20Z", "#8FD0A0"), "".join(leaf(330, r, x=a, y=640) for a, r in ((20, -10), (170, 12), (640, -14), (800, 6))), ground(500, "#A5CF62"),
     monkey(500, 580, 2.15, "happy", ((-34, -62), (36, -62)), "sit", front=mango(-26, -84, .85, -10) + mango(28, -84, .85, 12) + mango(0, -92, .85), tail="M26 -10 C90 0 120 -40 100 -110"),
     turtle(168, 580, 1.15, "oh", ((-54, -56), (80, -108)), look=5, down=-4, lean=8)])

svg(4, "Something in the river",
    "A long banana plant floats in the river, with green leaves at one end and roots at the other. Turtle swims behind it and pushes the roots, while Monkey stands on the bank and pulls a leaf.", STORM,
    [cloud(160, 80, 1.2, "#D5DDE2"), cloud(420, 60, 1.0, "#C3CED6"), hills(230, "#8DB8A6", "#5E9F80"), palm(90, 250, .7), river(270), ripples([(60, 330), (300, 310), (180, 540), (420, 560)]),
     f'<g transform="translate(280 446) rotate(84)">{roots(1.2)}{stem(200, 30)}<g transform="translate(0 -194)">{crown(180, (-62, 60, -34, 32, 0))}</g></g>',
     torn("M560 640 Q570 500 660 440 Q740 410 820 414 V640Z", "#8CC65A"), monkey(684, 560, 1.3, "talk", ((-96, -98), (-62, -76)), look=-5, tail="M26 -26 C70 -10 84 -60 70 -118", rot=6),
     swimmer(84, 478, .74), stroke("M10 494 q30 -14 60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0", "#fff", 6, .85)])

svg(5, "Snap!",
    "The banana plant has snapped in two. Monkey lifts up the leafy green top and grins. Turtle holds the short bottom end with its muddy roots and smiles.", DAY,
    [cloud(120, 80, .8), hills(360), river(400), ground(460), burst(392, 290, 40, "#FFF3B8", 8), word(392, 150, "SNAP!", 72, rot=-6),
     turtle(210, 576, 1.4, "smile", ((-34, -76), (36, -76)), front=rooty(0, -62, .8), look=4),
     leafy(600, 316, 1.05), monkey(600, 576, 1.35, "happy", ((-26, -226), (26, -226)), look=-4)])

svg(6, "The highest banana plant in the world",
    "High in a big tree, Monkey sits on a branch and holds the leafy top, which he has stuck where the branches meet. Far below, Turtle stands beside his rooty end and looks up.", DAY,
    [hills(500), ground(556), tree(), leafy(330, 372, .98), monkey(520, 340, 1.12, "happy", ((-116, -26), (50, -110)), "dangle", look=-3, tail="M26 -10 C84 10 100 60 84 120"),
     turtle(130, 590, .74, "oh", look=5, down=-5, lean=10), rooty(218, 556, .5)])

svg(7, "Dig, dig, dig",
    "The ground is cut open so we can see inside. Turtle stands in a hole and digs, and mud flies up. A pink worm pokes out of the soil, and the stem with its roots waits on the grass.", PEARL,
    [hills(230), palm(70, 250, .85), soil(330), path("M196 366 Q210 552 330 562 H450 Q566 552 580 362 Q400 392 196 366Z", MUD_D),
     turtle(390, 552, 1.35, "happy", ((-78, -30), (80, -34)), front=ell(-80, -24, 26, 14, MUD_L) + ell(82, -28, 26, 14, MUD_L)),
     "".join(ell(a, b, r, r * .8, MUD_L) for a, b, r in ((230, 250, 14), (190, 200, 9), (270, 180, 10), (540, 220, 13), (590, 170, 10), (520, 160, 7))),
     rooty(684, 312, 1.0, rot=-74), stroke("M110 470 Q140 440 168 462 T206 440", "#F2929B", 17) + ell(204, 434, 3, 3, INK) + ell(212, 438, 3, 3, INK)])

svg(8, "Pour, pour, pour",
    "Monkey sits on a branch and tips water from a coconut shell over his leafy top. It drips onto Turtle's head. Turtle waters his own stem, and under the ground its roots are in the wet mud.", DAY,
    [hills(330), soil(430), stroke("M-20 214 Q200 236 520 222", BARK, 46), stroke("M20 212 q80 12 160 10 M300 226 q60 0 120 -4", BARK_D, 4), leafy(392, 224, .72), monkey(178, 212, .86, "smile", ((62, -100), (92, -84)), "dangle", front=scoop(84, -112, 34, .9), look=4, tail="M-24 -10 C-80 10 -90 60 -70 110"),
     drops([(296, 128), (316, 152), (334, 178), (352, 250), (342, 266)]), ell(620, 506, 110, 62, "#4E3A3A", .75), rooty(620, 452, 1.2, shadow=False),
     turtle(344, 452, .92, "oh", ((96, -110), (128, -92)), front=scoop(120, -122, 34), look=2, down=-5), drops([(490, 358), (516, 376), (546, 392)]), drops([(560, 524), (684, 522), (620, 550), (586, 552), (654, 550)], s=.8)])

svg(9, "One tiny green leaf",
    "In the pink morning, Monkey sadly holds his leafy top, which has turned brown and floppy. Turtle points to his short stem in the ground, where one new green leaf is growing.", DAWN,
    [sun(440, 200, 60), hills(370, "#F3C6A5", "#A9C78A"), ground(450, "#93C765"), monkey(300, 574, 1.3, "sad", ((-100, -92), (-74, -76)), look=-4, down=2), leafy(174, 494, .95, True, -6), ell(174, 452, 14, 12, FACE), ell(196, 474, 14, 12, FACE),
     path("M590 574 Q670 530 770 574 Q680 600 590 574Z", MUD), rooty(682, 566, 1.35, True).replace(roots(), ""), turtle(510, 580, 1.15, "happy", ((-54, -60), (92, -106)), look=4)])

svg(10, "Pit, pat, pit, pat",
    "It is a dark blue rainy night. Turtle stands with his eyes shut under a big leaf he holds like an umbrella. Beside him the banana plant is now taller than he is.", NIGHT,
    [cloud(180, 90, 1.3, "#4B638E"), cloud(500, 60, 1.4, "#3F577F"), hills(420, "#2C5570", "#23495A"), hut(110, 430, .7, True), ground(480, "#2F6B5A"),
     stroke(" ".join(f"M{(i * 97) % 800} {(i * 61) % 440 + 30} l-6 24" for i in range(44)), "#A9D3EA", 3.4, .7), plant(560, 566, 190, 210, w=26),
     group(0, 0, 1, leaf(300, 78, x=170, y=356)), turtle(300, 576, 1.25, "asleep", ((-56, -60), (54, -150)), lean=-4), stroke("M367 390 L352 322", VEIN, 7)])

svg(11, "Bump!",
    "Turtle has slid down the banana plant and landed on his back. Yellow bananas hang high above him. Monkey points up at them and smiles.", DAY,
    [sun(90, 90, 42), hills(400), river(424), ground(480), plant(400, 570, 360, 240, w=30), bunch(500, 250, .95, 4), stroke("M336 340 v80 M316 370 v60 M354 320 v60", "#fff", 5, .8),
     turtle(262, 566, 1.15, "oh", ((-66, -130), (66, -130)), rot=-52), stroke("M314 556 l24 -10 M318 582 h26", "#fff", 6), word(130, 356, "Bump!", 50, rot=-8),
     monkey(660, 576, 1.3, "talk", ((-78, -190), (42, -60)), look=-5)])

svg(12, "One for me",
    "Close up among the big green leaves, Monkey sits with his cheeks full, holding a peeled banana in each hand. A bunch of yellow bananas hangs next to him.", GOLD,
    [cloud(90, 90, .8, "#FFF4D8"), f'<g transform="translate(330 480)">{crown(430, (-100, 98, -70, 68, -42, 40, -12, 14))}</g>', path("M262 640 L280 470 H384 L402 640Z", STEM), stroke("M320 640 Q340 560 324 484", STEM_D, 5), bunch(610, 250, 1.6, 4),
     monkey(332, 490, 1.95, "happy", ((-70, -104), (72, -104)), "dangle", front=peeled(-70, -114, .95, -8) + peeled(72, -114, .95, 8), tail="M-24 -10 C-90 -10 -110 -60 -90 -120", full=True)])

svg(13, "Flop!",
    "Turtle stands under the plant with a yellow banana skin on his head. Three more skins and one green banana are falling. Monkey sits at the top, eating.", GOLD,
    [hills(440, "#E9CF86", "#A8C46C"), ground(500, "#93C152"), plant(620, 590, 430, 220, w=30), monkey(620, 172, .72, "happy", ((-20, -112), (50, -100)), "dangle", front=peeled(50, -108, .9), look=-3, down=4, full=True), bunch(706, 206, .6, 2),
     turtle(270, 580, 1.75, "grump", ((-74, -50), (74, -50)), front=skin(0, -210, 1.0), look=3, down=-4), skin(470, 180, .95, 20), skin(130, 150, .95, -24), skin(476, 390, .95, -14), banana(330, 130, 1.1, 40, GREEN_B), word(114, 290, "Flop!", 50, rot=-12)])

svg(14, "Crocodile!",
    "Monkey tumbles down from the banana plant with his arms up and his mouth open, over a big heap of yellow banana skins. At the side, Turtle shouts with his hands by his mouth.", GOLD,
    [hills(430, "#E9CF86", "#A8C46C"), ground(490, "#93C152"), plant(610, 580, 400, 230, w=30), bunch(706, 220, .8, 3, True), heap(452, 560, 1.12), stroke("M500 120 q-20 40 -30 60 M450 90 q-14 40 -20 60 M540 170 q-14 30 -24 44", "#fff", 6, .85),
     monkey(462, 420, 1.1, "oh", ((-78, -190), (78, -186)), "dangle", tail="M24 -14 C70 -30 96 -80 130 -70", rot=-20), turtle(150, 582, 1.25, "talk", ((-42, -134), (44, -134)), look=5), word(200, 210, "Crocodile!", 56, rot=-7)])

svg(15, "Hee hee, said the coconut shell",
    "Monkey sits on a big brown coconut shell with one hand on his chin, looking puzzled. Two bright eyes peep out of a hole in the shell.", PEARL,
    [hills(330), river(360), ripples([(90, 400), (600, 396)]), ground(440), palm(120, 520, 1.7), hibiscus(690, 540, 1.2),
     group(440, 586, 1.35, path("M-124 0 Q-124 -138 0 -142 Q124 -138 124 0Z", BARK) + stroke("M-100 -40 Q-90 -96 -56 -116 M-88 -14 q2 -20 8 -34 M100 -40 Q90 -96 60 -114 M88 -14 q-2 -20 -8 -34 M-40 -124 q20 -8 40 -8", BARK_D, 5) + ell(0, -48, 50, 30, "#2E1B12") + eyes("smile", 17, -48, 0, -4)),
     monkey(440, 408, 1.35, "oh", ((-10, -122), (44, -34)), "dangle", look=5, down=3, tail="M-24 -10 C-100 0 -120 -50 -100 -110"),
     word(664, 330, "Hee hee!", 48, rot=8)])

svg(16, "Anything but the water!",
    "At sunset Monkey stands at the edge of the river and holds Turtle high above his head. Turtle waves his arms, and his mouth is wide open.", DUSK,
    [ell(150, 300, 66, 66, "#FFE3A0"), hills(340, "#A56C94", "#7A5A86"), river(370, "#D98A93", "#8A6CA0"), ripples([(60, 430), (200, 470), (90, 540)]), torn("M330 640 Q350 500 460 460 Q640 430 820 440 V640Z", "#6D9A5C"),
     turtle(520, 300, 1.12, "oh", ((-92, -120), (92, -120)), look=-3, down=2), monkey(520, 580, 1.4, "grump", ((-36, -204), (36, -204)), look=-4, tail="M26 -26 C90 -10 104 -70 94 -120")])

svg(17, "The water is my home",
    "With a big splash all around him, Turtle floats on his back in the river and laughs. Monkey stands on the bank with his mouth open.", DUSK,
    [hills(230, "#A56C94", "#7A5A86"), river(260, "#6FB3C4", "#3B8AA6"), torn("M-20 640 V360 Q120 340 190 420 Q230 520 240 640Z", "#6D9A5C"), monkey(112, 560, 1.12, "oh", ((-46, -148), (46, -148)), look=5, tail="M-20 -26 C-60 -10 -74 -60 -64 -110"),
     path("M330 480 Q320 330 270 270 Q370 300 400 400 Q410 280 390 200 Q470 270 480 380 Q520 270 590 210 Q570 300 590 390 Q640 300 730 270 Q680 340 690 480Z", "#BFEAF0", True),
     turtle(632, 470, 1.35, "happy", ((-88, -76), (88, -96)), rot=-80), torn("M236 510 Q360 484 480 508 T820 500 V640 H236Z", "#2F7C9A"), drops([(300, 220), (470, 180), (650, 170), (740, 220), (540, 160)], "#DDF6F8", 1.4), ripples([(300, 556), (560, 560), (680, 580)]), word(500, 110, "SPLASH!", 78, "#2A5E86", -4)])

svg(18, "What has it got?",
    "In the purple evening Monkey sits on the grass with both hands on his round tummy and looks down. Turtle stands beside him and holds out a small green shoot with roots.", DUSK,
    [stars([(80, 60), (240, 110), (420, 50), (700, 80), (600, 140)]), hills(360, "#8A6494", "#5F6C86"), hut(660, 370, .8, True), river(390, "#8A7FAF", "#5D6B9A"), ground(460, "#5B8F62"),
     monkey(250, 572, 1.45, "sad", ((-22, -54), (24, -50)), "sit", look=5, down=3, front=ell(0, -62, 34, 36, FUR_L), tail="M-26 -10 C-100 0 -110 -60 -90 -110"),
     turtle(570, 574, 1.35, "smile", ((-92, -84), (-60, -66)), front=shoot(-84, -76, .85), look=-5)])

svg(19, "Nice and squishy",
    "The ground is cut open. Monkey sits by the hole with muddy hands and mud on his nose, next to a little green shoot with its roots in the soil. Turtle waters it from a coconut shell.", DAY,
    [cloud(620, 80, .9), hills(260), palm(80, 290, .9), soil(440), ell(416, 516, 120, 60, MUD_D, .8), shoot(416, 464, 1.5).replace(' filter="url(#p)"', "", 1),
     monkey(236, 474, 1.25, "happy", ((68, -44), (104, -22)), "sit", front=ell(70, -36, 19, 13, MUD_D) + ell(106, -14, 19, 13, MUD_D) + ell(0, -158, 9, 6, MUD), look=4, tail="M-26 -10 C-90 0 -100 -60 -84 -120"),
     turtle(650, 472, 1.25, "happy", ((-104, -120), (-78, -102)), front=scoop(-98, -128, -34), look=-4), drops([(500, 338), (486, 366), (474, 398), (376, 548), (456, 546), (416, 574)])])

svg(20, "One for you, and one for me",
    "Now there are two banana plants with yellow bananas. Monkey sits at the top of one and has dropped a banana to Turtle, who holds a leaf over his head. Two bananas lie on the grass on each side of him.", PEARL,
    [sun(400, 90, 42), hills(420), ground(490), plant(120, 560, 260, 200, w=26), bunch(196, 330, .72, 3), plant(640, 580, 340, 230, w=30), bunch(736, 262, .8, 3),
     monkey(640, 252, .95, "happy", ((-90, -70), (40, -40)), "dangle", look=-4, down=3, tail="M24 -10 C80 10 90 60 70 100"), banana(512, 268, 1.1, -30),
     group(0, 0, 1, leaf(230, 84, x=230, y=346)), turtle(360, 566, 1.2, "happy", ((-60, -166), (80, -130)), look=4, down=-4), stroke("M288 368 L300 338", VEIN, 6),
     *[banana(a, 556, .72) for a in (196, 254)], *[banana(a, 556, .72) for a in (480, 538)]])

svg(21, "One for you",
    "Under a big yellow moon, Turtle stands close beside Monkey, who sits by the dark river. Each of them holds half a banana. Banana plants stand on both sides.", NIGHT,
    [stars([(60, 60), (170, 130), (300, 50), (690, 70), (750, 160), (560, 40), (240, 210)]), moon(430, 150, 66), hills(330, "#2F5877", "#264B63"), hut(270, 322, .55, True), river(360, "#3B6C94", "#2B5179"),
     ground(480, "#2F6B5A"), plant(70, 570, 250, 200, w=26), plant(760, 580, 230, 180, w=26),
     turtle(330, 574, 1.25, "happy", ((-50, -56), (44, -78)), front=peeled(44, -84, .7, 6), lean=6), monkey(508, 574, 1.25, "asleep", ((-40, -72), (44, -34)), "sit", front=peeled(-40, -80, .7, -6), lean=-10)])
