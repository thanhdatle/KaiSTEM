#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "The Golden Touch".

Usage: python3 midas_gen.py <output-dir>

The cast is fixed: King Midas = brown curly beard, crown, purple wrap over a cream chiton (the clothes are
gold from page 8 until the river on page 17); Marygold = brown ringlets, turquoise ribbon, coral dress;
the stranger = fair curls, a green leaf wreath, a white tunic with a blue belt, and light all round him.
Anything Midas touches is drawn in its own colours and then passed through gild().
"""
import math
import sys
from dataclasses import dataclass

from paper import CHEEK, INK, LIP, cloud, craft, ell, group, path, rect, stroke, sun, torn, write_svg

craft()
GOLD, GOLD_D, GOLD_L = "#F2BC3C", "#B9781A", "#FFE994"
SEA, SEA_D = "#3FA7B5", "#2B8398"
PINK, PINK_D, PINK_L = "#EE7F9B", "#C94F74", "#F9B9C6"
LEAF, LEAF_D = "#5C9A5B", "#3D7549"
STONE, STONE_D = "#FBF1E0", "#D9C6AC"
CLAY, CLAY_D = "#C8693F", "#96452A"
WOOD, WOOD_D = "#A66E48", "#74472D"
DAY = [(0, "#6FC3DD"), (1, "#E9F5E4")]
DAWN = [(0, "#F7B49B"), (1, "#FDE8CC")]
NIGHT = [(0, "#25305F"), (1, "#5C609C")]
WARM = [(0, "#F6CF6B"), (1, "#FFF0BF")]
GILD = ('<filter id="gild" x="-15%" y="-15%" width="130%" height="135%" color-interpolation-filters="sRGB">'
        '<feColorMatrix values=".3 .59 .11 0 0 .3 .59 .11 0 0 .3 .59 .11 0 0 0 0 0 1 0"/><feComponentTransfer>'
        '<feFuncR type="table" tableValues=".28 .66 .9 .98 1"/><feFuncG type="table" tableValues=".15 .38 .62 .79 .95"/>'
        '<feFuncB type="table" tableValues=".04 .07 .14 .32 .68"/></feComponentTransfer></filter>')


def page(n: int, title: str, desc: str, stops: list, body: list) -> None:
    """Write one picture, with the gold filter ready to use."""
    write_svg(sys.argv[1], "midas", n, title, desc, stops, [f"<defs>{GILD}</defs>"] + body)


def gild(*parts: str) -> str:
    """Turn drawings to gold: light parts shine, dark parts go deep bronze."""
    return f'<g filter="url(#gild)">{"".join(parts)}</g>'


def sparkle(pts: list, col: str = "#FFFBE2") -> str:
    """Four-pointed twinkles; each point is (x, y, size)."""
    return "".join(path(f"M{x} {y - r} Q{x + r * .14:g} {y - r * .14:g} {x + r} {y} Q{x + r * .14:g} {y + r * .14:g} {x} {y + r} "
                        f"Q{x - r * .14:g} {y + r * .14:g} {x - r} {y} Q{x - r * .14:g} {y - r * .14:g} {x} {y - r}Z", col, flat=True) for x, y, r in pts)


def word(x: float, y: float, text: str, size: int = 44, col: str = "#8A4B12", rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF9E6" stroke-width="7" paint-order="stroke">{text}</text>')


# ---------------------------------------------------------------- people
@dataclass(frozen=True)
class Look:
    """What one person looks like. high: shoulder height; wide: half the shoulders; hem: half the hem; head: head size."""
    skin: str
    skin_d: str
    robe: str
    robe_d: str
    wrap: str
    hair: str
    high: float
    wide: float
    hem: float
    head: float
    arm: float


CAST = {
    "midas": Look("#DDA377", "#BC7F56", "#FBF0DA", "#DCC8A4", "#7B4C9E", "#64422F", 138, 36, 58, 1.0, 17),
    "mary": Look("#EDB88F", "#CB8D66", "#F0785E", "#CC5541", "#2FA59B", "#7A4A2C", 84, 23, 42, .92, 13),
    "stranger": Look("#F2BC92", "#D18E63", "#FFFFFF", "#D5E0EA", "#3E8FC4", "#EBA93A", 152, 31, 44, .95, 15),
}


def face(who: str, mood: str, look: tuple) -> str:
    """Eyes, brows, nose and mouth. look: which way the pupils go, about -4 to 4 each way."""
    lx, ly = look
    skin_d, hair = CAST[who].skin_d, CAST[who].hair
    out = ell(-26, 11, 8, 6, CHEEK, .5) + ell(26, 11, 8, 6, CHEEK, .5)
    if mood == "happy":
        out += stroke("M-23 -3 q8 -9 16 0 M7 -3 q8 -9 16 0", INK, 3.6)
    elif mood == "asleep":
        out += stroke("M-23 -4 q8 7 16 0 M7 -4 q8 7 16 0", INK, 3.4)
    elif mood == "ouch":
        out += stroke("M-23 -10 L-9 -4 L-23 3 M23 -10 L9 -4 L23 3", INK, 3.8)
    else:
        r = 10.5 if mood == "oh" else 8.6
        out += "".join(ell(a, -4, r, r, "#fff") + ell(a + lx, -4 + ly, 5.4, 5.4, INK) + ell(a + lx + 1.8, -6 + ly, 1.8, 1.8, "#fff") for a in (-15, 15))
    brow = {"sad": "M-25 -15 L-9 -21 M25 -15 L9 -21", "hmm": "M-25 -18 L-8 -17 M25 -23 L9 -19", "oh": "M-25 -21 q8 -6 16 -2 M25 -21 q-8 -6 -16 -2"}
    out += stroke(brow.get(mood, "M-24 -17 q8 -5 15 -1 M24 -17 q-8 -5 -15 -1"), hair, 4 if who == "midas" else 3)
    out += ell(0, 8, 7 if who == "midas" else 4.5, 5.5 if who == "midas" else 3.6, skin_d)
    if mood in ("happy", "talk"):
        return out + path("M-13 19 Q0 23 13 19 Q10 34 0 34 Q-10 34 -13 19Z", LIP) + ell(0, 30, 6, 3, "#E98A86")
    if mood == "ouch":
        return out + path("M-15 18 Q0 14 15 18 Q18 42 0 42 Q-18 42 -15 18Z", LIP) + ell(0, 35, 8, 5, "#E98A86")
    if mood == "oh":
        return out + ell(0, 26, 6, 7.5, LIP)
    if mood in ("sad", "hmm"):
        return out + stroke("M-9 27 q9 -8 18 0", LIP, 3.4)
    return out + stroke("M-11 21 q11 10 22 0", LIP, 3.4)


def crown() -> str:
    return (path("M-34 -26 L-40 -62 L-21 -46 L0 -70 L21 -46 L40 -62 L34 -26 Q0 -38 -34 -26Z", GOLD) + stroke("M-33 -30 Q0 -42 33 -30", GOLD_D, 4)
            + ell(0, -47, 5, 6, "#D2415A") + ell(-22, -41, 3.6, 4.4, SEA) + ell(22, -41, 3.6, 4.4, SEA))


def head(who: str, mood: str = "smile", look: tuple = (0, 0), glint: bool = False) -> str:
    """A head about 84 wide, centred on (0, 0). glint: the gold that stays in Marygold's hair."""
    c = CAST[who]
    skin = ell(-40, 3, 7, 9, c.skin) + ell(40, 3, 7, 9, c.skin) + ell(0, 0, 40, 39, c.skin)
    if who == "midas":
        back = "".join(ell(a * x, y, 15, 15, c.hair) for a in (-1, 1) for x, y in ((33, -22), (42, -4), (41, 16)))
        beard = path("M-41 0 Q-32 16 -18 15 Q0 7 18 15 Q32 16 41 0 Q50 18 42 32 Q46 50 28 54 Q18 70 0 64 Q-18 70 -28 54 Q-46 50 -42 32 Q-50 18 -41 0Z", c.hair)
        curls = stroke("M-30 34 q8 -9 12 0 q-2 8 -8 4 M30 34 q-8 -9 -12 0 q2 8 8 4 M-9 50 q9 -8 14 1 q-3 8 -9 3", "#86604A", 3)
        return back + skin + path("M-39 -8 Q-38 -40 0 -40 Q38 -40 39 -8 Q26 -26 0 -26 Q-26 -26 -39 -8Z", c.hair) + beard + curls + face(who, mood, look) + crown()
    if who == "mary":
        back = ell(0, -8, 47, 42, c.hair) + "".join(ell(a * x, y, 14, 15, c.hair) for a in (-1, 1) for x, y in ((43, 8), (47, 28), (43, 48)))
        back += stroke("M-52 24 q8 9 14 -2 M-50 46 q8 8 14 -2 M52 24 q-8 9 -14 -2 M50 46 q-8 8 -14 -2", "#9A6640", 3)
        front = path("M-40 0 Q-42 -42 0 -42 Q42 -42 40 0 Q32 -20 8 -24 Q-22 -20 -40 0Z", c.hair) + stroke("M-41 -22 Q0 -50 41 -22", c.wrap, 9)
        front += path("M34 -30 L52 -46 L56 -26Z M34 -30 L54 -16 L40 -8Z", c.wrap)
        if glint:
            front += stroke("M-30 -14 Q-20 -28 0 -29 M12 -28 Q28 -22 35 -8 M-54 18 q4 14 -2 26 M54 18 q-4 14 2 26 M-38 6 q-6 16 -2 40 M40 6 q6 16 2 40", "#FFD251", 4)
        return back + skin + front + face(who, mood, look)
    curls = "".join(ell(38 * math.cos(math.radians(a)), -8 + 36 * math.sin(math.radians(a)), 15, 15, c.hair) for a in range(170, 371, 25))
    leaves = "".join(group(sgn * 36 * math.cos(math.radians(a)), -8 + 32 * math.sin(math.radians(a)), 1, path("M0 0 Q12 -12 26 0 Q12 10 0 0Z", LEAF if sgn > 0 else "#7DB65E"),
                           flip=sgn < 0, shadow=False, rot=sgn * (a + 70)) for sgn in (1, -1) for a in (190, 210, 230, 250))
    return curls + skin + path("M-38 -8 Q-36 -38 0 -38 Q36 -38 38 -8 Q26 -24 12 -20 Q0 -30 -12 -20 Q-26 -24 -38 -8Z", c.hair) + leaves + face(who, mood, look)


def legs_of(c: Look, pose: str) -> str:
    """Bare legs and sandals. pose: stand, run or hop."""
    hip = -c.high * .42
    feet = {"stand": ((-c.wide * .5, -8), (c.wide * .5, -8)), "run": ((-c.hem * 1.1, -26), (c.hem * .95, -10)), "hop": ((-c.hem * .8, -46), (c.wide * .4, -8))}[pose]
    out = ""
    for sgn, (fx, fy) in zip((-1, 1), feet):
        out += stroke(f"M{sgn * c.wide * .4:g} {hip:g} L{fx:g} {fy:g}", c.skin, c.arm) + stroke(f"M{fx - 8:g} {fy - 9:g} h16", "#7A4B31", 3.4)
        out += ell(fx + (sgn * 5 if pose == "stand" else 7), fy + 4, c.arm, 6.5, "#7A4B31")
    return out


def dress(who: str) -> str:
    """The chiton, with Midas's purple wrap or a belt."""
    c = CAST[who]
    h, w, e, y = c.high, c.wide, c.hem, 30 if who == "midas" else 26
    out = path(f"M{-w + 4} {-h} Q{-w - 10} {-h * .55:g} {-e} {-y} Q0 {-y + 10} {e} {-y} Q{w + 10} {-h * .55:g} {w - 4} {-h} Q0 {-h - 9:g} {-w + 4} {-h}Z", c.robe)
    out += stroke(f"M{-e * .55:g} {-y} L{-w * .4:g} {-h * .55:g} M0 {-y + 3} V{-h * .5:g} M{e * .55:g} {-y} L{w * .4:g} {-h * .55:g}", c.robe_d, 3.4)
    if who == "midas":
        out += path(f"M{-w + 2} {-h - 2} L{-w + 28} {-h - 5} Q8 {-h * .62:g} {e - 6} {-h * .52:g} L{e + 1} {-y - 14} Q0 {-h * .28:g} {-w - 12} {-h * .5:g}Z", c.wrap)
        return out + stroke(f"M{-w + 18} {-h + 4} Q0 {-h * .5:g} {e - 6} {-h * .4:g} M{-w + 5} {-h + 14} Q-10 {-h * .42:g} {e - 4} {-h * .3:g}", "#5D3680", 3.4)
    return out + stroke(f"M{-w - 4} {-h * .6:g} Q0 {-h * .54:g} {w + 4} {-h * .6:g}", c.wrap, 9) + stroke(f"M{-e + 4} {-y - 2} Q0 {-y + 8} {e - 4} {-y - 2}", c.wrap, 5)


def figure(who: str, x: float, y: float, s: float, mood: str = "smile", look: tuple = (0, 0), arms: tuple = ((-54, -70), (54, -70)), pose: str = "stand",
           front: str = "", gold: bool = False, glint: bool = False, flip: bool = False, rot: float = 0, tilt: float = 0) -> str:
    """One person, feet at (x, y). arms: two hands as (x, y), or (x, y, fx, fy) with a pointing finger. gold: golden clothes.
    front: things held, drawn under the hands."""
    c = CAST[who]
    clothes = dress(who) + "".join(ell(a * (c.wide - 5), -c.high + 8, c.arm * .85, c.arm * .8, c.wrap if who == "midas" and a < 0 else c.robe) for a in (-1, 1))
    out = legs_of(c, pose) + rect(-9, -c.high - 14, 18, 20, c.skin_d) + (gild(clothes) if gold else clothes)
    limbs, hands = "", ""
    for sgn, hand in zip((-1, 1), arms):
        hx, hy = hand[:2]
        sx, sy = sgn * (c.wide - 3), -c.high + 12
        d = f"M{sx} {sy} Q{(sx + hx) / 2 + sgn * 9:g} {(sy + hy) / 2 + 12:g} {hx} {hy}"
        limbs += stroke(d, c.skin_d, c.arm + 2.6) + stroke(d, c.skin, c.arm)
        hands += ell(hx, hy, c.arm * .62, c.arm * .62, c.skin)
        if len(hand) == 4:
            hands += stroke(f"M{hx} {hy} l{hand[2]} {hand[3]}", c.skin_d, c.arm * .56) + stroke(f"M{hx} {hy} l{hand[2]} {hand[3]}", c.skin, c.arm * .42)
    top = f'<g transform="translate(0 {-c.high - 36 * c.head:g}) rotate({tilt}) scale({c.head})">{head(who, mood, look, glint)}</g>'
    return group(x, y, s, out + top + limbs + front + hands, flip, rot=rot)


def tears(x: float, y: float) -> str:
    return ell(x, y, 4, 6, "#8FD0EE") + ell(x + 2, y + 15, 3.4, 5, "#8FD0EE")


# ---------------------------------------------------------------- things
def rose(x: float, y: float, s: float = 1) -> str:
    out = ell(-10, 3, 13, 12, PINK_D) + ell(10, 3, 13, 12, PINK_D) + ell(0, -8, 13, 12, PINK) + ell(0, 5, 14, 12, PINK)
    return group(x, y, s, out + ell(0, -1, 9, 9, PINK_L) + stroke("M-4 -1 q4 -7 8 0 q-3 7 -8 3", PINK_D, 2.6), shadow=False)


def stem_rose(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    """One cut rose, held at the foot of the stem."""
    return group(x, y, s, stroke("M0 0 V-52", LEAF_D, 5) + path("M0 -18 Q18 -36 28 -20 Q14 -8 0 -18Z", LEAF) + rose(0, -64, 1.05), rot=rot, shadow=False)


def bush(x: float, y: float, s: float = 1) -> str:
    out = "".join(ell(a, b, r, r * .92, LEAF_D if i % 2 else LEAF) for i, (a, b, r) in enumerate(((-46, -34, 40), (46, -34, 40), (0, -44, 46), (-26, -78, 36), (28, -80, 36))))
    return group(x, y, s, out + "".join(rose(a, b, .82) for a, b in ((-58, -36), (-20, -26), (24, -34), (62, -30), (-36, -76), (4, -66), (38, -84), (0, -104))))


def snail(x: float, y: float, s: float = 1, flip: bool = False) -> str:
    out = path("M-30 0 Q-30 -10 -8 -10 H16 Q22 -30 30 -30 Q42 -28 36 -12 Q34 0 22 0Z", "#E3B98C") + stroke("M28 -28 L24 -42 M34 -28 L40 -41", "#E3B98C", 3)
    out += ell(24, -43, 3, 3, INK) + ell(41, -42, 3, 3, INK) + ell(-6, -22, 21, 20, "#5F86C4") + stroke("M-6 -22 q6 -6 9 1 q0 10 -11 9 q-12 -4 -8 -15 q8 -12 20 -5", "#34548C", 3.4)
    return group(x, y, s, out, flip)


def coin(x: float, y: float, r: float = 13, squash: float = .5) -> str:
    return ell(x, y + 4, r, r * squash, GOLD_D) + ell(x, y, r, r * squash, GOLD) + ell(x, y, r * .6, r * squash * .6, GOLD_L)


def heap(x: float, y: float, w: float, h: float) -> str:
    """A hill of coins, w to each side and h high."""
    out = path(f"M{-w} 0 Q{-w * .5:g} {-h * .5:g} {-w * .16:g} {-h} Q0 {-h * 1.08:g} {w * .16:g} {-h} Q{w * .5:g} {-h * .5:g} {w} 0Z", "#D99A28")
    rows = max(3, int(h / 19))
    for i in range(rows):
        half = w * (i + .45) / rows * .86
        count = max(1, int(half / 17))
        out += "".join(coin(-half + (2 * half) * (k + .5) / count + (i % 2) * 5, -h + 12 + i * (h - 8) / rows) for k in range(count))
    return group(x, y, 1, out)


def jug(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    out = stroke("M16 -72 Q50 -70 34 -34", CLAY_D, 8) + path("M-16 -84 H16 L12 -64 Q40 -44 26 -10 Q20 0 0 0 Q-20 0 -26 -10 Q-40 -44 -12 -64Z", CLAY) + ell(0, -84, 18, 5, CLAY_D)
    return group(x, y, s, out + stroke("M-30 -38 H30", "#4A2A20", 4) + stroke("M-28 -28 l7 -6 l7 6 l7 -6 l7 6 l7 -6 l7 6 l7 -6 l7 6", "#4A2A20", 3), rot=rot)


def plate(x: float, y: float, s: float, food: str) -> str:
    return group(x, y, s, ell(0, 0, 58, 15, "#2F7F95") + ell(0, -3, 46, 10, "#BFE3E2") + food)


def grapes(x: float, y: float, s: float = 1) -> str:
    dots = [(-18, 0), (0, 0), (18, 0), (-10, 15), (9, 15), (0, 30)]
    return group(x, y, s, stroke("M0 -8 V-24", WOOD_D, 5) + path("M0 -16 Q14 -34 30 -20 Q18 -6 0 -16Z", LEAF) + "".join(ell(a, b, 11, 11, "#7A4FA3") + ell(a - 3, b - 4, 3, 3, "#C6A5DE") for a, b in dots), shadow=False)


def fish(x: float, y: float, s: float = 1) -> str:
    out = path("M34 -14 L62 -32 L58 -12 L62 6Z", "#4C86A8") + path("M-44 -12 Q-10 -42 40 -14 Q-8 10 -44 -12Z", "#79B4CC")
    return group(x, y, s, out + ell(-27, -15, 4, 4, INK) + stroke("M-14 -24 q6 11 0 20 M2 -24 q5 10 0 18 M17 -20 q4 6 0 12", "#4C86A8", 3), shadow=False)


def bun(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M-30 0 Q-34 -32 0 -33 Q34 -32 30 0Z", "#D08A4C") + stroke("M-12 -26 l6 12 M4 -28 l5 12 M18 -23 l3 10", "#F6D9A8", 4), shadow=False)


def bowl(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M-38 -30 H38 Q32 0 0 0 Q-32 0 -38 -30Z", "#E9EEF0") + ell(0, -30, 38, 9, "#FFFDF4") + path("M-24 -12 l8 -8 l8 8 l8 -8 l8 8 l8 -8 l8 8", "#2F7F95", flat=True))


def honey(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M-22 -44 H22 Q34 -20 20 0 H-20 Q-34 -20 -22 -44Z", CLAY) + ell(0, -44, 23, 7, "#F0A52E") + stroke("M8 -42 L22 -72", WOOD_D, 5) + stroke("M-27 -20 H27", "#4A2A20", 4))


def chair(x: float, y: float, s: float = 1) -> str:
    out = stroke("M-34 -56 Q-30 -20 -48 0 M34 -56 Q30 -20 48 0 M-34 -56 Q-28 -96 -46 -128", WOOD_D, 10) + rect(-42, -66, 84, 14, WOOD) + rect(-36, -78, 72, 15, "#3F8FA3", 6)
    return group(x, y, s, out + stroke("M-54 -128 Q-40 -120 -34 -132", WOOD, 13))


def lamp(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, stroke("M0 0 V-150 M-24 0 Q0 -26 24 0", "#5E6672", 8) + path("M-30 -166 H34 Q30 -146 0 -146 Q-26 -146 -30 -166Z", CLAY) + path("M30 -168 q-10 -14 2 -30 q12 16 -2 30Z", "#FF9D3B"))


# ---------------------------------------------------------------- places
def column(x: float, y: float, h: float, s: float = 1, col: str = STONE, dark: str = STONE_D) -> str:
    w = 26 * s
    out = path(f"M{-w * .82:g} {-h} H{w * .82:g} L{w} 0 H{-w}Z", col) + stroke(" ".join(f"M{k * w * .5:g} {-h + 8:g} L{k * w * .58:g} -6" for k in (-1, 0, 1)), dark, 4 * s)
    out += rect(-w * 1.35, -10 * s, w * 2.7, 14 * s, col) + rect(-w * 1.4, -h - 14 * s, w * 2.8, 14 * s, col) + "".join(ell(a * w, -h + 4 * s, 11 * s, 11 * s, col) + ell(a * w, -h + 4 * s, 4.5 * s, 4.5 * s, dark) for a in (-1, 1))
    return group(x, y, 1, out)


def palace(x: float, y: float, s: float = 1) -> str:
    out = rect(-150, -140, 300, 140, "#E9A98B") + rect(-34, -98, 68, 98, "#5E3A4E", 6)
    out += "".join(column(a, 0, 126, .66) for a in (-136, -76, 76, 136)) + rect(-172, -160, 344, 24, STONE)
    out += path("M-184 -158 L0 -232 L184 -158Z", CLAY) + path("M-138 -166 L0 -220 L138 -166Z", STONE) + ell(0, -184, 14, 14, SEA) + rect(-180, -4, 360, 16, STONE)
    return group(x, y, s, out)


def olive(x: float, y: float, s: float = 1) -> str:
    out = stroke("M0 0 Q-14 -40 4 -66 Q14 -84 -18 -108 M2 -60 Q22 -76 34 -104", "#84664F", 17)
    out += "".join(ell(a, b, r, r * .82, k) for a, b, r, k in ((-40, -118, 40, "#8FAE7B"), (38, -116, 40, "#7C9E70"), (0, -146, 46, "#A0BC88")))
    return group(x, y, s, out + stroke("M-52 -122 l14 -8 M-30 -104 l14 -8 M26 -124 l14 -8 M46 -104 l12 -8 M-14 -152 l14 -8 M10 -140 l14 -8", "#5F7F5B", 4))


def cypress(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, stroke("M0 0 V-24", WOOD_D, 13) + path("M0 -18 Q-36 -24 -28 -80 Q-20 -150 0 -196 Q20 -150 28 -80 Q36 -24 0 -18Z", LEAF_D) + path("M0 -18 Q36 -24 28 -80 Q20 -150 0 -196Z", "#4F8A58"))


def shore(near: str = "#A9C878", far: str = "#7FB0A0") -> list:
    """The sea with an island behind, then the green garden."""
    return [torn("M-20 330 Q120 262 260 316 L300 400 H-20Z", far), torn("M-20 340 Q400 322 820 340 V640 H-20Z", SEA), stroke("M330 372 q14 -8 28 0 M470 390 q14 -8 28 0 M620 366 q14 -8 28 0 M710 396 q14 -8 28 0", "#D6F1EE", 4),
            torn("M-20 430 Q200 396 420 424 Q640 446 820 410 V640 H-20Z", near)]


def key_band(y: float, col: str, back: str) -> str:
    """A strip of Greek key pattern across the wall."""
    return rect(-10, y, 820, 38, back) + stroke(" ".join(f"M{x} {y + 30} V{y + 8} H{x + 26} V{y + 23} H{x + 13} V{y + 17}" for x in range(4, 800, 40)), col, 4)


def sea_window(x: float, y: float, w: float, h: float, sky: str = "#A9DDE8", sea: str = SEA) -> str:
    return rect(x - 12, y - 12, w + 24, h + 24, STONE, 4, True) + rect(x, y, w, h, sky, 2) + path(f"M{x} {y + h * .62:g} H{x + w} V{y + h} H{x}Z", sea) + rect(x - 20, y + h + 8, w + 40, 14, STONE_D)


def room(wall: str, band: str, floor: str, floor_d: str, window: str = "", y: float = 460) -> list:
    """Inside the palace: painted wall, key pattern, tiled floor."""
    return [rect(-10, -10, 820, 640, wall), key_band(28, "#FFF6E2", band), window, path(f"M-10 {y} H810 V620 H-10Z", floor),
            stroke(f"M-10 {y + 44} H810 M-10 {y + 98} H810 M120 {y} L40 610 M300 {y} L262 610 M500 {y} L538 610 M680 {y} L760 610", floor_d, 3.4)]


def vault(beam: str) -> list:
    """The treasure room under the palace, with one small window and one sunbeam."""
    stones = " ".join(f"M{x + (j % 2) * 60} {j * 66} v66" for j in range(8) for x in range(-20, 820, 120)) + " ".join(f" M-10 {j * 66} H810" for j in range(1, 8))
    return [rect(-10, -10, 820, 640, "#4B4470"), stroke(stones, "#3B355C", 5), path("M-10 500 H810 V620 H-10Z", "#352F54"), f'<path d="{beam}" fill="#FFE9A0" opacity=".42"/>']


def rays(x: float, y: float, r: float, n: int = 16, op: float = .5) -> str:
    """Broad beams of light around the stranger."""
    out, step = "", math.pi / n
    for k in range(n):
        a = 2 * k * step
        out += f"M{x} {y} L{x + r * math.cos(a - step / 2):.0f} {y + r * math.sin(a - step / 2):.0f} L{x + r * math.cos(a + step / 2):.0f} {y + r * math.sin(a + step / 2):.0f}Z "
    return f'<path d="{out}" fill="#FFF6CC" opacity="{op}"/>' + ell(x, y, 150, 150, "#FFF6CC", op * .8) + ell(x, y, 105, 105, "#FFFBE6", op)


def bed(x: float, y: float, s: float, cover: str, dark: str, gold: bool = False, sleeper: str = "") -> str:
    """A bed seen from the side, pillow on the left. gold: a golden blanket. sleeper: drawn between pillow and blanket."""
    frame = stroke("M-210 0 V-120 M210 0 V-84", WOOD_D, 20) + rect(-214, -64, 428, 28, WOOD) + rect(-200, -88, 400, 28, "#F6EBDD", 10) + rect(-196, -124, 116, 42, "#fff", 18)
    quilt = path("M-92 -92 Q-60 -156 20 -148 Q130 -150 204 -96 L206 -44 Q60 -34 -84 -46Z", cover) + stroke("M-60 -76 Q20 -118 120 -112 M-40 -56 Q60 -84 186 -74", dark, 4)
    return group(x, y, s, frame + sleeper + (gild(quilt) if gold else quilt))


def table(y: float, col: str = WOOD, dark: str = WOOD_D) -> str:
    return stroke(f"M110 {y + 14} L92 620 M690 {y + 14} L708 620", dark, 24) + rect(30, y, 740, 34, col, 8, True) + stroke(f"M60 {y + 18} H400 M460 {y + 18} H730", dark, 3)


def drops(pts: list, col: str = "#BFE9F5") -> str:
    return "".join(path(f"M{x} {y - r * 1.6:g} Q{x + r} {y - r * .2:g} {x + r * .8:g} {y + r * .4:g} Q{x} {y + r * 1.3:g} {x - r * .8:g} {y + r * .4:g} Q{x - r} {y - r * .2:g} {x} {y - r * 1.6:g}Z", col, flat=True) for x, y, r in pts)


# ---------------------------------------------------------------- pages
MAUVE, MAUVE_B = "#C9B4DC", "#8E6BB0"      # bedroom
AQUA, AQUA_B = "#9FD3CF", "#2F8C93"        # breakfast room
TILE, TILE_D = "#E8C3A0", "#CB9A74"

page(1, "The Golden Touch",
     "King Midas, with a crown, a curly brown beard and a purple wrap, stretches out one finger and touches a rose bush, which has turned to shining gold. On his other side his little girl Marygold, in a coral dress, holds a real pink rose beside a green bush.", DAY,
     [sun(700, 82, 40), cloud(400, 76, .8)] + shore() + [palace(566, 430, .84), cypress(752, 462, 1.0), gild(cypress(46, 470, 1.15), bush(150, 560, 1.5)), bush(724, 584, 1.0),
      figure("midas", 400, 582, 1.5, "talk", (-4, 0), ((-92, -118, -22, 2), (56, -66))), figure("mary", 588, 588, 1.42, "smile", (-4, -2), ((-40, -40), (36, -70)), front=stem_rose(36, -62, .72, 14)),
      sparkle([(112, 392, 22), (236, 378, 26), (60, 330, 14), (214, 500, 13), (40, 520, 16), (268, 440, 12)])])

page(2, "A king by the sea",
     "In a garden by the blue sea, in front of a palace with columns, little Marygold runs up with a bunch of yellow flowers. King Midas looks down at the gold coins in his hand.", DAY,
     [sun(96, 84, 40), cloud(300, 90, .9), cloud(690, 64, .7)] + shore() + [palace(210, 438, .98), olive(420, 446, .8), cypress(760, 470, 1.2), bush(66, 520, .7),
      figure("midas", 592, 578, 1.4, "smile", (-3, 4), ((-66, -88), (52, -62)), front=coin(-74, -98, 10) + coin(-60, -101, 10) + coin(-68, -108, 10)),
      figure("mary", 330, 584, 1.35, "happy", arms=((-46, -58), (48, -78)), pose="run", rot=5,
             front="".join(stroke(f"M46 -72 L{a} {b}", LEAF_D, 3.4) + ell(a, b, 9, 9, "#FFDB3D") + ell(a, b, 3.4, 3.4, "#E99A1E") for a, b in ((36, -106), (50, -116), (64, -106), (54, -100))))])

page(3, "Chink, chink, chink",
     "Down in the dark treasure room a single sunbeam falls on heaps of gold. King Midas holds up a coin and looks at a huge gold cup, where his own wobbly face grins back at him.", NIGHT,
     vault("M60 0 L170 0 L560 620 L250 620Z") + [heap(110, 600, 200, 150), figure("midas", 270, 640, 1.75, "talk", (4, 1), ((-60, -76), (54, -168)), front=coin(56, -186, 15, 1)),
      group(596, 596, 1.0, stroke("M-124 -250 Q-196 -240 -170 -160 Q-150 -120 -108 -130 M124 -250 Q196 -240 170 -160 Q150 -120 108 -130", GOLD_D, 17) + path("M-46 0 Q-10 -20 -16 -64 H16 Q10 -20 46 0Z", GOLD_D)
            + path("M-134 -290 H134 Q136 -120 60 -72 Q0 -48 -60 -72 Q-136 -120 -134 -290Z", GOLD) + ell(0, -290, 134, 25, GOLD_D) + ell(0, -286, 116, 17, "#7A4B12")
            + gild(f'<g transform="translate(0 -174) scale(1.45 .98) rotate(6)">{head("midas", "talk", (-3, 0))}</g>') + stroke("M-112 -244 Q-108 -168 -76 -120", GOLD_L, 8)),
      heap(740, 612, 130, 80), heap(440, 620, 110, 60), sparkle([(470, 270, 18), (724, 330, 15), (90, 440, 16), (690, 520, 14)])])

page(4, "Somebody in the sunbeam",
     "A cheerful young stranger with fair curls and a wreath of leaves stands shining in the sunbeam. King Midas, sitting low among his heaps of coins, stares up at him with wide eyes.", NIGHT,
     vault("M470 0 L600 0 L740 620 L390 620Z") + [rays(560, 290, 330, 14, .3), heap(330, 560, 150, 100), heap(744, 590, 150, 110), figure("stranger", 560, 560, 1.55, "smile", (-4, 2), ((-64, -104), (52, -72))),
      figure("midas", 190, 640, 1.3, "oh", (4, -3), ((-66, -120), (66, -130))), heap(180, 626, 240, 110), heap(470, 630, 110, 50), sparkle([(420, 160, 18), (690, 190, 20), (330, 440, 13), (742, 470, 15), (110, 500, 14)])])

page(5, "The wish",
     "Very close up, King Midas clasps his hands and makes his wish. The stranger smiles and holds up one finger with a bright spark on its tip, and his light fills the whole room.", WARM,
     [rays(600, 250, 760, 18, .55), figure("midas", 220, 760, 2.7, "talk", (4, -1), ((-8, -86), (8, -86))), figure("stranger", 590, 790, 2.55, "talk", (-4, 1), ((-72, -196, 0, -20), (52, -80))),
      sparkle([(406, 206, 46)], "#FFFFFF"), sparkle([(406, 206, 30)], GOLD), sparkle([(330, 90, 16), (470, 90, 20), (740, 100, 18), (400, 400, 14), (60, 120, 14)], "#FFFFFF")])

page(6, "Nothing yet",
     "In the grey light before sunrise King Midas lies in bed, still wearing his crown. He presses one finger on a wooden chair, but the chair is still a plain wooden chair, and he looks disappointed.", NIGHT,
     room("#8D93AE", "#666C8E", "#767A98", "#5F6385", sea_window(560, 130, 150, 160, "#B9BFD2", "#6E7F9E")) + [chair(112, 566, 1.5),
      bed(500, 576, 1.35, "#7487B8", "#566A9C", sleeper=f'<g transform="translate(-128 -160) rotate(-10)">{head("midas", "sad", (-4, 3))}</g>'),
      stroke("M392 424 Q290 470 214 446", CAST["midas"].skin_d, 27) + stroke("M392 424 Q290 470 214 446", CAST["midas"].skin, 23) + ell(208, 446, 15, 14, CAST["midas"].skin) + stroke("M202 446 L172 449", CAST["midas"].skin, 10)])

page(7, "The first sunbeam",
     "A bright sunbeam pours through the window. King Midas sits up in bed with both arms in the air, and the blanket he has touched is shining gold.", DAWN,
     room("#F2C5B4", "#D9826B", "#E3AF8C", "#C68C68", sea_window(66, 120, 170, 170, "#FFDCA0", "#EFA98C") + ell(150, 212, 32, 32, "#FFF1B0")) + ['<path d="M66 120 H236 L800 520 V620 H330Z" fill="#FFF3B8" opacity=".5"/>',
      group(430, 640, 1, rect(-330, -330, 34, 340, WOOD_D) + rect(300, -330, 34, 340, WOOD_D) + rect(-300, -270, 600, 270, "#C98B5E", 12) + rect(-190, -290, 380, 130, "#fff", 40)),
      figure("midas", 430, 610, 1.75, "happy", arms=((-88, -196), (88, -196))),
      gild(path("M96 640 Q90 500 160 480 Q300 440 430 462 Q580 440 700 480 Q776 500 764 640Z", "#B9C4E8", True), stroke("M170 520 Q300 480 420 506 M480 504 Q600 480 700 520 M150 580 Q320 530 500 560 Q620 574 720 560", "#8E9AC8", 6)),
      sparkle([(160, 470, 24), (330, 540, 18), (620, 500, 26), (724, 580, 16), (520, 580, 14)]), word(620, 170, "Ting!", 74, rot=-8)])

page(8, "Touch! Ting! Gold!",
     "King Midas dashes across his bedroom in clothes that are now gold. The lamp, the chair and the curtain behind him have all turned to gold, and he reaches one finger towards a blue striped jar that is next.", DAWN,
     room(MAUVE, MAUVE_B, TILE, TILE_D, sea_window(110, 140, 150, 170)) + [gild(path("M60 96 H150 Q140 220 74 300 Q50 330 58 440 H34 Q30 220 60 96Z", "#C95C78", True), stroke("M88 104 Q80 200 58 280 M120 104 Q112 200 70 290", "#8F3A58", 5), stroke("M48 300 Q70 312 84 294", "#F6D9A8", 9)), stroke("M30 92 H300", WOOD_D, 10),
      gild(lamp(330, 500, 1.5), chair(150, 566, 1.4)), rect(628, 440, 140, 24, STONE) + column(698, 580, 122, 1.1),
      group(698, 440, 1.35, path("M-24 -112 H24 L18 -88 Q60 -60 34 -12 Q26 0 0 0 Q-26 0 -34 -12 Q-60 -60 -18 -88Z", "#3E7FBF") + stroke("M-42 -52 H42 M-40 -34 H40", "#E9F3F8", 7) + ell(0, -112, 27, 7, "#2A5C92")),
      figure("midas", 478, 582, 1.5, "talk", (4, 0), ((-72, -96), (82, -124, 22, -3)), "run", gold=True, rot=5), sparkle([(330, 230, 24), (210, 380, 20), (52, 210, 18), (110, 520, 14), (420, 470, 14)]), word(500, 150, "Ting! Ting! Ting!", 44, rot=-4)])

page(9, "The little handkerchief",
     "Looking down on a table: two big hands hold a square handkerchief that has turned to gold, with a crooked stitched flower and heart on it. Beside it lies an open scroll, all gold and quite blank.", DAWN,
     [rect(-10, -10, 820, 640, "#8A5A6E"), stroke("M-10 130 H810 M-10 290 H810 M-10 450 H810", "#6E4458", 5),
      gild(group(590, 210, 1, rect(-150, -100, 300, 200, "#F3E6CB") + rect(-182, -118, 40, 236, "#C9AE80", 16) + rect(142, -118, 40, 236, "#C9AE80", 16), rot=9)),
      gild(group(310, 330, 1, path("M-140 -132 Q0 -146 136 -136 Q148 0 138 130 Q0 142 -142 134 Q-132 0 -140 -132Z", "#F4F6FA")
                 + f'<path d="M-122 -116 H120 V114 H-124Z" fill="none" stroke="#7A6A9A" stroke-width="6" stroke-dasharray="13 10" stroke-linecap="round"/>'
                 + stroke("M-34 64 Q-42 20 -32 -10", "#5C6A5A", 6) + "".join(ell(-32 + 24 * math.cos(k * 1.26), -30 + 24 * math.sin(k * 1.26), 12, 12, "#8B79A8") for k in range(5)) + ell(-32, -30, 10, 10, "#fff")
                 + path("M48 34 Q18 6 34 -6 Q46 -10 50 6 Q58 -12 72 -2 Q84 14 48 34Z", "#8B79A8"), rot=-6)),
      *[group(x, y, 1.3, stroke(d, CAST["midas"].skin_d, 60) + stroke(d, CAST["midas"].skin, 54) + ell(0, 0, 38, 34, CAST["midas"].skin)
              + stroke("M10 -18 L50 -34 M20 0 L62 -8 M20 16 L56 20", CAST["midas"].skin_d, 21) + stroke("M10 -18 L50 -34 M20 0 L62 -8 M20 16 L56 20", CAST["midas"].skin, 17), f)
        for x, y, d, f in ((146, 420, "M0 0 Q-30 80 -10 220", False), (474, 420, "M0 0 Q-60 80 -90 220", True))],
      sparkle([(720, 110, 24), (450, 170, 18), (540, 290, 16), (200, 190, 15), (400, 240, 12)])])

page(10, "Every single rose",
     "King Midas stands in the rose garden in his gold clothes. Behind him two rose bushes, a cypress tree and a small snail have turned to gold. In front of him the last bushes are still green with pink roses.", DAY,
     [sun(620, 76, 38), cloud(400, 110, .8)] + shore() + [cypress(690, 460, 1.15), cypress(764, 474, .9), gild(cypress(70, 470, 1.3), bush(250, 486, 1.0), bush(110, 572, 1.25)), bush(740, 520, .9), bush(626, 586, 1.45),
      figure("midas", 410, 576, 1.4, "talk", (4, 1), ((-60, -70), (76, -92, 24, 0)), gold=True, rot=4), gild(snail(278, 590, 1.1)), sparkle([(60, 420, 22), (190, 420, 18), (276, 366, 20), (40, 540, 14), (290, 520, 12)]), word(430, 176, "Ting!", 50, rot=-6)])

page(11, "It has no smell",
     "Marygold, close up, has tears on her cheeks and holds up a stiff golden rose. Behind her King Midas, in his gold clothes, looks worried and scratches his beard. The garden through the doorway is gold.", DAY,
     room(AQUA, AQUA_B, TILE, TILE_D, rect(60, 110, 250, 360, "#CDEBEA", 4) + gild(torn("M50 380 Q180 340 320 372 V474 H50Z", "#A9C878"), cypress(116, 412, 1.0), bush(220, 462, .85)) + column(48, 484, 370, 1.1) + column(322, 484, 370, 1.1)) + [
      figure("midas", 672, 590, 1.35, "hmm", (-4, 3), ((-34, -150), (56, -66)), gold=True), figure("mary", 390, 690, 2.9, "sad", (3, 3), ((-44, -44), (52, -46)), front=gild(stem_rose(52, -38, .74, 4))),
      tears(310, 372), tears(440, 378), sparkle([(566, 400, 16), (180, 330, 15), (250, 380, 12)])])

page(12, "Clonk!",
     "At breakfast King Midas holds up a bunch of grapes that has turned to solid gold and stares at it. On the table there are still a fish, warm buns, a pot of honey and Marygold's white bowl. Marygold looks up at him.", DAY,
     room(AQUA, AQUA_B, TILE, TILE_D, sea_window(330, 128, 170, 150)) + [column(70, 500, 380, 1.2), column(736, 500, 380, 1.2), figure("midas", 296, 606, 1.6, "oh", (4, -1), ((-66, -100), (72, -156)), gold=True, front=gild(grapes(72, -134, 1.0))),
      figure("mary", 586, 582, 1.6, "smile", (-4, -2), ((-40, -46), (40, -46))), table(500), plate(150, 494, 1.05, fish(0, -4, .82)), plate(330, 500, 1.05, bun(-24, -4, .7) + bun(24, -4, .7)), honey(686, 504, .95), bowl(590, 506, 1.15), word(470, 108, "Clonk!", 54, rot=-6)])

page(13, "Hot! Hot! Hot!",
     "King Midas hops on one leg with his mouth wide open, a hot gold bun flying out of it. The table and the fish, buns and honey pot on it have all turned to gold. Marygold jumps up, worried.", DAY,
     room(AQUA, AQUA_B, TILE, TILE_D) + [column(748, 480, 366, 1.1), gild(group(620, 520, 1, stroke("M-150 -70 L-166 60 M150 -70 L166 60", WOOD_D, 20) + rect(-190, -92, 380, 28, WOOD, 8)), plate(530, 422, .95, fish(0, -4, .82)), plate(646, 422, .95, bun(-24, -4, .7) + bun(22, -4, .7)), honey(750, 430, .95)),
      figure("midas", 206, 566, 1.5, "ouch", arms=((-86, -178), (84, -178)), pose="hop", gold=True, rot=-8), gild(bun(330, 190, .8)), stroke("M296 226 q10 -8 16 -14 M356 158 q6 -12 0 -20 M374 180 q12 -6 14 -16", "#fff", 5),
      figure("mary", 404, 592, 1.4, "oh", (-4, -2), ((-48, -92), (46, -92))), word(560, 170, "Hot! Hot! Hot!", 50, "#B8391F", -5), sparkle([(520, 370, 14), (646, 366, 16), (766, 350, 12)])])

GOLD_ROOM = gild(*room("#E6DCC8", "#A89878", "#C8B898", "#8E8068", sea_window(330, 130, 150, 160, "#F6F0E0", "#C0B49C")), column(70, 500, 380, 1.2), column(736, 500, 380, 1.2))

page(14, "One hug",
     "The whole room has gone gold and still. King Midas looks down sadly at Marygold, who has her arms round him and her face turned up to his. She is a little golden statue.", WARM,
     [GOLD_ROOM, figure("midas", 440, 590, 1.75, "sad", (-4, 4), ((-62, -84), (60, -66)), gold=True, tilt=-6), gild(figure("mary", 318, 592, 1.6, "smile", (4, -3), ((-34, -50), (62, -66)), tilt=6)), sparkle([(240, 330, 16), (180, 560, 12)])])

page(15, "Which would you rather have?",
     "The shining stranger is back. He stands by the wall and holds out a clay cup of cold water. King Midas goes down on the floor and reaches both hands towards golden Marygold, who stands between them.", WARM,
     [GOLD_ROOM, rays(630, 260, 300, 14, .5), figure("stranger", 636, 576, 1.5, "smile", (-4, 2), ((-74, -118), (50, -70)), front=group(-76, -124, .8, path("M-20 -30 H20 L14 8 H-14Z", CLAY) + ell(0, -30, 20, 6, "#8FD6EA"), shadow=False)),
      figure("midas", 190, 640, 1.45, "sad", (4, 0), ((-40, -80), (76, -100)), gold=True), gild(figure("mary", 396, 592, 1.5, "smile", (-3, -2), ((-46, -72), (46, -72)))), gild(rect(-10, 596, 400, 20, "#C8B898"))])

page(16, "Run, Midas, run",
     "Seen from far off, tiny King Midas races down the green hill with a gold jug, towards a wide blue river. Every tree he has brushed past is gold, and the trees ahead of him are still green.", DAY,
     [sun(690, 80, 40), cloud(470, 90, .8), torn("M-20 250 Q160 190 380 262 Q600 330 820 300 V640 H-20Z", "#8DBB8B"), torn("M-20 300 Q200 280 420 380 Q600 450 820 440 V640 H-20Z", "#A9C878"), torn("M330 640 Q470 520 620 500 Q730 480 820 486 V640Z", SEA),
      stroke("M560 560 q16 -9 32 0 M660 530 q16 -9 32 0 M700 586 q16 -9 32 0 M600 610 q16 -9 32 0", "#D6F1EE", 5), palace(120, 288, .5), gild(cypress(228, 326, .72), olive(300, 366, .72), olive(110, 420, .95), bush(214, 440, .62), olive(262, 540, 1.1)),
      olive(560, 420, .8), cypress(650, 446, .8), olive(752, 460, .9), figure("midas", 402, 520, .82, "oh", (4, 0), ((-70, -112), (66, -104)), "run", gold=True, rot=10, front=gild(jug(70, -88, .8, 12))),
      stroke("M330 470 h-34 M326 492 h-46 M334 514 h-32", "#fff", 5), sparkle([(110, 250, 14), (320, 280, 16), (90, 330, 14), (236, 410, 18)])])

page(17, "Splash!",
     "King Midas bobs up in the middle of the river with water flying everywhere and his arms in the air. His wrap is purple again, and the jug beside him has turned back to plain brown clay.", DAY,
     [cloud(140, 80, .8), torn("M-20 250 Q200 210 420 246 Q640 270 820 226 V640 H-20Z", "#8DBB8B"), olive(90, 270, .8), cypress(720, 268, .8), torn("M-20 316 Q400 290 820 316 V640 H-20Z", SEA_D),
      path("M250 420 Q190 300 120 270 Q200 270 260 330 Q260 230 210 180 Q300 210 330 320 L470 320 Q500 200 590 170 Q540 240 540 330 Q600 260 690 262 Q610 300 556 420 L540 540 H260Z", "#CDEFF6", True),
      figure("midas", 400, 610, 1.65, "happy", arms=((-88, -186), (88, -186))), jug(640, 502, 1.35, 16), torn("M-20 480 Q160 446 300 484 Q400 508 510 482 Q660 456 820 480 V640 H-20Z", SEA),
      stroke("M120 540 q16 -9 32 0 M300 560 q16 -9 32 0 M470 556 q16 -9 32 0 M220 600 q16 -9 32 0", "#D6F1EE", 5), drops([(150, 200, 12), (220, 140, 10), (320, 130, 12), (490, 130, 11), (610, 120, 13), (690, 200, 10), (90, 330, 9), (740, 330, 11)], "#F2FCFF"), word(400, 74, "SPLASH!", 64, "#1F6F8B")])

page(18, "One small violet",
     "King Midas lies on his tummy on the river bank, his hair dripping, and touches a little violet with the tip of one finger. The violet is still purple. The sand by the water glitters.", DAY,
     [torn("M-20 170 Q300 130 820 176 V640 H-20Z", SEA), stroke("M120 210 q16 -9 32 0 M560 220 q16 -9 32 0 M690 206 q16 -9 32 0", "#D6F1EE", 5), torn("M-20 280 Q300 240 820 290 V640 H-20Z", "#EBCF9A"),
      sparkle([(60, 300, 12), (420, 290, 13), (520, 312, 9), (610, 300, 14), (720, 320, 11), (770, 300, 8), (470, 326, 8)], "#FFF6B0"), torn("M-20 440 Q300 400 820 430 V640 H-20Z", "#8FBF69"),
      stroke("M60 420 Q50 340 90 300", CAST["midas"].skin, 24) + ell(94, 290, 13, 24, "#7A4B31"), path("M10 500 Q20 380 160 372 Q290 370 330 450 Q330 510 250 516 H30Z", CAST["midas"].wrap, True) + stroke("M50 480 Q90 410 180 400 M90 496 Q140 440 260 440", "#5D3680", 5),
      group(330, 380, 2.0, head("midas", "oh", (4, 4)), rot=6), stroke("M300 500 Q420 560 540 510", CAST["midas"].skin_d, 38) + stroke("M300 500 Q420 560 540 510", CAST["midas"].skin, 34) + ell(548, 506, 23, 21, CAST["midas"].skin) + stroke("M556 498 L604 470", CAST["midas"].skin_d, 17) + stroke("M556 498 L604 470", CAST["midas"].skin, 13),
      group(660, 566, 1.5, stroke("M0 0 Q-4 -40 -8 -66", LEAF_D, 6) + path("M0 0 Q-44 -8 -40 -34 Q-6 -30 0 0Z M0 0 Q44 -8 42 -36 Q8 -32 0 0Z", LEAF) + ell(-24, -80, 15, 13, "#8A5BC7") + ell(6, -82, 15, 13, "#8A5BC7") + ell(-22, -62, 14, 12, "#A47BDA") + ell(6, -62, 14, 12, "#A47BDA") + ell(-8, -54, 13, 15, "#6D41AB") + ell(-8, -69, 6, 6, "#FFD84F")),
      drops([(230, 440, 8), (440, 400, 9), (452, 330, 8), (212, 350, 8)])])

page(19, "Papa, I'm all wet!",
     "King Midas, in purple again, tips water from the clay jug over Marygold. Her hair, her face and the top of her dress are back in colour and she splutters in surprise. Her skirt and her feet are still gold.", WARM,
     [GOLD_ROOM, figure("midas", 230, 588, 1.6, "smile", (4, -1), ((-54, -74), (92, -204)), front=jug(70, -218, 1.0, 112)),
      '<clipPath id="up"><rect x="300" y="0" width="500" height="512"/></clipPath><clipPath id="low"><rect x="300" y="512" width="500" height="110"/></clipPath>',
      f'<g clip-path="url(#low)">{gild(figure("mary", 600, 590, 1.7, "oh", (-4, -3), ((-54, -98), (54, -98))))}</g><g clip-path="url(#up)">{figure("mary", 600, 590, 1.7, "oh", (-4, -3), ((-54, -98), (54, -98)), glint=True)}</g>',
      stroke("M474 292 Q540 270 566 326 M470 306 Q526 292 538 346", "#BFE9F5", 10), drops([(590, 270, 12), (640, 290, 12), (690, 340, 12), (504, 390, 11), (712, 430, 12), (490, 470, 10), (700, 500, 10), (560, 250, 9)])])

page(20, "Pink, pink, pink",
     "In the rose garden King Midas and Marygold splash water from the clay jug over the bushes. The roses are pink again, one last bush is still gold, and the snail slides along with its blue shell.", DAY,
     [sun(110, 84, 42), cloud(330, 74, .8), cloud(640, 110, .9)] + shore() + [palace(600, 430, .6), cypress(44, 470, 1.2), bush(150, 500, 1.1), bush(76, 594, 1.05), gild(bush(706, 560, 1.3)),
      figure("mary", 530, 588, 1.4, "happy", arms=((-46, -58), (58, -96)), glint=True), figure("midas", 300, 582, 1.45, "happy", arms=((-76, -112), (56, -76)), front=jug(64, -56, .85)),
      drops([(600, 420, 11), (628, 394, 12), (656, 428, 11), (640, 456, 9), (686, 402, 11), (176, 370, 11), (150, 346, 12), (124, 380, 10), (196, 336, 9)]), snail(414, 594, 1.15, True)])

page(21, "Goodnight, Marygold",
     "Night has come. Marygold sleeps under a coral blanket, with a few gold strands shining in her brown hair. King Midas sits by the bed with one finger resting softly on her hand. A pink rose stands in a cup by the moonlit window.", NIGHT,
     room("#5B5D97", "#444680", "#4C4A78", "#3C3A66", sea_window(470, 110, 210, 180, "#2B3768", "#3C5C93") + ell(610, 170, 30, 30, "#FFF3C4") + "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in ((500, 140), (540, 190), (560, 130), (660, 210))) + stroke("M590 246 h40 M598 260 h26", "#FFF3C4", 4))
     + [group(520, 300, .9, stem_rose(0, -14, 1.0, 8) + path("M-18 -34 H18 L13 0 H-13Z", CLAY)), figure("midas", 186, 640, 1.6, "smile", (4, 3), ((-56, -70), (66, -86))),
      bed(530, 588, 1.25, "#E57A66", "#B8524A", sleeper=f'<g transform="translate(-118 -148) rotate(-8) scale(.92)">{head("mary", "asleep", glint=True)}</g>'),
      stroke("M440 440 Q410 462 388 470", CAST["mary"].skin, 19) + ell(384, 472, 12, 11, CAST["mary"].skin), stroke("M262 470 Q310 510 344 486", CAST["midas"].skin, 24) + ell(346, 484, 15, 14, CAST["midas"].skin) + stroke("M350 482 L376 474", CAST["midas"].skin, 10)])
