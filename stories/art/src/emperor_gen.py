#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "The Emperor's New Clothes".

Usage: python3 emperor_gen.py <output-dir>

The cast is fixed: Emperor = white wig, gold crown, brown moustache and red-spotted long underwear, which shows
under every coat (the coats change on purpose: he has one for every hour); tall swindler = violet coat, green top
hat; short swindler = teal coat, orange hat, red beard; Minister = wine-red coat, white beard, round glasses;
Courtier = orange coat, very tall mint wig; the child = yellow smock, dark hair; Father = brown coat, blue cap.
The looms are drawn with nothing in them, so that whatever is behind shows through; only page 20 has cloth.
"""
import math
import re
import sys
from functools import partial

from paper import INK, LIP, cloud, craft, ell, group, hair_front, human_face, path, rect, stroke, sun, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "emperor")
SKIN, TAN, BROWN, DEEP = "#F3C8A6", "#D9A077", "#A56B45", "#7A4B32"
PINK, PINK_D, MINT, MINT_D = "#F29BB4", "#CF6F8D", "#8FD0B5", "#5FA68A"
GOLD, GOLD_D, CREAM, SPOT = "#F0BE45", "#C08A22", "#FFF9EF", "#DE4350"
WOOD, WOOD_D, SACK, SACK_D = "#B27C4C", "#7A4F2E", "#C9A66E", "#997643"
DAY = [(0, "#8FD3E8"), (1, "#FFF0E0")]
DUSK = [(0, "#E9A0B4"), (1, "#FFE7B8")]
NIGHT = [(0, "#1E2456"), (1, "#5B5C9E")]
DOWN, UP = ((-46, -84), (46, -84)), ((-60, -196), (60, -196))
CLASP, CHEEKS = ((-12, -112), (12, -112)), ((-36, -168), (36, -168))


# ---------------------------------------------------------------- heads
def face(mood: str, brow: str, skin: str, look: float, dip: float) -> str:
    """paper.py's face, slid sideways (look) or down (dip), plus four moods of our own."""
    if mood in ("sly", "worry"):
        out = human_face("smile", skin) + stroke("M-20 -17 L-6 -10 M20 -17 L6 -10" if mood == "sly" else "M-20 -10 L-7 -17 M20 -10 L7 -17", brow, 3.4)
    elif mood == "laugh":
        out = human_face("taste", brow) + path("M-15 11 Q0 14 15 11 Q14 31 0 31 Q-14 31 -15 11Z", LIP) + ell(0, 26, 7, 4, "#E87A86")
    elif mood == "down":
        out = human_face("asleep", skin).replace("M-8 14 q8 8 16 0", "M-5 17 h10") + stroke("M-20 -13 L-7 -17 M20 -13 L7 -17", brow, 3)
    else:
        out = human_face(mood, brow)
    return f'<g transform="translate({look * 8:g} {dip:g})">{out}</g>'


def hairdo(kind: str, col: str, hat: str = "#7C86C9") -> tuple[str, str]:
    """What is behind the head and what is in front of it, around a head centred on (0, 0)."""
    curls = "".join(ell(a, b, 11, 9, col) + stroke(f"M{a - 4} {b} q4 -5 8 0", "#8A8296", 2, .5) for a in (-37, 37) for b in (8, 25))
    back = ell(0, -10, 41, 38, col)
    front = path("M-33 -2 Q-42 -52 0 -52 Q42 -52 33 -2 Q22 -23 0 -23 Q-22 -23 -33 -2Z", col)
    if kind == "wig":
        return back, front + curls + stroke("M-20 -34 q8 -9 16 0 M4 -34 q8 -9 16 0", "#8A8296", 2.4, .5)
    if kind == "tall":
        tower = path("M-32 -4 Q-46 -60 -28 -104 Q0 -128 28 -104 Q46 -60 32 -4 Q22 -23 0 -23 Q-22 -23 -32 -4Z", col)
        return back, tower + curls + stroke("M-24 -50 q12 -12 24 0 q12 -12 24 0 M-22 -76 q11 -12 22 0 q11 -12 22 0", "#8A8296", 2.6, .5) + ell(16, -100, 9, 9, SPOT) + ell(16, -100, 3, 3, "#fff")
    if kind == "tricorn":
        return back, curls + path("M-54 -10 Q-40 -50 0 -52 Q40 -50 54 -10 Q24 -30 0 -20 Q-24 -30 -54 -10Z", hat) + stroke("M-50 -13 Q-24 -32 0 -22 Q24 -32 50 -13", GOLD, 4)
    if kind == "bonnet":
        return ell(0, -4, 43, 42, hat), hair_front("short", col) + stroke("M-37 12 Q-42 -40 0 -41 Q42 -40 37 12", "#fff", 10)
    if kind == "top":
        return "", hair_front("short", col) + rect(-27, -88, 54, 62, hat, 5) + rect(-27, -42, 54, 11, GOLD) + rect(-44, -30, 88, 11, hat, 5)
    if kind == "cap":
        return ell(0, 0, 36, 34, col), hair_front("cap", hat)
    if kind == "bun":
        return ell(0, -42, 19, 17, col), hair_front("short", col)
    if kind == "bald":
        return ell(-31, 6, 12, 15, col) + ell(31, 6, 12, 15, col), ""
    return "", hair_front("short", col)


def head(mood: str, do: tuple[str, str], skin: str, brow: str, look: float, dip: float, extra: str) -> str:
    ears = ell(-32, 3, 6, 8, skin) + ell(32, 3, 6, 8, skin)
    return do[0] + ears + ell(0, 0, 33, 33, skin) + face(mood, brow, skin, look, dip) + do[1] + f'<g transform="translate({look * 8:g} {dip:g})">{extra}</g>'


# ---------------------------------------------------------------- bodies
def dots(pts: list, r: float = 5) -> str:
    return "".join(ell(a, b, r, r, SPOT) for a, b in pts)


def fig(x: float, y: float, s: float, *, coat: str = "", dark: str = "", vest: str = CREAM, legs: str = "#FFFFFF", do: tuple = ("", ""), skin: str = SKIN,
        brow: str = "#6B5A4E", mood: str = "smile", look: float = 0, dip: float = 0, arms: tuple = DOWN, front: str = "", bow: float = 0, walk: bool = False,
        gown: bool = False, under: bool = False, extra: str = "", hs: float = 1.06, tilt: float = 0, rot: float = 0, shoe: str = "#54405C") -> str:
    """Anybody, facing us, about 230 units tall. arms: where the hands are, measured from the feet.
    bow: bends the body at the hips (right is +). under: spotted long underwear, with the coat (if any) open over it."""
    cloth, k = CREAM if under else coat, 1.28 if under else 1
    fa, fb = ((-36, -6), (38, -6)) if walk else ((-17, -5), (17, -5))
    low = ""
    if not gown:
        low = stroke(f"M-15 -84 L{fa[0]} {fa[1] - 8} M15 -84 L{fb[0]} {fb[1] - 8}", cloth if under else legs, 25 if under else 18)
        if under:
            low += dots([(fa[0] + 3, -22), (fa[0] * .7 - 6, -44), (fa[0] * .5 + 4, -64), (fb[0] - 3, -26), (fb[0] * .7 + 6, -46), (fb[0] * .5 - 2, -66)], 4.6)
            low += stroke(f"M{fa[0] - 10} -17 h20 M{fb[0] - 10} -17 h20", PINK, 6)
        else:
            low += stroke(f"M-15 -84 L{fa[0] * .7:g} -48 M15 -84 L{fb[0] * .7:g} -48", dark, 24)
    side = 4 * (look > 0) - 4 * (look < 0)
    low += ell(fa[0] + side, -5, 16, 8, shoe) + ell(fb[0] + side, -5, 16, 8, shoe)
    if gown:
        body = path("M-22 -148 Q-26 -104 -58 -62 Q-74 -30 -70 -10 Q0 4 70 -10 Q74 -30 58 -62 Q26 -104 22 -148Z", coat) + path("M-12 -110 L-34 -8 Q0 0 34 -8 L12 -110Z", vest)
        body += stroke("M-68 -16 q11 10 22 2 q12 10 24 3 q11 8 22 0 q11 8 22 0 q12 6 24 -3 q11 7 22 -2", dark, 5)
    elif under:
        body = path("M-30 -152 Q-54 -112 -46 -82 Q-30 -66 0 -68 Q30 -66 46 -82 Q54 -112 30 -152 Q0 -160 -30 -152Z", CREAM)
        body += dots([(-30, -132), (28, -136), (-16, -114), (16, -112), (-36, -98), (37, -100), (-14, -86), (15, -84), (-2, -136)]) + stroke("M0 -146 V-80", "#D8C9BC", 2.4)
        if coat:
            body += "".join(path(f"M{a * 16} -154 Q{a * 60} -140 {a * 58} -90 L{a * 66} -46 Q{a * 46} -38 {a * 28} -46 Q{a * 34} -100 {a * 16} -154Z", coat) + stroke(f"M{a * 17} -150 Q{a * 33} -100 {a * 29} -50", GOLD, 6) for a in (-1, 1))
    else:
        body = path("M-26 -152 Q-38 -116 -32 -96 L-48 -52 Q0 -42 48 -52 L32 -96 Q38 -116 26 -152 Q0 -160 -26 -152Z", coat)
        body += path("M-13 -153 H13 L16 -82 Q0 -74 -16 -82Z", vest) + stroke("M-15 -151 Q-20 -110 -22 -52 M15 -151 Q20 -110 22 -52", dark, 4) + ell(0, -124, 2.8, 2.8, GOLD_D) + ell(0, -106, 2.8, 2.8, GOLD_D)
    if coat:
        body += path("M-13 -156 Q0 -146 13 -156 L10 -130 Q0 -122 -10 -130Z", "#fff")
    sleeve, seam, rad = coat or CREAM, dark or "#E2D3C6", math.radians(-bow)
    hands = ""
    for sgn, (wx, wy) in zip((-1, 1), arms):
        hx, hy = wx * math.cos(rad) - (wy + 84) * math.sin(rad), wx * math.sin(rad) + (wy + 84) * math.cos(rad) - 84
        sx = sgn * 25 * k
        ex, ey = (sx + hx) / 2 + sgn * 13, (-140 + hy) / 2 + 12
        qx, qy = hx + (ex - hx) * .2, hy + (ey - hy) * .2
        d = f"M{sx:g} -140 Q{ex:g} {ey:g} {hx:g} {hy:g}"
        body += stroke(d, seam, 20) + stroke(d, sleeve, 16)
        if under and not coat:
            body += dots([(sx * .5 + ex * .5, (-140 + ey) / 2 + 2), (ex * .55 + hx * .45, ey * .55 + hy * .45)], 4.4)
        hands += ell(qx, qy, 10, 10, "#fff") + ell(hx, hy, 9.5, 9.5, skin)
    body += rect(-8, -166, 16, 16, skin)
    face_on = f'<g transform="translate(0 -188) rotate({tilt - bow * .55:g}) scale({hs})">{head(mood, do, skin, brow, look, dip, extra)}</g>'
    fr = f'<g transform="rotate({-bow:g} 0 -84)">{front}</g>' if bow else front
    return group(x, y, s, low + f'<g transform="rotate({bow:g} 0 -84)">{body}{face_on}{fr}{hands}</g>', rot=rot)


CROWN = path("M-26 -44 L-31 -76 L-14 -61 L0 -82 L14 -61 L31 -76 L26 -44 Q0 -52 -26 -44Z", GOLD) + ell(0, -57, 5, 5, SPOT) + ell(-31, -78, 4, 4, GOLD) + ell(31, -78, 4, 4, GOLD) + ell(0, -84, 5, 5, GOLD)
TACHE = stroke("M0 9 q-10 8 -20 1 q-8 -8 -3 -11 M0 9 q10 8 20 1 q8 -8 3 -11", "#7A4B2C", 5)


def emperor(x: float, y: float, s: float, mood: str = "smile", **kw) -> str:
    """The Emperor. coat="" leaves him in his spotted long underwear."""
    back, top = hairdo("wig", "#FFFFFF")
    kw = {"shoe": "#D8486A", **kw}
    return fig(x, y, s, under=True, do=(back, top + CROWN), brow="#7A4B2C", mood=mood, extra=TACHE, **kw)


def tall(x: float, y: float, s: float, mood: str = "sly", front: str = "", **kw) -> str:
    curl = stroke("M0 8 q-9 5 -17 -2 M0 8 q9 5 17 -2", "#2F2438", 3)
    return fig(x, y, s * 1.1, coat="#7B5BB0", dark="#573C86", vest="#E9D9F5", legs="#EADCF2", do=hairdo("top", "#2F2438", "#3E8A5C"), brow="#2F2438", mood=mood, extra=curl, front=front, **kw)


def short(x: float, y: float, s: float, mood: str = "sly", front: str = "", **kw) -> str:
    beard = path("M-9 23 Q0 27 9 23 Q8 42 0 48 Q-8 42 -9 23Z", "#C5512C")
    return fig(x, y, s * .88, coat="#2F8F99", dark="#1F6670", vest="#F6D9A8", legs="#F4E6CC", do=hairdo("tricorn", "#C5512C", "#E88A3A"), brow="#A23E1E", mood=mood, extra=beard, front=front, hs=1.18, **kw)


def minister(x: float, y: float, s: float, mood: str = "oh", front: str = "", **kw) -> str:
    beard = path("M-27 10 Q-30 48 0 64 Q30 48 27 10 Q16 30 0 29 Q-16 30 -27 10Z", "#FFFFFF")
    glass = "".join(f'<circle cx="{a}" cy="-2" r="11.5" fill="#CFEAF2" fill-opacity=".35" stroke="{GOLD_D}" stroke-width="3.4"/>' for a in (-13, 13)) + stroke("M-2 -3 h4", GOLD_D, 3)
    return fig(x, y, s, coat="#A63A50", dark="#7A2538", legs="#EFE3D3", do=hairdo("bald", "#FFFFFF"), brow="#B9B2B0", mood=mood, extra=beard + glass, front=front, **kw)


def courtier(x: float, y: float, s: float, mood: str = "worry", wig: bool = True, **kw) -> str:
    return fig(x, y, s, coat="#EE8B45", dark="#BC5F22", legs="#FFE9C9", do=hairdo("tall", "#BFE8D3") if wig else hairdo("short", "#5B3A28"), brow="#5B3A28", skin=TAN, mood=mood, **kw)


def child(x: float, y: float, s: float, mood: str = "smile", front: str = "", **kw) -> str:
    return fig(x, y, s * .62, coat="#F6CF3F", dark="#D09E1C", vest="#F6CF3F", legs="#D9566F", do=hairdo("short", "#4A2E22"), brow="#4A2E22", skin=TAN, mood=mood, front=front, hs=1.4, **kw)


def father(x: float, y: float, s: float, mood: str = "smile", coat: bool = True, **kw) -> str:
    c, d = ("#94673F", "#6B4627") if coat else ("#5F93C4", "#41709D")
    stubble = path("M-29 8 Q-24 38 0 38 Q24 38 29 8 Q18 14 0 12 Q-18 14 -29 8Z", "#4A2E22") + (path("M-10 17 Q0 19 10 17 Q8 28 0 28 Q-8 28 -10 17Z", "#F6D9CF") if mood in ("happy", "laugh") else stroke("M-7 21 q7 5 14 0", "#F0C0B0", 3) if mood != "oh" else ell(0, 23, 5, 6, "#F0C0B0"))
    return fig(x, y, s, coat=c, dark=d, vest="#5F93C4", legs="#D9CDB8", do=hairdo("cap", "#4A2E22", "#3F6EA5"), brow="#4A2E22", skin=TAN, mood=mood, extra=stubble, **kw)


FOLK = [  # coat, dark, hairdo, hair or wig colour, hat, skin, gown?
    ("#F2A3BE", "#CB6E90", "tall", "#FBE3EC", "", SKIN, True), ("#6FA8D6", "#4279A8", "tricorn", "#FFFFFF", "#35588A", BROWN, False),
    ("#A7D49B", "#6FA763", "bonnet", "#B5632F", "#EFA5B8", SKIN, True), ("#E7B94A", "#B88822", "wig", "#D9CDEB", "", TAN, False),
    ("#B79BDC", "#8668B3", "bun", "#2E2230", "", DEEP, True), ("#D8705C", "#A84835", "tricorn", "#5B3A28", "#4B7A5A", SKIN, False),
    ("#72C2BE", "#46908D", "tall", "#FFF1C9", "", BROWN, True), ("#8792C9", "#5C679F", "bald", "#C9C3C6", "", SKIN, False),
    ("#F4B08A", "#CB7D54", "bonnet", "#3A2620", "#7FB8DC", DEEP, True), ("#C98BA8", "#99597A", "short", "#D98A3A", "", TAN, False),
]


def folk(i: int, x: float, y: float, s: float, mood: str = "happy", **kw) -> str:
    coat, dark, kind, hair, hat, skin, gown = FOLK[i % len(FOLK)]
    return fig(x, y, s, coat=coat, dark=dark, do=hairdo(kind, hair, hat), skin=skin, brow="#6B5A4E" if kind in ("wig", "tall", "tricorn") else hair, mood=mood, gown=gown, **kw)


def bust(i: int, x: float, y: float, s: float, mood: str = "happy", look: float = 0, front: str = "") -> str:
    """Head and shoulders, resting on y: people at windows or in a crowd."""
    coat, dark, kind, hair, hat, skin, _ = FOLK[i % len(FOLK)]
    out = path("M-50 0 Q-50 -44 -20 -50 H20 Q50 -44 50 0Z", coat) + path("M-13 -52 Q0 -40 13 -52 L9 -22 Q0 -16 -9 -22Z", "#fff") + front
    return group(x, y, s, out + f'<g transform="translate(0 -82)">{head(mood, hairdo(kind, hair, hat), skin, "#6B5A4E", look, 0, "")}</g>')


def shade(drawing: str, col: str) -> str:
    """The same drawing as one flat silhouette."""
    return re.sub(r'(fill|stroke)="#[0-9A-Fa-f]{3,6}"', rf'\1="{col}"', drawing)


# ---------------------------------------------------------------- things
def pineapple(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M0 -10 L-11 -24 L-3 -20 L0 -30 L3 -20 L11 -24Z", "#4C9A5C") + ell(0, 3, 10, 14, GOLD) + stroke("M-7 -4 L6 11 M7 -4 L-6 11", GOLD_D, 2), shadow=False)


def loom(x: float, y: float, s: float = 1, cloth: bool = False) -> str:
    """A weaving frame, 260 wide and 300 tall. Without cloth there is nothing at all between its beams."""
    out = ""
    if cloth:
        out += stroke(" ".join(f"M{a} -276 V-170" for a in range(-88, 92, 11)), "#F7C2D0", 4) + rect(-96, -190, 192, 104, PINK, 2) + stroke("M-94 -184 H94 M-94 -96 H94", GOLD, 5)
        out += "".join(pineapple(a, -140, 1.15) for a in (-66, -22, 22, 66))
    out += stroke("M-112 0 V-300 M112 0 V-300", WOOD_D, 24) + stroke("M-114 -2 V-298 M110 -2 V-298", WOOD, 17)
    out += rect(-138, -302, 276, 26, WOOD) + rect(-138, -92, 276, 24, WOOD) + rect(-124, -34, 248, 16, WOOD_D)
    out += "".join(ell(a, b, 5, 5, GOLD) for a in (-112, 112) for b in (-289, -80)) + ell(-112, 0, 26, 9, WOOD_D) + ell(112, 0, 26, 9, WOOD_D)
    return group(x, y, s, out)


def shuttle(x: float, y: float) -> str:
    return path(f"M{x - 30} {y} Q{x} {y - 15} {x + 30} {y} Q{x} {y + 15} {x - 30} {y}Z", "#8A5A34") + ell(x, y, 11, 3.6, "#F6E6CC")


def skein(x: float, y: float, col: str, s: float = 1) -> str:
    return group(x, y, s, stroke("M-26 0 Q0 -18 26 0 Q0 18 -26 0Z", col, 13) + stroke("M-22 -2 Q0 -14 22 -2 M-22 3 Q0 14 22 3", "#fff", 2, .6) + stroke("M0 -15 V15", GOLD, 5), shadow=False)


def sack(x: float, y: float, s: float = 1, full: bool = True) -> str:
    """The swindlers' sack: limp and empty, or stuffed with silk."""
    if not full:
        return group(x, y, s, path("M-40 -84 Q0 -74 40 -84 Q34 -40 48 -6 Q0 6 -46 -4 Q-30 -44 -40 -84Z", SACK) + stroke("M-16 -66 Q-8 -40 -18 -14 M16 -64 Q8 -36 20 -12", SACK_D, 4))
    silk = skein(-26, -122, PINK) + skein(24, -126, MINT) + skein(0, -138, GOLD)
    return group(x, y, s, silk + path("M-46 -112 Q0 -100 46 -112 Q84 -50 60 -6 Q0 8 -60 -6 Q-84 -50 -46 -112Z", SACK) + stroke("M-44 -100 Q0 -88 44 -100", SACK_D, 6) + rect(-22, -62, 40, 32, "#DDBF8C") + stroke("M-18 -58 h32 v24 h-32Z", SACK_D, 2))


def coat_on_hook(x: float, y: float, s: float, col: str, dark: str) -> str:
    out = stroke("M0 0 Q12 -12 0 -18", "#8C8296", 4) + path("M-18 0 Q0 8 18 0 L46 22 L40 78 L28 74 L40 142 Q0 156 -40 142 L-28 74 L-40 78 L-46 22Z", col)
    return group(x, y, s, out + stroke("M0 8 V146", GOLD, 6) + stroke("M-28 74 L-26 38 M28 74 L26 38", dark, 4) + "".join(ell(9, b, 3, 3, GOLD) for b in (34, 58, 82)))


def candle(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, ell(0, -40, 24, 26, "#FFE38C", .45) + rect(-5, -26, 10, 26, "#FFFDF2") + path("M0 -50 Q11 -34 0 -28 Q-11 -34 0 -50Z", "#FF9D2E"), shadow=False)


def canopy(x: float, y: float, w: float, h: float) -> str:
    """The procession's pink roof on two poles; (x, y) is the middle of its bottom edge, h how long the poles are."""
    n = 6
    step = w / n
    out = stroke(f"M{x - w / 2 + 14:g} {y} V{y + h:g} M{x + w / 2 - 14:g} {y} V{y + h:g}", GOLD, 9)
    out += path(f"M{x - w / 2:g} {y} Q{x - w * .3:g} {y - 78} {x} {y - 90} Q{x + w * .3:g} {y - 78} {x + w / 2:g} {y}Z", PINK, True) + path(f"M{x} {y - 90} Q{x + w * .3:g} {y - 78} {x + w / 2:g} {y} H{x + w * .16:g} Q{x + w * .12:g} {y - 60} {x} {y - 90}Z", "#E58AA6")
    for i in range(n):
        a = x - w / 2 + i * step
        out += path(f"M{a:g} {y - 6} H{a + step:g} V{y + 6} Q{a + step / 2:g} {y + 44} {a:g} {y + 6}Z", CREAM if i % 2 else MINT) + ell(a + step / 2, y + 28, 5, 5, GOLD)
    return out + stroke(f"M{x - w / 2:g} {y - 4} H{x + w / 2:g}", GOLD, 7) + ell(x, y - 98, 12, 12, GOLD)


def medal(x: float, y: float, s: float = 1) -> str:
    rays = " ".join(f"{'M' if i == 0 else 'L'}{math.sin(i * math.pi / 5) * (17 if i % 2 == 0 else 8):.1f} {-math.cos(i * math.pi / 5) * (17 if i % 2 == 0 else 8):.1f}" for i in range(10))
    return group(x, y, s, path("M-10 -30 H10 L6 -8 H-6Z", SPOT) + ell(0, 0, 19, 19, SPOT) + path(rays + "Z", GOLD) + ell(0, 0, 4, 4, "#fff"), shadow=False)


# ---------------------------------------------------------------- places
def window(x: float, y: float, w: float, h: float, glass: str, inside: str = "") -> str:
    """An arched window, gold-framed, standing on (x, y)."""
    d = f"M{x} {y} V{y - h + w / 2:g} Q{x} {y - h} {x + w / 2:g} {y - h} Q{x + w} {y - h} {x + w} {y - h + w / 2:g} V{y}Z"
    return path(d, glass) + inside + stroke(d + f" M{x + w / 2:g} {y - h} V{y} M{x} {y - h * .5:g} H{x + w}", CREAM, 8) + rect(x - 12, y - 4, w + 24, 15, GOLD)


def room(wall: str, panel: str, floor: str, core: str = "#FFFDF6") -> list:
    """A palace room: gilded wall panels and a torn-edged floor."""
    out = [f'<rect width="800" height="520" fill="{wall}"/>', stroke("M0 38 H800", GOLD, 9), stroke("M0 52 H800", CREAM, 5)]
    out += [path(f"M{a} 90 H{a + 140} V430 H{a}Z", panel) + stroke(f"M{a + 12} 102 H{a + 128} V418 H{a + 12}Z", GOLD, 3, .8) for a in (24, 224, 424, 624)]
    return out + [torn("M-20 474 H820 V640 H-20Z", floor, core)]


def drape(x: float, col: str, dark: str, flip: bool = False) -> str:
    return group(x, 0, 1, path("M-10 -10 H130 Q120 150 40 250 Q70 380 60 500 H-10Z", col) + stroke("M30 0 Q40 150 14 240 M70 0 Q70 140 28 244 M20 270 Q36 380 30 490", dark, 4, .7) + stroke("M-6 252 Q24 262 44 246", GOLD, 12), flip)


def house(x: float, y: float, w: float, h: float, col: str, roof: str, who: tuple = (), mood: str = "happy", look: float = 0, glass: str = "#BFE3EE") -> str:
    """A tall town house with a stepped gable. who: folk numbers for its two top windows (None = empty)."""
    st = w / 8
    gable = f"M{x} {y} V{y - h} h{st} v-22 h{st} v-22 h{st} v-22 h{st * 2} v22 h{st} v22 h{st} v22 h{st} V{y}Z"
    out = path(gable, col, True) + stroke(f"M{x} {y - h} h{st} v-22 h{st} v-22 h{st} v-22 h{st * 2} v22 h{st} v22 h{st} v22 h{st}", roof, 8)
    ww, wh = w * .32, w * .4
    for r in range(max(1, int((h - 10) // (wh + 24)))):
        for c in (0, 1):
            a, b = x + w * (.12 + c * .44), y - h + 14 + r * (wh + 24)
            out += rect(a, b, ww, wh, glass)
            if r == 0 and c < len(who) and who[c] is not None:
                out += bust(who[c], a + ww / 2, b + wh, ww / 100, mood, look)
            else:
                out += stroke(f"M{a + ww / 2:g} {b} v{wh:g} M{a:g} {b + wh / 2:g} h{ww:g}", "#fff", 3)
            out += rect(a - 5, b + wh - 2, ww + 10, 8, "#fff")
    return out


def street(who: bool = True, mood: str = "happy") -> list:
    """Two rows of gabled houses going away from us, with a square between them."""
    p = [(0, 1), (2, 5), (3, 4), (6, 7), (8, 9)] if who else [()] * 5
    return [house(214, 400, 104, 190, "#F7D58C", "#C9824A"), house(486, 400, 104, 180, "#BFDDE8", "#6F8FB5"), house(104, 430, 132, 250, "#F4B6C0", "#B85C70", p[0], mood, 1), house(566, 430, 132, 260, "#A9D9BF", "#4F9378", p[1], mood, -1),
            house(-46, 470, 164, 320, "#C9BBE4", "#7D68AB", p[2], mood, 1), house(684, 470, 164, 310, "#F6C79A", "#B8703A", p[3], mood, -1)]


def bunting(y: float, sag: float = 60) -> str:
    out = stroke(f"M-10 {y} Q400 {y + sag * 2} 810 {y}", "#fff", 4)
    for i in range(16):
        t = (i + .5) / 16
        a, b = -10 + 820 * t, y + 4 * sag * t * (1 - t)
        out += path(f"M{a - 15:.0f} {b:.0f} h30 l-15 32Z", (PINK, GOLD, MINT, "#9C8AD0")[i % 4])
    return out


def cobbles(col: str = "#EBCFB8", far: str = "#DDB9A6") -> list:
    return [torn("M-20 404 Q400 380 820 404 V640 H-20Z", far), torn("M-20 474 Q400 450 820 474 V640 H-20Z", col),
            "".join(ell(30 + (i * 173) % 760, 500 + (i * 47) % 94, 15, 5, "#fff", .4) for i in range(18))]


def word(x: float, y: float, text: str, size: int = 44, rot: float = 0, col: str = "#8C3560") -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFFDF6" stroke-width="8" paint-order="stroke">{text}</text>')


def stars(n: int = 14) -> str:
    return "".join(ell((i * 137 + 40) % 800, (i * 59 + 30) % 190, 2.8, 2.8, "#FFF7D6") for i in range(n))


# ---------------------------------------------------------------- pages
svg(1, "The Emperor’s New Clothes",
    "Under a pink canopy, the Emperor marches down a street in his gold crown, white wig and red-spotted long underwear, looking very proud. Two people carry the canopy, and a small child in yellow points at him.", DAY,
    [cloud(400, 60, .8)] + street() + cobbles() + [folk(1, 80, 566, 1.2, "worry", look=.6, arms=((-40, -92), (53, -118))), folk(3, 600, 566, 1.2, "worry", look=-.6, arms=((-53, -118), (40, -92))), canopy(340, 132, 420, 420), ell(144, 424, 11, 9, BROWN), ell(536, 424, 11, 9, TAN),
     emperor(340, 584, 1.52, "happy", arms=((-54, -92), (72, -160)), walk=True), child(722, 588, 1.35, "oh", look=-.9, arms=((-84, -150), (44, -92)))])

COATS = [("#D8D27A", "#A9A24C"), ("#8CB8E4", "#5D8ABA"), (GOLD, GOLD_D), ("#B79BDC", "#8668B3"), ("#C99276", "#9A6448"), ("#F2A06A", "#C67240"), ("#E8737F", "#B4485A"), ("#7CC6C9", "#4A9497")]
svg(2, "A coat for every hour",
    "In a pale green dressing room, eight bright coats hang on a long gold rail under a round clock. The Emperor stands in his crown, wig and red-spotted long underwear and holds up a pink coat and a green coat.", DAY,
    room("#CFE9DC", "#E2F3EA", "#E9B7A6") + [stroke("M40 118 H760", GOLD, 11)] + [coat_on_hook((62, 146, 230, 314, 486, 570, 654, 738)[i], 136, .92, *c) for i, c in enumerate(COATS)]
    + [ell(400, 66, 46, 46, GOLD), ell(400, 66, 37, 37, CREAM), stroke("M400 66 V40 M400 66 L380 58", INK, 5), "".join(ell(400 + 30 * math.sin(i * math.pi / 6), 66 - 30 * math.cos(i * math.pi / 6), 2.4, 2.4, INK) for i in range(12)),
     ell(400, 580, 250, 26, "#D98C86"), emperor(400, 582, 1.45, "happy", look=-.5, arms=((-104, -150), (104, -150)), front=coat_on_hook(-104, -142, .82, PINK, PINK_D) + coat_on_hook(104, -142, .82, MINT, MINT_D))])

svg(3, "Two strangers come to town",
    "Two strangers stand by the town gate. The tall one, in a violet coat and a green top hat, holds up his hands with nothing between them. The short one, in a teal coat and an orange hat, holds an empty sack. A woman and a man listen with round mouths.", DAY,
    [sun(700, 80, 38), cloud(500, 70, .8), torn("M-20 330 Q200 280 420 320 Q640 280 820 320 V640 H-20Z", "#A9D6A6"), house(470, 420, 110, 170, "#F7D58C", "#C9824A"), house(570, 430, 120, 220, "#F4B6C0", "#B85C70"), house(686, 440, 130, 190, "#BFDDE8", "#6F8FB5"),
     torn("M-20 440 Q400 414 820 440 V640 H-20Z", "#EBCFB8"),
     group(130, 470, 1, path("M-150 0 V-330 H-124 V-352 H-92 V-330 H-60 V-352 H-28 V-330 H4 V-352 H36 V-330 H68 V-352 H100 V-330 H130 V0 H66 V-150 Q0 -240 -66 -150 V0Z", "#D9C6D8") + stroke("M-66 0 V-150 Q0 -240 66 -150 V0", "#B39BB5", 9) + stroke("M-130 -290 h40 M-100 -262 h40 M70 -290 h40 M90 -200 h30 M84 -100 h36 M-130 -190 h36", "#B9A3BA", 5)),
     tall(196, 580, 1.42, "sly", look=.7, arms=((-58, -150), (58, -150))), short(400, 588, 1.4, "sly", look=.7, arms=((-26, -100), (42, -100)), front=sack(8, -22, .95, False)),
     folk(2, 580, 580, 1.22, "oh", look=-.8, arms=CHEEKS), folk(5, 714, 588, 1.28, "oh", look=-.8)])

THRONE = path("M-84 0 V-210 Q-84 -290 0 -300 Q84 -290 84 -210 V0Z", GOLD) + path("M-62 -20 V-204 Q-62 -262 0 -272 Q62 -262 62 -204 V-20Z", "#D9566F") + ell(0, -304, 17, 17, GOLD) + ell(-84, -230, 14, 14, GOLD) + ell(84, -230, 14, 14, GOLD)
svg(4, "I must have it!",
    "On a red and gold throne at the top of some steps, the Emperor, in a pink coat over his spotted underwear, holds out a bag of gold. Below him the two swindlers bow very low. Bundles of coloured silk lie on the floor.", DAY,
    room("#F6CBD3", "#FBDFE3", "#CDE6DC") + [drape(0, "#8D6FBE", "#6A4E9B"), rect(440, 520, 380, 90, "#F3E3CF"), rect(486, 470, 340, 54, "#FBF0E0"), group(652, 474, 1.22, THRONE),
     emperor(646, 512, 1.32, "happy", look=-.9, coat=PINK, dark=PINK_D, arms=((-92, -122), (52, -96)), front=group(-92, -112, 1, path("M-10 0 Q0 6 10 0 Q32 30 20 46 Q0 54 -20 46 Q-32 30 -10 0Z", "#A8713C") + stroke("M-11 6 H11", GOLD, 5) + ell(0, 28, 8, 8, GOLD), shadow=False)),
     tall(100, 556, 1.3, "sly", bow=52, look=.6, arms=((84, -70), (112, -84))), short(312, 588, 1.35, "sly", bow=48, look=.6, arms=((84, -70), (108, -86))),
     skein(470, 574, MINT, 1.1), skein(536, 580, PINK, 1.1), skein(500, 552, GOLD, 1.1), skein(600, 574, "#8CB8E4", 1.1)])

svg(5, "Clack, clack, clack!",
    "The two swindlers stand behind two big wooden looms and pretend to weave. The evening sky glows in the window. There is no thread on the looms, so we can see right through them. Between them stands a sack stuffed with pink, green and gold silk.", DUSK,
    room("#BFD9EC", "#D3E6F3", "#D7A97C") + [window(340, 360, 120, 230, "#F6C98E"), tall(166, 552, 1.12, "sly", look=.7, arms=((-40, -128), (44, -128)), front=shuttle(44, -128)), short(634, 552, 1.36, "sly", look=-.7, arms=((-44, -122), (40, -122)), front=shuttle(-44, -122)),
     loom(166, 574, 1.18), loom(634, 574, 1.18), sack(400, 582, 1.12), word(170, 184, "Clack!", 44, -6), word(632, 184, "Clack!", 44, 6)])

svg(6, "The old minister looks",
    "Close up, the old minister, in a wine-red coat with a white beard, holds his round glasses and stares with a small round mouth at a loom with nothing on it. The tall swindler points at the empty space.", DAY,
    room("#F3DDB6", "#FAEBCF", "#C98F6A") + [window(290, 400, 130, 250, "#BFE3EE"), loom(354, 590, 1.36), tall(74, 584, 1.45, "sly", look=.8, arms=((-34, -84), (124, -150))), minister(648, 640, 2.15, "oh", look=-1, arms=((-40, -180), (48, -88)))])

BUBBLE = ell(0, 0, 176, 84, "#fff") + ell(120, 80, 20, 16, "#fff") + ell(148, 108, 11, 9, "#fff") + rect(-120, -48, 240, 92, PINK) + stroke("M-116 -40 H116 M-116 36 H116", GOLD, 6) + "".join(pineapple(a, 0, 1.5) for a in (-82, -28, 28, 82))
svg(7, "Golden pineapples!",
    "The Emperor, in a green coat over his spotted underwear, sits at breakfast with a boiled egg and claps his hands. The old minister, looking worried, spreads his arms. A bubble shows what he is making up: pink cloth with golden pineapples.", DAY,
    room("#FBE3B8", "#FDF0D6", "#E3A9B4") + [window(610, 380, 140, 270, "#BFE3EE", cloud(680, 200, .5)), group(330, 128, 1, BUBBLE),
     emperor(196, 610, 1.5, "happy", look=.8, coat=MINT, dark=MINT_D, arms=CLASP), minister(554, 584, 1.5, "worry", look=-.8, arms=((-76, -130), (76, -130))),
     rect(20, 486, 376, 24, "#fff", 8, True), path("M20 500 H396 V570 Q360 590 330 568 Q290 592 250 568 Q208 592 166 568 Q124 592 84 568 Q50 590 20 570Z", "#fff"), rect(60, 580, 20, 30, WOOD_D), rect(334, 580, 20, 30, WOOD_D),
     group(300, 488, 1, path("M-20 -26 H20 Q16 -4 0 -4 Q-16 -4 -20 -26Z", "#8CB8E4") + ell(0, -34, 16, 20, "#FBE6CF") + ell(0, 0, 24, 6, "#8CB8E4")), group(98, 488, 1, path("M-24 -34 H24 Q22 0 0 0 Q-22 0 -24 -34Z", PINK) + stroke("M24 -28 q18 4 0 18", PINK_D, 6))])

svg(8, "Upside down",
    "The courtier in the orange coat bends right over in front of an empty loom to look at it upside down, and his tall green wig has dropped on the floor. Behind the other loom the short swindler laughs. The sack of silk is bigger than ever.", DAY,
    room("#D8CDEE", "#E8E0F6", "#C79A6F") + [window(40, 380, 120, 240, "#BFE3EE"), short(166, 558, 1.4, "laugh", look=.6, arms=((-34, -84), (16, -152))), loom(166, 574, 1.2), loom(446, 530, 1.24), sack(690, 578, 1.7),
     courtier(384, 590, 1.36, "oh", wig=False, bow=112, tilt=-118, look=.2, arms=((40, -14), (92, -14))), group(588, 590, 1.05, hairdo("tall", "#BFE8D3")[1], rot=66)])

svg(9, "The Emperor looks too",
    "We look through the frame of an empty loom, straight at the Emperor. He is very close, in a gold coat, with wide eyes and a small round mouth. The minister and the courtier stand behind him and look worried.", DAY,
    [f'<rect width="800" height="600" fill="#A9D9C6"/>', stroke("M80 0 V600 M240 0 V600 M400 0 V600 M560 0 V600 M720 0 V600", "#C4E7D8", 34), torn("M-20 520 H820 V640 H-20Z", "#7FBBA3"),
     minister(190, 640, 1.55, "worry", look=.6), courtier(622, 640, 1.42, "worry", look=-.6), emperor(404, 826, 2.7, "oh", coat=GOLD, dark=GOLD_D, arms=((-50, -130), (50, -130))),
     group(0, 0, 1, stroke("M44 -20 V620 M756 -20 V620", WOOD_D, 66) + stroke("M38 -20 V620 M750 -20 V620", WOOD, 50) + rect(-10, 4, 820, 46, WOOD) + rect(-10, 540, 820, 44, WOOD) + "".join(ell(a, b, 9, 9, GOLD) for a in (40, 752) for b in (27, 562)))])

svg(10, "Magnificent!",
    "The Emperor, in a gold coat, holds out a gold star medal to the short swindler. The tall one already wears his, and both bow in front of an empty loom. On both sides people of the court, in bright clothes and wigs, smile worried smiles.", DAY,
    room("#F9C9B6", "#FCDFD1", "#B9D8E4") + [loom(420, 500, 1.18), folk(0, 100, 510, 1.0, "worry", look=.8, arms=UP), folk(3, 700, 520, 1.0, "worry", look=-.8, arms=UP), minister(764, 596, 1.2, "worry", look=-.8, arms=CLASP), courtier(40, 596, 1.16, "worry", look=.8, arms=CLASP),
     emperor(224, 590, 1.4, "happy", look=.8, coat=GOLD, dark=GOLD_D, arms=((-56, -100), (84, -122)), front=medal(86, -92, 1.1)), short(480, 592, 1.32, "sly", bow=-18, look=-.7, arms=((-50, -84), (20, -92))), tall(634, 592, 1.24, "sly", bow=-20, look=-.7, arms=((-44, -84), (26, -92)), front=medal(-22, -118, 1.1))])

DARK = "#2A2150"
SCISSORS = stroke("M0 0 L56 -34 M0 -30 L58 -2", DARK, 8) + stroke("M-14 6 a10 10 0 1 0 .1 0 M-14 -36 a10 10 0 1 0 .1 0", DARK, 6)
svg(11, "Snip, snip, snip",
    "Night. In the dark palace one huge window glows gold. The black shapes of the two swindlers snip the empty air with giant scissors and sew with a needle. Sixteen candles burn in two rows, and the tall swindler holds one more.", NIGHT,
    [stars(20), ell(92, 92, 40, 40, "#FFF3C4"), torn("M-20 300 Q200 260 420 290 Q640 260 820 300 V640 H-20Z", "#3A3B78"), rect(130, 60, 540, 560, "#6C5D9E", 4, True), stroke("M130 64 H670", "#8F80BF", 14), "".join(rect(a, 24, 34, 40, "#6C5D9E") for a in (140, 266, 386, 506, 626)),
     path("M184 480 V250 Q184 100 400 100 Q616 100 616 250 V480Z", "#FFCF6B"), ell(400, 320, 160, 130, "#FFE9A6", .8),
     shade(tall(300, 470, 1.24, "sly", arms=((-62, -160), (52, -130))), DARK), group(362, 306, 1, SCISSORS, shadow=False), shade(short(506, 470, 1.3, "sly", arms=((-46, -120), (54, -158))), DARK), stroke("M578 288 l16 -36", DARK, 5), candle(224, 262, 1.1),
     stroke("M184 480 V250 Q184 100 400 100 Q616 100 616 250 V480Z", "#C9BCE8", 13), rect(160, 474, 480, 20, "#C9BCE8"), rect(160, 540, 480, 18, "#C9BCE8"), "".join(candle(204 + i * 56, 475, .9) + candle(204 + i * 56, 541, .9) for i in range(8)),
     torn("M-20 580 Q400 560 820 580 V640 H-20Z", "#29295C"), word(690, 200, "Snip!", 44, 8, "#5B3C8C")])

svg(12, "Light as a cobweb",
    "Beside a tall gold mirror the Emperor stands in his spotted long underwear and smiles, arms out. His back shows in the glass. On each side a swindler holds up empty hands, as if he were carrying clothes.", DAY,
    room("#BFE3DE", "#D6EFEA", "#F0C3A8") + [drape(0, "#F29BB4", "#CF6F8D"), drape(800, "#F29BB4", "#CF6F8D", True), rect(396, 70, 236, 430, GOLD, 60, True), rect(416, 90, 196, 392, "#DDF1F6", 46), stroke("M436 170 L482 112 M440 214 L510 126", "#fff", 7, .8),
     group(530, 476, 1.1, stroke("M-15 -84 V-12 M15 -84 V-12", CREAM, 25) + path("M-32 -152 Q-54 -112 -46 -80 Q0 -62 46 -80 Q54 -112 32 -152Z", CREAM) + dots([(-30, -128), (24, -132), (-8, -112), (30, -100), (-30, -92), (4, -84), (-16, -50), (14, -36), (16, -62), (-14, -26)]) + stroke("M-34 -138 Q-62 -122 -74 -136 M34 -138 Q62 -122 74 -136", CREAM, 17) + ell(-78, -138, 9, 9, SKIN) + ell(78, -138, 9, 9, SKIN) + ell(0, -192, 43, 45, "#fff") + stroke("M0 -232 V-172 M-18 -228 Q-24 -196 -6 -172 M18 -228 Q24 -196 6 -172", "#8A8296", 3, .5) + stroke("M0 -164 V-122", "#fff", 15) + stroke("M0 -164 V-122", "#D9D3E0", 9) + path("M0 -166 L-20 -178 V-154Z M0 -166 L20 -178 V-154Z", "#7B5BB0", flat=True) + ell(-36, -172, 12, 10, "#fff") + ell(36, -172, 12, 10, "#fff") + '<g transform="translate(0 -196)">' + CROWN + "</g>", shadow=False),
     emperor(350, 592, 1.42, "happy", look=.8, arms=((-76, -134), (72, -140))), tall(112, 588, 1.36, "sly", look=.8, arms=((-60, -120), (74, -150))), short(706, 590, 1.42, "sly", look=-.8, arms=((-78, -136), (62, -110)))])

svg(13, "The long, long train",
    "The Emperor strides away from the palace in his spotted long underwear, nose in the air. Behind him two gentlemen bend low and pinch the air, as if they were carrying the end of a long cloak. There is no cloak.", DAY,
    [sun(720, 80, 38), cloud(560, 90, .9), cloud(420, 50, .6), torn("M-20 380 Q200 340 420 370 Q640 340 820 370 V640 H-20Z", "#A9D6A6"),
     rect(-20, 110, 300, 380, "#F4B6C0", 3, True), stroke("M-20 114 H284", GOLD, 14), path("M50 490 V270 Q120 180 190 270 V490Z", "#8D4E6B") + stroke("M50 490 V270 Q120 180 190 270 V490", CREAM, 12), rect(212, 210, 46, 80, "#BFE3EE"), rect(-14, 210, 40, 80, "#BFE3EE"),
     torn("M-20 484 Q400 460 820 480 V640 H-20Z", "#EBCFB8"), path("M-20 530 Q400 510 820 528 V572 Q400 556 -20 576Z", "#D9566F"), folk(3, 130, 572, 1.26, "worry", bow=46, look=.7, walk=True, arms=((92, -52), (112, -64))), folk(1, 326, 584, 1.26, "worry", bow=46, look=.7, walk=True, arms=((92, -52), (112, -64))),
     emperor(616, 584, 1.62, "happy", look=.8, tilt=8, walk=True, arms=((-62, -110), (64, -156)))])

CROWD = [(1, 60, .92), (8, 164, 1.0), (3, 268, .92), (4, 540, .92), (5, 640, 1.0), (2, 744, .94)]
svg(14, "Down the street",
    "Flags hang across a street full of people. The Emperor walks under his pink canopy in his spotted long underwear. People smile worried smiles from the windows and from both sides of the road.", DAY,
    [cloud(400, 50, .7)] + street(True, "worry") + [bunting(28, 34)] + cobbles() + [path("M330 404 H470 L620 620 H180Z", "#D9566F"), folk(9, 262, 480, .74, "worry", look=.6, arms=((-34, -92), (46, -112))), folk(7, 538, 480, .74, "worry", look=-.6, arms=((-46, -112), (34, -92))), canopy(400, 206, 236, 262), ell(296, 397, 7, 6, TAN), ell(504, 397, 7, 6, SKIN),
     emperor(400, 510, 1.0, "happy", walk=True, arms=((-64, -170), (54, -92)))] + [bust(i, x, 606 + (n % 2) * 10, s * 1.15, "worry", .8 if x < 400 else -.8) for n, (i, x, s) in enumerate(CROWD)])

FATHER_LEGS = "".join(stroke(f"M{a * 19} -150 L{a * 17} -98", "#D9566F", 17) + ell(a * 18, -86, 13, 9, "#54405C") for a in (-1, 1))
svg(15, "The child says it",
    "High on Father’s shoulders sits a small child in a yellow smock, pointing at the Emperor. Father, in a brown coat and a blue cap, looks surprised. The Emperor stands far off in his crown and spotted underwear. A lady and a gentleman turn round to stare.", DAY,
    [cloud(120, 70, .8), house(20, 430, 130, 210, "#C9BBE4", "#7D68AB"), house(150, 420, 110, 170, "#F7D58C", "#C9824A"), house(690, 450, 150, 300, "#A9D9BF", "#4F9378")] + cobbles() + [emperor(130, 520, .92, "happy", look=.5, walk=True, arms=((-60, -92), (62, -150))),
     folk(0, 322, 620, 1.34, "oh", look=.8), folk(7, 744, 620, 1.36, "oh", look=-.8),
     child(540, 366, 1.95, "talk", look=-.7, arms=((-104, -156), (40, -130))), father(540, 640, 1.8, "oh", look=-.4, front=FATHER_LEGS, arms=((-27, -106), (27, -106)))])


def whisperer(i: int, x: float, y: float, s: float, mood: str) -> str:
    """Somebody with one hand beside the mouth, telling the person on the right."""
    coat, dark, skin = FOLK[i][0], FOLK[i][1], FOLK[i][5]
    arm = stroke("M44 -8 Q70 -34 44 -58", dark, 20) + stroke("M44 -8 Q70 -34 44 -58", coat, 16) + ell(42, -64, 10, 12, skin)
    return bust(i, x, y, s, mood, .9) + group(x, y, s, arm, shadow=False)


svg(16, "Psst! Psst!",
    "Eight people in wigs, hats and bonnets stand close together in two rows. Each one holds a hand beside the mouth and whispers to the next, with round eyes.", DUSK,
    [torn("M-20 150 Q200 110 420 140 Q640 110 820 150 V640 H-20Z", "#F7D3B8"), torn("M-20 330 Q200 300 420 326 Q640 300 820 330 V640 H-20Z", "#F0B49F")]
    + [whisperer(i, 112 + n * 186, 372 - n * 10, 1.42, "oh" if n % 2 else "talk") for n, i in enumerate((0, 5, 4, 3))] + [torn("M-20 372 Q200 350 420 366 Q640 344 820 360 V640 H-20Z", "#D98F92")]
    + [whisperer(i, 104 + n * 190, 608, 1.62, "talk" if n % 2 else "oh") for n, i in enumerate((1, 2, 7, 8))] + [word(300, 74, "Psst!", 46, -6), word(560, 60, "Psst!", 38, 5)])

svg(17, "He looks down",
    "The Emperor stands all alone in the middle of a wide, quiet road. He looks down at his spotted tummy and holds out his empty hands. Far behind him the crowd is only a row of pale shapes.", [(0, "#C9D8EE"), (1, "#FBEFE2")],
    [shade("".join(house(a, 372, 116, h, "#C9BBE4", "#C9BBE4") for a, h in ((-30, 170), (92, 130), (586, 140), (706, 180))), "#C3CBE2"), torn("M-20 360 Q400 340 820 360 V640 H-20Z", "#D9D3E3"),
     "".join(shade(bust(i, 40 + i * 80, 404, .62), "#B5B4D2") for i in range(10)), torn("M-20 400 Q400 384 820 400 V640 H-20Z", "#F1E2D6"), path("M330 398 H470 L640 620 H160Z", "#E9A9AF"), ell(400, 566, 110, 16, "#1B1B33", .14),
     emperor(400, 562, 1.28, "down", dip=9, arms=((-58, -88), (58, -88)))])

svg(18, "Ha, ha, ha!",
    "The Emperor, very close, holds his spotted tummy and roars with laughter, with his crown tipped to one side. All around him people laugh too.", DAY,
    [path(f"M400 330 L{400 + 900 * math.cos(a):.0f} {330 + 900 * math.sin(a):.0f} L{400 + 900 * math.cos(a + .2):.0f} {330 + 900 * math.sin(a + .2):.0f}Z", "#FFE39A", flat=True) for a in (i * math.pi / 8 for i in range(16))]
    + [torn("M-20 380 Q400 350 820 380 V640 H-20Z", "#F7B9C4")] + [bust(i, x, y, 1.25, "laugh", k) for i, x, y, k in ((6, 84, 440, .5), (3, 716, 440, -.5))]
    + [torn("M-20 424 Q400 400 820 424 V640 H-20Z", "#F2A3B3")] + [bust(i, x, y, 1.25, "laugh", k) for i, x, y, k in ((4, 206, 510, .5), (9, 604, 510, -.5))]
    + [torn("M-20 492 Q400 470 820 492 V640 H-20Z", "#E88DA2")] + [bust(i, x, y, 1.25, "laugh", k) for i, x, y, k in ((5, 76, 614, .5), (2, 730, 614, -.5))]
    + [emperor(400, 660, 2.05, "laugh", tilt=-9, arms=((-24, -98), (24, -98))), word(176, 150, "HA!", 66, -10, "#C23A5C"), word(628, 140, "HA!", 66, 10, "#C23A5C"), word(268, 78, "HA!", 48, -4, "#C23A5C")])

svg(19, "The Royal Truth-Teller",
    "The Emperor, wrapped in Father’s big brown coat over his spotted underwear, holds out a gold star medal to the child in yellow. Father smiles in his blue shirt. On a far hill the two swindlers run off with their sack, and a pink thread trails behind them down the road.", DUSK,
    [sun(120, 90, 36), torn("M-20 250 Q160 230 360 240 Q600 150 820 170 V640 H-20Z", "#9CCB9C"), path("M800 178 Q650 220 560 290 Q480 350 520 420 L640 420 Q590 360 650 300 Q720 240 820 210Z", "#F1DDB8"), house(0, 420, 120, 180, "#F4B6C0", "#B85C70"), house(120, 414, 110, 140, "#F7D58C", "#C9824A"),
     stroke("M664 236 Q560 290 540 350 Q520 410 600 440 Q700 480 620 540 Q560 580 640 594", "#E8557F", 6), tall(724, 214, .42, "oh", walk=True, look=.8, arms=((-46, -110), (52, -130))), short(676, 232, .46, "oh", walk=True, look=.8, arms=((-30, -140), (52, -120)), front=sack(-52, -100, .7)),
     torn("M-20 440 Q400 420 820 446 V640 H-20Z", "#EBCFB8"), stroke("M600 440 Q700 480 640 540 Q580 580 660 596", "#E8557F", 6), father(150, 584, 1.45, "happy", coat=False, look=.8, arms=((-46, -90), (52, -96))),
     child(322, 590, 1.55, "happy", look=.8, arms=((-46, -96), (66, -128))), emperor(500, 588, 1.4, "happy", look=-.9, coat="#94673F", dark="#6B4627", bow=-12, arms=((-86, -104), (54, -90)), front=medal(-88, -80, 1.15))])

svg(20, "Clack, clack, clack, for real",
    "Out in the town square stands a loom with real pink cloth on it, covered in golden pineapples. The Emperor, in Father’s brown coat, holds the shuttle, and the child holds a big ball of pink thread. Far away on a hill the two swindlers look into a limp, empty sack.", DAY,
    [cloud(330, 70, .7), torn("M-20 300 Q200 280 400 270 Q620 150 820 180 V640 H-20Z", "#9CCB9C"), tall(640, 250, .5, "oh", look=.8, arms=((-40, -90), (54, -118))), short(716, 246, .54, "oh", look=-.8, arms=((-56, -118), (40, -90))), sack(676, 226, .46, False), house(-20, 440, 130, 230, "#BFDDE8", "#6F8FB5"), house(112, 430, 110, 160, "#F4B6C0", "#B85C70")] + [torn("M-20 430 Q400 410 820 436 V640 H-20Z", "#EBCFB8"),
     loom(400, 560, 1.18, True), emperor(168, 588, 1.42, "happy", look=.8, coat="#94673F", dark="#6B4627", arms=((-54, -92), (84, -128)), front=shuttle(88, -128)), stroke("M606 512 Q560 560 510 548 Q500 520 506 470", "#E8557F", 5),
     father(720, 580, 1.32, "happy", coat=False, look=-.7, arms=((-60, -130), (44, -90))), child(608, 592, 1.5, "happy", look=-.7, arms=((-34, -100), (34, -100)), front=ell(0, -92, 40, 40, "#E8557F") + stroke("M-28 -104 Q0 -124 28 -104 M-34 -90 Q0 -110 34 -90 M-28 -72 Q0 -92 30 -74", "#F9A6BC", 4))])

svg(21, "Goodnight, Emperor",
    "Night in the palace. The Emperor lies in a big curtained bed under his pink pineapple blanket, eyes shut and smiling, with his crown on the bedpost. The child, wearing the gold star, stands by the bed with Father and holds a finger to the lips.", NIGHT,
    ['<rect width="800" height="520" fill="#3B3F7C"/>', stroke("M60 0 V500 M180 0 V500 M300 0 V500 M660 0 V500 M780 0 V500", "#454A8C", 30), window(590, 330, 150, 260, "#1E2456", "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in ((616, 190), (650, 140), (710, 220), (630, 270))) + ell(700, 160, 20, 20, "#FFF3C4")), torn("M-20 490 H820 V640 H-20Z", "#5A4A86", "#CFC4EA"),
     rect(30, 220, 40, 330, GOLD_D), rect(40, 250, 130, 250, "#8D6FBE", 30), path("M20 60 H520 V110 Q478 140 436 110 Q394 140 352 110 Q310 140 270 110 Q228 140 186 110 Q144 140 102 110 Q60 140 20 110Z", "#C2698B", True), path("M20 100 H100 Q104 200 60 300 Q80 400 70 520 H20Z", "#A9557A"), stroke("M508 70 V560", GOLD_D, 18), ell(160, 366, 100, 46, "#fff"),
     group(176, 344, 1.35, head("asleep", hairdo("wig", "#FFFFFF"), SKIN, "#7A4B2C", .3, 2, TACHE), rot=-12), path("M120 416 Q190 376 300 386 Q430 380 506 410 V556 Q300 580 84 556 Q84 450 120 416Z", PINK, True), stroke("M118 426 Q190 388 300 398 Q430 392 502 420", GOLD, 9), "".join(pineapple(a, b, 1.45) for a, b in ((160, 470), (250, 450), (340, 450), (430, 458), (120, 530), (210, 526), (300, 520), (390, 522), (470, 526))),
     group(508, 96, .9, CROWN, rot=8), rect(556, 420, 12, 130, WOOD_D), rect(532, 410, 60, 14, WOOD), candle(560, 411, 1.2), father(706, 588, 1.38, "smile", coat=True, look=-.8, arms=((-54, -84), (44, -88))),
     child(614, 594, 1.4, "smile", look=-.7, arms=((-6, -158), (40, -92)), front=medal(17, -84, 1.1))])
