#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "How the Beetles Got Their Coats".

Usage: python3 beetles_gen.py <output-dir>

The cast is fixed: Beetle = plain chestnut brown until picture 19, then folded green and gold; Rat = big and
grey; Parrot = green with a gold front; the five who watch = toucan, golden monkey, armadillo, capybara, sloth.
"""
import sys
from functools import partial

from paper import CHEEK, INK, LIP, burst, cloud, craft, ell, group, path, rect, stroke, sun, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "beetles")
Pts = tuple[tuple[float, float], tuple[float, float]]
BROWN, BROWN_D, BROWN_L, SKIN = "#8A4E2C", "#643519", "#A9683C", "#C98A55"
JADE, JADE_D, JADE_L, GOLD, GOLD_L = "#0E9A66", "#08705A", "#45C878", "#F5BE2E", "#FFE38A"
GREY, GREY_D, GREY_L, ROSE = "#9397A3", "#6D717E", "#D3D6DC", "#EFA3A8"
LEAF, LEAF_D, LEAF_L, VEIN = "#1FA05C", "#0D7A50", "#6CC04A", "#C6EA8A"
PINK, BLUE, SUNNY, MANGO, WING = "#F0307F", "#2546B8", "#FFC928", "#F79A34", "#DDF4F6"
CLAY, CLAY_D, BARK, BARK_D = "#E98B6A", "#C4664B", "#8B5A3C", "#613A26"
MORN = [(0, "#38BFDD"), (1, "#FFF0B8")]
DAY = [(0, "#2C8FE0"), (1, "#BDEBE4")]
HOT = [(0, "#FF9F45"), (1, "#FFE79A")]
ROSY = [(0, "#F2609A"), (1, "#FFD9A0")]
LATE = [(0, "#F47B5C"), (.6, "#FFC55C"), (1, "#FFF0B0")]
NIGHT = [(0, "#10184F"), (1, "#3A50A8")]


# ---------------------------------------------------------------- faces
def eyes(mood: str, gap: float, y: float, look: float = 0, down: float = 0, r: float = 9.5) -> str:
    """Two eyes and brows. look: pupils left/right; down: pupils up (-) or down (+)."""
    if mood in ("happy", "asleep"):
        k = -9 if mood == "happy" else 8
        return stroke(f"M{-gap - 8} {y} q8 {k} 16 0 M{gap - 8} {y} q8 {k} 16 0", INK, 3.6)
    r = r * 1.2 if mood == "oh" else r
    out = "".join(ell(a, y, r, r, "#fff") + ell(a + look, y + down, r * .58, r * .58, INK) + ell(a + look + 1.8, y + down - 2, 1.8, 1.8, "#fff") for a in (-gap, gap))
    return out


def mouth(mood: str, y: float, w: float = 11) -> str:
    if mood == "oh":
        return ell(0, y + 4, 7, 8.5, LIP)
    if mood == "happy":
        return path(f"M{-w} {y - 3} Q0 {y + 2} {w} {y - 3} Q{w - 2} {y + 13} 0 {y + 13} Q{2 - w} {y + 13} {-w} {y - 3}Z", LIP, flat=True)
    return stroke(f"M{-w} {y} q{w} 9 {2 * w} 0", LIP, 3.4)


# ---------------------------------------------------------------- the beetle
def beetle_head(mood: str, look: float, down: float) -> str:
    out = stroke("M-14 -26 Q-22 -52 -44 -56 M14 -26 Q22 -52 44 -56", BROWN_D, 5) + ell(-45, -57, 7, 7, BROWN_D) + ell(45, -57, 7, 7, BROWN_D)
    out += ell(0, 0, 38, 34, SKIN) + path("M-33 -14 Q-24 -34 0 -34 Q24 -34 33 -14 Q0 -24 -33 -14Z", BROWN_D, flat=True)
    out += ell(-24, 11, 7, 5, CHEEK, .55) + ell(24, 11, 7, 5, CHEEK, .55)
    return out + eyes(mood, 15, -3, look, down) + mouth(mood, 15)


def fan(rim: list, hub: tuple, cols: tuple) -> str:
    """Folded paper: flat triangles from a hub to the rim, each a different tone."""
    return "".join(path(f"M{hub[0]} {hub[1]} L{a[0]} {a[1]} L{b[0]} {b[1]}Z", cols[i % len(cols)], flat=True) for i, (a, b) in enumerate(zip(rim, rim[1:])))


FOLDS = (JADE_D, JADE_L, GOLD, JADE, GOLD_L, JADE_D, JADE_L)


def beetle(x: float, y: float, s: float, new: bool = False, mood: str = "smile", look: float = 2, down: float = 0, flip: bool = False, rot: float = 0) -> str:
    """The beetle creeping to the right (flip: left), about 90 tall."""
    out = stroke("M-40 -22 L-58 -4 M-12 -20 L-20 -3 M16 -20 L22 -3 M40 -22 L56 -4", BROWN_D, 8)
    out += path("M-62 -16 H60 Q40 -6 0 -6 Q-44 -6 -62 -16Z", SKIN) + path("M-68 -16 Q-66 -92 0 -94 Q58 -92 60 -16Z", JADE if new else BROWN)
    if new:
        out += fan([(-66, -17), (-60, -48), (-42, -74), (-14, -92), (14, -92), (36, -78), (30, -17)], (-14, -40), FOLDS)
    else:
        out += path("M-50 -50 Q-36 -80 -6 -84 Q-30 -70 -38 -46Z", BROWN_L, flat=True)
        out += stroke("M4 -92 Q-30 -60 -34 -18", BROWN_D, 3.4)
    out += path("M26 -87 Q62 -80 62 -16 H36 Q44 -54 26 -87Z", JADE_D if new else BROWN_D)
    return group(x, y, s, out + f'<g transform="translate(72 -50)">{beetle_head(mood, look, down)}</g>', flip, rot=rot)


def half(new: bool) -> str:
    """The left half of her coat: one hard wing case."""
    out = path("M0 -122 Q-66 -112 -60 -46 Q-54 -14 -22 -8 Q-34 -62 0 -122Z", JADE if new else BROWN)
    if new:
        return out + fan([(-3, -119), (-34, -106), (-54, -80), (-59, -46), (-46, -18), (-24, -11), (-27, -52)], (-38, -62), FOLDS)
    return out + path("M-24 -102 Q-52 -88 -50 -52 Q-42 -84 -24 -102Z", BROWN_L, flat=True)


def beetle_up(x: float, y: float, s: float, coat: str = "brown", mood: str = "smile", arms: Pts = ((-52, -56), (52, -56)), look: float = 0, down: float = 0,
              fly: bool = False, front: str = "", rot: float = 0) -> str:
    """The beetle upright and facing us, about 210 tall. coat: brown, new or none. fly: coat open, wings out."""
    shell = "" if coat == "none" else half(coat == "new")
    out = ""
    if fly:
        wing = path("M-6 -108 Q-70 -176 -176 -150 Q-206 -120 -160 -96 Q-90 -74 -6 -96Z", WING) + path("M-8 -96 Q-90 -84 -140 -40 Q-140 -12 -100 -18 Q-40 -34 -6 -84Z", "#BFE6F2")
        wing += stroke("M-14 -106 Q-90 -134 -168 -124 M-20 -102 Q-90 -106 -150 -104 M-20 -90 Q-80 -66 -122 -34", "#7DBBD2", 3)
        out += wing + f'<g transform="scale(-1 1)">{wing}</g>'
        shell = f'<g transform="rotate(78 0 -112)">{shell}</g>'
    out += shell + f'<g transform="scale(-1 1)">{shell}</g>'
    out += stroke("M-16 -24 L-24 -6 M16 -24 L24 -6 M-26 -46 L-46 -28 M26 -46 L46 -28", BROWN_D, 9)
    out += ell(0, -66, 34, 52, SKIN) + stroke("M-28 -88 Q0 -78 28 -88 M-32 -64 Q0 -54 32 -64 M-28 -40 Q0 -30 28 -40", BROWN_L, 3)
    out += front + f'<g transform="translate(0 -142)">{beetle_head(mood, look, down)}</g>'
    for sgn, (hx, hy) in zip((-1, 1), arms):
        out += stroke(f"M{sgn * 24} -98 Q{(sgn * 24 + hx) / 2 + sgn * 10:g} {(-98 + hy) / 2 + 8:g} {hx} {hy}", BROWN_D, 10) + ell(hx, hy, 7, 7, BROWN_D)
    return group(x, y, s, out, rot=rot)


# ---------------------------------------------------------------- the rat
def rat_head(mood: str) -> str:
    """In profile, looking right. mood: smug, oh, happy, puffed, sad, smile."""
    droop = 34 if mood == "sad" else 0
    out = f'<g transform="rotate({-droop} -10 -20)">' + ell(12, -40, 20, 23, GREY_D) + ell(-22, -38, 27, 29, GREY) + ell(-21, -36, 17, 19, ROSE) + "</g>"
    out += path("M-42 6 Q-42 -38 2 -38 Q36 -34 86 0 Q92 10 82 16 Q40 36 2 36 Q-40 36 -42 6Z", GREY) + path("M4 30 Q40 28 82 14 Q44 36 4 36Z", GREY_L, flat=True)
    out += ell(86, 4, 10, 9, "#E0607A") + ell(8, 14, 9, 6, CHEEK, .45) + stroke("M58 8 L88 -14 M60 12 L98 20 M56 14 L86 34", GREY_D, 2.2)
    if mood in ("happy", "puffed"):
        out += stroke("M10 -10 q10 -11 20 0" if mood == "happy" else "M10 -12 l18 6 l-18 6", INK, 4.2)
    else:
        r = 14 if mood == "oh" else 11
        out += ell(21, -11, r, r, "#fff") + ell(25, -9, 6, 6, INK) + ell(27, -11, 2, 2, "#fff")
        if mood == "smug":
            out += path("M8 -12 Q14 -26 34 -16 L33 -10Z", GREY_D, flat=True)
        elif mood == "sad":
            out += stroke("M8 -22 L28 -32", GREY_D, 4)
    if mood in ("happy", "oh", "puffed"):
        out += path("M34 19 Q54 18 72 12 Q70 40 52 40 Q38 38 34 19Z", LIP, flat=True) + path("M62 15 L71 12 L69 24 L63 24Z", "#fff", flat=True)
    else:
        out += stroke("M36 26 Q48 14 64 17" if mood == "sad" else "M34 18 Q54 26 72 12", INK, 3.4)
    return out


def rat(x: float, y: float, s: float, mood: str = "smug", hands: Pts = ((52, -78), (30, -92)), coat: tuple = (), flip: bool = False, rot: float = 0, lean: float = 0) -> str:
    """The rat standing up, facing right (flip: left), about 230 tall. hands: far, near. coat: (colour, stripe) or none."""
    (fx, fy), (nx, ny) = hands
    out = stroke("M-30 -30 Q-90 -26 -98 -66 Q-102 -96 -128 -92", ROSE, 10)
    out += stroke(f"M18 -132 Q{(18 + fx) / 2 + 6:g} {(-132 + fy) / 2 + 14:g} {fx} {fy}", GREY_D, 17) + ell(fx, fy, 10, 9, ROSE)
    out += stroke("M-14 -40 L-16 -12 M16 -40 L20 -12", GREY_D, 22) + ell(-6, -6, 24, 9, ROSE) + ell(30, -6, 24, 9, ROSE)
    out += path("M-22 -156 Q-58 -90 -44 -36 Q0 -18 40 -36 Q50 -90 26 -156Z", GREY) + path("M14 -128 Q44 -84 32 -38 Q14 -32 4 -34 Q26 -80 14 -128Z", GREY_L, flat=True)
    if coat:
        out += path("M-24 -154 Q-68 -90 -56 -28 Q-30 -14 0 -20 Q30 -14 54 -30 Q58 -96 28 -154 L4 -134Z", coat[0])
        out += stroke("M-34 -128 L-14 -118 M-46 -98 L-20 -90 M-52 -66 L-22 -60 M-52 -40 L-26 -36 M34 -128 L20 -118 M44 -98 L24 -90 M50 -66 L26 -60 M50 -40 L28 -36", coat[1], 9)
    near = coat[0] if coat else GREY
    out += f'<g transform="translate(6 -182) rotate({lean})">{rat_head(mood)}</g>'
    out += stroke(f"M-6 -130 Q{(-6 + nx) / 2 - 12:g} {(-130 + ny) / 2 + 18:g} {nx} {ny}", GREY_D, 21) + stroke(f"M-6 -130 Q{(-6 + nx) / 2 - 12:g} {(-130 + ny) / 2 + 18:g} {nx} {ny}", near, 17)
    return group(x, y, s, out + ell(nx, ny, 11, 10, ROSE), flip, rot=rot)


def rat_run(x: float, y: float, s: float, mood: str = "smug", flip: bool = False, rot: float = 0, creep: bool = False, coat: tuple = ()) -> str:
    """The rat on all fours heading right, at a gallop (or creep: low and slow)."""
    legs = ("M-46 -34 L-54 -10 M46 -34 L54 -10", "M-26 -32 L-22 -8 M26 -32 L30 -8") if creep else ("M-50 -50 L-98 -26 M52 -52 L102 -40", "M-40 -46 L-76 -10 M40 -46 L84 -16")
    out = stroke("M-70 -56 Q-120 -40 -140 -66 Q-156 -84 -182 -72" if creep else "M-70 -70 Q-120 -96 -150 -72 Q-172 -58 -196 -76", ROSE, 9)
    out += stroke(legs[0], GREY_D, 18) + stroke(legs[1], GREY, 18)
    out += path("M-84 -52 Q-80 -106 -10 -104 Q60 -108 82 -70 Q70 -28 0 -28 Q-70 -26 -84 -52Z", GREY) + path("M-56 -36 Q0 -48 62 -44 Q40 -28 0 -28 Q-36 -27 -56 -36Z", GREY_L, flat=True)
    if coat:
        out += path("M-88 -40 Q-88 -114 -10 -112 Q46 -114 66 -88 L50 -42 Q0 -56 -88 -40Z", coat[0]) + stroke("M-62 -92 L-52 -58 M-34 -104 L-26 -62 M-4 -106 L0 -64 M28 -104 L26 -62", coat[1], 10)
    return group(x, y, s, out + f'<g transform="translate(88 -98)">{rat_head(mood)}</g>', flip, rot=rot)


# ---------------------------------------------------------------- birds
def parrot(x: float, y: float, s: float, wing: str = "down", mood: str = "smile", down: float = 0, flip: bool = False, rot: float = 0) -> str:
    """Parrot facing right, about 200 tall, perched with feet at y=0. wing: down, point (ahead) or fly (both up)."""
    out = path("M-34 -40 L-74 62 L-52 58 L-44 72 L-14 -30Z", LEAF_D) + path("M-26 -40 L-52 50 L-38 44 L-8 -30Z", GOLD)
    if wing == "fly":
        out += path("M10 -118 Q30 -190 96 -214 Q92 -186 78 -176 Q82 -160 66 -152 Q68 -138 50 -132 Q40 -112 20 -98Z", LEAF_D)
    out += ell(0, -80, 44, 66, LEAF) + path("M10 -132 Q46 -100 34 -44 Q22 -22 0 -16 Q24 -74 10 -132Z", GOLD)
    if wing != "fly":
        out += stroke("M-6 -14 V-2 M14 -16 V-2 M-14 0 h16 M8 0 h16", BARK_D, 6)
    out += path("M50 -176 Q96 -172 84 -122 Q74 -140 46 -140Z", "#3B3540") + path("M46 -140 Q66 -138 66 -122 Q52 -118 42 -130Z", "#5A5362")
    out += ell(16, -158, 40, 37, LEAF) + path("M-18 -174 Q-4 -200 26 -196 Q48 -190 54 -172 Q18 -186 -18 -174Z", GOLD, flat=True)
    out += ell(26, -156, 17, 17, "#FFF8E4")
    out += stroke("M17 -155 q9 -10 18 0", INK, 4) if mood == "happy" else ell(29, -155 + down, 7, 7, INK) + ell(31, -157 + down, 2.2, 2.2, "#fff")
    if wing == "down":
        out += path("M-14 -118 Q-58 -92 -50 -28 L-34 -36 L-24 -22 L-14 -40 L-2 -36 Q14 -84 -14 -118Z", LEAF_D) + stroke("M-18 -100 Q-38 -76 -36 -48 M-10 -96 Q-20 -76 -18 -52", GOLD, 5)
    elif wing == "point":
        out += path("M-18 -112 Q50 -128 132 -104 L114 -94 L118 -82 L96 -84 L92 -70 L70 -78 Q10 -58 -20 -84Z", LEAF_D) + stroke("M0 -100 Q50 -110 96 -100 M0 -90 Q36 -96 70 -90", GOLD, 5)
    else:
        out += path("M-14 -108 Q-40 -196 -118 -222 Q-120 -192 -102 -182 Q-110 -164 -90 -154 Q-94 -138 -72 -130 Q-60 -104 -26 -80Z", LEAF_L) + stroke("M-26 -112 Q-52 -168 -94 -192 M-30 -100 Q-54 -138 -80 -150", GOLD, 5)
    return group(x, y, s, out, flip, rot=rot)


def tailor(x: float, y: float, s: float, flip: bool = False) -> str:
    """The tailor bird: small and olive, rust-red cap, a measuring tape round her neck, needle in her wing."""
    out = path("M-40 -60 L-92 -112 L-78 -122 L-24 -86Z", "#7F8E3A") + stroke("M-8 -20 V-2 M14 -20 V-2 M-14 0 h16 M8 0 h16", "#D88A4A", 6)
    out += ell(0, -62, 48, 44, "#A9B24C") + ell(14, -50, 32, 30, "#FFF1CF") + ell(24, -122, 36, 33, "#FFF1CF") + path("M-12 -120 Q-10 -158 26 -156 Q56 -152 58 -130 Q22 -142 -12 -120Z", "#CF5A2E")
    out += path("M56 -126 L98 -114 L56 -108Z", "#D88A4A") + ell(34, -124, 6.5, 6.5, INK) + ell(36, -126, 2, 2, "#fff") + ell(24, -106, 7, 5, CHEEK, .5)
    out += stroke("M-6 -98 Q14 -78 44 -92 M40 -92 L48 -36", SUNNY, 10) + stroke("M4 -92 v8 M16 -87 v8 M28 -87 v8 M42 -74 h8 M44 -58 h8", INK, 2)
    out += stroke("M78 -96 L104 -70", "#EDEFF3", 5) + path("M-20 -86 Q30 -90 82 -90 Q74 -70 56 -68 Q20 -46 -12 -56Z", "#7F8E3A")
    return group(x, y, s, out, flip)


def toucan(x: float, y: float, s: float, mood: str = "smile", down: float = 0, flip: bool = False) -> str:
    beak = path("M44 -146 Q104 -164 134 -120 Q130 -108 122 -108 Q86 -124 46 -116Z", "#FF8A1F") + ell(126, -116, 9, 11, "#2B2320")
    if mood != "smile":
        beak += path("M46 -114 Q84 -112 104 -88 Q70 -86 44 -104Z", "#E5661A")
    out = path("M-34 -40 L-70 14 L-44 18 L-14 -20Z", "#1D1B26") + stroke("M-6 -18 V-2 M16 -18 V-2 M-14 0 h16 M8 0 h16", "#4C79C9", 6)
    out += beak + ell(0, -70, 42, 56, "#2A2735") + ell(22, -132, 36, 34, "#2A2735") + path("M12 -122 Q46 -132 50 -106 Q48 -76 24 -72 Q4 -92 12 -122Z", "#FFFBEA")
    out += ell(30, -140, 14, 14, "#36B6EE") + ell(31, -140, 9, 9, "#fff") + ell(33, -140 + down, 5.4, 5.4, INK) + path("M-12 -104 Q-48 -70 -34 -26 Q-2 -48 -12 -104Z", "#45405A")
    return group(x, y, s, out, flip)


# ---------------------------------------------------------------- the others who watch
def sloth(x: float, y: float, s: float, mood: str = "smile", look: float = 0, down: float = 0, arms: Pts = ((-58, -30), (58, -30))) -> str:
    fur, dark, pale = "#B39A78", "#8A7050", "#F3E2C2"
    out = path("M-36 -120 Q-66 -50 -50 -10 Q0 4 50 -10 Q66 -50 36 -120Z", fur) + ell(0, -58, 26, 38, "#C9B392") + ell(-32, -8, 24, 12, dark) + ell(32, -8, 24, 12, dark)
    for sgn, (hx, hy) in zip((-1, 1), arms):
        out += stroke(f"M{sgn * 32} -104 Q{sgn * 74} {(-104 + hy) / 2:g} {hx} {hy}", dark, 20) + stroke(f"M{hx - 7} {hy + 4} v14 M{hx} {hy + 6} v14 M{hx + 7} {hy + 4} v14", "#FFF6DC", 4.4)
    out += ell(0, -138, 50, 42, fur) + ell(0, -134, 40, 32, pale) + path("M-36 -146 Q-12 -152 -6 -136 Q-20 -122 -40 -124Z M36 -146 Q12 -152 6 -136 Q20 -122 40 -124Z", dark, flat=True)
    return group(x, y, s, out + f'<g transform="translate(0 -134)">{eyes(mood, 18, -3, look, down, 7.5)}{ell(0, 8, 8, 6, INK)}{mouth(mood, 18)}</g>')


def capybara(x: float, y: float, s: float, mood: str = "smile", down: float = 0, flip: bool = False) -> str:
    fur, dark = "#C07F45", "#91592C"
    out = stroke("M-54 -30 V-8 M-20 -26 V-8 M30 -26 V-8 M58 -30 V-8", dark, 19) + path("M-86 -40 Q-88 -110 -10 -110 Q74 -110 78 -50 Q60 -18 0 -20 Q-74 -18 -86 -40Z", fur)
    out += ell(40, -154, 13, 13, dark) + path("M28 -120 Q28 -156 62 -156 L112 -146 Q132 -138 128 -104 Q122 -82 96 -84 H56 Q28 -86 28 -120Z", fur) + path("M106 -146 Q132 -140 128 -112 Q114 -112 106 -124Z", dark, flat=True)
    out += ell(74, -132, 9, 9, "#fff") + ell(77, -132 + down, 5.4, 5.4, INK) + ell(70, -110, 9, 6, CHEEK, .5)
    out += ell(108, -96, 7, 8, LIP) if mood == "oh" else path("M88 -104 Q106 -96 122 -104 Q116 -86 102 -88 Q90 -92 88 -104Z", LIP, flat=True) if mood == "happy" else stroke("M90 -100 Q104 -92 120 -100", INK, 3.2)
    return group(x, y, s, out, flip)


def monkey(x: float, y: float, s: float, mood: str = "smile", look: float = 0, down: float = 0, arms: Pts = ((-46, -34), (46, -34))) -> str:
    """A little golden monkey with a great big mane."""
    fur, dark, face = "#F39A22", "#CC6A12", "#8C5A4A"
    out = stroke("M24 -16 Q92 -4 84 -70 Q78 -100 100 -108", dark, 12) + path("M-26 -96 Q-46 -40 -36 -8 Q0 2 36 -8 Q46 -40 26 -96Z", fur) + ell(-26, -6, 19, 9, dark) + ell(26, -6, 19, 9, dark)
    for sgn, (hx, hy) in zip((-1, 1), arms):
        out += stroke(f"M{sgn * 24} -84 Q{sgn * 54} {(-84 + hy) / 2:g} {hx} {hy}", fur, 16) + ell(hx, hy, 10, 9, dark)
    mane = "M0 -186 L18 -172 L42 -174 L44 -152 L62 -136 L50 -118 L52 -96 L28 -94 L14 -78 L0 -86 L-14 -78 L-28 -94 L-52 -96 L-50 -118 L-62 -136 L-44 -152 L-42 -174 L-18 -172Z"
    out += path(mane, fur) + ell(0, -128, 33, 32, face) + ell(0, -114, 20, 15, "#C48E78")
    return group(x, y, s, out + f'<g transform="translate(0 -128)">{eyes(mood, 13, -5, look, down, 8.5)}{stroke("M-3 5 v1 M3 5 v1", INK, 3)}{mouth(mood, 14, 9)}</g>')


def armadillo(x: float, y: float, s: float, mood: str = "smile", down: float = 0, flip: bool = False) -> str:
    shell, dark, skin = "#D3A08C", "#A06A5C", "#F2CDB8"
    out = stroke("M-60 -22 Q-96 -14 -112 -4", dark, 12) + stroke("M-38 -20 V-6 M34 -20 V-6", skin, 18)
    out += path("M56 -88 L52 -124 L72 -94Z", dark) + path("M40 -58 Q44 -96 78 -92 Q104 -80 126 -54 Q124 -42 108 -42 H60 Q40 -42 40 -58Z", skin) + ell(124, -50, 7, 6, INK) + ell(76, -58, 8, 5, CHEEK, .5)
    out += ell(84, -74, 8.5, 8.5, "#fff") + ell(86, -74 + down, 5, 5, INK) + (ell(98, -46, 6, 7, LIP) if mood != "smile" else stroke("M88 -50 Q100 -44 112 -50", INK, 3))
    out += path("M-74 -18 Q-76 -98 -8 -100 Q58 -98 60 -18Z", shell) + stroke("M-34 -92 Q-46 -54 -44 -20 M-14 -98 Q-22 -56 -20 -20 M8 -98 Q8 -56 6 -20 M28 -92 Q36 -56 32 -20", dark, 5)
    return group(x, y, s, out, flip)


# ---------------------------------------------------------------- forest, wall and cliff
def leaf(x: float, y: float, ln: float, rot: float, a: str = LEAF, b: str = LEAF_D) -> str:
    """A big leaf growing up from (x, y), folded along its rib."""
    w = ln * .28
    out = path(f"M0 0 Q{-w * 1.7:g} {-ln * .4:g} 0 {-ln:g}Z", a) + path(f"M0 0 Q{w * 1.7:g} {-ln * .4:g} 0 {-ln:g}Z", b)
    ribs = " ".join(f"M0 {-ln * k:g} L{sg * w * .6:g} {-ln * (k + .13):g}" for k in (.2, .36, .52) for sg in (-1, 1))
    return f'<g transform="translate({x:g} {y:g}) rotate({rot:g})">{out}{stroke(f"M0 0 V{-ln * .94:g} " + ribs, VEIN, 3)}</g>'


def clump(x: float, y: float, s: float, a: str = LEAF, b: str = LEAF_D) -> str:
    return group(x, y, s, "".join(leaf(0, 0, ln, r, a, b) for ln, r in ((120, -70), (120, 70), (160, -36), (160, 38), (185, 0))))


def flower(x: float, y: float, s: float = 1, col: str = PINK) -> str:
    petals = "".join(f'<g transform="rotate({a})">{ell(0, -17, 14, 17, col)}</g>' for a in range(0, 360, 72))
    return group(x, y, s, leaf(0, 0, 60, -100) + leaf(0, 0, 60, 110) + petals + ell(0, 0, 7, 7, "#8E1250") + stroke("M0 0 Q12 -10 16 -24", SUNNY, 5))


def royal(x: float, y: float, h: float, s: float = 1) -> str:
    """The royal palm: a tall pale trunk, a smooth green neck and long folded fronds."""
    out = path(f"M-15 0 Q-22 {-h * .4:g} -11 {-h:g} H11 Q22 {-h * .4:g} 15 0Z", "#D9CDBB") + stroke(" ".join(f"M-12 {-h * k:g} q12 5 24 0" for k in (.12, .26, .4, .54, .68, .82)), "#A8998A", 3)
    out += path(f"M-12 {-h + 4:g} Q-13 {-h - 34:g} -5 {-h - 48:g} H5 Q13 {-h - 34:g} 12 {-h + 4:g}Z", LEAF_L)
    for i, a in enumerate((-122, 122, -88, 88, -54, 54, -20, 20)):
        out += leaf(0, -h - 44, 122, a, LEAF_L if i % 4 > 1 else LEAF, LEAF if i % 4 > 1 else LEAF_D)
    return group(x, y, s, out)


def jungle(y: float, far: str = "#7FCFA0", mid: str = "#35A86B", near: str = "") -> str:
    """Torn forest banks, rising from a horizon near y."""
    out = torn(f"M-20 {y - 40} Q80 {y - 120} 200 {y - 60} Q320 {y - 140} 460 {y - 66} Q620 {y - 150} 820 {y - 56} V640 H-20Z", far)
    out += torn(f"M-20 {y + 10} Q120 {y - 50} 280 {y + 6} Q440 {y - 46} 600 {y + 8} Q720 {y - 30} 820 {y} V640 H-20Z", mid)
    return out + (torn(f"M-20 {y + 92} Q220 {y + 70} 430 {y + 90} T820 {y + 78} V640 H-20Z", near) if near else "")


def wall(top: float, x: float = -20, w: float = 840) -> str:
    """The old clay wall, its flat top at y=top."""
    out = rect(x, top + 8, w, 660 - top, CLAY)
    for i, yy in enumerate(range(int(top) + 54, 620, 48)):
        out += "".join(rect(a, yy, 62, 26, c, 8) for a, c in ((x + 26 + 118 * k + (i % 2) * 56, CLAY_D if (k + i) % 3 else "#F4A98A") for k in range(int(w / 118))) if a + 66 < x + w)
    return out + rect(x - 6, top - 4, w + 12, 24, "#FFD0A6", 8, True)


def word(x: float, y: float, text: str, size: int = 50, col: str = "#C01661", rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF6E2" stroke-width="8" paint-order="stroke">{text}</text>')


def trail(d: str, col: str = "#fff", w: float = 6) -> str:
    """A dotted line showing where somebody has just buzzed."""
    return f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-dasharray="1 16"/>'


def butterfly(x: float, y: float, s: float, col: str, rot: float = 0) -> str:
    return group(x, y, s, path("M0 0 Q-34 -40 -40 -10 Q-38 8 0 4 Q-30 20 -22 32 Q-8 34 0 6Z", col) + path("M0 0 Q34 -40 40 -10 Q38 8 0 4 Q30 20 22 32 Q8 34 0 6Z", col) + stroke("M0 -8 V14", INK, 5), rot=rot)


def mango(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    """Green, with a gold blush."""
    return group(x, y, s, path("M-24 -30 Q0 -44 20 -26 Q34 -8 30 14 Q26 40 4 42 Q-10 40 -18 26 Q-38 -6 -24 -30Z", "#5DB548") + path("M20 -26 Q34 -8 30 14 Q26 40 4 42 Q20 10 20 -26Z", GOLD, flat=True) + stroke("M-4 -36 l2 -10", BARK_D, 5), rot=rot)


def coat_on_line(x: float, y: float, a: str, b: str) -> str:
    """A tiny beetle coat pegged to a line at (x, y)."""
    side = path("M0 0 Q-44 6 -40 52 Q-36 78 -14 84 Q-22 40 0 0Z", a) + stroke("M-20 14 Q-34 34 -30 64", b, 7)
    return group(x, y, 1.1, side + f'<g transform="scale(-1 1)">{side}</g>' + rect(-5, -12, 10, 22, "#E8C48C"), shadow=True)


def sea(y: float) -> str:
    return torn(f"M-20 {y} Q200 {y - 10} 420 {y + 3} T820 {y - 3} V640 H-20Z", "#1F86C9") + torn(f"M-20 {y + 44} Q240 {y + 54} 460 {y + 42} T820 {y + 48} V640 H-20Z", BLUE)


def ground(y: float, col: str = "#8CCB4A") -> str:
    return torn(f"M-20 {y + 8} Q200 {y - 12} 420 {y + 4} T820 {y - 6} V640 H-20Z", col)


def stars(pts: list) -> str:
    return "".join(ell(a, b, 3.4, 3.4, "#FFF3C4") for a, b in pts)


def bubble(x: float, y: float, dots: list) -> str:
    return "".join(ell(a, b, r, r, "#FFFBEF") for a, b, r in [(x - 90, y + 10, 62), (x + 90, y + 8, 64), (x - 40, y - 36, 74), (x + 44, y - 34, 74), (x, y + 34, 84)] + dots)


UP: Pts = ((-58, -150), (58, -150))
TIGER, LEAFY = (SUNNY, "#3A2418"), (LEAF_L, SUNNY)

# ---------------------------------------------------------------- pages
svg(1, "How the Beetles Got Their Coats",
    "Five tiny coats, pink, blue, orange, purple and yellow, hang on a line in a bright forest. On the wall below, a plain brown beetle gazes up at them, between a big grey rat and a green and gold parrot.", MORN,
    [sun(716, 66, 34), jungle(350), royal(60, 430, 230), clump(760, 450, 1.3), stroke("M-10 84 Q400 170 810 84", "#FFF6DC", 6),
     *[coat_on_line(a, b, c, d) for a, b, c, d in ((180, 118, PINK, "#FF8DBA"), (290, 130, BLUE, "#7FA4FF"), (400, 134, MANGO, SUNNY), (510, 130, "#8A3FB0", "#D79AF0"), (620, 118, SUNNY, "#3A2418"))],
     wall(500), rat(136, 502, 1.1, "smug"), beetle_up(400, 502, 1.0, mood="smile", down=-4, arms=((-46, -76), (46, -76))), parrot(668, 502, 1.1, flip=True), flower(40, 560, 1.1), flower(766, 566, 1.1, SUNNY)])

svg(2, "Plain brown",
    "A little plain brown beetle walks along the top of an old wall. All round her are bright things: pink and yellow flowers, blue and orange butterflies, and green palms.", MORN,
    [sun(110, 100, 46), cloud(560, 80, .9), jungle(350), royal(690, 440, 230), royal(590, 420, 130, .7), clump(80, 460, 1.3, LEAF_L, LEAF), clump(420, 470, .9), butterfly(300, 180, 1.1, BLUE, -14), butterfly(440, 140, .9, MANGO, 16), butterfly(180, 270, .8, PINK, 8),
     wall(430), beetle(330, 430, 1.5), flower(80, 500, 1.6), flower(196, 560, 1.2, SUNNY), flower(720, 520, 1.6), flower(600, 566, 1.1, MANGO)])

svg(3, "A hole in the wall",
    "A big grey rat leans out of a dark round-topped hole high in the wall and looks down his long nose. Below him the little brown beetle looks back up.", DAY,
    [jungle(300), clump(720, 480, 1.6), clump(560, 470, 1.0, LEAF_L, LEAF), wall(60, -20, 440), path("M90 330 V210 Q90 110 200 110 Q310 110 310 210 V330Z", "#4A2430"),
     rat(178, 470, 1.3, "smug", hands=((74, -112), (30, -112)), lean=16), rect(-20, 334, 440, 300, CLAY, 3), *[rect(a, b, 74, 30, c, 8) for a, b, c in ((20, 384, CLAY_D), (140, 384, "#F4A98A"), (290, 384, CLAY_D), (80, 440, CLAY_D), (220, 440, CLAY_D))],
     rect(-20, 324, 446, 24, "#FFD0A6", 8, True), wall(490), beetle(560, 490, 1.35, flip=True, down=-4, look=2), flower(746, 550, 1.4), flower(40, 560, 1.2, SUNNY)])

svg(4, "Zoom!",
    "The rat gallops along the wall so fast that he leaves white streaks and puffs of dust. Far behind him the brown beetle has only just passed one small pebble.", HOT,
    [sun(680, 90, 40), jungle(330, "#F2C45A", "#5DB85A"), clump(330, 470, 1.0), wall(450), stroke("M210 300 H400 M170 342 H380 M230 388 H370", "#fff", 9, .9), *[ell(a, b, r, r * .8, "#FFF3DC") for a, b, r in ((310, 434, 22), (270, 440, 16), (350, 438, 17))],
     rat_run(516, 452, 1.36, "smug"), beetle(110, 450, .85, mood="oh"), ell(40, 446, 15, 11, "#8E7C86"), word(330, 220, "ZOOM!", 70, rot=-5), flower(90, 548, 1.3), flower(640, 560, 1.3, BLUE)])

svg(5, "Something she did not say",
    "Close up, the brown beetle smiles with one little hand up to her mouth. In a thought bubble her mama, a brown beetle in a pink flower hat, holds up a hand to teach her.", ROSY,
    [leaf(-10, 620, 420, 14), leaf(130, 660, 380, 34, LEAF_L, LEAF), leaf(820, 640, 420, -20), leaf(700, 680, 330, -44, LEAF_L, LEAF), torn("M-20 530 Q200 510 420 528 T820 516 V640 H-20Z", CLAY),
     bubble(590, 150, [(452, 262, 20), (416, 296, 12)]), beetle_up(590, 246, .98, mood="happy", arms=((-46, -66), (54, -130))), flower(604, 78, .7),
     beetle_up(290, 584, 2.05, look=3, down=-3, arms=((-50, -56), (13, -121)))])

svg(6, "Up in the mango tree",
    "Seen from below, a big green and gold parrot leans from a branch of a tree hung with mangoes and stretches out one wing. Far down on the wall, the rat and the brown beetle look up.", DAY,
    ["".join(ell(a, b, r, r * .72, c) for a, b, r, c in ((90, 30, 150, LEAF_D), (330, 0, 170, LEAF), (600, 10, 170, LEAF_D), (780, 60, 120, LEAF))), stroke("M-20 330 Q160 262 380 300 Q480 312 590 290", BARK, 38), stroke("M60 296 q90 -28 190 -14", BARK_D, 4),
     *[stroke(f"M{a} {b - 60} V{b - 30}", BARK_D, 4) + mango(a, b, .9) for a, b in ((70, 170), (460, 170), (560, 130), (680, 190))], parrot(270, 278, 1.2, "point", "happy"),
     jungle(500, "#6CC79A", "#3AA76A"), wall(540), rat(560, 542, .62, "oh", flip=True, lean=-24), beetle(720, 542, .62, flip=True, down=-4)])

svg(7, "Yellow, with stripes",
    "The rat throws back his head and laughs, holding his tummy. In the bubble above he pictures himself in a yellow coat with tiger stripes. The little brown beetle beside him waits politely.", HOT,
    [jungle(400, "#F7B24C", "#E8743F"), torn("M-20 520 Q200 500 420 518 T820 506 V640 H-20Z", CLAY), clump(760, 540, 1.2), bubble(540, 160, [(364, 214, 18), (330, 236, 11)]), rat(526, 246, .76, "smile", ((50, -120), (-44, -92)), TIGER),
     rat(230, 584, 1.45, "happy", ((36, -72), (18, -84)), rot=-5, lean=-16), beetle_up(580, 584, 1.15, mood="smile", look=-4, down=-3)])

svg(8, "First one to the royal palm",
    "A path winds from the old wall across the green land to a high cliff by the blue sea. At the very top stands one tall royal palm. The parrot flies towards it while the rat stretches up his arms and the beetle looks on.", DAY,
    [sun(90, 80, 40), cloud(260, 90, .8), sea(330), torn("M-20 440 Q200 400 420 430 Q560 450 820 440 V640 H-20Z", LEAF_L), torn("M520 640 L548 470 L566 350 L600 262 Q700 236 820 246 V640Z", CLAY_D), torn("M590 278 Q700 226 820 236 V286 Q700 270 590 290Z", LEAF),
     path("M236 560 Q420 600 470 530 Q500 470 590 500 Q700 520 690 440 Q610 420 650 350 Q700 320 690 262 L712 262 Q728 334 676 364 Q650 410 716 430 Q736 540 600 524 Q520 500 500 540 Q450 630 236 588Z", "#FFE2AE"), royal(700, 258, 120, .82),
     parrot(420, 260, .66, "fly", "happy", rot=14), wall(470, -20, 270), rat(84, 472, .72, "smile", ((26, -262), (-10, -258)), lean=-10), beetle(190, 472, .62, down=-3)])

svg(9, "Everybody came to watch",
    "Five animals wait in a row on the grass: a toucan, a golden monkey, an armadillo, a capybara and a sloth.", MORN,
    [cloud(620, 80, .8), jungle(340), clump(60, 420, 1.3, LEAF_L, LEAF), clump(420, 400, 1.2), clump(760, 420, 1.3), ground(440),
     toucan(64, 540, .9), monkey(276, 500, 1.05, "happy", look=3), armadillo(330, 588, .86), capybara(520, 540, 1.0), sloth(726, 580, .98, "smile", look=-4)])

svg(10, "Um, dois, três!",
    "With both wings high, the parrot starts the race. The rat shoots off across the red earth in a cloud of dust. The brown beetle has not quite got over the white starting line.", DAY,
    [cloud(120, 90, .8), jungle(330), clump(740, 410, 1.1), royal(80, 420, 200, .9), ground(410, "#F0A070"), torn("M-20 520 Q200 506 420 518 T820 510 V640 H-20Z", CLAY_D), stroke("M268 440 L236 600", "#FFF8E8", 14),
     stroke("M296 470 H380 M288 512 H372", "#fff", 8, .9), *[ell(a, b, r, r * .8, "#FFE8D0") for a, b, r in ((372, 566, 24), (328, 572, 17), (412, 574, 17))], parrot(330, 330, 1.05, "fly", "happy"), rat_run(536, 566, 1.32, "smug"), beetle(136, 574, 1.05)])

svg(11, "Bzzzz!",
    "A dotted trail curls up from behind a huge leaf and away into the sky. The monkey, the toucan, the armadillo and the capybara stare up with open mouths. The sloth is looking the other way.", ROSY,
    [cloud(640, 80, .7, "#FFF1E0"), jungle(360, "#F58FA8", "#2FA36B"), ground(450, "#7CC653"), trail("M150 330 Q150 200 250 190 Q330 190 316 250 Q290 300 250 250 Q240 130 440 120 Q640 120 820 20"),
     leaf(110, 620, 330, 6), leaf(60, 630, 260, -34, LEAF_L, LEAF), leaf(160, 630, 220, 46, LEAF_L, LEAF), word(520, 220, "Bzzzz!", 72, rot=-6), monkey(330, 490, 1.0, "oh", 2, -4, UP), toucan(496, 474, .85, "oh", -3), armadillo(370, 590, .86, "oh", -3), capybara(574, 592, .82, "oh", -3), sloth(738, 500, .82, "smile", 6, 2)])

svg(12, "Just a bee",
    "Hot and puffed, the rat strolls up the hill with his eyes shut and his mouth open. Behind him, a tiny dark shape with wings crosses the big yellow sun, leaving a dotted trail.", HOT,
    [ell(600, 170, 128, 128, "#FFF0A8", .7), ell(600, 170, 100, 100, "#FFD23C"), trail("M-10 250 Q150 60 330 130 Q440 190 566 166", "#B8481E"), ell(588, 158, 17, 6, "#7A3A1C") + ell(612, 156, 17, 6, "#7A3A1C") + ell(600, 168, 10, 8, "#4A2412"),
     torn("M-20 480 Q300 420 820 330 V640 H-20Z", "#F0A03C"), torn("M-20 560 Q400 520 820 440 V640 H-20Z", LEAF_L), clump(740, 480, .9), rat(310, 566, 1.6, "puffed", ((60, -66), (-34, -66)), rot=3), stroke("M420 210 l10 -20 M450 224 l18 -16 M472 246 l22 -8", "#3BA7DE", 8), flower(90, 590, 1.0)])

svg(13, "Hurry up! Hurry up!",
    "The rat races up the steep red cliff on all fours with his mouth open. Above him a big pink heart goes thump, thump.", LATE,
    [sun(90, 420, 50), sea(470), torn("M-20 640 L120 560 L330 440 L560 300 L700 160 L820 110 V640Z", CLAY_D), torn("M160 660 L420 520 L640 390 L820 250 V640Z", CLAY), *[rect(a, b, 80, 32, c, 12) for a, b, c in ((520, 520, CLAY_D), (660, 450, "#F4A98A"), (660, 560, CLAY_D), (400, 590, "#F4A98A"))],
     rat_run(440, 432, 1.25, "oh", rot=-33), group(210, 180, 1.5, path("M0 40 Q-52 2 -40 -26 Q-22 -48 0 -20 Q22 -48 40 -26 Q52 2 0 40Z", PINK) + stroke("M-58 -30 q-14 24 0 48 M58 -30 q14 24 0 48", PINK, 6)), flower(716, 330, .9, SUNNY)])

svg(14, "Is it a dream?",
    "At the top of the cliff the rat stops and stares, both paws up by his face. Under the tall royal palm the brown beetle waits calmly beside the parrot, high above the sea.", LATE,
    [sun(230, 110, 42), sea(400), torn("M-20 480 Q200 462 420 480 T820 468 V640 H-20Z", LEAF), royal(580, 500, 300, 1.0), rat(190, 572, 1.35, "oh", ((74, -146), (30, -138)), rot=-6), beetle_up(486, 570, 1.0, look=-4, arms=((-20, -56), (20, -56))), parrot(712, 566, 1.05, "down", "happy", flip=True)])

svg(15, "Wings!",
    "The brown beetle flies up, very big, with her arms out. Her hard brown coat has opened down the middle, and four pale blue wings stretch wide from underneath.", [(0, "#E0206F"), (1, "#FF9A5C")],
    ["".join(path(f"M400 320 L{a} {b} L{c} {d}Z", "#FFC94A", flat=True) for a, b, c, d in ((-20, -20, 130, -20), (330, -20, 470, -20), (670, -20, 820, -20), (820, 190, 820, 330), (820, 500, 820, 640), (560, 640, 420, 640), (240, 640, 90, 640), (-20, 480, -20, 350), (-20, 220, -20, 110))),
     beetle_up(400, 530, 1.95, mood="happy", arms=((-62, -52), (62, -52)), fly=True)])

svg(16, "A very small voice",
    "The rat stands with his ears drooping and his mouth turned down. The brown beetle puts her hand on his paw, and the parrot watches kindly from a rock.", ROSY,
    [sea(400), torn("M-20 470 Q200 452 420 470 T820 458 V640 H-20Z", "#3FA866"), clump(40, 520, 1.0), path("M580 640 Q584 480 660 470 Q770 464 796 640Z", "#9C7F9A"), parrot(690, 478, 1.0, "down", "smile", 3, flip=True),
     rat(250, 584, 1.5, "sad", ((40, -64), (74, -74)), lean=12), beetle_up(468, 584, 1.15, look=-4, down=-3, arms=((-92, -96), (46, -60)))])

svg(17, "Green and gold",
    "The brown beetle stands on the cliff among green mangoes with gold cheeks. In front of her a golden sun shines over green hills and palm trees.", [(0, "#FFB93A"), (1, "#FFF3B8")],
    [ell(560, 210, 150, 150, "#FFF0A8", .8), ell(560, 210, 108, 108, "#FFD23C"), jungle(400, "#B9CF52", "#4DAE55"), royal(420, 440, 90, .6), royal(700, 430, 130, .7), royal(780, 460, 90, .6), torn("M-20 500 Q200 480 420 512 Q600 540 820 540 V640 H-20Z", LEAF),
     leaf(60, 0, 250, 150), leaf(-10, 60, 260, 110, LEAF_L, LEAF), beetle(200, 556, 1.7, look=4, down=-3), mango(410, 556, 1.1, 60), mango(480, 580, 1.2, -20), mango(566, 566, 1.0, 80), mango(60, 584, .9, 30)])

svg(18, "Snip, snip!",
    "In her workshop, with bright threads on the shelf, the olive-green tailor bird sews a tiny green and gold coat. The beetle waits beside her, wrapped in a big leaf.", [(0, "#8E2F62"), (1, "#D65A6E")],
    [torn("M-20 500 Q200 488 420 500 T820 494 V640 H-20Z", "#F2B56A"), rect(60, 150, 680, 20, BARK, 4, True), *[group(a, 150, 1, rect(-20, -58, 40, 50, c, 4) + rect(-27, -66, 54, 11, "#F6DDB0") + rect(-27, -10, 54, 11, "#F6DDB0")) for a, c in ((120, PINK), (210, SUNNY), (300, BLUE), (390, JADE), (480, MANGO), (570, "#8A3FB0"), (660, "#36B6EE"))],
     path("M330 580 L346 470 H466 L482 580Z", BARK), rect(310, 456, 190, 22, "#C98A55", 6, True), group(410, 474, 1.35, half(True) + f'<g transform="scale(-1 1)">{half(True)}</g>'), tailor(200, 580, 1.55),
     stroke("M361 474 Q384 430 372 386", GOLD, 4),
     beetle_up(640, 580, 1.4, "none", "smile", ((-22, -84), (22, -84)), -4, 2, front=path("M-46 -108 Q0 -84 46 -108 Q60 -50 0 -10 Q-60 -50 -46 -108Z", LEAF_L) + stroke("M0 -94 V-16 M0 -72 L-28 -86 M0 -72 L28 -86 M0 -48 L-30 -64 M0 -48 L30 -64", VEIN, 3.4))])

svg(19, "Ta-da!",
    "The beetle flies high in her shining new coat, folded in green and gold, with her wings spread wide. Below, the toucan, the armadillo, the sloth, the monkey and the capybara cheer.", [(0, "#1F49C4"), (1, "#7FE0E0")],
    [jungle(470, "#4CC08A", "#1F9A62"), burst(400, 188, 150, GOLD_L, 9), trail("M60 330 Q120 180 214 190"), ground(520), beetle_up(400, 326, 1.35, "new", "happy", ((-66, -62), (66, -62)), fly=True, rot=-9),
     toucan(70, 580, .78, "oh", -3), armadillo(216, 592, .74, "oh", -3), sloth(400, 590, .92, "happy", arms=((-66, -168), (66, -168))), monkey(540, 588, .82, "happy", arms=UP), capybara(686, 590, .7, "happy", -3)])

svg(20, "Grrr, I am a tiger",
    "The rat shows off a green leaf coat with yellow stripes painted on it, one paw in the air, laughing with his eyes shut. The beetle in her new green and gold coat laughs too.", [(0, "#FF7FB0"), (1, "#FFE6B0")],
    [jungle(360, "#FFB65C", "#2FA36B"), clump(90, 500, 1.7), clump(770, 480, 1.2, LEAF_L, LEAF), ground(480), rat(300, 580, 1.6, "happy", ((104, -122), (-46, -72)), LEAFY, lean=-8), beetle(650, 586, 1.45, True, "happy", flip=True), flower(40, 580, 1.1)])

svg(21, "Slowly, slowly",
    "Under the moon and stars the rat, in his striped leaf coat, creeps slowly along the wall behind the beetle in her green and gold coat. In front of them is a little snail.", NIGHT,
    [stars([(60, 80), (150, 180), (250, 60), (350, 150), (470, 70), (540, 190), (740, 60), (760, 220), (90, 290), (440, 250)]), ell(640, 130, 74, 74, "#FFF3C4", .2), ell(640, 130, 52, 52, "#FFF3C4"), jungle(400, "#2C4A9A", "#1B3A78"), royal(80, 450, 190, .9), clump(420, 480, 1.0, "#1E6A6A", "#15505C"),
     *[ell(a, b, 5, 5, "#FFE97A") for a, b in ((330, 330), (500, 350), (700, 330), (220, 380))], wall(450), rat_run(200, 452, 1.15, "smile", creep=True, coat=LEAFY), beetle(510, 450, 1.05, True, "smile"),
     group(710, 450, 1.1, path("M-34 0 Q-20 -14 10 -12 Q20 -34 30 -34 Q42 -28 34 -6 Q32 0 24 0Z", "#F2C9A0") + ell(-6, -24, 21, 20, PINK) + stroke("M-6 -24 q8 -6 8 4 q-8 10 -16 -2 q0 -16 14 -14", "#FFC2DA", 3.4) + stroke("M28 -34 l-3 -14 M34 -33 l5 -13", "#F2C9A0", 4) + ell(34, -25, 2.6, 2.6, INK)), flower(60, 560, 1.2, "#B0347F")])
