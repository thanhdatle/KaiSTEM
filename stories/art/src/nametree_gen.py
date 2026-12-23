#!/usr/bin/env python3
"""Generates the 13 Name-of-the-Tree flip-book SVGs.

Usage: python3 nametree_gen.py <output-dir>
Name rule: the tree's name, U-wun-ge-le-ma, is drawn as five coloured stars. A row of five means the
name is remembered; scattered stars mean it has flown out of somebody's head.
Animal rule: the hare is sandy with long ears, there are two dark buffaloes, the tortoise has an ochre
shell and a yellow-green face.
"""
import math
import sys
from functools import partial

from paper import CHEEK, INK, LIP, beast, burst, cloud, ell, group, path, person, stroke, sun, tufts, write_svg

svg = partial(write_svg, sys.argv[1], "nametree")
DAY = [(0, "#6FBDEB"), (1, "#FDF0C4")]
HOT = [(0, "#F7A94B"), (.55, "#FFD277"), (1, "#FFF0BE")]
MORN = [(0, "#A9D4EE"), (.6, "#FFE0C2"), (1, "#FFF3D0")]
EVE = [(0, "#7B6FB0"), (.5, "#F29A86"), (1, "#FFD08A")]
GOLD, GOLD_D, GOLD_L = "#E9B44C", "#C08A2C", "#F6D27C"
SHELL, SHELL_D, SHELL_L = "#B9772F", "#80501E", "#E5AD52"
TSKIN, TSKIN_D = "#B9C95B", "#8A9C3A"
HARE, HARE_D, HARE_L = "#C99A66", "#9C7043", "#F6E3C5"
BUF, BUF_D, BUF_L, HORN = "#5B4A46", "#3F322F", "#8C7570", "#E8D9B5"
STARS = ("#E8433F", "#F58A1F", "#FFD21F", "#35A862", "#8C4FC0")
FRUIT = ("#E8333F", "#FF8A1F", "#FFCE1F", "#D92F86", "#7C3FB5")


# ---------------------------------------------------------------- the name
def star(x: float, y: float, r: float, col: str, rot: float = 0) -> str:
    pts = []
    for i in range(10):
        a = math.radians(i * 36 - 90 + rot)
        q = r if i % 2 == 0 else r * .5
        pts.append(f"{x + q * math.cos(a):.1f} {y + q * math.sin(a):.1f}")
    return f'<path d="M{" L".join(pts)}Z" fill="{col}" stroke="#fff" stroke-width="{r * .2:.1f}" stroke-linejoin="round"/>'


def name_row(x: float, y: float, r: float = 22, gap: float = 54, arc: float = 16) -> str:
    """Five stars in a gentle arch, centred on (x, y): the whole name, safe and sound."""
    return "".join(star(x + (i - 2) * gap, y + abs(i - 2) ** 2 * arc / 4, r, c) for i, c in enumerate(STARS))


def name_lost(pts: list, r: float = 21) -> str:
    return "".join(star(a, b, r, c, rot) for (a, b, rot), c in zip(pts, STARS))


# ---------------------------------------------------------------- tortoise
def eyes(cx: float, cy: float, dx: float, r: float, mood: str, look: float = 0) -> str:
    if mood in ("happy", "munch"):
        return stroke(f"M{cx - dx - r} {cy + 2} q{r} {-r * 1.2} {2 * r} 0 M{cx + dx - r} {cy + 2} q{r} {-r * 1.2} {2 * r} 0", INK, 3.6)
    return "".join(ell(a, cy, r, r * 1.1, "#fff") + ell(a + look, cy + 1, r * .62, r * .7, INK) + ell(a + look + 2, cy - 2, r * .24, r * .24, "#fff") for a in (cx - dx, cx + dx))


def mouth(x: float, y: float, mood: str) -> str:
    if mood in ("talk", "happy"):
        return path(f"M{x - 13} {y} Q{x} {y + 3} {x + 13} {y} Q{x + 10} {y + 17} {x} {y + 17} Q{x - 10} {y + 17} {x - 13} {y}Z", LIP)
    if mood == "oh":
        return ell(x, y + 7, 6, 8, LIP)
    if mood == "munch":
        return ell(x, y + 6, 8, 6, LIP)
    return stroke(f"M{x - 12} {y + 2} q12 12 24 0", LIP, 3.4)


def t_head(x: float, y: float, mood: str, look: float = 0) -> str:
    out = ell(x, y, 40, 37, TSKIN) + ell(x - 14, y - 27, 9, 5, TSKIN_D, .6) + ell(x + 10, y - 30, 7, 4, TSKIN_D, .6)
    out += ell(x - 24, y + 11, 9, 6, CHEEK, .6) + ell(x + 26, y + 11, 9, 6, CHEEK, .6)
    out += eyes(x + 2, y - 7, 14, 11.5, mood, look) + ell(x - 3, y + 9, 1.8, 1.8, TSKIN_D) + ell(x + 8, y + 9, 1.8, 1.8, TSKIN_D)
    return out + mouth(x + 2, y + 15, mood)


def shell() -> str:
    out = path("M-98 -42 Q-92 -146 -6 -150 Q80 -146 86 -42 Q-6 -20 -98 -42Z", SHELL)
    out += "".join(path(d, SHELL_L) for d in (
        "M-30 -132 L14 -132 L30 -106 L10 -80 L-28 -80 L-46 -106Z", "M-80 -96 L-58 -102 L-44 -80 L-58 -58 L-86 -58Z",
        "M46 -102 L68 -94 L74 -58 L48 -56 L34 -80Z", "M-36 -66 L16 -66 L30 -46 L-48 -46Z"))
    out += stroke("M-30 -132 L-52 -144 M14 -132 L30 -146 M30 -106 L46 -102 M-46 -106 L-58 -102 M10 -80 L16 -66 M-28 -80 L-36 -66 M34 -80 L10 -80 M-44 -80 L-28 -80", SHELL_D, 4)
    return out + stroke("M-98 -42 Q-6 -18 86 -42", SHELL_D, 15) + stroke("M-92 -45 Q-6 -24 80 -45", "#F3C977", 4)


def tortoise(x: float, y: float, s: float = 1, mood: str = "smile", flip: bool = False, look: float = 3, walk: bool = False, rot: float = 0) -> str:
    """Side view facing right, big face turned to us. About 260 wide and 175 tall; origin under the shell."""
    step = 12 if walk else 0
    leg = lambda a, b, c: stroke(f"M{a} -44 L{b} -13", c, 34) + ell(b + 4, -9, 21, 10, c) + stroke(f"M{b + 8} -7 v6 M{b + 18} -9 v6", "#F4EFC8", 3)
    out = stroke("M-96 -44 L-122 -30", TSKIN_D, 13)
    out += leg(-52, -52 + step, TSKIN_D) + leg(36, 36 - step, TSKIN_D) + leg(-72, -74 - step, TSKIN) + leg(56, 60 + step, TSKIN)
    out += stroke("M62 -54 Q100 -52 108 -96", TSKIN, 36)
    face = t_head(117, -112, mood, look)
    return group(x, y, s, out + shell() + face, flip, rot=rot)


def tortoise_back(x: float, y: float, s: float = 1, mood: str = "smile", rot: float = 0) -> str:
    """Tipped over onto his shell, feet waving in the air, face the right way up."""
    out = "".join(stroke(f"M{a} -68 Q{a + b} -104 {c} {d}", TSKIN, 32) + ell(c, d, 20, 15, TSKIN) + stroke(f"M{c - 8} {d - 11} v-7 M{c + 3} {d - 13} v-7", "#F4EFC8", 3)
                  for a, b, c, d in [(-68, -34, -104, -130), (-32, -12, -54, -152), (12, 8, 20, -152), (48, 24, 80, -132)])
    out += path("M-104 -66 Q-92 14 -6 10 Q78 8 88 -66Z", SHELL) + stroke("M-78 -40 L-48 -20 L-52 2 M-48 -20 L-10 -26 L-6 8 M-10 -26 L28 -16 L34 2 M28 -16 L60 -40", SHELL_D, 5)
    out += path("M-104 -66 Q-8 -92 88 -66 Q-8 -44 -104 -66Z", "#F0D38A") + stroke("M-60 -70 v12 M-20 -76 v18 M22 -74 v18 M56 -70 v12", "#CFA75A", 4)
    out += stroke("M66 -58 Q96 -44 112 -48", TSKIN, 34)
    return group(x, y, s, out + t_head(120, -52, mood, 0), rot=rot)


# ---------------------------------------------------------------- hare
def hare_head(mood: str, look: float = 0) -> str:
    out = "".join(path(f"M{a * 6} -26 Q{a * 4} -108 {a * 26} -112 Q{a * 46} -106 {a * 28} -22Z", HARE) + path(f"M{a * 14} -34 Q{a * 13} -96 {a * 26} -100 Q{a * 36} -94 {a * 24} -32Z", "#F2A99A") + ell(a * 24, -105, 9, 8, "#4A3527") for a in (-1, 1))
    out += ell(0, 0, 40, 36, HARE) + ell(0, 14, 25, 18, HARE_L) + ell(-27, 10, 7, 5, CHEEK, .45) + ell(27, 10, 7, 5, CHEEK, .45)
    out += eyes(0, -7, 15, 10, mood, look)
    if mood == "oh":
        out += ell(0, 24, 7, 8, LIP)
    elif mood in ("talk", "happy", "munch"):
        out += path("M-10 18 Q0 21 10 18 Q8 32 0 32 Q-8 32 -10 18Z", LIP)
    elif mood == "hmm":
        out += stroke("M-9 25 q9 -7 18 0", INK, 3)
    else:
        out += stroke("M-10 18 q5 7 10 0 q5 7 10 0", INK, 3)
    out += path("M-7 8 H7 Q5 15 0 16 Q-5 15 -7 8Z", "#8E4A44")
    out += stroke("M-22 12 L-52 6 M-22 18 L-50 22 M22 12 L52 6 M22 18 L50 22", "#FFF8EA", 2.2)
    if mood == "hmm":
        out += stroke("M-25 -20 L-10 -25 M25 -20 L10 -25", INK, 3)
    return out


def hare(x: float, y: float, s: float = 1, mood: str = "smile", arms: str = "down", look: float = 0, flip: bool = False, rot: float = 0) -> str:
    """Sitting up and facing us, about 225 units tall."""
    out = ell(38, -30, 16, 16, HARE_L)
    out += path("M-28 -108 Q-54 -40 -44 -10 Q0 4 44 -10 Q54 -40 28 -108Z", HARE) + ell(0, -56, 22, 36, HARE_L)
    out += ell(-42, -28, 24, 26, HARE) + ell(42, -28, 24, 26, HARE) + ell(-40, -8, 31, 11, HARE) + ell(40, -8, 31, 11, HARE)
    out += stroke("M-60 -8 v5 M-50 -7 v5 M50 -7 v5 M60 -8 v5", HARE_D, 2.4)
    hands = {"down": [(-12, -44), (12, -44)], "up": [(-62, -140), (62, -140)], "ear": [(-14, -44), (58, -172)], "chin": [(-14, -48), (16, -104)]}[arms]
    for sg, (a, b) in zip((-1, 1), hands):
        arm = f"M{sg * 22} -92 Q{(sg * 22 + a) / 2 + sg * 18:g} {(b - 92) / 2 + 6:g} {a} {b}"
        out += stroke(arm, HARE_D, 19) + stroke(arm, HARE, 14) + ell(a, b, 11, 11, HARE_L)
    return group(x, y, s, out + f'<g transform="translate(0 -132)">{hare_head(mood, look)}</g>', flip, rot=rot)


# ---------------------------------------------------------------- buffalo
def buf_head(mood: str, look: float = 0) -> str:
    out = "".join(path(f"M{a * 34} -12 Q{a * 76} -22 {a * 80} 2 Q{a * 60} 20 {a * 34} 8Z", BUF) + ell(a * 58, -2, 14, 7, "#C9928A") for a in (-1, 1))
    out += path("M-42 -34 Q-46 44 0 58 Q46 44 42 -34 Q0 -54 -42 -34Z", BUF)
    out += "".join(stroke(f"M{a * 6} -44 Q{a * 46} -60 {a * 66} -30 Q{a * 92} -18 {a * 88} -66", HORN, 17) + stroke(f"M{a * 88} -54 L{a * 88} -68", "#B8A278", 9) for a in (-1, 1))
    out += ell(-19, -43, 23, 13, "#CDBB94") + ell(19, -43, 23, 13, "#CDBB94")
    out += ell(0, 30, 33, 24, BUF_L) + ell(-13, 26, 5, 7, BUF_D) + ell(13, 26, 5, 7, BUF_D)
    out += eyes(0, -9, 19, 10, mood, look)
    if mood in ("talk", "oh", "happy", "munch"):
        out += ell(0, 44, 12, 8, "#5A2028")
    else:
        out += stroke("M-12 47 q12 -9 24 0" if mood == "hmm" else "M-12 43 q12 8 24 0", BUF_D, 3.4)
    if mood == "hmm":
        out += stroke("M-31 -23 L-12 -29 M31 -23 L12 -29", "#F1E4D2", 3.4)
    return out


def buffalo(x: float, y: float, s: float = 1, mood: str = "smile", flip: bool = False, look: float = 0, rot: float = 0) -> str:
    """Side body facing right, head turned to us. About 250 wide, 210 tall."""
    leg = lambda a, c: stroke(f"M{a} -80 V-12", c, 30) + f'<rect x="{a - 17}" y="-16" width="34" height="16" rx="5" fill="#2A2220"/>'
    out = stroke("M-106 -118 Q-136 -96 -128 -52", BUF_D, 9) + ell(-127, -44, 10, 16, "#2A2220")
    out += leg(-52, BUF_D) + leg(34, BUF_D) + leg(-80, BUF) + leg(62, BUF)
    out += path("M-110 -100 Q-108 -156 -40 -150 Q20 -176 70 -148 Q102 -110 82 -68 Q-10 -46 -96 -64 Q-112 -74 -110 -100Z", BUF)
    out += ell(-20, -76, 62, 15, BUF_L, .45)
    return group(x, y, s, out + f'<g transform="translate(78 -138)">{buf_head(mood, look)}</g>', flip, rot=rot)


def eland(x: float, y: float, s: float = 1, mood: str = "smile") -> str:
    """Only used in the crowd: a fawn antelope with straight twisted horns, facing us."""
    coat, dk = "#C9A06C", "#8C6A42"
    out = stroke("M-26 -76 V-12 M26 -76 V-12", coat, 17) + ell(-26, -8, 12, 9, "#3A2E24") + ell(26, -8, 12, 9, "#3A2E24")
    out += ell(0, -96, 50, 46, coat) + ell(0, -82, 26, 30, "#EBD6B0") + stroke("M-34 -110 q6 24 2 46 M34 -110 q-6 24 -2 46", "#F3E6C8", 3)
    out += stroke("M0 -110 V-164", coat, 36)
    out += "".join(stroke(f"M{a * 11} -206 L{a * 28} -276", "#5A4330", 10) + stroke(f"M{a * 12} -218 l{a * 10} -4 M{a * 17} -238 l{a * 10} -4 M{a * 22} -256 l{a * 8} -4", "#C9AE7C", 3) for a in (-1, 1))
    out += "".join(path(f"M{a * 22} -196 Q{a * 64} -222 {a * 68} -194 Q{a * 46} -176 {a * 22} -180Z", coat) + ell(a * 48, -196, 11, 6, "#E9B7A0") for a in (-1, 1))
    out += path("M-28 -206 Q-30 -140 0 -130 Q30 -140 28 -206 Q0 -224 -28 -206Z", coat) + ell(0, -146, 19, 16, "#EBD6B0") + eyes(0, -188, 13, 8, mood)
    out += ell(-7, -148, 3, 4, dk) + ell(7, -148, 3, 4, dk) + stroke("M-8 -137 q8 6 16 0", INK, 2.6) + path("M-8 -210 L0 -172 L8 -210Z", dk)
    return group(x, y, s, out)


# ---------------------------------------------------------------- the chief
def chief(x: float, y: float, s: float = 1.3, mood: str = "talk", arms: tuple = ((-58, -96), (48, -104)), flip: bool = False) -> str:
    """The chief of the tree: an old man with grey hair, a long blue wrap and a staff."""
    staff = stroke(f"M{arms[0][0] - 2} -2 L{arms[0][0]} -196", "#7A4E2A", 11) + ell(arms[0][0], -200, 12, 14, "#5C381C")
    trim = stroke("M-46 -30 Q0 -20 46 -30", "#F2B23C", 9) + stroke("M-44 -30 l8 -6 l8 8 l8 -6 l8 7 l8 -6 l8 7 l8 -7 l8 6 l8 -8", "#C8402F", 3) + stroke("M-22 -152 Q0 -122 22 -152", "#F6EAD0", 5) + ell(0, -136, 7, 9, "#F6EAD0") + stroke("M-33 -96 Q0 -88 33 -96", "#F2B23C", 8)
    return person(x, y, s, robe="#2F5C9E", robe_d="#234779", hair="#D9D5D0", skin="#8D5836", mood=mood, arms=arms, front=trim + staff, shoes="#6E4428", flip=flip)


def house(x: float, y: float, s: float = 1) -> str:
    out = path("M-74 0 V-96 H74 V0Z", "#C97F4C") + stroke("M-74 -30 H74", "#A8613A", 8) + path("M-28 0 V-60 Q0 -84 28 -60 V0Z", "#5A3524")
    out += path("M-108 -86 Q-40 -124 0 -188 Q40 -124 108 -86 Q0 -108 -108 -86Z", "#D8A84A") + stroke("M-6 -176 L-70 -98 M0 -180 L-28 -102 M4 -176 L20 -104 M10 -170 L66 -100", "#A87B28", 4) + ell(0, -188, 9, 9, "#8A6220")
    return group(x, y, s, out)


# ---------------------------------------------------------------- the tree
SPOTS = [(-196, -316), (-128, -372), (-48, -410), (48, -404), (132, -368), (196, -312), (-226, -258), (-150, -284), (-78, -326), (6, -346),
         (86, -312), (158, -264), (226, -252), (-108, -240), (-26, -268), (52, -250), (114, -222), (-180, -226), (-56, -374), (140, -316), (-134, -326), (36, -298)]


def fruit(x: float, y: float, s: float = 1, i: int = 0) -> str:
    c = FRUIT[i % len(FRUIT)]
    return group(x, y, s, stroke("M0 -20 q2 -8 8 -12", "#4B6B2A", 4) + ell(12, -30, 10, 5, "#8CC152") + ell(0, 0, 20, 22, c) + ell(-7, -8, 6, 8, "#fff", .55), shadow=False)


def tree(x: float, y: float, s: float = 1, fruits: int = len(SPOTS)) -> str:
    """The great tree: the crown reaches about 450 units up and 290 to each side."""
    out = path("M-70 0 Q-30 -40 -34 -120 Q-40 -200 -110 -262 L-78 -282 Q-30 -236 -12 -214 Q-6 -280 -20 -340 L22 -340 Q22 -270 20 -214 Q42 -244 90 -280 L118 -256 Q46 -198 38 -128 Q32 -40 80 0 Q40 -12 22 -2 Q0 -14 -30 -2 Q-46 -12 -70 0Z", "#8B5A38")
    out += stroke("M-14 -30 Q-6 -100 -16 -170 M14 -40 Q22 -90 14 -150", "#6B4126", 6)
    crown = [(-184, -268, 108, 74), (186, -268, 104, 72), (-108, -356, 112, 80), (110, -352, 112, 80), (0, -386, 122, 78), (-70, -268, 116, 76), (78, -268, 116, 74)]
    out += "".join(ell(a, b, rx, ry, "#2F7A4A") for a, b, rx, ry in crown)
    out += "".join(ell(a - 14, b - 14, rx * .74, ry * .7, "#46A05A") for a, b, rx, ry in crown)
    out += "".join(ell(a - 34, b - 36, rx * .3, ry * .24, "#7FC464") for a, b, rx, ry in crown)
    out += "".join(fruit(a, b, 1.08, i) for i, (a, b) in enumerate(SPOTS[:fruits]))
    return group(x, y, s, out)


# ---------------------------------------------------------------- scenery
def acacia(x: float, y: float, s: float = 1, col: str = "#8C9C44") -> str:
    """A flat-topped woodland tree in the distance."""
    out = stroke("M0 0 Q4 -50 -4 -84 M-2 -60 L-30 -92 M0 -66 L28 -96", "#8A6440", 9)
    out += ell(-26, -100, 46, 20, col) + ell(30, -104, 44, 19, col) + ell(2, -116, 42, 18, col)
    return group(x, y, s, out, shadow=False)


def anthill(x: float, y: float, s: float = 1) -> str:
    """The little red anthill in the path that everybody trips on."""
    out = path("M-46 0 Q-34 -10 -24 -34 Q-20 -62 -6 -62 Q4 -62 6 -46 Q14 -56 22 -44 Q28 -22 46 0Z", "#B4542C")
    out += path("M-46 0 Q-34 -10 -24 -34 Q-20 -62 -6 -62 Q-14 -40 -14 0Z", "#94401F") + ell(2, -26, 3.4, 3, "#6E2E16") + ell(16, -14, 3.4, 3, "#6E2E16") + ell(-8, -48, 3, 2.6, "#6E2E16")
    return group(x, y, s, out)


def land(hill_y: int = 360, far: bool = True) -> list:
    out = []
    if far:
        out += [path(f"M0 {hill_y} Q180 {hill_y - 60} 390 {hill_y - 8} Q600 {hill_y - 62} 800 {hill_y - 16} V600 H0Z", "#E7C27A"), acacia(96, hill_y + 2, .55), acacia(704, hill_y - 10, .46), acacia(420, hill_y + 6, .34)]
    out += [path(f"M0 {hill_y + 44} Q230 {hill_y + 8} 470 {hill_y + 40} Q660 {hill_y + 16} 800 {hill_y + 36} V600 H0Z", GOLD_L),
            path(f"M0 {hill_y + 92} Q400 {hill_y + 64} 800 {hill_y + 92} V600 H0Z", GOLD, True),
            tufts([(40, 506), (84, 560), (250, 590), (520, 592), (724, 512), (766, 566), (30, 440), (772, 446)], GOLD_D, 4)]
    return out


def trail(d: str = "M0 530 Q220 500 430 522 Q640 540 800 508", w: int = 62) -> str:
    return stroke(d, "#E7A66A", w)


def village() -> list:
    return [sun(704, 92, 40), cloud(240, 90, .8)] + land(330) + [acacia(70, 442, 1.25), house(400, 430, .95), house(712, 452, 1.2), path("M0 512 Q400 490 800 512 V600 H0Z", "#E7A66A")]


# ---------------------------------------------------------------- pages
# 01 cover
svg(1, "The Name of the Tree", "A huge tree hung with red, orange, yellow, pink and purple fruit. Under it a smiling tortoise with a golden-brown shell stands below an arch of five coloured stars, and a sandy hare on the left holds up its paws.", DAY,
    [sun(70, 80, 36)] + land(380) + [tree(400, 500, 1.02), hare(128, 560, .95, "happy", "up"), tortoise(470, 572, 1.22, "happy"), name_row(440, 302, 19, 46, 16)])

# 02 the hungry time
svg(2, "No food anywhere", "Under a blazing sun, on dry cracked ground beside a bare tree, a dark buffalo, a sandy hare and a little tortoise look hungry and worried.", HOT,
    [sun(400, 116, 70), path("M0 380 Q200 330 420 372 Q620 330 800 366 V600 H0Z", "#DDA457"), path("M0 440 Q400 410 800 440 V600 H0Z", "#CF8B45", True),
     stroke("M60 500 l40 16 l-8 24 M100 516 l38 -8 M330 470 l26 18 l34 -6 M356 488 l-6 26 M600 570 l30 -24 l40 6 M630 546 l-8 -24 M180 590 l24 -22", "#9C5F2A", 4),
     stroke("M716 420 Q722 320 708 250 M714 320 L762 270 M712 292 L668 236 M744 288 L748 244 M686 260 L652 258", "#8A5A34", 14),
     buffalo(190, 540, 1.12, "hmm", look=3), hare(436, 552, 1.05, "hmm", "down"), tortoise(668, 572, .9, "oh", flip=True),
     stroke("M300 446 q11 13 0 26 M315 438 q19 21 0 42 M374 478 q-11 13 0 26 M359 470 q-19 21 0 42 M498 478 q11 13 0 26 M513 470 q19 21 0 42", "#fff", 5)])

# 03 they find the tree
svg(3, "A tree full of fruit", "The animals arrive at a huge tree full of coloured fruit. A lion, a buffalo, a hare and a tortoise gaze up at it, and two little grass-roofed shelters stand behind them.", DAY,
    [sun(72, 76, 34)] + land(360) + [tree(420, 476, .98), house(240, 456, .62), house(724, 470, .55), beast("lion", 112, 566, .9, "oh", 3), buffalo(330, 556, .74, "oh", look=2),
                                     hare(508, 566, .85, "oh", "up", look=-2), tortoise(690, 572, .78, "happy", flip=True)])

# 04 not one fruit
svg(4, "Not one fruit", "Close under the tree, a buffalo pushes at the trunk with its head, a hare leaps high with its paws up, and an eland and a tortoise watch. All the fruit stays on the branches.", DAY,
    land(400, False) + [tree(440, 544, 1.2), buffalo(262, 560, 1.02, "hmm", rot=4), burst(402, 452, 15, "#fff", 5), hare(580, 420, .9, "oh", "up", rot=-8),
                        stroke("M552 446 v40 M580 452 v48 M608 446 v40", "#fff", 6, .9), eland(722, 562, .9, "hmm"), tortoise(550, 578, .7, "oh", flip=True)])

# 05 hare asks
svg(5, "Say this", "In a village of round houses with grass roofs, the chief, an old man in a long blue wrap holding a staff, raises one hand and speaks. The hare sits on the left with one paw raised, listening. Five coloured stars arch between them.", MORN,
    village() + [hare(228, 566, 1.3, "smile", "ear", look=4), chief(590, 562, 1.42, "talk", ((-62, -108), (54, -160))), name_row(400, 196, 25, 62, 20)])

# 06 hare trips
svg(6, "Hare trips", "Running too fast, the hare trips over a little red anthill and flies through the air. The five coloured stars tumble away in all directions.", DAY,
    [sun(90, 90, 40)] + land(360) + [trail(), tree(712, 420, .3), anthill(268, 532, 1.5), burst(268, 450, 22, "#fff", 6),
                                     hare(470, 420, 1.32, "oh", "up", rot=38),
                                     stroke("M150 330 h90 M130 372 h80 M160 414 h62", "#fff", 7, .9),
                                     name_lost([(120, 190, -20), (262, 110, 14), (430, 82, -34), (552, 118, 22), (742, 128, 40)], 24),
                                     stroke("M126 226 q14 16 2 34 M266 146 q18 10 14 30 M570 150 q-4 18 -22 22", "#fff", 4)])

# 07 two buffaloes ask
svg(7, "Two buffaloes", "In the village, two dark buffaloes stand side by side on the left, listening hard. The chief, in his blue wrap with his staff, speaks on the right, and five coloured stars arch above them.", MORN,
    village() + [buffalo(132, 522, .84, "smile", look=4), buffalo(362, 580, 1.02, "talk", look=4), chief(630, 564, 1.42, "talk", ((-52, -96), (56, -170))), name_row(420, 190, 24, 60, 20)])

# 08 buffaloes trip
svg(8, "Two buffaloes trip", "The two buffaloes trip over the little red anthill and tumble towards each other, looking puzzled. The five coloured stars scatter into the sky.", DAY,
    [sun(700, 84, 40)] + land(360) + [trail(), buffalo(172, 524, 1.12, "hmm", rot=16, look=4), buffalo(628, 524, 1.12, "oh", flip=True, rot=-16, look=4),
                                      anthill(400, 560, 1.4), burst(400, 300, 26, "#fff", 7),
                                      name_lost([(80, 150, -24), (228, 84, 20), (400, 150, -40), (556, 76, 30), (690, 190, 12)], 24)])

# 09 tortoise asks
svg(9, "Tortoise asks twice", "In the village, the little tortoise stretches up its neck on the left and the chief, smiling and holding his staff, holds out his other hand towards it. Five coloured stars make an arch between them.", MORN,
    village() + [tortoise(232, 566, 1.35, "smile", look=4), chief(590, 562, 1.42, "talk", ((-56, -96), (78, -104)), flip=True), name_row(392, 208, 25, 62, 20)])

# 10 slow steps
svg(10, "Step, step", "The tortoise walks slowly along a red path through golden grass, saying the name with his mouth open. The five stars stay in a neat row above him, and small footprints trail behind.", HOT,
    [sun(94, 300, 46)] + land(350) + [tree(726, 414, .32), trail("M0 540 Q300 520 500 534 Q660 540 800 500", 70),
                                      "".join(ell(a, b, 11, 6, "#B76C3A") for a, b in [(34, 530), (66, 552), (104, 526), (140, 548), (172, 524)]),
                                      tortoise(392, 540, 1.75, "talk", walk=True), name_row(412, 130, 33, 100, 30)])

# 11 tortoise trips
svg(11, "Over he goes", "The tortoise has tripped over the little red anthill and lies on his shell with his feet in the air. He is still saying the name, and all five stars are still in their row.", DAY,
    [sun(700, 90, 40)] + land(360) + [trail(), anthill(132, 532, 1.5), stroke("M128 420 Q132 312 214 320", "#fff", 7), stroke("M196 303 L218 321 L195 336", "#fff", 7),
                                      tortoise_back(420, 530, 1.55, "talk"), name_row(420, 146, 31, 92, 28), tufts([(250, 540), (636, 548)], GOLD_D, 4)])

# 12 the fruit falls
fallen = "".join(fruit(a, b, s, i) for i, (a, b, s) in enumerate([(170, 250, 1.3), (150, 326, 1.1), (330, 230, 1), (558, 262, 1.25), (648, 350, 1.15), (706, 236, 1.1), (612, 318, 1),
                                                                  (110, 392, 1), (92, 228, 1.2), (624, 452, 1), (232, 448, 1.1), (64, 548, 1.3), (158, 572, 1.2), (648, 556, 1.35), (736, 534, 1.15), (586, 578, 1.2), (246, 576, 1)]))
drops = stroke("M170 190 v30 M330 176 v26 M558 204 v26 M706 180 v28 M92 172 v24 M648 298 v24 M150 276 v24 M612 268 v22", "#fff", 5)
svg(12, "The fruit falls", "The tortoise stands still under the great tree and calls out the name, with the five stars in an arc just above him. Red, orange, yellow, pink and purple fruit pours down all round him, while the hare cheers on the right.", DAY,
    land(400, False) + [tree(400, 440, 1.0, 11), drops, hare(718, 494, .8, "happy", "up"), tortoise(382, 566, 1.35, "talk"), fallen, name_row(400, 306, 28, 68, 24)])


# 13 everybody eats
def heap(x: float, y: float) -> str:
    return "".join(fruit(x + a, y + b, .9, i + int(x)) for i, (a, b) in enumerate([(-30, 0), (4, 6), (36, -2), (-12, -26), (20, -24)]))


svg(13, "Everyone eats", "In the evening glow, a lion, a buffalo, a hare, an eland and the tortoise sit happily under the tree among heaps of coloured fruit. The hare bites a red one, and the five stars shine above the tortoise.", EVE,
    [sun(84, 262, 44)] + land(382) + [tree(400, 470, .92, 6), beast("lion", 100, 528, .84, "happy"), buffalo(226, 480, .72, "munch"), eland(704, 516, .84, "happy"), hare(588, 540, .92, "munch", "chin"), fruit(606, 444, .9, 0),
                                      tortoise(372, 570, 1.12, "happy"), name_row(440, 318, 16, 40, 12),
                                      heap(92, 570), heap(214, 578), heap(590, 574), heap(716, 566)])
