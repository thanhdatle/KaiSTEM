#!/usr/bin/env python3
"""Generates the 13 flip-book SVGs for "Glooscap and the Baby".

Usage: python3 wasis_gen.py <output-dir>

The cast is fixed: Glooscap = huge, long dark hair, red tunic with a plain gold band; the woman = two braids,
blue dress; Baby (Wasis) = golden smock, one curl, a lump of maple sugar. Clothes are plain on purpose.
"""
import sys
from functools import partial

from paper import CHEEK, INK, LIP, cloud, craft, ell, group, path, stroke, sun, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "wasis")
SKIN, SKIN_D, HAIR = "#C98F63", "#A9714A", "#2E2422"
RED, RED_D, GOLD, HIDE, HIDE_D = "#C23B2E", "#962A22", "#E8B04A", "#C79A66", "#9A7044"
BLUE, BLUE_D = "#2F6C96", "#214F70"
BARK, BARK_D, POLE = "#F3EADB", "#BBA88F", "#8A5F3C"
SPRUCE, SPRUCE_D, LAKE, LAKE_L = "#2F6152", "#234A40", "#4C93B5", "#8CC3D6"
MAPLES = ("#D5532F", "#E98B32", "#EDB83D")
DAY = [(0, "#7DBFDD"), (1, "#F6EFD6")]
GOLDEN = [(0, "#F3B765"), (1, "#FCE9C4")]
NIGHT = [(0, "#1B2550"), (1, "#5D6AA0")]
Arms = tuple[tuple[float, float, float, float], tuple[float, float, float, float]]
# each arm: elbow control point, then the hand
HIPS: Arms = ((-92, -112, -44, -88), (92, -112, 44, -88))
UP: Arms = ((-84, -128, -86, -212), (84, -128, 86, -212))
WIDE: Arms = ((-74, -106, -112, -146), (74, -106, 112, -146))
KNEES: Arms = ((-74, -104, -42, -64), (74, -104, 42, -64))


# ---------------------------------------------------------------- faces
def face(mood: str, look: float = 0, down: float = 0) -> str:
    """A face on a head of radius 32. mood: smile, happy, grin, oh, sing, shout, cry, calm, asleep. look/down move the pupils."""
    out = ell(-20, 10, 7, 5, CHEEK, .45) + ell(20, 10, 7, 5, CHEEK, .45)
    if mood in ("happy", "grin", "sing"):
        out += stroke("M-18 -2 q6 -7 12 0 M6 -2 q6 -7 12 0", INK, 3)
    elif mood in ("asleep", "cry"):
        out += stroke("M-18 -4 q6 6 12 0 M6 -4 q6 6 12 0", INK, 3)
    else:
        r = 7.6 if mood in ("oh", "shout") else 6.6
        out += "".join(ell(a, -3, r, r, "#fff") + ell(a + look, -3 + down, 4.2, 4.2, INK) + ell(a + look + 1.3, -4.4 + down, 1.3, 1.3, "#fff") for a in (-12, 12))
    brow = {"shout": "M-21 -19 L-6 -12 M21 -19 L6 -12", "cry": "M-20 -12 L-7 -17 M20 -12 L7 -17", "oh": "M-18 -17 q6 -4 12 0 M6 -17 q6 -4 12 0"}
    out += stroke(brow.get(mood, "M-18 -14 q6 -4 12 0 M6 -14 q6 -4 12 0"), HAIR, 2.6) + stroke("M-3 5 q3 3 6 0", SKIN_D, 2.6)
    if mood == "grin":
        return out + path("M-17 11 Q0 16 17 11 Q14 27 0 27 Q-14 27 -17 11Z", LIP, flat=True) + path("M-14 12.6 Q0 16.6 14 12.6 L12.6 17 Q0 20.6 -12.6 17Z", "#fff", flat=True)
    if mood == "happy":
        return out + path("M-11 12 Q0 15 11 12 Q9 24 0 24 Q-9 24 -11 12Z", LIP, flat=True)
    if mood in ("oh", "sing"):
        return out + ell(0, 18, 5.4, 6.8, LIP)
    if mood in ("shout", "cry"):
        return out + path("M-14 13 Q0 7 14 13 Q17 30 0 30 Q-17 30 -14 13Z", LIP, flat=True) + ell(0, 25, 7, 3.6, "#E8877D")
    return out + stroke("M-6 15 q6 5 12 0" if mood in ("calm", "asleep") else "M-9 13 q9 9 18 0", LIP, 2.8)


def hair_behind(who: str, blown: bool) -> str:
    """The hair that hangs behind the shoulders, so it is drawn before the body."""
    if blown:
        return path("M-20 -36 Q24 -52 36 -14 L34 24 Q10 40 -26 28 Q-70 40 -124 22 Q-96 14 -92 6 Q-122 2 -132 -14 Q-96 -12 -86 -20 Q-104 -28 -106 -40 Q-60 -26 -20 -36Z", HAIR)
    return path("M-36 0 Q-42 -43 0 -43 Q42 -43 36 0 Q42 40 38 76 Q0 90 -38 76 Q-42 40 -36 0Z", HAIR) if who == "hero" else ell(0, -4, 36, 38, HAIR)


def head(who: str, mood: str, look: float = 0, down: float = 0, blown: bool = False) -> str:
    """Glooscap (centre parting, a lock over each shoulder) or the woman (two braids)."""
    out = ell(-32, 2, 6, 8, SKIN) + ell(32, 2, 6, 8, SKIN) + ell(0, 0, 32, 32, SKIN)
    out += path("M-35 4 Q-41 -42 0 -42 Q41 -42 35 4 Q28 -18 0 -31 Q-28 -18 -35 4Z", HAIR, flat=True)
    if who != "hero":
        out += stroke("M-33 8 Q-40 34 -32 66 M33 8 Q40 34 32 66", HAIR, 12) + stroke("M-38 60 h12 M26 60 h12", RED, 5)
    elif not blown:
        out += path("M-35 -6 Q-45 34 -42 78 Q-32 84 -25 76 Q-30 40 -30 12Z M35 -6 Q45 34 42 78 Q32 84 25 76 Q30 40 30 12Z", HAIR, flat=True)
    return out + face(mood, look, down)


# ---------------------------------------------------------------- people
def torso(who: str, arms: Arms, seated: bool = False) -> str:
    """Shoulders to hem (y -156 to -70, or to the ankles for the dress), with arms and hands."""
    cloth, dark = (RED, RED_D) if who == "hero" else (BLUE, BLUE_D)
    w, hem, hx = (38, -70, 46) if who == "hero" else (27, -70 if seated else -14, 50)
    out = path(f"M{-w} -146 Q0 -166 {w} -146 L{hx} {hem} Q0 {hem + 10} {-hx} {hem}Z", cloth)
    out += path(f"M{-hx + 1} {hem - 12} Q0 {hem - 2} {hx - 1} {hem - 12} L{hx} {hem} Q0 {hem + 10} {-hx} {hem}Z", GOLD, flat=True)
    if who == "hero":
        out += stroke("M-41 -102 Q0 -94 41 -102", HIDE_D, 8)
    out += path("M-14 -156 Q0 -132 14 -156Z", SKIN, flat=True) + f'<rect x="-10" y="-168" width="20" height="18" fill="{SKIN_D}"/>'
    for sgn, (cx, cy, hx_, hy) in zip((-1, 1), arms):
        d = f"M{sgn * (w - 8)} -138 Q{cx} {cy} {hx_} {hy}"
        out += stroke(d, dark, 23) + stroke(d, cloth, 18)
    return out + "".join(ell(a[2], a[3], 12, 12, SKIN) for a in arms)


def adult(x: float, y: float, s: float, who: str, mood: str, arms: Arms, pose: str = "stand", look: float = 0, down: float = 0,
          flip: bool = False, rot: float = 0, blown: bool = False, tilt: float = 0) -> str:
    """A grown-up facing us, 230 units tall standing. pose: stand, sit (cross-legged) or kneel."""
    shoe = HIDE_D
    drop, legs, over = 0, "", ""
    if pose == "sit":
        drop = 56
        over = stroke("M-24 -26 Q-84 -40 -80 -14 Q-40 -2 16 -10", HIDE, 25) + stroke("M24 -26 Q84 -40 80 -14 Q50 -6 20 -8", HIDE, 25) + ell(26, -9, 17, 9, shoe) + ell(-22, -7, 17, 9, shoe)
    elif pose == "kneel":
        drop = 44
        over = ell(-34, -20, 32, 20, HIDE) + ell(34, -20, 32, 20, HIDE)
    elif who == "hero":
        legs = stroke("M-20 -78 V-16 M20 -78 V-16", HIDE, 27) + ell(-23, -7, 21, 10, shoe) + ell(23, -7, 21, 10, shoe)
    else:
        legs = ell(-16, -5, 16, 8, shoe) + ell(16, -5, 16, 8, shoe)
    at = f'<g transform="translate(0 {drop - 190}) rotate({tilt})">'
    behind, top = f"{at}{hair_behind(who, blown)}</g>", f"{at}{head(who, mood, look, down, blown)}</g>"
    body = f'<g transform="translate(0 {drop})">{torso(who, arms, pose == "sit")}</g>'
    # hands on knees belong over the legs, so a kneeling body goes on top of them
    return group(x, y, s, behind + (legs + over + body if pose == "kneel" else legs + body + over) + top, flip, rot=rot)


def on_tummy(x: float, y: float, s: float, mood: str) -> str:
    """Glooscap flat on his tummy, chin in his hands, his long body stretching off to the left."""
    out = stroke("M-250 -30 Q-290 -40 -284 -98", HIDE, 27) + stroke("M-238 -22 Q-262 -36 -244 -90", HIDE, 27) + ell(-282, -106, 12, 20, HIDE_D) + ell(-240, -98, 12, 20, HIDE_D)
    out += stroke("M-160 -26 H-246", HIDE, 34)
    out += f'<g transform="translate(0 -84)">{ell(0, -4, 38, 40, HAIR)}</g>' + path("M20 -4 Q46 -70 -6 -84 Q-90 -76 -176 -56 Q-190 -26 -176 -4Z", RED) + path("M-164 -58 L-176 -56 Q-190 -26 -176 -4 L-162 -4 Q-174 -30 -164 -58Z", GOLD, flat=True)
    out += f'<g transform="translate(0 -84)">{head("hero", mood, 3)}</g>'
    arms = "M-40 -12 Q-62 -30 -31 -58 M40 -12 Q62 -30 31 -58"
    return group(x, y, s, out + stroke(arms, RED_D, 23) + stroke(arms, RED, 18) + ell(-30, -62, 11, 12, SKIN) + ell(30, -62, 11, 12, SKIN))


def sugar(x: float, y: float) -> str:
    return path(f"M{x - 13} {y + 8} L{x - 10} {y - 9} L{x + 5} {y - 13} L{x + 14} {y - 2} L{x + 9} {y + 11}Z", "#D98E3C", flat=True) + path(f"M{x - 10} {y - 9} L{x + 5} {y - 13} L{x + 1} {y - 1}Z", "#F6C77C", flat=True)


def baby(x: float, y: float, s: float, mood: str = "calm", hold: str = "suck", look: float = 0, down: float = 0, flip: bool = False) -> str:
    """Wasis, sitting on the floor facing us, about 140 units tall. hold: suck, lap, or up (crowing)."""
    out = path("M-26 -66 Q-50 -30 -46 -8 Q0 6 46 -8 Q50 -30 26 -66Z", "#EDB441")
    out += stroke("M-26 -14 Q-46 -14 -56 -10 M26 -14 Q46 -14 56 -10", SKIN, 21)
    for a in (-62, 62):
        out += ell(a, -14, 13, 17, SKIN) + ell(a, -10, 7, 8, "#E0AE86") + "".join(ell(a + i * 5.4, -31 + abs(i) * 2, 3.2, 3.6, SKIN) for i in (-2, -1, 0, 1, 2))
    brow = f'<g transform="translate(0 -94) scale(1.28)">{ell(-32, 4, 6, 7, SKIN) + ell(32, 4, 6, 7, SKIN) + ell(0, 0, 33, 31, SKIN)}'
    brow += path("M-29 -14 Q-22 -34 0 -34 Q22 -34 29 -14 Q12 -25 0 -23 Q-14 -25 -29 -14Z", HAIR, flat=True) + stroke("M0 -31 q-4 -14 6 -15 q9 1 4 9", HAIR, 4.5) + face(mood, look, down) + "</g>"
    left, right = {"suck": ((-34, -26), (17, -62)), "lap": ((-24, -24), (24, -24)), "up": ((-66, -112), (66, -112))}[hold]
    arm = f"M-26 -54 Q-52 -48 {left[0]} {left[1]} M26 -54 Q{54 if hold == 'suck' else 52} -44 {right[0]} {right[1]}"
    out += brow + stroke(arm, "#C98F2B", 19) + stroke(arm, "#EDB441", 15)
    out += sugar(*((8, -69) if hold == "suck" else (right[0] + 2, right[1] - 9))) + ell(*left, 10, 10, SKIN) + ell(*right, 10, 10, SKIN)
    return group(x, y, s, out, flip)


def giant(x: float, y: float, s: float, col: str, dark: str) -> str:
    """A big mossy boulder of a giant, running off to the right and looking back."""
    out = stroke("M-26 -50 Q-50 -30 -78 -26 M24 -50 Q60 -40 62 -8", dark, 32) + ell(-84, -30, 13, 19, dark) + ell(70, -7, 22, 11, dark)
    out += path("M-56 -64 Q-74 -150 -20 -166 Q50 -176 62 -110 Q66 -60 40 -38 Q-20 -26 -56 -64Z", col) + path("M-40 -152 Q-4 -196 48 -150 Q30 -138 16 -150 Q0 -136 -12 -150 Q-26 -138 -40 -152Z", "#7F9A4E")
    out += stroke("M-44 -96 Q-84 -108 -92 -146 M48 -92 Q86 -98 98 -132", dark, 25)
    out += "".join(ell(a, -116, 13, 13, "#fff") + ell(a - 5, -115, 6, 6, INK) for a in (-24, 12)) + ell(-6, -82, 10, 13, "#5A2B2B") + stroke("M-40 -134 L-20 -138 M8 -138 L28 -134", dark, 5)
    return group(x, y, s, out)


# ---------------------------------------------------------------- outdoors
def spruce(x: float, y: float, s: float = 1, col: str = SPRUCE, rot: float = 0) -> str:
    out = stroke("M0 0 V-40", "#5E4431", 16)
    for i, (w, b) in enumerate(((62, -24), (50, -78), (36, -130))):
        out += path(f"M{-w} {b} L0 {b - 92 + i * 6} L{w} {b} Q{w / 2} {b - 10} 0 {b + 2} Q{-w / 2} {b - 10} {-w} {b}Z", col) + path(f"M0 {b - 92 + i * 6} L{w} {b} Q{w / 2} {b - 10} 0 {b + 2}Z", "#0E2A26", flat=True).replace("/>", ' opacity=".18"/>')
    return group(x, y, s, out, rot=rot)


def broadleaf(x: float, y: float, s: float, col: str, birch: bool = False) -> str:
    trunk = stroke("M0 0 V-120", "#F7F2E6" if birch else "#6B4A34", 17) + (stroke("M-7 -22 h7 M1 -46 h7 M-7 -66 h6 M0 -84 h7", "#4A4038", 3) if birch else "")
    return group(x, y, s, trunk + ell(-34, -128, 40, 36, col) + ell(34, -132, 42, 38, col) + ell(0, -168, 46, 42, col) + ell(-14, -176, 22, 15, "#fff", .18))


def leaf(x: float, y: float, s: float, col: str, rot: float = 0) -> str:
    """A maple leaf, folded down the middle."""
    half = "M0 16 L{0}8 12 L{0}20 14 L{0}16 4 L{0}28 -4 L{0}18 -8 L{0}18 -18 L{0}8 -12 L0 -30Z"
    return group(x, y, s, path(half.format("-"), col, flat=True) + path(half.format(""), col, flat=True) + path(half.format(""), "#fff", flat=True).replace("/>", ' opacity=".22"/>') + stroke("M0 -20 V28", "#8E3B1E", 2.6), rot=rot)


def canoe(x: float, y: float, s: float = 1) -> str:
    d = "M-118 -46 Q-104 -30 -60 -26 H60 Q104 -30 118 -46 Q122 -6 78 0 H-78 Q-122 -6 -118 -46Z"
    return group(x, y, s, path(d, "#E6CFA4") + stroke("M-114 -40 Q-100 -26 -60 -23 H60 Q100 -26 114 -40", POLE, 6) + stroke("M-50 -20 V-3 M0 -20 V-2 M50 -20 V-3", POLE, 2.6))


def wigwam(x: float, y: float, s: float = 1, inside: str = "") -> str:
    """A domed birchbark wigwam: overlapping sheets of bark, seams, a dark doorway."""
    out = path("M-190 0 Q-196 -236 0 -244 Q196 -236 190 0Z", BARK)
    out += path("M-190 0 Q-192 -84 -170 -128 Q-90 -108 0 -112 Q90 -108 170 -128 Q192 -84 190 0Z", "#E9DCC6") + path("M-170 -128 Q-140 -186 -96 -216 Q0 -196 96 -216 Q140 -186 170 -128 Q90 -106 0 -110 Q-90 -106 -170 -128Z", BARK)
    out += stroke("M-60 -206 L-66 -112 M70 -208 L64 -112 M-120 -120 L-128 -4 M118 -120 L128 -4", BARK_D, 3.4)
    out += stroke("M-150 -60 h18 M-104 -84 h20 M-100 -30 h16 M84 -66 h18 M146 -44 h16 M92 -24 h20 M-120 -156 h18 M-30 -150 h22 M20 -172 h18 M100 -150 h18 M-20 -220 h20 M30 -226 h14", "#8D7B68", 3.4)
    return group(x, y, s, out + path("M-52 0 V-84 Q0 -134 52 -84 V0Z", "#4A3022") + inside + stroke("M-54 0 V-84 Q0 -134 54 -84 V0", POLE, 9))


def shore(near: str = "#8FAE58", far: str = SPRUCE, lake: str = LAKE) -> list[str]:
    """Far spruce hills, a lake, and the near bank."""
    return [torn("M-20 330 Q90 262 230 312 Q380 250 540 308 Q690 262 820 316 V640 H-20Z", far), torn("M-20 382 Q400 366 820 384 V640 H-20Z", lake),
            stroke("M80 418 h70 M300 408 h90 M560 424 h80 M690 404 h50", LAKE_L, 5), torn("M-20 474 Q200 440 420 462 Q640 484 820 452 V640 H-20Z", near)]


def stars(pts: list[tuple[int, int]]) -> str:
    return "".join(ell(a, b, 3, 3, "#FFF3C4") for a, b in pts)


def star(x: float, y: float, r: float, col: str = "#FFE07A") -> str:
    return path(f"M{x} {y - r} L{x + r * .28} {y - r * .28} L{x + r} {y} L{x + r * .28} {y + r * .28} L{x} {y + r} L{x - r * .28} {y + r * .28} L{x - r} {y} L{x - r * .28} {y - r * .28}Z", col, flat=True)


def word(x: float, y: float, text: str, size: int = 44, col: str = "#8A2B1E", rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


def bird(x: float, y: float, s: float, flip: bool = False) -> str:
    out = path("M-20 -8 L-42 -20 L-38 0Z", "#3C3A3A") + ell(0, -12, 24, 17, "#F4CB3F") + ell(18, -26, 14, 13, "#F4CB3F") + path("M30 -30 L44 -25 L30 -20Z", "#E07B2E", flat=True) + ell(22, -28, 2.6, 2.6, INK)
    return group(x, y, s, out + path("M-18 -18 Q4 -24 8 -8 Q-8 2 -18 -18Z", "#3C3A3A", flat=True), flip)


def note(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, stroke("M8 0 V-40 q16 4 18 18", "#2F6C96", 5) + ell(0, 0, 10, 7.5, "#2F6C96"), shadow=False)


# ---------------------------------------------------------------- indoors
def doorway(x: float, y: float, s: float, time: str = "day") -> str:
    """The open doorway, with the lake outside by day or by night."""
    sky, hill, water, bank = {"day": ("#A9DAE8", SPRUCE, LAKE, "#A6BE63"), "gold": ("#F9D590", "#5E7F58", "#7FB0BA", "#C4B658"), "night": ("#26346A", "#1D3A44", "#3F6390", "#35584A")}[time]
    arch = "M-84 0 V-170 Q-80 -250 0 -254 Q80 -250 84 -170 V0Z"
    out = path(arch, sky) + (ell(28, -196, 19, 19, "#FFF3C4") + stars([(-40, -200), (-10, -224), (-50, -160), (56, -160)]) if time == "night" else "")
    out += path("M-84 -118 L-60 -146 L-44 -122 L-20 -156 L2 -124 L28 -150 L50 -122 L66 -142 L84 -116 V-80 H-84Z", hill, flat=True) + f'<rect x="-84" y="-104" width="168" height="64" fill="{water}"/>' + path("M-84 -50 Q0 -66 84 -48 V0 H-84Z", bank, flat=True)
    return group(x, y, s, out + stroke("M-88 0 V-170 Q-84 -256 0 -260 Q84 -256 88 -170 V0", POLE, 15), shadow=False)


def indoors(wall: str = "#DDAE72", seam: str = "#B98349", floor: str = "#A9794B", pole: str = POLE, floor_y: int = 452) -> list[str]:
    """Inside the wigwam: warm bark walls, bent poles meeting overhead, a floor."""
    ribs = " ".join(f"M{a} 480 Q{a + (400 - a) * .06:g} 130 {400 + (a - 400) * .42:g} -30" for a in (-70, 90, 250, 550, 710, 870))
    marks = " ".join(f"M{a} {b} h{24 + a % 13}" for a, b in ((30, 220), (130, 330), (190, 110), (320, 60), (300, 290), (430, 150), (470, 340), (600, 90), (620, 270), (740, 190), (752, 360), (160, 214), (390, 236)))
    return [f'<rect width="800" height="600" fill="{wall}"/>', stroke("M-10 176 Q400 120 810 176 M-10 326 Q400 290 810 326", seam, 4), stroke(marks, seam, 4), stroke(ribs, pole, 14),
            stroke("M-10 90 Q400 24 810 90 M-10 254 Q400 206 810 254", pole, 9), torn(f"M-20 {floor_y} Q200 {floor_y - 14} 420 {floor_y} Q640 {floor_y + 12} 820 {floor_y - 6} V640 H-20Z", floor, "#F0D9B4")]


def rug(x: float, y: float, rx: float, col: str = "#7C9A6A") -> str:
    """A plain mat for Baby to sit on, in a patch of sun."""
    return ell(x, y, rx + 46, rx * .24 + 16, "#FFE7A3", .45) + ell(x, y, rx, rx * .24, col)


def fire(x: float, y: float, s: float) -> str:
    out = ell(0, -40, 150, 130, "#FFC861", .1) + ell(0, -40, 96, 90, "#FFC861", .16) + stroke("M-44 -4 L44 -16 M-44 -16 L44 -4", "#5E3E28", 15)
    out += path("M-36 -12 Q-44 -56 -20 -74 Q-18 -56 -8 -58 Q-10 -100 14 -116 Q12 -84 28 -66 Q46 -40 34 -12Z", "#E8752E") + path("M-18 -12 Q-22 -40 -4 -56 Q2 -44 10 -46 Q24 -28 16 -12Z", "#FFD460", flat=True)
    return group(x, y, s, out + "".join(ell(a, 2, 15, 10, c) for a, c in ((-56, "#8E8A86"), (-28, "#A5A09A"), (0, "#8E8A86"), (28, "#A5A09A"), (56, "#8E8A86"))))


# ---------------------------------------------------------------- pages
svg(1, "Glooscap and the Baby",
    "Beside a lake with red and gold maple trees, the huge hero Glooscap, in a red tunic, kneels down with his hands on his knees and looks at one tiny baby. The baby sits on a mat in a golden smock, sucking a lump of maple sugar.", DAY,
    [sun(700, 84, 40), cloud(560, 130, .7)] + shore() + [broadleaf(752, 486, 1.15, MAPLES[0]), broadleaf(506, 474, .75, MAPLES[2], True), spruce(40, 480, 1.1), rug(612, 560, 104),
     adult(270, 590, 2.55, "hero", "smile", KNEES, "kneel", look=3, down=2.4, tilt=5), baby(612, 566, 1.2, look=-2.6, down=-2), leaf(470, 100, .9, MAPLES[1], 24), leaf(640, 250, .8, MAPLES[0], -30), leaf(462, 566, .8, MAPLES[2], 60)])

svg(2, "As tall as the trees",
    "Glooscap, a giant of a man with long dark hair and a red tunic, stands behind a row of spruce trees with his hands on his hips. The trees only reach his waist. A birchbark canoe rests by the lake.", DAY,
    [sun(110, 90, 42), cloud(640, 90, 1), cloud(196, 210, .7), torn("M-20 330 Q200 270 400 310 Q620 260 820 320 V640 H-20Z", "#6E9C86"), adult(420, 640, 2.65, "hero", "smile", HIPS),
     torn("M-20 440 Q200 412 420 436 Q640 412 820 436 V640 H-20Z", "#5D8A5A")]
    + [spruce(a, b, c, d) for a, b, c, d in ((40, 474, .95, SPRUCE), (136, 480, .8, SPRUCE_D), (226, 474, .7, SPRUCE), (318, 484, .62, SPRUCE_D), (420, 482, .56, SPRUCE), (520, 484, .62, SPRUCE_D), (612, 476, .74, SPRUCE), (700, 482, .84, SPRUCE_D), (780, 476, .95, SPRUCE))]
    + [torn("M-20 496 Q400 478 820 496 V640 H-20Z", LAKE), stroke("M80 536 h80 M520 530 h70 M640 566 h90 M330 580 h70", LAKE_L, 5), canoe(250, 570, 1)])

svg(3, "Three stompy giants",
    "Glooscap, in his red tunic, stands on the left with his hands on his hips and smiles. Three big mossy stone giants run away from him over the hills, looking back with round eyes.", GOLDEN,
    [sun(400, 96, 42), torn("M-20 330 Q200 250 420 300 Q640 240 820 296 V640 H-20Z", "#B9A24E"), spruce(330, 330, .6), giant(712, 306, .66, "#8C8F94", "#6D7078"), torn("M-20 420 Q240 380 480 408 Q680 372 820 400 V640 H-20Z", "#9A9A45"),
     giant(470, 420, .86, "#A08E80", "#7E6C60"), torn("M-20 520 Q300 480 520 504 Q700 516 820 492 V640 H-20Z", "#7C8E3E"), giant(672, 578, 1.1, "#80909A", "#5F6E78"), adult(170, 588, 2.05, "hero", "grin", HIPS),
     stroke("M376 392 h-30 M368 412 h-24 M556 546 h-34 M552 566 h-26", "#FFF6E2", 7)])

svg(4, "The wind in the night",
    "At night the wind blows in big white swirls and bends the spruce trees over. Glooscap stands still in the middle with his hands on his hips, his long hair streaming sideways. Three puffs of coloured smoke float around him.", NIGHT,
    [stars([(60, 60), (180, 40), (330, 70), (520, 40), (690, 90), (760, 50), (620, 170), (90, 190)]), ell(706, 92, 38, 38, "#FFF3C4"), torn("M-20 420 Q200 370 420 400 Q640 370 820 410 V640 H-20Z", "#35586A"),
     spruce(90, 486, 1.25, "#2A5552", -15), spruce(226, 456, .8, "#23464A", -15), spruce(590, 456, .85, "#23464A", -15), spruce(740, 490, 1.3, "#2A5552", -15), torn("M-20 500 Q300 466 520 486 Q680 500 820 478 V640 H-20Z", "#294A48"),
     adult(410, 586, 2.0, "hero", "calm", HIPS, blown=True), *[group(a, b, c, ell(-20, 4, 22, 20, k) + ell(18, 6, 24, 20, k) + ell(0, -14, 24, 22, k) + star(0, -4, 13, "#FFF6D8")) for a, b, c, k in ((160, 548, 1.1, "#8E6BB0"), (590, 552, 1.0, "#4FA095"), (706, 566, 1.15, "#D77A8C"))],
     stroke("M790 210 Q660 170 560 214 Q520 232 526 200 Q540 172 566 192 M780 296 Q660 270 556 306 M250 96 Q170 66 80 108 Q36 130 50 90 Q70 66 94 88 M250 330 Q150 300 30 336", "#EAF1FA", 9, .9)])

svg(5, "Who can beat me?",
    "By the lake, Glooscap in his red tunic holds both arms up in the air. A woman with two braids and a blue dress laughs and points to a birchbark wigwam, where a tiny baby sits in the doorway.", DAY,
    [cloud(420, 70, .8)] + shore("#A3B255") + [broadleaf(776, 470, 1.0, MAPLES[1]), broadleaf(30, 480, 1.0, MAPLES[0], True), wigwam(610, 520, .94, baby(0, -4, .5, look=-2)), adult(200, 588, 1.95, "hero", "grin", UP),
     adult(416, 584, 1.25, "woman", "happy", ((-60, -108, -40, -74), (62, -120, 88, -112)))])

svg(6, "The mighty Wasis",
    "One small round baby sits on a green mat in a beam of sunshine, sucking a lump of maple sugar. He wears a golden smock, his toes point up, and he looks perfectly calm.", DAY,
    indoors() + [path("M400 -40 L-60 640 H190Z M400 -40 L330 640 H470Z M400 -40 L610 640 H860Z", "#FFE9A8", flat=True).replace("/>", ' opacity=".38"/>'), rug(400, 548, 270), baby(400, 566, 3.35, "calm")])

svg(7, "A great big smile",
    "Glooscap lies flat on his tummy on the wigwam floor, chin in his hands, with a huge toothy grin. The baby sits on his mat, smiles back and holds his maple sugar.", DAY,
    indoors("#E3B878") + [doorway(170, 456, 1.05), rug(672, 544, 104), on_tummy(462, 580, 1.46, "grin"), baby(672, 554, 1.4, "smile", "lap", look=-3)])

svg(8, "Like a summer bird",
    "Glooscap kneels in the wigwam with his arms held wide and sings, while yellow birds perch on his hands and blue notes float in the air. The baby on the mat listens and sucks his maple sugar.", DAY,
    indoors("#D9B07E", "#B58A58", "#A67C50") + [doorway(690, 458, 1.0), rug(124, 546, 94), adult(484, 590, 2.1, "hero", "sing", WIDE, "kneel", tilt=-5), bird(250, 352, 1.1), bird(718, 352, 1.1, True), bird(330, 110, .9),
     note(560, 130, 1.2), note(130, 230, 1.2), note(230, 180, 1), baby(124, 556, 1.25, "calm", look=3, down=-2)])

svg(9, "A voice like thunder",
    "The wigwam has gone dark. Glooscap stands up as tall as the roof, arms high, and shouts with his mouth wide open. Down by his feet the tiny baby looks up at him with round eyes.", NIGHT,
    indoors("#6E5B78", "#54446A", "#4F4258", "#3F3148") + [path("M680 60 L600 210 H652 L610 340 L752 170 H692 L756 60Z", "#F6C94A", True), path("M60 60 L18 170 H52 L26 260 L118 136 H78 L118 60Z", "#F6C94A", True),
     rug(634, 552, 90, "#6C8A78"), adult(334, 594, 2.1, "hero", "shout", UP, look=2, down=2), word(334, 66, "COME HERE!", 50), baby(634, 560, 1.05, "oh", "lap", look=-3, down=-3)])

svg(10, "Waaah!",
    "The baby cries with his mouth wide open and big blue tears flying out. Behind him, Glooscap claps his hands over his ears.", DAY,
    indoors("#D8A070", "#B47A4C", "#9A6B48") + [adult(158, 548, 1.75, "hero", "oh", ((-92, -140, -40, -186), (92, -140, 40, -186)), look=3), rug(542, 552, 216), baby(542, 570, 2.7, "cry", "lap"),
     *[path(f"M{a} {b} q{-c} {c * 1.2} 0 {c * 1.7} q{c} {-c * .5} 0 {-c * 1.7}Z", "#5FB4DC", flat=True).replace("/>", f' transform="rotate({r} {a} {b})"/>') for a, b, c, r in ((404, 250, 34, 60), (376, 320, 28, 50), (402, 386, 24, 30), (690, 250, 34, -60), (718, 320, 28, -50), (690, 386, 24, -30))],
     word(560, 106, "WAAAH!", 78, "#2F6C96", -4)])

svg(11, "The grandest magic",
    "The wigwam glows deep blue and purple. Glooscap lifts his arms and stars, maple leaves and two shining fish whirl in the air around him. The baby holds up his arms and laughs.", NIGHT,
    indoors("#3B3F80", "#5459A0", "#3C3566", "#2B2B5C") + [ell(400, 250, 330, 240, "#8E6BC0", .3), ell(400, 250, 230, 180, "#D98BC0", .25), stroke("M130 330 Q40 120 260 70 Q520 10 670 130 Q770 240 660 360", "#FFE07A", 7, .8), stroke("M190 300 Q130 150 300 116 M620 300 Q690 200 580 124", "#7FE0D0", 6, .8),
     adult(340, 550, 1.9, "hero", "sing", UP), *[star(a, b, c) for a, b, c in ((130, 90, 28), (690, 96, 30), (250, 44, 18), (560, 60, 20), (60, 250, 20), (744, 270, 24), (150, 420, 18), (752, 430, 18))],
     leaf(90, 170, 1.2, MAPLES[0], -30), leaf(262, 110, .9, MAPLES[2], 20), leaf(610, 210, 1.2, MAPLES[1], 40), leaf(730, 180, 1.1, MAPLES[0], -20), leaf(100, 330, 1.1, MAPLES[1], 60),
     *[group(a, b, 1.1, path("M-34 0 Q0 -28 34 0 Q0 28 -34 0Z M-28 0 L-52 -18 L-52 18Z", "#8FE3DC") + ell(18, -4, 3.4, 3.4, INK) + stroke("M2 -9 q-7 9 0 18", "#3F9FA0", 3), f, rot=r) for a, b, f, r in ((680, 340, True, 24), (160, 270, False, -24))],
     rug(620, 556, 110), baby(620, 568, 1.3, "happy", "up")])

svg(12, "Baby wins",
    "Glooscap lies flat on his back across the wigwam floor with his eyes shut and his arms flung out. Next to him the baby sits on his mat with both arms up, laughing, his maple sugar in one hand.", GOLDEN,
    indoors("#EDC07A", "#C9924E", "#B98550", floor_y=392) + [doorway(170, 392, .95, "gold"), rug(640, 526, 126), adult(30, 476, 1.75, "hero", "asleep", ((-74, -122, -78, -186), (62, -118, 60, -84)), rot=90),
     baby(640, 538, 1.75, "happy", "up"), word(620, 170, "Goo! Goo!", 58, rot=-4)])

svg(13, "Goo",
    "Night has come. In the firelight Glooscap sits cross-legged on the floor and smiles down at the baby, who sleeps sitting up on his mat. The woman in the blue dress sits on the other side, and the moon shines in at the door.", NIGHT,
    indoors("#A9683F", "#87502F", "#6E4630", "#5E3B27") + [doorway(500, 456, 1.3, "night"), fire(66, 560, .8), rug(510, 562, 80, "#6C8A5E"),
     adult(270, 580, 1.65, "hero", "smile", ((-74, -104, -46, -68), (74, -104, 46, -68)), "sit", look=3, down=3, tilt=6), adult(706, 580, 1.2, "woman", "smile", ((-56, -100, -26, -66), (56, -100, 26, -66)), "sit", look=-3, down=2, tilt=-6), baby(510, 570, 1.15, "asleep", "lap")])
