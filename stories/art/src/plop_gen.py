#!/usr/bin/env python3
"""Generates the 13 "Plop!" flip-book SVGs.

Usage: python3 plop_gen.py <output-dir>
Cast, always in this order of joining: three rabbits (white, brown, grey), monkey, fox, goat, deer,
elephant. The wild ox never runs. They run to the RIGHT, away from the lake, and walk back to the left.
"""
import sys
from functools import partial

from paper import (CHEEK, INK, beast, beast_face, beast_head, beast_run, cloud, ell, group,
                   path, stroke, sun, tufts, write_svg)

svg = partial(write_svg, sys.argv[1], "plop")

WATER, WATER_D, WATER_L = "#2FA6A0", "#1D7F86", "#8FD8CC"
GRASS, GRASS_D, GRASS_L = "#8DBE55", "#5E8F3C", "#BEDB7E"
EARTH = "#E9CF98"
LEAF, LEAF_D = "#4F9A4A", "#35763C"
PAPAYA, PAPAYA_D, PAPAYA_L = "#F59B2E", "#D9731C", "#FFC65C"
DAY = [(0, "#7CC7EC"), (1, "#EFF9F6")]
MORN = [(0, "#A9D7EE"), (.7, "#FDE9C8"), (1, "#FFDCB0")]
DUSK = [(0, "#4F5E9E"), (.6, "#C58AA8"), (1, "#F7B98A")]
GOLD = [(0, "#8FBBE0"), (.6, "#FFE0A8"), (1, "#FFC079")]

#          coat,      dark,      light
COATS = {"white": ("#FBF7EF", "#C9BFB0", "#FFFFFF"), "brown": ("#C99561", "#96673C", "#F6E2C4"),
         "grey": ("#AEB2BE", "#7C8190", "#E9EBF0"), "monkey": ("#8A5A3C", "#603B26", "#F4CFA8"),
         "goat": ("#E9E2D2", "#A79B86", "#FFFDF6"), "deer": ("#C97F45", "#8E5128", "#FBE6C8"),
         "ox": ("#4A332B", "#2E1F1A", "#C9A588")}
RABBITS = ("white", "brown", "grey")
HORN, HOOF = "#E8D7AE", "#4A382C"


# ---------------------------------------------------------------- heads (centred on 0,0, about 100 wide)
def head(kind: str, mood: str = "smile", look: float = 0) -> str:
    if kind == "fox":
        return beast_head("fox", mood, look)
    coat, dark, light = COATS[kind]
    out = ""
    if kind in RABBITS:
        for a in (-1, 1):
            out += path(f"M{a * 8} -30 Q{a * 6} -112 {a * 30} -112 Q{a * 48} -104 {a * 34} -28Z", coat)
            out += path(f"M{a * 16} -38 Q{a * 15} -96 {a * 28} -98 Q{a * 37} -90 {a * 28} -38Z", "#F2A9A0")
        out += ell(0, 0, 46, 42, coat) + ell(-14, 22, 18, 14, light) + ell(14, 22, 18, 14, light)
        if mood == "asleep":
            return out + (stroke("M-27 -8 q8 9 16 0 M11 -8 q8 9 16 0", INK, 3.6) + path("M-9 6 H9 Q7 15 0 17 Q-7 15 -9 6Z", INK)
                          + stroke("M-10 24 q5 5 10 0 q5 5 10 0", INK, 3))
        face = beast_face(mood, look)
        if mood not in ("oh", "scared"):
            face += path("M-6 31 H6 V40 H-6Z", "#fff") + stroke("M0 31 V40", COATS[kind][1], 1.5)
        return out + face
    if kind == "monkey":
        out += "".join(ell(a * 48, -4, 20, 22, coat) + ell(a * 49, -4, 11, 13, light) for a in (-1, 1))
        out += ell(0, 0, 47, 45, coat) + stroke("M-6 -44 q2 -16 16 -18 M2 -44 q10 -10 20 -6", coat, 7)
        out += ell(-17, -8, 22, 23, light) + ell(17, -8, 22, 23, light) + ell(0, 20, 34, 27, light)
        return out + beast_face(mood, look)
    if kind == "goat":
        out += stroke("M-16 -34 Q-30 -82 -62 -70 M16 -34 Q30 -82 62 -70", "#B89A68", 13)
        out += path("M-34 -20 Q-84 -30 -82 -4 Q-60 8 -34 0Z", coat) + path("M34 -20 Q84 -30 82 -4 Q60 8 34 0Z", coat)
        out += path("M-40 -22 Q-44 -46 0 -46 Q44 -46 40 -22 L30 30 Q24 48 0 48 Q-24 48 -30 30Z", coat)
        out += path("M-12 44 Q0 50 12 44 L2 80Z", dark) + ell(0, 24, 25, 20, light)
        return out + beast_face(mood, look)
    if kind == "deer":
        out += stroke("M-16 -34 L-30 -82 M-24 -60 L-48 -70 M16 -34 L30 -82 M24 -60 L48 -70", "#8A6136", 9)
        out += path("M-32 -20 Q-72 -62 -82 -26 Q-64 -4 -36 -4Z", coat) + path("M32 -20 Q72 -62 82 -26 Q64 -4 36 -4Z", coat)
        out += path("M-40 -28 Q-62 -38 -70 -26 Q-58 -14 -40 -14Z", "#F2B8A0") + path("M40 -28 Q62 -38 70 -26 Q58 -14 40 -14Z", "#F2B8A0")
        out += path("M-41 -16 Q-42 -46 0 -46 Q42 -46 41 -16 L28 30 Q20 48 0 48 Q-20 48 -28 30Z", coat)
        out += ell(0, 26, 24, 20, light) + ell(0, -32, 5, 7, light)
        return out + beast_face(mood, look)
    if kind == "ox":
        out += stroke("M-30 -28 Q-84 -22 -82 -72 M30 -28 Q84 -22 82 -72", HORN, 17) + stroke("M-82 -68 L-80 -80 M82 -68 L80 -80", "#8E7548", 12)
        out += path("M-40 -8 Q-86 -14 -82 10 Q-60 20 -40 10Z", dark) + path("M40 -8 Q86 -14 82 10 Q60 20 40 10Z", dark)
        out += path("M-44 -26 Q-42 -48 0 -48 Q42 -48 44 -26 L38 30 Q34 52 0 52 Q-34 52 -38 30Z", coat)
        out += path("M-28 -40 Q0 -56 28 -40 Q14 -24 0 -30 Q-14 -24 -28 -40Z", "#8E7358")
        out += ell(0, 25, 36, 24, light)
        face = ""
        if mood == "happy":
            face += stroke("M-27 -6 q8 -9 16 0 M11 -6 q8 -9 16 0", "#FFF3DC", 4)
        else:  # calm, steady eyes
            face += "".join(ell(a, -7, 9, 9, "#fff") + ell(a + look, -6, 6, 6, INK) + ell(a + look + 2, -8, 1.8, 1.8, "#fff") for a in (-19, 19))
            face += stroke("M-29 -20 q10 -6 20 -1 M9 -21 q10 -5 20 1", "#C9A588", 3.6)
        face += ell(-13, 17, 5, 6, INK) + ell(13, 17, 5, 6, INK)
        face += path("M-13 33 Q0 37 13 33 Q10 47 0 47 Q-10 47 -13 33Z", "#7A2630") if mood in ("talk", "happy") else stroke("M-14 34 q14 11 28 0", "#3A2218", 4)
        return out + face
    if kind == "elephant":
        return elephant_head(mood, look)
    raise ValueError(kind)


ELE, ELE_D, ELE_L = "#97A5BC", "#6F7F9B", "#C3CDDD"


def elephant_head(mood: str, look: float = 0, trunk: str = "down") -> str:
    """Centred on 0,0, about 200 wide with the ears. trunk: down, up, or point (to the right)."""
    out = "".join(path(f"M{a * 34} -44 Q{a * 118} -86 {a * 118} -4 Q{a * 112} 62 {a * 36} 36Z", ELE_D) + path(f"M{a * 46} -32 Q{a * 102} -62 {a * 102} -6 Q{a * 98} 40 {a * 46} 24Z", "#E3AFB0") for a in (-1, 1))
    out += ell(0, -6, 58, 60, ELE)
    out += path("M-32 26 q-6 30 -26 36 q22 8 36 -22Z M32 26 q6 30 26 36 q-22 8 -36 -22Z", "#FFF6E0")
    d = {"down": "M0 8 Q-2 62 4 86 Q10 108 34 98", "up": "M0 14 Q6 60 46 56 Q84 48 76 -2",
         "point": "M0 12 Q8 58 58 48 Q96 40 130 30"}[trunk]
    out += stroke(d, ELE_D, 34) + stroke(d, ELE, 28)
    out += ell(-32, 14, 9, 7, CHEEK, .35) + ell(32, 14, 9, 7, CHEEK, .35)
    if mood == "happy":
        out += stroke("M-35 -14 q9 -10 18 0 M17 -14 q9 -10 18 0", INK, 4)
    else:
        r, p = (13, 5.5) if mood in ("oh", "scared") else (10, 6)
        out += "".join(ell(a, -15, r, r, "#fff") + ell(a + look, -15, p, p, INK) + ell(a + look + 2, -17, 2, 2, "#fff") for a in (-26, 26))
    if mood in ("scared", "sad", "hmm"):
        out += stroke("M-40 -32 L-18 -40 M40 -32 L18 -40", INK, 3.6)
    return out


# ---------------------------------------------------------------- bodies
def shadow(w: float, y: float = 0) -> str:
    return ell(0, y, w, w * .13, "#1f3b2a", .18)


def rabbit_sit(c: str, mood: str, point: bool, look: float) -> str:
    coat, dark, light = COATS[c]
    out = ell(-40, -26, 26, 27, coat) + ell(40, -26, 26, 27, coat) + ell(0, -46, 38, 48, coat) + ell(0, -38, 22, 32, light)
    out += ell(-27, -8, 25, 12, coat) + ell(27, -8, 25, 12, coat) + stroke("M-36 -8 v7 M-24 -8 v7 M24 -8 v7 M36 -8 v7", dark, 2.4)
    if point:
        out += stroke("M20 -60 Q56 -60 90 -74", dark, 21) + stroke("M20 -60 Q56 -60 90 -74", coat, 17) + ell(94, -75, 12, 11, coat) + stroke("M16 -58 L16 -30", coat, 15)
    else:
        out += stroke("M-16 -60 L-14 -36 M16 -60 L14 -36", coat, 15) + stroke("M-16 -60 L-14 -36 M16 -60 L14 -36", dark, 2)
    return out + f'<g transform="translate(0 -118)">{head(c, mood, look)}</g>'


def rabbit_run(c: str, mood: str) -> str:
    coat, dark, light = COATS[c]
    out = ell(-78, -66, 18, 17, light) + stroke("M-48 -44 Q-70 -14 -104 -16", dark, 24) + stroke("M-40 -46 Q-56 -12 -92 -4", coat, 25)
    out += stroke("M34 -48 Q64 -32 92 -38", dark, 15) + stroke("M28 -44 Q56 -16 84 -12", coat, 16)
    out += ell(-6, -60, 64, 36, coat) + ell(-6, -48, 40, 17, light, .8)
    return out + f'<g transform="translate(54 -98) scale(.86)">{head(c, mood)}</g>'


def monkey_sit(mood: str, point: bool, look: float) -> str:
    coat, dark, light = COATS["monkey"]
    out = stroke("M30 -22 C100 -14 108 -100 66 -92 C50 -86 62 -66 76 -74", coat, 13)
    out += path("M-28 -116 Q-48 -54 -40 -16 H40 Q48 -54 28 -116Z", coat) + ell(0, -60, 22, 38, light)
    out += stroke("M-26 -30 Q-56 -44 -44 -10 M26 -30 Q56 -44 44 -10", coat, 22) + ell(-46, -7, 19, 10, light) + ell(46, -7, 19, 10, light)
    if point:
        out += stroke("M24 -98 Q58 -86 104 -100", coat, 18) + ell(108, -101, 12, 11, light) + stroke("M112 -103 l16 -5", light, 7)
        out += stroke("M-24 -98 Q-50 -66 -30 -44", coat, 18) + ell(-28, -42, 11, 11, light)
    else:
        out += stroke("M-24 -98 Q-50 -66 -22 -46 M24 -98 Q50 -66 22 -46", coat, 18) + ell(-20, -44, 11, 11, light) + ell(20, -44, 11, 11, light)
    return out + f'<g transform="translate(0 -148)">{head("monkey", mood, look)}</g>'


def monkey_run(mood: str) -> str:
    coat, dark, light = COATS["monkey"]
    out = stroke("M-54 -74 C-120 -70 -134 -150 -96 -148 C-76 -144 -82 -120 -98 -126", coat, 13)
    out += stroke("M-38 -60 Q-44 -22 -84 -12 M38 -68 Q76 -52 90 -16", dark, 18) + stroke("M-30 -60 Q-12 -28 -46 -6 M36 -70 Q62 -30 44 -8", coat, 20)
    out += "".join(ell(a, b, 14, 8, light) for a, b in [(-86, -10), (-46, -6), (44, -8), (92, -14)])
    out += ell(-4, -72, 58, 32, coat)
    return out + f'<g transform="translate(46 -116) scale(.9)">{head("monkey", mood)}</g>'


def hoofed_stand(c: str, mood: str, point: bool, look: float) -> str:
    """Goat, deer or ox standing, facing us."""
    coat, dark, light = COATS[c]
    big = 1.32 if c == "ox" else 1
    socks = "#EFE6CF" if c == "ox" else coat
    w = 58 * big
    out = stroke(f"M{-w * .8} -70 V-10 M{w * .8} -70 V-10", dark, 18 * big)
    out += ell(0, -88, w, 56 * big, coat) + ell(0, -72, w * .55, 34 * big, light, .55)
    if c == "deer":
        out += "".join(ell(a, b, 5, 5, "#FFF3DC") for a, b in [(-46, -96), (-38, -76), (-48, -66), (46, -96), (38, -76), (48, -66)])
    legs = [(-28 * big, 1), (28 * big, 0 if point else 1)]
    for lx, down in legs:
        if down:
            out += stroke(f"M{lx} -74 V-10", coat, 20 * big) + stroke(f"M{lx} -38 V-10", socks, 18 * big) + ell(lx, -7, 13 * big, 8, HOOF)
    if point:
        out += stroke("M34 -82 Q64 -84 108 -100", dark, 22) + stroke("M34 -82 Q64 -84 108 -100", coat, 18) + ell(113, -102, 11, 11, HOOF)
    hy = -168 if c != "ox" else -176
    out += path(f"M{-26 * big} -110 L{-22 * big} {hy + 20} H{22 * big} L{26 * big} -110Z", coat)
    return out + f'<g transform="translate(0 {hy}) scale({1.12 if c == "ox" else 1})">{head(c, mood, look)}</g>'


def hoofed_run(c: str, mood: str) -> str:
    coat, dark, light = COATS[c]
    tail = {"goat": stroke("M-70 -112 l-14 -24", coat, 14), "deer": stroke("M-70 -108 l-20 -14", "#FFF3DC", 16), "ox": ""}[c]
    out = tail + stroke("M-52 -84 Q-72 -44 -112 -30 M46 -84 Q76 -62 108 -60", dark, 15)
    out += stroke("M-40 -82 Q-30 -42 -62 -6 M40 -84 Q70 -44 62 -6", coat, 17)
    out += "".join(ell(a, b, 10, 8, HOOF) for a, b in [(-114, -29), (-63, -7), (62, -7), (111, -60)])
    out += ell(-4, -96, 76, 36, coat) + ell(-4, -80, 50, 15, light, .7)
    if c == "deer":
        out += "".join(ell(a, b, 5, 5, "#FFF3DC") for a, b in [(-46, -106), (-22, -116), (-14, -94), (12, -112), (-52, -86)])
    out += path("M34 -116 L60 -160 L94 -146 L68 -86Z", coat)
    return out + f'<g transform="translate(80 -160) scale(.9)">{head(c, mood)}</g>'


def elephant_stand(mood: str, trunk: str, look: float) -> str:
    out = stroke("M-70 -100 V-24 M70 -100 V-24", ELE_D, 42)
    out += ell(0, -128, 108, 92, ELE)
    out += stroke("M-40 -90 V-24 M40 -90 V-24", ELE, 46) + "".join(ell(a, -10, 27, 14, ELE_D) + "".join(ell(a + d, -5, 6, 6, ELE_L) for d in (-13, 0, 13)) for a in (-42, 42))
    return out + f'<g transform="translate(0 -212)">{elephant_head(mood, look, trunk)}</g>'


def elephant_run(mood: str) -> str:
    out = stroke("M-108 -150 Q-146 -140 -140 -100", ELE_D, 9) + ell(-139, -94, 8, 12, ELE_D)
    out += stroke("M-70 -100 L-104 -22 M62 -100 L104 -38", ELE_D, 38) + stroke("M-46 -96 L-34 -20 M42 -100 L54 -20", ELE, 42)
    out += "".join(ell(a, b, 24, 13, ELE_D) for a, b in [(-108, -18), (-32, -12), (56, -12), (108, -36)])
    out += ell(-10, -140, 116, 74, ELE)
    return out + f'<g transform="translate(92 -188)">{elephant_head(mood, 0, "up")}</g>'


def sit(kind: str, x: float, y: float, s: float, mood: str = "smile", point: bool = False, look: float = 0,
        flip: bool = False, shade: bool = True, trunk: str = "down") -> str:
    if kind in RABBITS:
        inner, w = rabbit_sit(kind, mood, point, look), 66
    elif kind == "monkey":
        inner, w = monkey_sit(mood, point, look), 70
    elif kind == "fox":
        inner = beast("fox", 0, 0, 1, mood, look)
        if point:
            inner += stroke("M30 -90 Q66 -84 108 -100", "#B4561F", 23) + stroke("M30 -90 Q66 -84 108 -100", "#E07B39", 19) + ell(113, -102, 12, 11, "#5A3324")
        w = 76
    elif kind == "elephant":
        inner, w = elephant_stand(mood, "point" if point else trunk, look), 130
    else:
        inner, w = hoofed_stand(kind, mood, point, look), 100 if kind == "ox" else 76
    return group(x, y, s, (shadow(w) if shade else "") + inner, flip)


def run(kind: str, x: float, y: float, s: float, mood: str = "scared", flip: bool = False, shade: bool = True) -> str:
    if kind in RABBITS:
        inner, w = rabbit_run(kind, mood), 90
    elif kind == "monkey":
        inner, w = monkey_run(mood), 90
    elif kind == "fox":
        inner, w = beast_run("fox", 0, 0, 1, mood), 105
    elif kind == "elephant":
        inner, w = elephant_run(mood), 140
    else:
        inner, w = hoofed_run(kind, mood), 105
    return group(x, y, s, (shadow(w) if shade else "") + inner, flip)


# ---------------------------------------------------------------- scenery
def mountains(y: float = 250, far: str = "#8FB6C4", near: str = "#6E9E86") -> str:
    out = path(f"M0 {y} L90 {y - 110} L160 {y - 50} L280 {y - 150} L390 {y - 40} L500 {y - 120} L610 {y - 50} L700 {y - 140} L800 {y - 60} V600 H0Z", far)
    out += "".join(path(f"M{a - 34} {b + 27} L{a} {b} L{a + 36} {b + 27} L{a + 14} {b + 20} L{a} {b + 32} L{a - 14} {b + 20}Z", "#FFFFFF") for a, b in [(90, y - 110), (280, y - 150), (500, y - 120), (700, y - 140)])
    out += path(f"M0 {y + 10} Q130 {y - 46} 270 {y + 6} Q420 {y - 40} 560 {y + 10} Q690 {y - 36} 800 {y} V600 H0Z", near)
    return out


def papaya(x: float, y: float, s: float = 1, rot: float = 0, stalk: bool = False) -> str:
    """A ripe orange papaya, about 70 by 96, centred."""
    out = path("M0 -48 Q20 -46 24 -16 Q40 8 32 28 Q22 50 0 50 Q-22 50 -32 28 Q-40 8 -24 -16 Q-20 -46 0 -48Z", PAPAYA)
    out += path("M-24 -16 Q-40 8 -32 28 Q-22 50 0 50 Q-24 30 -18 -6Z", PAPAYA_D) + stroke("M10 -28 Q22 -6 22 16", PAPAYA_L, 8)
    out += ell(-10, 34, 9, 6, "#B7C94A", .9) + (stroke("M0 -46 V-66", LEAF_D, 9) if stalk else ell(0, -46, 7, 5, LEAF_D))
    return group(x, y, s, out, rot=rot)


def palm_leaf(x: float, y: float, s: float, rot: float) -> str:
    """One big lobed papaya leaf at the end of its stalk."""
    lobes = "".join(f'<g transform="rotate({a})">' + path("M0 0 Q-20 -34 -9 -50 L-2 -42 L0 -68 L6 -44 L13 -52 Q18 -30 0 0Z", c) + '</g>'
                    for a, c in [(-110, LEAF_D), (-62, LEAF), (-14, LEAF_D), (34, LEAF), (82, LEAF_D), (130, LEAF)])
    return group(x, y, s, lobes + ell(0, 0, 9, 9, LEAF_D), shadow=False, rot=rot)


def papaya_tree(x: float, y: float, s: float = 1, fruit: int = 3, lean: float = 0) -> str:
    """A papaya tree: one bare trunk, a crown of big leaves, fruit clustered under the crown."""
    out = stroke(f"M0 0 Q{lean * .4} -120 {lean} -250", "#A98E6B", 28) + stroke(" ".join(f"M{lean * t * t:.0f} {-250 * t:.0f} h10" for t in (.2, .35, .5, .65, .78)), "#7F6647", 4)
    top = -256
    for dx, dy, r in [(-82, -8, -70), (-58, -56, -35), (0, -70, 0), (60, -54, 40), (84, -6, 75)]:
        out += stroke(f"M{lean} {top} Q{lean + dx * .5} {top + dy - 14} {lean + dx} {top + dy}", LEAF_D, 7) + palm_leaf(lean + dx, top + dy, 1, r)
    out += "".join(papaya(lean + a, top + b, .5) for a, b in [(-20, 26), (20, 30), (0, 46)][:fruit])
    return group(x, y, s, out)


def bough(x: float, y: float, fruit: bool = True, rot: float = 0, s: float = 1) -> str:
    """A papaya tree leaning over the water from the left edge; (x, y) is where the last fruit hangs from."""
    out = stroke(f"M-40 {y + 200} Q{x - 190} {y - 10} {x} {y - 34}", "#A98E6B", 26)
    for dx, dy, r in [(-90, -60, -50), (-30, -90, -10), (40, -76, 30), (84, -34, 80)]:
        out += stroke(f"M{x - 20} {y - 32} Q{x + dx * .5} {y + dy - 30} {x + dx} {y + dy}", LEAF_D, 7) + palm_leaf(x + dx, y + dy, 1, r)
    out += papaya(x - 52, y - 8, .5, 12).replace(PAPAYA_D, "#6E9436").replace(PAPAYA_L, "#C4DA78").replace(PAPAYA, "#96BC48")
    if fruit:
        out += stroke(f"M{x} {y - 36} V{y - 4}", LEAF_D, 8) + papaya(x, y + 46 * s, s, rot)
    return out


def bamboo(x: float, y: float, s: float = 1) -> str:
    out = ""
    for dx, h, lean in [(-30, 210, -14), (0, 260, 4), (30, 180, 18)]:
        out += stroke(f"M{dx} 0 L{dx + lean} {-h}", "#7FA64A", 10) + stroke(" ".join(f"M{dx + lean * t - 7:.0f} {-h * t:.0f} h14" for t in (.25, .5, .75)), "#4F7430", 3)
        for t in (.6, .85, 1):
            a, b = dx + lean * t, -h * t
            out += path(f"M{a:.0f} {b:.0f} q22 -20 46 -6 q-24 8 -46 6Z", "#6E9A3E") + path(f"M{a:.0f} {b + 8:.0f} q-22 -16 -44 2 q24 8 44 -2Z", "#86B252")
    return group(x, y, s, out, shadow=False)


def lake(d: str) -> str:
    return path(d, WATER, True)


def ripples(pts: list, col: str = WATER_L, w: float = 4) -> str:
    return stroke(" ".join(f"M{a - 26} {b} q13 -8 26 0 q13 8 26 0" for a, b in pts), col, w)


def lily(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M0 0 L34 -8 A36 13 0 1 1 26 -12Z", "#5FA84C") + ell(-12, -4, 7, 5, "#F7A8C4") + ell(-12, -6, 3, 3, "#FFE07A"), shadow=False)


def rings(x: float, y: float, s: float = 1) -> str:
    return "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r * s:g}" ry="{r * s * .26:g}" fill="none" stroke="#D9F6EE" stroke-width="{w}" opacity="{o}"/>' for r, w, o in [(70, 7, .95), (120, 5, .7), (175, 4, .45)])


def splash(x: float, y: float, s: float = 1) -> str:
    """A tall crown of water rising from (x, y)."""
    out = ""
    for dx, h, w, c in [(-96, 110, 22, WATER_L), (96, 118, 22, WATER_L), (-60, 190, 28, "#C4EEE6"), (62, 180, 28, "#C4EEE6"), (-22, 240, 30, "#EFFFFC"), (26, 215, 28, "#DDF8F2")]:
        out += path(f"M{dx * .45 - w} 0 Q{dx * .7 - w * .4} {-h * .7} {dx} {-h} Q{dx * .8 + w} {-h * .55} {dx * .45 + w} 0Z", c)
    out += "".join(ell(a, b, r, r * 1.25, "#D9F6EE") for a, b, r in [(-128, -150, 13), (130, -168, 12), (-88, -238, 10), (88, -240, 13), (-30, -276, 9), (40, -262, 8), (-150, -82, 8), (154, -90, 9)])
    out += ell(0, 0, 100, 24, "#EFFFFC")
    return group(x, y, s, out)


def dust(pts: list, col: str = "#F3E3BE") -> str:
    return "".join(ell(a, b, r, r * .8, col, .9) + ell(a + r, b + 4, r * .65, r * .55, col, .9) + ell(a - r * .9, b + 5, r * .55, r * .45, col, .9) for a, b, r in pts)


def whoosh(pts: list) -> str:
    return stroke(" ".join(f"M{a} {b} h-46 M{a - 8} {b + 18} h-30" for a, b in pts), "#FFFFFF", 6, .9)


def meadow(y: float = 440, path_y: float = 500) -> list:
    return [path(f"M0 {y} Q200 {y - 34} 420 {y - 4} Q640 {y + 22} 800 {y - 18} V600 H0Z", GRASS, True),
            path(f"M0 {path_y} Q260 {path_y - 24} 520 {path_y - 4} Q680 {path_y + 8} 800 {path_y - 12} V{path_y + 76} Q560 {path_y + 92} 360 {path_y + 74} Q160 {path_y + 58} 0 {path_y + 86}Z", EARTH),
            tufts([(40, path_y - 30), (260, path_y - 40), (560, path_y - 26), (760, path_y - 36), (110, 592), (440, 594), (720, 590)], GRASS_D)]


def shore() -> list:
    """The lake seen from its bank: water behind, grass in front."""
    return [mountains(220), path("M0 270 Q200 240 420 262 Q640 236 800 260 V340 H0Z", GRASS_L),
            lake("M0 300 Q400 268 800 302 V600 H0Z"), ripples([(440, 330), (620, 362), (300, 372), (720, 318), (130, 334)])]


# ---------------------------------------------------------------- pages
def p01() -> None:  # cover: everyone charging at us
    body = [sun(690, 86, 40), cloud(150, 80, .8), mountains(230), lake("M0 290 Q400 250 800 290 V400 H0Z"), ripples([(120, 320), (690, 326), (400, 290)]),
            papaya_tree(60, 390, .8, 2, 24), papaya_tree(752, 380, .72, 3, -18),
            path("M0 372 Q400 340 800 372 V600 H0Z", GRASS, True), path("M300 366 H500 L760 600 H40Z", EARTH),
            sit("elephant", 400, 390, 1.0, "scared"), sit("deer", 172, 424, .9, "scared", look=3), sit("goat", 632, 430, .9, "scared", look=-3),
            sit("monkey", 272, 462, .9, "scared"), sit("fox", 536, 474, .86, "scared"),
            dust([(60, 560, 34), (740, 556, 36), (250, 500, 22), (560, 510, 22)]),
            run("white", 150, 570, 1.04, "scared", flip=True), run("grey", 660, 572, 1.04, "scared"), sit("brown", 402, 584, 1.12, "scared")]
    svg(1, "Plop!", "Startled animals stare straight out at us: an elephant at the back, a deer, a monkey, a fox and a goat in the middle, and three rabbits in front, the white and grey ones leaping. A green-blue lake lies behind them.", DAY, body)


def p02() -> None:  # the quiet lake; rabbits asleep
    body = [sun(650, 100, 40), cloud(440, 84, .7, op=.85), *shore(), lily(560, 420), lily(690, 372, .8), lily(470, 388, .6),
            bough(250, 190), papaya(250, 446, .62, 180).replace("<g ", '<g opacity=".28" ', 1), ripples([(250, 420)]),
            path("M250 600 Q300 450 500 462 Q660 440 800 420 V600Z", GRASS, True), bamboo(770, 452, .9),
            sit("white", 384, 556, .88, "asleep"), sit("brown", 520, 546, .88, "asleep"), sit("grey", 656, 536, .88, "asleep"),
            tufts([(310, 580), (460, 590), (600, 574), (730, 560)], GRASS_D),
            stroke("M430 330 h24 l-24 26 h24 M466 292 h18 l-18 20 h18", "#4A5A78", 5)]
    svg(2, "The quiet lake", "Three rabbits, one white, one brown and one grey, doze with closed eyes on the grassy bank of a green-blue lake. On the left a fat orange papaya hangs over the water.", MORN, body)


def p03() -> None:  # PLOP!
    body = [sun(690, 92, 38), *shore(), bough(196, 150, fruit=False), rings(296, 446, 1.35), splash(296, 446, 1.18),
            stroke("M196 184 v40 M170 196 v26", "#fff", 6, .9),
            path("M330 600 Q390 486 560 488 Q700 470 800 448 V600Z", GRASS, True),
            sit("white", 490, 548, .98, "scared", look=-5), sit("brown", 608, 566, .98, "scared", look=-5), sit("grey", 724, 540, .98, "scared", look=-5),
            stroke("M444 330 l-16 -26 M490 318 v-30 M692 312 l8 -28 M740 330 l20 -22", "#fff", 6)]
    svg(3, "PLOP!", "A huge splash leaps up out of the lake where the papaya was. The white, brown and grey rabbits sit on the bank at the right with their eyes wide open and their mouths round with fright.", MORN, body)


def p04() -> None:  # rabbits run; the monkey
    body = [sun(108, 90, 38), cloud(400, 80, .8), mountains(240), lake("M0 300 Q130 286 250 310 Q200 380 0 398Z"), ripples([(90, 340)]),
            *meadow(380, 470), papaya_tree(700, 470, 1.0, 2, -16), bamboo(330, 420, .8),
            sit("monkey", 640, 500, 1.08, "oh", look=-5),
            run("white", 392, 548, .86), run("brown", 232, 566, .86), run("grey", 94, 528, .86),
            whoosh([(80, 420), (232, 446), (392, 424)]), dust([(24, 544, 22), (140, 578, 18), (306, 566, 16)])]
    svg(4, "Plop is coming!", "The three rabbits race to the right along a path, leaving the lake behind. On the right a brown monkey sits under a papaya tree and stares at them with round eyes.", DAY, body)


def p05() -> None:  # the fox
    body = [sun(400, 80, 36), cloud(170, 100, .9), cloud(640, 130, .6), mountains(260),
            path("M0 370 Q220 330 420 372 Q640 330 800 360 V600 H0Z", GRASS_L), *meadow(410, 476),
            bamboo(60, 440), path("M560 470 Q660 270 800 320 V480Z", GRASS_D, True),
            sit("fox", 690, 488, 1.06, "oh", look=-5),
            run("monkey", 462, 540, .9), run("white", 292, 560, .7), run("brown", 180, 522, .7), run("grey", 82, 564, .7),
            whoosh([(66, 460), (300, 456)]), dust([(30, 576, 18), (388, 566, 18)])]
    svg(5, "The fox", "The monkey and the three rabbits run to the right. A fox sits up outside a den in a green bank and watches them, amazed.", DAY, body)


def p06() -> None:  # the goat, on a steep hillside
    body = [sun(680, 90, 40), cloud(250, 90, .8), mountains(300, "#9BBFD0", "#7FAE8E"),
            path("M0 250 L800 440 V600 H0Z", GRASS, True), path("M0 372 L800 544 V600 H640 L0 476Z", EARTH),
            tufts([(90, 306), (300, 356), (520, 410), (70, 560), (320, 580)], GRASS_D),
            path("M596 470 Q600 388 672 392 Q760 372 800 420 V600 H600Z", "#A9A495", True),
            sit("goat", 690, 404, 1.0, "oh", look=-5),
            run("fox", 500, 484, .8, "scared"), run("monkey", 334, 452, .72), run("white", 228, 420, .6), run("brown", 150, 400, .6), run("grey", 66, 376, .6),
            dust([(52, 390, 14), (262, 440, 15), (416, 474, 17)])]
    svg(6, "The goat", "On a steep grassy hillside the fox, the monkey and the three rabbits tumble along downhill to the right. A cream-coloured goat with curly horns stands on a rock and looks at them.", DAY, body)


def p07() -> None:  # from high up: the deer
    body = ['<rect width="800" height="600" fill="#A9CF66"/>',
            lake("M40 96 Q150 30 300 70 Q430 110 390 200 Q350 300 200 290 Q40 280 30 200 Q20 130 40 96Z"),
            ripples([(130, 130), (260, 190), (150, 240), (300, 120)]), rings(200, 180, .5),
            stroke("M330 300 C460 250 520 350 420 420 C300 500 520 580 650 500 C720 456 700 380 760 340", EARTH, 76),
            "".join(ell(a, b, r, r, LEAF_D) + ell(a - 6, b - 8, r * .65, r * .65, LEAF) for a, b, r in [(470, 90, 34), (530, 130, 26), (600, 70, 30), (740, 150, 40), (690, 210, 24), (80, 370, 36), (140, 430, 28), (60, 520, 44), (250, 560, 30), (770, 560, 46)]),
            papaya_tree(560, 250, .46, 2), papaya_tree(380, 170, .4, 3), tufts([(250, 360), (560, 470), (700, 300), (170, 500), (600, 180)], GRASS_D),
            sit("deer", 700, 320, .78, "oh", look=-5),
            run("goat", 634, 500, .56), run("fox", 516, 550, .55), run("monkey", 404, 514, .56),
            run("white", 414, 424, .5), run("brown", 484, 356, .48), run("grey", 400, 320, .46),
            dust([(380, 316, 9), (548, 560, 10), (600, 516, 9)])]
    svg(7, "The deer", "Seen from high up, the three rabbits, the monkey, the fox and the goat run along a winding path away from the round lake. A spotted deer stands ahead of them at the right.", DAY, body)


def p08() -> None:  # the elephant: low view, huge
    body = [sun(100, 90, 38), cloud(660, 80, .8), mountains(270), *meadow(380, 440),
            bamboo(40, 430, .9), papaya_tree(770, 420, .9, 3, -20),
            sit("elephant", 420, 452, 1.22, "scared", trunk="up"),
            run("deer", 172, 476, .84), run("goat", 676, 500, .76), run("fox", 540, 556, .68), run("monkey", 376, 570, .7),
            run("white", 240, 562, .56), run("brown", 126, 582, .56), run("grey", 58, 530, .54),
            dust([(20, 558, 18), (756, 530, 30), (660, 580, 22)]),
            stroke("M300 70 l-22 -26 M420 56 v-34 M540 70 l22 -26", INK, 6)]
    svg(8, "The elephant", "A very big grey-blue elephant throws up its trunk in fright. Around its feet run the three rabbits, the monkey, the fox, the goat and the deer, all heading to the right.", DAY, body)


def p09() -> None:  # the wild ox stops them
    body = [sun(690, 110, 46), cloud(300, 90, .8), mountains(280), *meadow(400, 470),
            sit("elephant", 214, 470, .86, "oh", look=5), sit("deer", 92, 500, .74, "oh", look=5), sit("goat", 360, 486, .72, "oh", look=5),
            sit("fox", 128, 574, .68, "oh", look=6), sit("monkey", 270, 576, .68, "oh", look=6),
            sit("white", 368, 582, .54, "oh", look=6), sit("brown", 436, 556, .54, "oh", look=6), sit("grey", 476, 590, .54, "oh", look=6),
            sit("ox", 636, 558, 1.34, "talk", look=-5),
            dust([(30, 588, 20), (210, 590, 14)])]
    svg(9, "Who saw it?", "A big dark-brown wild ox with cream horns and pale legs stands calmly on the right, with its mouth open to ask. On the left the elephant, deer, goat, fox, monkey and three rabbits have skidded to a stop.", GOLD, body)


def p10() -> None:  # each points to the one before
    body = [sun(400, 76, 34), cloud(160, 100, .7), cloud(620, 90, .8), mountains(250),
            path("M0 330 Q400 300 800 330 V600 H0Z", GRASS, True), tufts([(60, 372), (400, 360), (740, 376), (480, 588), (240, 590)], GRASS_D),
            # top row, left to right: elephant -> deer -> goat
            sit("elephant", 150, 392, .82, "hmm", point=True, look=5), sit("deer", 404, 392, .82, "hmm", point=True, look=5),
            sit("goat", 628, 392, .82, "hmm", point=True, look=5),
            stroke("M706 312 Q790 380 712 436", "#FFFFFF", 9) + stroke("M712 436 l4 -24 M712 436 l24 -4", "#FFFFFF", 9),
            # bottom row, right to left: fox -> monkey -> rabbits
            sit("fox", 682, 562, .8, "hmm", point=True, look=-5, flip=True), sit("monkey", 478, 562, .84, "hmm", point=True, look=-5, flip=True),
            sit("white", 72, 570, .7, "sad"), sit("brown", 182, 578, .7, "sad"), sit("grey", 292, 570, .7, "sad")]
    svg(10, "He told me!", "Each animal points to the one who told them. In the back row the elephant points to the deer and the deer to the goat. The goat points on round to the fox in the front row, the fox to the monkey, and the monkey to the three rabbits, who look sheepish.", GOLD, body)


def p11() -> None:  # the hush
    body = ['<circle cx="640" cy="96" r="36" fill="#FFF3C8"/><circle cx="656" cy="86" r="32" fill="#6E6BA2"/>',
            "".join(ell(a, b, 2.6, 2.6, "#fff") for a, b in [(90, 60), (380, 50), (470, 110), (730, 180), (540, 40), (760, 50)]),
            mountains(210, "#5D6A9C", "#47697A"),
            path("M0 262 Q400 230 800 262 V420 H0Z", "#4F7E55"),
            sit("elephant", 560, 366, .66, "oh", look=-5), sit("ox", 708, 376, .72, "smile", look=-5), sit("deer", 436, 368, .6, "oh", look=-5), sit("goat", 340, 372, .56, "oh", look=-5),
            sit("fox", 768, 414, .46, "oh", look=-5), sit("monkey", 402, 410, .52, "oh", look=-5),
            sit("white", 492, 414, .48, "oh", look=-5), sit("brown", 578, 420, .48, "oh", look=-5), sit("grey", 660, 414, .48, "oh", look=-5),
            path("M0 432 Q400 414 800 434 V600 H0Z", "#2A6F7C", True), ripples([(420, 480), (600, 520), (720, 450), (520, 570), (90, 560)], "#77B8B8", 3),
            tufts([(330, 424), (460, 420), (620, 424), (730, 426)], "#35603E", 4),
            "".join(ell(a, b, 46, 4, "#FFF3C8", .5) for a, b in [(640, 452), (640, 478)]),
            bough(232, 196, rot=-9, s=1.15),
            papaya(232, 512, .8, 180).replace("<g ", '<g opacity=".3" ', 1),
            stroke("M176 224 q-12 20 0 40 M292 226 q12 20 0 40", "#FFF3C8", 5)]
    svg(11, "Shhh…", "At dusk, everyone waits without a sound on the far bank of the lake: the goat, deer, elephant and wild ox behind, and the monkey, three rabbits and fox in front, all gazing left. A ripe papaya hangs over the still water, just beginning to wobble.", DUSK, body)


def p12() -> None:  # the second PLOP
    body = [mountains(210, "#7A74A6", "#5E8070"), path("M0 262 Q400 232 800 262 V400 H0Z", "#6B9A58"),
            sit("ox", 222, 378, .66, "smile", look=5), sit("deer", 92, 388, .56, "oh", look=5),
            sit("elephant", 588, 374, .66, "happy"), sit("goat", 724, 386, .56, "oh", look=-5),
            path("M0 390 Q400 376 800 392 V600 H0Z", WATER_D, True), ripples([(90, 424), (690, 420), (250, 570), (480, 566)]),
            bough(152, 86, fruit=False), rings(400, 486, 1.3), splash(400, 486, 1.06),
            papaya(400, 362, 1.55, 16),
            path("M0 458 Q190 462 290 540 Q330 576 336 600 H0Z M800 446 Q610 450 510 540 Q470 576 464 600 H800Z", GRASS_D, True),
            sit("white", 74, 566, .72, "oh", look=6), sit("monkey", 208, 588, .66, "happy"),
            sit("brown", 560, 590, .66, "oh", look=-6), sit("grey", 648, 556, .66, "oh", look=-6), sit("fox", 744, 584, .64, "happy")]
    svg(12, "PLOP!", "A fat orange papaya hits the lake in a tall splash. The elephant, wild ox, deer, goat, monkey, fox and three rabbits all see it for themselves.", DUSK, body)


def p13() -> None:  # everybody laughs
    body = [sun(400, 190, 60), cloud(150, 90, .8, "#FFF2DC"), cloud(660, 110, .9, "#FFF2DC"), mountains(250, "#A99BC0", "#7E9E72"),
            lake("M0 292 Q400 262 800 292 V450 H0Z"), ripples([(160, 330), (640, 340), (420, 380), (300, 320)]), papaya(400, 334, .7, 76), ripples([(400, 362)], "#D9F6EE"),
            papaya_tree(44, 420, .84, 2, 20),
            path("M0 410 Q400 376 800 408 V600 H0Z", GRASS, True),
            sit("elephant", 176, 468, .8, "happy"), sit("ox", 620, 466, .86, "happy"), sit("deer", 734, 484, .64, "happy"), sit("goat", 500, 462, .62, "happy"),
            sit("fox", 82, 570, .68, "happy"), sit("monkey", 708, 574, .76, "happy"),
            sit("white", 270, 576, .8, "happy"), sit("brown", 408, 586, .8, "happy"), sit("grey", 546, 576, .8, "happy")]
    svg(13, "Only a papaya!", "In the golden evening the elephant, wild ox, deer, goat, fox, monkey and three rabbits laugh together on the bank, while the orange papaya bobs in the lake.", GOLD, body)


for page in (p01, p02, p03, p04, p05, p06, p07, p08, p09, p10, p11, p12, p13):
    page()
