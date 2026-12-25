#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "Aladdin and the Lamp".

Usage: python3 aladdin_gen.py <output-dir>

The cast is fixed (see CAST): Aladdin = saffron robe, teal sash, red cap (a white turban round it once he is grown);
his mother = green dress, cream headscarf; the magician = neat purple coat, lilac turban; the princess = ruby gown,
sky-blue veil, gold headband; the Sultan = blue robe, big white turban. The ring genie is teal smoke and the lamp
genie is saffron smoke.
"""
import random
import sys
from functools import partial

from paper import CHEEK, INK, LIP, burst, cloud, craft, ell, group, path, rect, stroke, sun, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "aladdin")
Pt = tuple[float, float]
Arms = tuple[Pt, Pt]
SAFFRON, SAFFRON_D, TEAL, TEAL_D, RED, GOLD, GOLD_L, CREAM = "#EDA52C", "#C67C17", "#1F8A8C", "#14605F", "#C8323C", "#E9B23C", "#FFE08C", "#FFF6E2"
PURPLE, PURPLE_D, LILAC, RUBY, RUBY_D, SKY, NAVY, TILE = "#7A459F", "#55307A", "#CDB4E6", "#C22B58", "#8F1B40", "#7FCBE0", "#1D2A5E", "#2B7FA8"
GEMS = ("#E23B54", "#2FAE74", "#3C7FE0")
DAY, DAWN = [(0, "#6CC3DF"), (1, "#FCEFCB")], [(0, "#F3A683"), (1, "#FDE7B8")]
DUSK, NIGHT = [(0, "#5B3B86"), (1, "#F08F66")], [(0, "#141C4C"), (1, "#4A4C96")]
CAST: dict[str, dict] = {  # neck height, half width at the hem, colours
    "boy": dict(neck=-112, wide=38, robe=SAFFRON, dark=SAFFRON_D, trim=RED, sash=TEAL, skin="#C98F62", hair="#2E211E", legs=TEAL_D),
    "man": dict(neck=-150, wide=46, robe=SAFFRON, dark=SAFFRON_D, trim=RED, sash=TEAL, skin="#C98F62", hair="#2E211E"),
    "mother": dict(neck=-144, wide=54, robe="#3E8E5A", dark="#2A6841", trim=GOLD_L, sash="", skin="#C08659", hair="#4A3A36"),
    "magician": dict(neck=-156, wide=46, robe=PURPLE, dark=PURPLE_D, trim="#E4E4F2", sash="", skin="#CB9468", hair="#4B4552"),
    "princess": dict(neck=-146, wide=62, robe=RUBY, dark=RUBY_D, trim=GOLD, sash=GOLD, skin="#CE9669", hair="#33211F"),
    "sultan": dict(neck=-146, wide=60, robe="#2F5FB3", dark="#204487", trim=GOLD, sash=GOLD, skin="#CB9468", hair="#F4F1EC"),
    "pal": dict(neck=-104, wide=36, robe="#D9573F", dark="#A83D2A", trim=CREAM, sash="", skin="#B67C50", hair="#241A18", legs="#5C4A72"),
    "gal": dict(neck=-104, wide=40, robe="#4C8FD0", dark="#336BA3", trim=CREAM, sash="", skin="#D6A075", hair="#3C2722", legs="#A7436B"),
}


# ---------------------------------------------------------------- people
def face(mood: str, look: Pt, brow: str) -> str:
    """Eyes, brows, nose, cheeks and mouth, for a head about 72 wide. look: where the pupils and face turn, -1 to 1."""
    lx, ly = look
    out = ell(-23, 11, 8, 6, CHEEK, .45) + ell(23, 11, 8, 6, CHEEK, .45)
    if mood in ("happy", "polite", "laugh"):
        out += stroke("M-22 -3 q8 -9 16 0 M6 -3 q8 -9 16 0", INK, 3.6)
    elif mood in ("asleep", "yawn"):
        out += stroke("M-22 -4 q8 7 16 0 M6 -4 q8 7 16 0", INK, 3.4)
    else:
        r = 10.5 if mood == "oh" else 9
        out += "".join(ell(a, -4, r, r + 1, "#fff") + ell(a + lx * 4, -4 + ly * 4, 5.2, 5.6, INK) + ell(a + lx * 4 + 1.8, -6 + ly * 4, 1.7, 1.7, "#fff") for a in (-14, 14))
    brows = {"grump": "M-25 -21 L-6 -14 M25 -21 L6 -14", "sad": "M-24 -14 L-8 -21 M24 -14 L8 -21", "oh": "M-23 -22 q8 -6 16 0 M7 -22 q8 -6 16 0", "hmm": "M-24 -18 L-7 -16 M7 -22 q8 -6 17 1"}
    out += stroke(brows.get(mood, "M-23 -17 q8 -5 16 0 M7 -17 q8 -5 16 0"), brow, 3.4) + stroke("M-3 7 q3 4 6 0", "#00000055", 2.6)
    if mood in ("happy", "talk", "laugh"):
        d = 34 if mood == "laugh" else 27
        return out + path(f"M-12 14 Q0 17 12 14 Q10 {d} 0 {d} Q-10 {d} -12 14Z", LIP)
    if mood == "polite":  # every tooth on show
        return out + path("M-19 12 Q0 18 19 12 Q16 28 0 28 Q-16 28 -19 12Z", "#fff") + stroke("M-19 12 Q0 18 19 12 Q16 28 0 28 Q-16 28 -19 12Z M-9 16 V26 M0 17 V28 M9 16 V26", LIP, 2)
    if mood in ("oh", "yawn"):
        return out + (ell(0, 21, 10, 12, LIP) if mood == "yawn" else ell(0, 20, 6, 7, LIP))
    if mood in ("sad", "grump", "hmm"):
        return out + stroke("M-8 21 q8 -7 16 0", LIP, 3.2)
    return out + stroke("M-9 16 q9 8 18 0", LIP, 3.2)


def hat(who: str, bare: bool = False) -> str:
    """What each one wears on their head. bare: the Sultan's nightcap, or no hat at all."""
    if who in ("boy", "man"):
        out = path("M-32 -16 Q-32 -54 0 -56 Q32 -54 32 -16 Q0 -26 -32 -16Z", RED) + ell(0, -57, 5, 5, GOLD)
        if who == "boy":
            return out + stroke("M-32 -17 Q0 -29 32 -17", GOLD, 7)
        return out + path("M-40 -10 Q-50 -38 0 -42 Q50 -38 40 -10 Q0 -26 -40 -10Z", CREAM) + stroke("M-40 -18 Q-6 -38 30 -36 M-30 -14 Q8 -30 42 -24", "#D9C9A6", 3)
    if who == "magician" and not bare:
        out = path("M-38 -12 Q-54 -44 -24 -58 Q0 -76 24 -58 Q54 -44 38 -12 Q0 -28 -38 -12Z", LILAC)
        return out + stroke("M-40 -22 Q0 -56 34 -52 M-26 -17 Q12 -44 44 -36 M-34 -44 Q-10 -62 12 -64", "#A587C9", 3.4) + ell(0, -40, 8, 9, "#E4E4F2") + ell(0, -40, 4, 5, PURPLE_D)
    if who == "sultan":
        if bare:
            return path("M-36 -10 Q-36 -50 0 -52 Q52 -58 64 -8 Q42 -30 32 -24 Q36 -14 36 -10 Q0 -26 -36 -10Z", "#CFE0F2") + ell(64, -3, 10, 10, "#fff") + stroke("M-35 -12 Q0 -28 35 -12", "#fff", 9)
        out = path("M2 -52 Q-6 -98 20 -112 Q30 -84 10 -50Z", "#3FA58F") + path("M-42 -10 Q-66 -46 -28 -60 Q0 -76 28 -60 Q66 -46 42 -10 Q0 -28 -42 -10Z", "#fff")
        return out + stroke("M-46 -24 Q0 -58 44 -48 M-30 -18 Q14 -42 50 -34", "#C9CFDE", 3.4) + ell(4, -46, 9, 10, GOLD) + ell(4, -46, 5, 6, GEMS[0])
    if who == "princess":
        return stroke("M-33 -14 Q0 -36 33 -14", GOLD, 7) + ell(0, -28, 6, 7, GEMS[1])
    return ""


def head(who: str, mood: str, look: Pt, bare: bool) -> str:
    """A head centred on (0, 0), with hair, beard, scarf and hat."""
    c = CAST[who]
    skin, hair = c["skin"], c["hair"]
    out = ""
    if who == "gal":
        out += stroke("M-30 8 Q-44 28 -36 48 M30 8 Q44 28 36 48", hair, 13)
    elif who == "mother":
        out += path("M-40 -8 Q-44 -46 0 -46 Q44 -46 40 -8 Q46 34 34 52 H-34 Q-46 34 -40 -8Z", CREAM)
    if who != "mother":
        out += ell(-35, 3, 6, 8, skin) + ell(35, 3, 6, 8, skin)
    out += ell(0, 0, 35, 34, skin)
    if who == "mother":
        out += path("M-37 22 Q-46 -46 0 -46 Q46 -46 37 22 Q38 -28 0 -30 Q-38 -28 -37 22Z", CREAM) + stroke("M-35 12 Q-34 -26 0 -28 Q34 -26 35 12", TEAL, 3) + stroke("M-26 -18 Q0 -34 26 -18", hair, 5)
    elif who != "magician" or bare:
        out += path("M-36 0 Q-40 -39 0 -39 Q40 -39 36 0 Q28 -20 2 -24 Q-26 -20 -36 0Z", hair)
    if who == "sultan":
        out += path("M-35 4 Q-38 58 0 66 Q38 58 35 4 Q24 12 0 9 Q-24 12 -35 4Z", hair)
    elif who == "magician":
        out += path("M-35 2 Q-34 44 0 50 Q34 44 35 2 Q28 12 20 10 Q0 6 -20 10 Q-28 12 -35 2Z", hair)
    if who in ("sultan", "magician"):
        out += ell(look[0] * 4, 19, 21, 11, skin)
    out += f'<g transform="translate({look[0] * 4:g} {look[1] * 2:g})">{face(mood, look, hair if who != "sultan" else "#B9B3AA")}</g>'
    if who == "princess":
        out += ell(-36, 16, 4, 6, GOLD) + ell(36, 16, 4, 6, GOLD)
    return out + hat(who, bare)


def folk(who: str, x: float, y: float, s: float, mood: str = "smile", look: Pt = (0, 0), arms: Arms = ((-44, -80), (44, -80)), front: str = "",
         sit: bool = False, tilt: float = 0, rot: float = 0, bare: bool = False) -> str:
    """One of the cast. Adults are about 230 units tall, children 185; sit: cross-legged. arms: the two hands."""
    c = CAST[who]
    n, w, robe, dark = c["neck"], c["wide"], c["robe"], c["dark"]
    legs, out = c.get("legs", ""), ""
    if sit:
        n = -78 if legs else -96
    if who == "princess":  # long hair and veil, behind her
        out += f'<g transform="translate(0 {n - 40}) rotate({tilt:g})">' + path("M-34 -20 Q-72 40 -62 104 Q0 120 62 104 Q72 40 34 -20Z", SKY) + path("M-36 -8 Q-56 40 -46 78 H46 Q56 40 36 -8Z", c["hair"]) + "</g>"
    if sit:
        out += path(f"M-24 {n} Q-40 -50 -76 -22 Q-88 0 -50 2 H50 Q88 0 76 -22 Q40 -50 24 {n} Q0 {n - 10} -24 {n}Z", robe) + stroke("M-52 -6 Q-10 -28 34 -10 M52 -8 Q30 -22 12 -20", dark, 5)
    else:
        hem = -46 if legs else -10
        if legs:
            out += stroke("M-14 -50 V-14 M14 -50 V-14", legs, 22)
        out += ell(-17, -5, 16, 8, "#6A3B2C") + ell(17, -5, 16, 8, "#6A3B2C")
        out += path(f"M-25 {n} Q-34 {(n + hem) / 2:g} {-w} {hem} Q0 {hem + 9} {w} {hem} Q34 {(n + hem) / 2:g} 25 {n} Q0 {n - 10} -25 {n}Z", robe)
        out += path(f"M-25 {n} Q-34 {(n + hem) / 2:g} {-w} {hem} Q{-w * .7:g} {hem + 5} {-w * .5:g} {hem + 6} Q-20 {(n + hem) / 2:g} -13 {n - 4}Z", dark, flat=True) + stroke(f"M{-w + 3} {hem - 6} Q0 {hem + 3} {w - 3} {hem - 6}", c["trim"], 6)
        if who in ("magician", "sultan", "princess"):
            out += stroke(f"M0 {n} V{hem - 2}", c["trim"], 5)
    if who == "magician":
        out += "".join(ell(9, n + 22 + i * 20, 3.6, 3.6, "#E4E4F2") for i in range(3))
    if c["sash"]:
        yy = n + 54 if not sit else n + 46
        out += stroke(f"M-31 {yy} Q0 {yy + 7} 31 {yy}", c["sash"], 12)
    out += stroke(f"M-12 {n - 3} Q0 {n + 9} 12 {n - 3}", c["trim"], 5) + f'<rect x="-9" y="{n - 14}" width="18" height="17" fill="{c["skin"]}"/>'
    sleeves = ""
    for a, (hx, hy) in zip((-1, 1), arms):
        d = f"M{a * 22} {n + 13} Q{(a * 22 + hx) / 2 + a * 10:g} {(n + 13 + hy) / 2 + 9:g} {hx} {hy}"
        sleeves += stroke(d, dark, 21) + stroke(d, robe, 17)
    hands = "".join(ell(hx, hy, 9.5, 9.5, c["skin"]) for hx, hy in arms)
    return group(x, y, s, out + f'<g transform="translate(0 {n - 40}) rotate({tilt:g})">{head(who, mood, look, bare)}</g>' + sleeves + front + hands, rot=rot)


# ---------------------------------------------------------------- the genies
def star8(x: float, y: float, r: float, col: str, op: float = 1) -> str:
    """The eight-pointed star of the tiles: two squares, one turned."""
    q, o = r * .72, f' opacity="{op}"' if op != 1 else ""
    sq = f'<rect x="{x - q:g}" y="{y - q:g}" width="{q * 2:g}" height="{q * 2:g}"'
    return f'<g fill="{col}"{o}>{sq}/>{sq} transform="rotate(45 {x:g} {y:g})"/></g>'


def curl(x: float, y: float, r: float, col: str, w: float, flip: bool = False) -> str:
    """A spiral of smoke."""
    k = -1 if flip else 1
    return stroke(f"M{x} {y} q{k * r * .5:g} {-r * .5:g} {k * r * .7:g} {r * .1:g} q0 {r * .8:g} {-k * r * .9:g} {r * .6:g} q{-k * r * .9:g} {-r * .5:g} {-k * r * .5:g} {-r * 1.3:g} q{k * r * .8:g} {-r * .8:g} {k * r * 1.7:g} {-r * .2:g}", col, w)


def genie(kind: str, x: float, y: float, s: float, mood: str = "happy", look: Pt = (0, 0), arms: Arms = ((-120, -150), (120, -150)), rot: float = 0) -> str:
    """A genie of patterned smoke, about 380 tall, rising from (x, y). kind: "ring" (teal) or "lamp" (saffron).
    rot bends the smoke over; the head stays upright."""
    mid, dark, pale, skin = ("#2FA79B", "#17706C", "#A6E8D6", "#5CC7B4") if kind == "ring" else ("#F09A2B", "#CB5F20", "#FFE09A", "#FFC062")
    out = "".join(ell(a, b, r, r * .85, mid, .55) for a, b, r in ((-66, -100, 22), (70, -84, 18), (-44, -40, 14), (92, -196, 15)))
    out += path("M0 0 C-64 -26 44 -58 6 -92 C-14 -118 -92 -128 -88 -206 C-86 -262 -44 -284 0 -284 C44 -284 86 -262 88 -206 C92 -126 44 -120 48 -88 C54 -46 -14 -34 0 0Z", mid)
    out += path("M0 0 C-64 -26 44 -58 6 -92 C-14 -118 -92 -128 -88 -206 C-80 -170 -40 -132 14 -112 C40 -80 -10 -40 0 0Z", dark, flat=True)
    out += star8(8, -196, 27, pale) + star8(8, -196, 17, dark) + ell(8, -196, 7, 7, pale)
    out += "".join(ell(a, b, 4.5, 4.5, pale) for a, b in ((-46, -196), (-36, -168), (-14, -148), (62, -196), (52, -168), (30, -148), (22, -92), (14, -64))) + stroke("M-74 -236 Q0 -196 76 -236 M-66 -250 Q0 -214 68 -250", pale, 4.5)
    for a, (hx, hy) in zip((-1, 1), arms):
        d = f"M{a * 66} -240 Q{(a * 66 + hx) / 2 + a * 26:g} {(-240 + hy) / 2 + 16:g} {hx} {hy}"
        out += stroke(d, dark, 40) + stroke(d, mid, 33) + ell(hx, hy, 20, 19, skin) + curl((a * 66 + hx) / 2 + a * 14, (-240 + hy) / 2 + 8, 12, pale, 4.5, a < 0)
    h = path("M-34 -34 Q-52 -92 2 -100 Q-14 -126 24 -138 Q14 -116 36 -100 Q58 -78 36 -34Z", mid) + curl(4, -70, 17, pale, 5)
    h += ell(-52, 4, 10, 13, skin) + ell(52, 4, 10, 13, skin) + ell(-54, 20, 5, 8, GOLD_L) + ell(54, 20, 5, 8, GOLD_L) + ell(0, 0, 52, 47, skin)
    if kind == "lamp":
        h += path("M-50 8 Q-56 52 -22 58 Q-14 86 14 80 Q4 70 14 60 Q56 54 50 8 Q34 24 24 14 Q0 4 -24 14 Q-34 24 -50 8Z", mid) + ell(look[0] * 5, 27, 27, 15, skin)
    h += f'<g transform="translate({look[0] * 5:g} {look[1] * 3:g}) scale(1.36)">{face(mood, look, dark)}</g>'
    out += f'<g transform="translate(0 -318) rotate({-rot:g})">{h}</g>'
    return group(x, y, s, out, rot=rot)


# ---------------------------------------------------------------- props
def lamp(x: float, y: float, s: float = 1, shiny: bool = False, flip: bool = False) -> str:
    """The oil lamp, about 110 wide, standing on (x, y), spout to the right."""
    col, dark, light = ("#F2BE3F", "#C78A1E", "#FFF0B0") if shiny else ("#A9803F", "#6F5128", "#D0AC68")
    out = stroke("M-34 -34 Q-68 -50 -62 -20 Q-56 -4 -30 -16", dark, 7) + path("M-16 0 L-9 -14 H11 L18 0Z", dark)
    out += path("M-40 -30 Q-34 -8 0 -8 Q30 -8 44 -26 Q56 -40 72 -42 L68 -52 Q44 -52 32 -38 Q0 -48 -40 -30Z", col) + path("M-20 -40 Q0 -66 20 -40 Q0 -46 -20 -40Z", dark) + ell(0, -58, 5, 5, col) + stroke("M-26 -24 Q-6 -16 18 -20", light, 4)
    return group(x, y, s, out + ("" if shiny else ell(12, -28, 6, 3, "#54401F", .6) + ell(-12, -30, 5, 3, "#54401F", .6)), flip)


def gem(x: float, y: float, r: float, col: str) -> str:
    out = path(f"M{x - r} {y - r * .3:g} L{x - r * .5:g} {y - r} H{x + r * .5:g} L{x + r} {y - r * .3:g} L{x} {y + r}Z", col)
    return out + path(f"M{x - r * .5:g} {y - r} L{x} {y - r * .3:g} L{x - r} {y - r * .3:g}Z M{x} {y - r * .3:g} L{x + r * .5:g} {y - r} L{x + r} {y - r * .3:g}Z", "#ffffff77", flat=True)


def melon(x: float, y: float, r: float) -> str:
    return ell(x, y, r, r * .92, "#4FA05A") + stroke(f"M{x - r * .5:g} {y - r * .7:g} q{-r * .3:g} {r * .7:g} 0 {r * 1.4:g} M{x} {y - r * .85:g} v{r * 1.7:g} M{x + r * .5:g} {y - r * .7:g} q{r * .3:g} {r * .7:g} 0 {r * 1.4:g}", "#2F7440", 3)


def goat(x: float, y: float, s: float, col: str = "#F6EEDF", flip: bool = False, front: str = "") -> str:
    """A goat from the side, looking right, about 110 tall."""
    out = stroke("M-34 -34 V-4 M-20 -34 V-4 M20 -34 V-4 M34 -34 V-4", "#8B7560", 9) + stroke("M-46 -60 l-14 -12", col, 9) + ell(0, -50, 48, 26, col)
    out += path("M26 -54 L38 -92 H62 L52 -44Z", col) + stroke("M48 -104 Q42 -128 24 -126 M58 -104 Q56 -130 40 -134", "#8B7560", 7) + ell(60, -92, 25, 16, col) + path("M66 -80 L74 -58 L80 -80Z", "#D8C8AE") + ell(36, -96, 13, 6, "#D8C8AE")
    return group(x, y, s, out + ell(62, -97, 4, 4.5, INK) + stroke("M72 -84 q7 1 11 -4", LIP, 3) + front, flip)


def cushion(x: float, y: float, w: float, col: str) -> str:
    return path(f"M{x - w} {y - 26} Q{x} {y - 42} {x + w} {y - 26} Q{x + w + 12} {y - 8} {x + w} {y + 6} Q{x} {y + 14} {x - w} {y + 6} Q{x - w - 12} {y - 8} {x - w} {y - 26}Z", col) + star8(x, y - 13, 12, GOLD_L, .8)


def teapot(x: float, y: float, s: float) -> str:
    out = stroke("M-26 -34 Q-54 -40 -44 -12 Q-38 0 -22 -8", "#8F9BB5", 7) + path("M22 -14 Q48 -20 50 -50 L60 -52 Q62 -8 20 0Z", "#C3CCE0")
    return group(x, y, s, out + path("M-20 -52 H20 Q40 -26 24 0 H-24 Q-40 -26 -20 -52Z", "#C3CCE0") + path("M-20 -52 Q0 -78 20 -52Z", "#8F9BB5") + ell(0, -68, 5, 5, GOLD))


# ---------------------------------------------------------------- places
def stars(seed: int, n: int = 34, low: int = 330) -> str:
    rng = random.Random(seed)
    return "".join(ell(rng.randint(10, 790), rng.randint(12, low), r, r, "#FFF4C8") for r in (rng.choice((1.6, 2.2, 3)) for _ in range(n)))


def moon(x: float, y: float, r: float) -> str:
    """A crescent moon."""
    return ell(x, y, r * 1.5, r * 1.5, "#FFF1B8", .16) + path(f"M{x} {y - r} A{r} {r} 0 1 0 {x + r} {y + r * .3:g} A{r * .8:g} {r * .8:g} 0 0 1 {x} {y - r}Z", "#FFF1B8")


def arch(x: float, y: float, w: float, h: float) -> str:
    """The outline of a pointed arch, standing on (x, y)."""
    a, spring = w / 2, y - h * .55
    return f"M{x - a:g} {y} V{spring:g} C{x - a:g} {spring - h * .28:g} {x - a * .35:g} {y - h * .9:g} {x} {y - h} C{x + a * .35:g} {y - h * .9:g} {x + a:g} {spring - h * .28:g} {x + a:g} {spring:g} V{y}Z"


def lattice(x: float, y: float, w: float, h: float, glass: str, frame: str) -> str:
    """An arched window with a star lattice in it."""
    out = path(arch(x, y, w + 14, h + 12), frame) + path(arch(x, y - 4, w, h - 4), glass, flat=True)
    return out + stroke(f"M{x - w / 2:g} {y - 4 - h * .45:g} L{x} {y - 4} L{x + w / 2:g} {y - 4 - h * .45:g} L{x} {y - h * .86:g}Z M{x - w / 2:g} {y - 4 - h * .45:g} H{x + w / 2:g} M{x} {y - 6} V{y - h * .86:g}", frame, 3)


def dome(x: float, y: float, w: float, col: str, dark: str) -> str:
    """An onion dome sitting on (x, y), w wide."""
    a = w / 2
    out = path(f"M{x - a * .82:g} {y} C{x - a * 1.35:g} {y - a:g} {x - a * .5:g} {y - a * 1.5:g} {x} {y - a * 2.1:g} C{x + a * .5:g} {y - a * 1.5:g} {x + a * 1.35:g} {y - a:g} {x + a * .82:g} {y}Z", col)
    out += path(f"M{x} {y - a * 2.1:g} C{x + a * .5:g} {y - a * 1.5:g} {x + a * 1.35:g} {y - a:g} {x + a * .82:g} {y} H{x + a * .35:g} C{x + a * .7:g} {y - a:g} {x + a * .2:g} {y - a * 1.5:g} {x} {y - a * 2.1:g}Z", dark, flat=True)
    return stroke(f"M{x} {y - a * 2.1:g} v{-a * .35:g}", GOLD, 4) + ell(x, y - a * 2.5, a * .1 + 3, a * .1 + 3, GOLD) + out + stroke(f"M{x - a * .82:g} {y} H{x + a * .82:g}", GOLD, 6)


def palace(x: float, y: float, s: float, lit: bool = False, rot: float = 0) -> str:
    """Aladdin's palace, about 420 wide and 420 tall: a big turquoise dome and six lattice windows in a row."""
    wall, shade, glass = ("#E9C9C4", "#CFA6AC", "#FFD970") if lit else ("#FFEFE0", "#EBCDBB", "#5CB4C6")
    out = "".join(path(f"M{a - 24} 0 V-236 H{a + 24} V0Z", shade) + dome(a, -236, 52, SKY, "#4FA3C4") + lattice(a, -170, 18, 40, glass, GOLD) for a in (-182, 182))
    out += path("M-86 -190 V-232 H86 V-190Z", shade) + dome(0, -232, 168, "#24A3A6", TEAL_D) + path("M-160 0 V-196 H160 V0Z", wall)
    out += "".join(star8(a, -178, 9, TILE) for a in range(-144, 145, 24)) + stroke("M-160 -160 H160", GOLD, 5)
    out += "".join(lattice(a, -92, 26, 52, glass, TILE) for a in (-130, -78, -26, 26, 78, 130))
    out += path(arch(0, 0, 78, 84), RUBY_D) + path(arch(0, 0, 58, 68), "#5A2230", flat=True) + stroke("M0 0 V-62", GOLD, 3) + "".join(star8(a, -34, 13, TEAL) + star8(a, -34, 7, GOLD_L) for a in (-124, -86, 86, 124)) + stroke("M-166 -3 H-42 M42 -3 H166", shade, 9)
    return group(x, y, s, out, rot=rot)


def skyline(y: float, col: str, win: str = "") -> str:
    """A far row of flat roofs, domes and towers."""
    d = f"M-20 640 V{y} H40 V{y - 40} H110 V{y - 10} H140 V{y - 110} L154 {y - 136} L168 {y - 110} V{y - 24} H200 Q196 {y - 74} 250 {y - 96} Q304 {y - 74} 300 {y - 24} H350 V{y - 60} H430 V{y - 16} H480 V{y - 46} H540 Q540 {y - 82} 576 {y - 98} Q612 {y - 82} 612 {y - 46} H650 V{y - 130} L664 {y - 156} L678 {y - 130} V{y - 20} H730 V{y - 54} H820 V640Z"
    return path(d, col) + ("".join(path(arch(a, y + b, 14, 24), win, flat=True) for a, b in ((74, 6), (154, -60), (250, 10), (390, -14), (510, 0), (576, -20), (664, -84), (770, -6))) if win else "")


def palm(x: float, y: float, s: float) -> str:
    out = stroke("M0 0 Q14 -80 4 -164", "#8A5C3A", 17) + stroke("M-4 -30 l14 -4 M0 -62 l14 -4 M0 -94 l14 -4 M-2 -126 l14 -4", "#5F3D26", 3)
    leaves = "".join(path(f"M4 -164 Q{4 + a * .5:g} {-206 + b * .2:g} {4 + a} {-164 + b} Q{4 + a * .4:g} {-172 + b * .5:g} 4 -164Z", c) for a, b, c in ((-92, 34, "#2F7D55"), (92, 34, "#2F7D55"), (-80, -14, "#3F9A64"), (82, -14, "#3F9A64"), (-34, -62, "#56B074"), (40, -62, "#56B074")))
    return group(x, y, s, out + leaves + "".join(ell(a, -156, 7, 8, "#C9772B") for a in (-8, 4, 16)))


def room(wall: str, print_: str, floor: str, tile: str, top: int = 372) -> list:
    """An indoor stage: a star-printed wall, a tiled band and a floor."""
    out = [f'<rect width="800" height="470" fill="{wall}"/>'] + [star8(a + (b // 74 % 2) * 40, b, 11, print_, .5) for b in range(34, top - 20, 74) for a in range(20, 800, 80)]
    out += [rect(-10, top, 820, 72, tile, 0), "".join(star8(a, top + 36, 24, CREAM) + star8(a, top + 36, 15, GOLD) + ell(a, top + 36, 5, 5, tile) for a in range(28, 800, 62)), stroke(f"M0 {top} H800 M0 {top + 72} H800", GOLD, 6)]
    return out + [torn(f"M-20 {top + 80} H820 V640 H-20Z", floor)]


def window(x: float, y: float, w: float, h: float, sky: str, inner: str = "", frame: str = GOLD) -> str:
    """A big open arch with the outdoors showing through."""
    return path(arch(x, y, w + 26, h + 20), frame) + path(arch(x, y, w, h), sky) + inner + stroke(f"M{x - w / 2 - 16:g} {y} H{x + w / 2 + 16:g}", CREAM, 12)


def house(x: float, y: float, w: float, h: float, col: str, shade: str, door: str, tall: float) -> str:
    """A flat-roofed town house with an arched door and a lattice balcony."""
    out = rect(x - w / 2, y - h, w, h, col) + rect(x - w / 2 - 8, y - h - 14, w + 16, 18, shade) + path(arch(x, y, tall * .56 + 18, tall + 16), shade) + path(arch(x, y, tall * .56, tall), door, flat=True)
    return out + "".join(lattice(x + a, y - h + 84, 26, 48, "#3E5F7A", shade) for a in (-w * .28, w * .28))


def cave(deep: str = "#241A4A", mid: str = "#3A2B6B", floor: str = "#51407F") -> list:
    return [f'<rect width="800" height="600" fill="{deep}"/>', torn("M-20 640 V-20 H190 Q120 90 170 210 Q90 330 130 640Z", mid), torn("M820 640 V-20 H620 Q690 110 640 230 Q720 350 670 640Z", mid), torn("M-20 500 Q220 470 420 494 Q620 514 820 482 V640 H-20Z", floor)]


def meadow(far: str, near: str, y: int = 410) -> list:
    return [torn(f"M-20 {y} Q180 {y - 46} 380 {y - 8} Q600 {y + 24} 820 {y - 34} V640 H-20Z", far), torn(f"M-20 {y + 74} Q240 {y + 44} 460 {y + 76} Q640 {y + 96} 820 {y + 58} V640 H-20Z", near)]


def word(x: float, y: float, text: str, size: int = 48, col: str = "#8F1B40", rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


# ---------------------------------------------------------------- pages
svg(1, "Aladdin and the Lamp",
    "At night, above a city of domes and towers, a huge smiling genie made of swirling saffron smoke rises out of a small brass lamp. A boy in a saffron robe and a red cap holds the lamp and looks up at him.", NIGHT,
    [stars(1), moon(96, 104, 40), skyline(410, "#1B2259", "#FFD970"), torn("M-20 520 Q220 490 430 514 Q640 530 820 500 V640 H-20Z", "#2C6A74"),
     genie("lamp", 492, 392, .84, "happy", (-1, .8), ((-160, -280), (156, -330))), folk("boy", 262, 580, 1.62, "laugh", (1, -.6), ((-50, -70), (66, -84)), front=lamp(80, -78, .82)),
     *[star8(a, b, r, GOLD_L) for a, b, r in ((610, 420, 9), (380, 90, 8), (690, 300, 7), (330, 190, 6))]])

svg(2, "Tomorrow!",
    "In a sunny street of flat-roofed houses, Aladdin, a boy in a saffron robe and a red cap, throws a ball to two laughing friends. In a doorway his mother, in a green dress and a cream headscarf, spins cotton and watches him.", DAY,
    [sun(420, 74, 34), skyline(330, "#8FC9C6"), house(136, 474, 270, 340, "#F6DDB4", "#DDB37E", "#6B4A3A", 226), house(690, 450, 250, 270, "#F3C9A6", "#D49A74", TEAL_D, 150), torn("M-20 466 Q240 440 460 462 Q660 474 820 446 V640 H-20Z", "#EBCB8E"),
     folk("mother", 136, 520, 1.12, "hmm", (1, .3), ((-40, -96), (50, -110)), front=stroke("M50 -128 V-46", "#8A5C3A", 5) + ell(50, -84, 12, 17, "#fff") + ell(-46, -104, 17, 14, "#fff") + stroke("M-34 -104 Q10 -124 50 -100", "#fff", 2.6)),
     folk("boy", 370, 572, 1.35, "laugh", (1, -.3), ((-52, -96), (54, -162))), ell(512, 270, 19, 19, RED) + stroke("M497 262 Q512 276 527 262", CREAM, 4), stroke("M456 330 Q470 300 488 284", "#fff", 4, .8),
     folk("pal", 566, 556, 1.2, "happy", (-1, -.4), ((-50, -156), (48, -150)), rot=-5), folk("gal", 704, 580, 1.2, "laugh", (-1, -.2), ((-50, -140), (50, -92)))])

svg(3, "An uncle?",
    "In a small room in the evening, a man in a neat purple coat and a lilac turban smiles with all his teeth and holds out a basket of grapes and a melon. Aladdin looks up at him, and his mother folds her hands and frowns.", DUSK,
    room("#E8B98A", "#D79F6C", "#A9673F", "#2C7F87") + [window(400, 330, 130, 220, "#5B3B86", moon(400, 200, 22)),
     folk("magician", 190, 584, 1.5, "polite", (1, .4), ((-30, -96), (66, -96)), front=melon(52, -134, 24) + "".join(ell(a, b, 8, 8, "#7B3FA0") for a, b in ((78, -120), (90, -122), (102, -118), (84, -132), (96, -132), (90, -143))) + path("M20 -118 H112 L100 -84 H32Z", "#C98B45") + stroke("M24 -108 H108 M28 -96 H104", "#8F5C26", 4), tilt=5),
     folk("boy", 434, 588, 1.45, "oh", (-1, -.6), ((-46, -74), (40, -66))), folk("mother", 636, 584, 1.42, "hmm", (-1, 0), ((-11, -90), (11, -88)))])

svg(4, "Pull!",
    "Between two purple mountains at sunset, Aladdin leans back and pulls with both hands on a brass ring in a flat stone. The man in the purple coat points at the stone beside a fire that sends up curls of violet smoke.", DUSK,
    [sun(400, 250, 46), torn("M-20 640 V150 L90 60 L210 210 L330 400 V640Z", "#6C4A93"), torn("M820 640 V120 L700 40 L600 190 L470 400 V640Z", "#563A80"), torn("M-20 440 Q200 410 420 436 Q640 452 820 420 V640 H-20Z", "#C9824F"),
     stroke("M150 566 L236 548 M156 546 L232 570", "#6F4527", 13), path("M156 548 Q150 500 178 486 Q180 456 200 436 Q214 470 222 486 Q246 506 232 548Z", "#F07F2E"), path("M176 548 Q172 516 194 494 Q216 520 212 548Z", "#FFD766"),
     curl(196, 390, 34, "#B583DD", 13), curl(214, 310, 28, "#D3B0EE", 11, True), curl(196, 240, 20, "#E9D6F7", 8),
     path("M398 556 L432 506 H584 L618 556Z", "#A3A7BF") + path("M398 556 H618 V576 H398Z", "#747A98") + star8(556, 531, 14, "#8E93AF") + star8(460, 531, 14, "#8E93AF"), ell(508, 536, 20, 6, "#8A6420") + stroke("M490 532 Q486 492 508 490 Q530 492 526 532", GOLD, 9),
     folk("boy", 408, 520, 1.2, "oh", (1, .8), ((64, -8), (84, -8)), rot=-9), folk("magician", 692, 562, 1.42, "polite", (-1, .5), ((-74, -78), (40, -74))),
     stroke("M360 590 l18 -10 l12 12 M622 590 l16 -8 l14 10 M300 576 l14 8", "#8A4F2C", 4)])

svg(5, "The garden of jewels",
    "In an underground garden, trees hang with red, green and blue jewel fruit. Aladdin, his robe pocket already full of jewels, reaches up to pick one, and looks at a dusty lamp glowing in an arched nook in the wall.", NIGHT,
    cave() + [path(arch(604, 400, 150, 230), "#6E57A8") + path(arch(604, 400, 116, 200), "#F3C65C") + rect(520, 398, 168, 24, "#8B74C4"), ell(604, 350, 60, 56, "#FFF1B8", .55), lamp(594, 398, .95),
     *[group(a, b, k, stroke("M0 0 Q-8 -60 0 -130 M0 -90 L-46 -130 M0 -100 L48 -140", "#8A6FB5", 15) + "".join(ell(u, v, r, r * .82, c) for u, v, r, c in ((-56, -150, 44, "#2A7F80"), (56, -156, 46, "#2A7F80"), (0, -190, 54, "#349A92"))) + "".join(gem(u, v, 13, GEMS[i % 3]) for i, (u, v) in enumerate(((-78, -138), (-44, -166), (-14, -212), (24, -184), (60, -146), (82, -178), (-30, -126), (30, -140))))) for a, b, k in ((118, 520, 1.5), (424, 508, .95), (764, 566, 1.1))],
     folk("boy", 300, 578, 1.5, "oh", (1, -.3), ((-60, -160), (40, -72)), front=gem(-62, -176, 14, GEMS[0]) + path("M12 -84 H50 Q52 -50 31 -50 Q10 -50 12 -84Z", SAFFRON_D) + gem(22, -88, 9, GEMS[1]) + gem(39, -90, 9, GEMS[2])),
     *[gem(a, b, 10, GEMS[i % 3]) for i, (a, b) in enumerate(((400, 566), (452, 584), (560, 556), (210, 590), (610, 584)))]])

svg(6, "Lamp first! Out first!",
    "Aladdin stands on dark steps underground and hugs the lamp to his chest, frowning up. At the top, in the bright opening, the man in the purple coat scowls and stretches down an open hand.", [(0, "#F6B25E"), (1, "#FCE6A8")],
    [cloud(720, 60, .7), folk("magician", 610, 350, 1.22, "grump", (-1, .8), ((-40, -60), (40, -60)), tilt=-6),
     torn("M-20 -30 H372 Q350 90 420 214 Q600 200 820 222 V640 H-20Z", "#2C2057"), "".join(rect(420 - i * 62, 232 + i * 62, 900, 420, c, 4) for i, c in enumerate(("#8A76BE", "#7A66B0", "#6A57A0", "#5B4990", "#4C3C80"))), torn("M-20 548 Q180 530 400 556 Q620 570 820 550 V640 H-20Z", "#3A2B6B"),
     stroke("M586 190 Q530 236 470 262", PURPLE_D, 28) + stroke("M586 190 Q530 236 470 262", PURPLE, 22) + ell(458, 270, 16, 15, "#CB9468") + stroke("M448 276 l-14 6 M452 282 l-8 12 M462 284 l0 13", "#CB9468", 7),
     folk("boy", 250, 562, 1.62, "grump", (1, -.9), ((-14, -76), (20, -70)), front=lamp(0, -58, .8), tilt=5)])

svg(7, "The genie of the ring",
    "Deep in the dark, Aladdin sits on the ground with his hands together and looks up in surprise. A friendly teal genie of swirling smoke curls up from the shining ring on his finger.", NIGHT,
    cave("#130F33", "#1F1949", "#2C2560") + [ell(480, 250, 300, 250, "#2FA79B", .16), ell(470, 260, 200, 180, "#7FE0CC", .13), genie("ring", 290, 474, 1.06, "smile", (-1, .7), ((-120, -330), (168, -250)), rot=28),
     folk("boy", 262, 574, 1.7, "oh", (1, -.8), ((-4, -56), (10, -56)), sit=True), ell(286, 476, 6, 6, GOLD_L) + burst(290, 474, 15, GOLD_L, 4), *[star8(a, b, r, "#A6E8D6") for a, b, r in ((700, 160, 8), (330, 130, 7), (680, 420, 7), (90, 300, 6), (250, 220, 5))]])

svg(8, "A big genie in a small room",
    "In the small room, Aladdin's mother holds the lamp and a polishing cloth and stares. An enormous saffron genie pours out of the spout and has to bend over sideways under the ceiling. Aladdin laughs below him.", NIGHT,
    room("#8C5A86", "#A06E98", "#7A4A5E", "#25717C") + [rect(20, 230, 130, 200, "#7A4C30"), rect(32, 244, 106, 80, "#4B2C1C"), rect(32, 334, 106, 84, "#4B2C1C"),
     genie("lamp", 324, 370, 1.06, "happy", (-.7, .9), ((-104, -140), (128, -180)), rot=54), folk("mother", 196, 586, 1.5, "oh", (1, -.7), ((14, -100), (64, -92)), front=lamp(28, -104, .82) + path("M52 -100 L82 -112 L92 -84 L68 -66Z", "#fff")),
     folk("boy", 672, 592, 1.4, "laugh", (-1, -.8), ((-52, -128), (54, -136)))])

svg(9, "Twelve silver plates",
    "Aladdin and his mother sit on either side of a low round table and eat. On it are twelve silver plates, each one full of food. Outside the arched window it is night.", NIGHT,
    room("#D9915E", "#E8AC79", "#8C3F4A", "#23757F") + [window(400, 320, 150, 250, "#26306E", moon(400, 180, 26) + ell(360, 250, 2.6, 2.6, "#FFF4C8") + ell(438, 140, 2.6, 2.6, "#FFF4C8")),
     folk("boy", 146, 536, 1.5, "happy", (1, .4), ((-30, -84), (44, -74)), sit=True, front=path("M30 -84 Q44 -106 62 -86 Q56 -72 36 -74Z", "#E3A85A")), folk("mother", 676, 546, 1.5, "smile", (-1, .5), ((-50, -70), (40, -40)), sit=True, front=ell(-54, -78, 11, 11, "#F08A34")),
     path("M190 470 V540 Q400 600 610 540 V470Z", "#6B3B22"), ell(400, 468, 232, 92, "#9A5B34"), ell(400, 464, 216, 82, "#B5713F"),
     *[ell(a, b, 41, 17, "#8F9BB5") + ell(a, b - 3, 41, 17, "#E3E8F2") + ell(a, b - 5, 30, 11, "#C3CCE0") + f for (a, b), f in zip(((292, 414), (376, 402), (460, 402), (544, 420), (246, 456), (342, 450), (436, 450), (530, 464), (284, 502), (376, 502), (468, 506), (400, 536)),
      (ell(284, 402, 11, 10, "#E2563F") + ell(302, 402, 11, 10, "#E2563F"), path("M350 396 Q376 360 402 396Z", "#F6D36B"), stroke("M442 394 H478 M446 388 H474", "#C98440", 9), "".join(ell(a, 408, 7, 7, "#7B3FA0") for a in (532, 544, 556)) + ell(538, 398, 7, 7, "#7B3FA0") + ell(550, 398, 7, 7, "#7B3FA0"), path("M222 450 Q246 414 270 450Z", "#FFF6E2") + ell(246, 434, 5, 4, "#4FA05A"),
       ell(342, 440, 21, 9, "#5FAF62") + ell(336, 436, 5, 5, "#E2563F") + ell(350, 438, 5, 5, "#E2563F"), path("M414 444 Q420 420 440 426 Q462 430 458 444Z", "#B96A34") + stroke("M456 436 l14 -10", CREAM, 5), melon(530, 446, 14), "".join(ell(a, 492, 7, 6, "#8A4A2A") for a in (270, 284, 298)) + ell(277, 483, 7, 6, "#8A4A2A") + ell(291, 483, 7, 6, "#8A4A2A"),
       path("M352 496 Q376 462 400 496Z", "#EFA13C") + ell(376, 480, 5, 4, "#E2563F"), "".join(rect(a, 488, 14, 12, "#F4D9A0", 2) for a in (446, 462, 478)) + rect(454, 476, 14, 12, "#F4D9A0", 2), stroke("M380 526 q20 -18 40 0", "#F5D04C", 9)))]])

svg(10, "Bump!",
    "The princess, in a ruby gown, leans from a high arched window to catch her blowing yellow scarf. Down in the street, Aladdin, grown up now, with a white turban round his red cap, stares up at her and bumps into a stall of melons. Three have rolled off.", DAY,
    [cloud(330, 84, .8), skyline(330, "#8FC9C6"), rect(500, -20, 320, 520, "#F5D9C2"), path(arch(652, 312, 196, 290), RUBY_D), path(arch(652, 312, 168, 262), "#5B2A55", flat=True),
     folk("princess", 652, 402, 1.24, "oh", (-1, -.1), ((-120, -176), (42, -108)), tilt=-6), rect(500, 326, 320, 200, "#F5D9C2"), stroke("M503 344 H800 M503 392 H800", TILE, 6), "".join(star8(a, 368, 13, TILE) for a in range(524, 800, 34)), rect(536, 300, 232, 30, "#E3B79C"), path("M496 178 Q440 130 390 168 Q340 200 292 160 Q330 226 392 204 Q446 180 500 196Z", "#F7C63F"), stroke("M296 126 q60 -18 100 4 M330 246 q50 16 90 -6", "#fff", 5, .8),
     torn("M-20 484 Q240 460 460 482 Q660 494 820 470 V640 H-20Z", "#E9C583"), rect(316, 470, 186, 24, "#A8683A"), stroke("M334 494 V566 M484 494 V566", "#7A4726", 13), *[melon(a, b, 26) for a, b in ((350, 446), (404, 444), (458, 446), (378, 404), (432, 402))],
     folk("man", 206, 578, 1.4, "oh", (1, -1), ((-56, -120), (76, -96)), rot=7, tilt=5), melon(352, 566, 27), melon(566, 562, 26), melon(430, 580, 24), stroke("M334 402 l-20 -10 M352 382 l-10 -20 M384 370 l0 -20", "#8F1B40", 6)])

svg(11, "What IS in there?",
    "In a throne room, Aladdin's mother kneels and opens a white napkin full of sparkling jewels. The Sultan, in a blue robe and a big white turban, leans forward on his golden throne with wide eyes.", DAY,
    room("#2A6C86", "#3A8199", "#8A2F4B", "#1D4E6B") + [path(arch(560, 470, 270, 440), GOLD), path(arch(560, 470, 232, 410), RUBY_D), path("M-20 -20 H250 Q220 150 90 230 Q30 262 -20 266Z", RUBY), stroke("M170 -10 Q140 130 -10 190 M90 -10 Q70 80 -10 110", RUBY_D, 7), stroke("M250 -16 Q220 150 90 230 Q30 262 -16 266", GOLD, 8),
     rect(436, 470, 250, 30, GOLD), rect(400, 498, 322, 34, "#D79B2C"), cushion(560, 470, 104, "#7A459F"), folk("sultan", 560, 462, 1.42, "oh", (-1, .7), ((-60, -62), (50, -44)), sit=True, tilt=-7),
     folk("mother", 234, 580, 1.5, "smile", (1, -.6), ((44, -84), (88, -80)), sit=True, front=path("M22 -84 L8 -46 L52 -62 L66 -40 L82 -62 L126 -44 L110 -84Z", "#fff") + "".join(gem(a, b, 12, GEMS[i % 3]) for i, (a, b) in enumerate(((40, -92), (62, -90), (86, -92), (52, -108), (76, -108), (64, -124))))),
     *[star8(a, b, r, GOLD_L) for a, b, r in ((330, 366, 9), (392, 396, 7), (278, 372, 6))]])

svg(12, "Hic!",
    "In a moonlit garden with a tiled fountain, Aladdin juggles with three jewel fruits in the air, and a fourth bounces off his turban. The princess laughs with a hand over her tummy.", NIGHT,
    [stars(12), moon(680, 90, 36)] + meadow("#2C5F73", "#2F8068", 400) + [path(arch(120, 440, 210, 330), "#5D6BB5"), path(arch(120, 440, 160, 286), "#232C68"), palm(716, 440, 1.5),
     path("M372 486 H428 L440 520 H360Z", TILE) + path("M314 452 H486 L464 490 H336Z", "#4FB3C0"), ell(400, 452, 94, 19, TILE) + ell(400, 450, 80, 13, "#A9E4EC"), "".join(star8(a, 471, 10, CREAM) for a in (352, 384, 416, 448)), stroke("M400 446 V380 M400 384 Q370 366 356 440 M400 384 Q430 366 444 440", "#D8F5F7", 6),
     folk("man", 226, 582, 1.45, "oh", (0, -1), ((-64, -128), (66, -132)), rot=-3), gem(108, 330, 18, GEMS[1]), gem(146, 226, 18, GEMS[2]), gem(330, 260, 18, GEMS[1]), gem(236, 190, 19, GEMS[0]), stroke("M206 202 l-14 -10 M266 200 l14 -12", GOLD_L, 5), stroke("M106 366 v14 M330 296 v16", "#fff", 4, .7),
     folk("princess", 580, 584, 1.45, "laugh", (-1, 0), ((-16, -84), (48, -150)), tilt=7), word(690, 262, "Hic!", 50, rot=8)])

svg(13, "A palace!",
    "In the pink morning, the Sultan stands at his window in a pale blue nightcap and rubs one eye. Across the grass gleams a new palace with a great turquoise dome, golden tips and six lattice windows in a row.", DAWN,
    [sun(364, 96, 36), cloud(730, 60, .7)] + meadow("#8FC58A", "#6FB06C", 420) + [palace(558, 500, 1.0), palm(330, 510, .8), path("M558 500 L528 640 H620 L586 500Z", RUBY) + stroke("M553 504 L540 600 M580 504 L606 600", GOLD, 4),
     path("M-20 -20 V640 H282 V-20Z " + arch(132, 540, 230, 474), "#D98E62"),
     folk("sultan", 134, 590, 1.35, "oh", (1, 0), ((-44, -94), (17, -184)), bare=True), rect(-20, 500, 312, 120, "#B9693F"), "".join(star8(a, 552, 26, CREAM) + star8(a, 552, 16, TEAL) for a in (30, 98, 166, 234))])

svg(14, "New lamps for old!",
    "Outside the palace door, the man in the purple coat smiles with all his teeth and carries a basket of shiny new lamps. The princess laughs and holds out the dusty old lamp to him.", DAY,
    [rect(-10, -10, 820, 500, "#FFE9D8"), stroke("M0 70 H800", GOLD, 7), "".join(star8(a, 34, 20, TILE) + star8(a, 34, 11, GOLD_L) for a in range(26, 800, 50)), path(arch(570, 480, 270, 390), TEAL), path(arch(570, 480, 226, 350), "#4B2342"), lattice(130, 330, 110, 210, "#5CB4C6", TILE), lattice(330, 330, 110, 210, "#5CB4C6", TILE),
     torn("M-20 486 Q240 466 460 484 Q660 494 820 474 V640 H-20Z", "#E3B878"), rect(440, 470, 262, 30, "#F7D7C0"), folk("princess", 580, 500, 1.4, "happy", (-1, .2), ((-86, -108), (50, -88)), front=lamp(-94, -108, .72, flip=True)),
     folk("magician", 236, 584, 1.5, "polite", (1, 0), ((-46, -78), (78, -118)), front=lamp(-78, -98, .55, True) + lamp(-28, -98, .55, True, True) + lamp(-54, -114, .55, True) + path("M-116 -100 H4 L-10 -54 H-100Z", "#C98B45") + stroke("M-110 -86 H-2 M-106 -70 H-6", "#8F5C26", 4))])

svg(15, "Up it went",
    "At night the saffron genie, looking sad, carries the whole palace up into the sky on his two hands. On the roof the magician holds the lamp, and the princess throws up her arms. The city lies far below.", NIGHT,
    [stars(15, 44, 420), moon(110, 110, 42), cloud(690, 330, 1.0, "#6E70B5"), cloud(110, 380, 1.1, "#6E70B5"), genie("lamp", 408, 640, .84, "sad", (0, .6), ((-128, -374), (128, -374))),
     folk("princess", 326, 192, .4, "oh", (1, 0), ((-54, -190), (54, -190))), folk("magician", 492, 192, .4, "polite", (-1, 0), ((-40, -80), (56, -190)), front=lamp(56, -196, .9)), palace(410, 324, .7, True), skyline(580, "#232A66", "#FFD970"),
     stroke("M200 420 v60 M170 450 v50 M640 440 v60 M612 470 v40", "#fff", 5, .4)])

svg(16, "No palace!",
    "In the morning there is only a bare square patch in the grass, with a goat standing on it. The Sultan, in his nightcap, scowls and holds out a hand towards it. Aladdin stares with his arms wide open.", DAWN,
    [sun(660, 100, 42), cloud(330, 90, .9), skyline(380, "#E9B79A")] + meadow("#8FC58A", "#6FB06C", 400) + [torn("M256 478 L552 478 L616 560 L190 560Z", "#C08F58"), stroke("M270 540 l16 -4 M330 500 l14 3 M520 546 l18 -3 M500 500 l12 -4", "#8F673A", 5), ell(250, 522, 9, 6, "#A3A7BF"), ell(548, 520, 11, 7, "#A3A7BF"), goat(404, 540, 1.05, flip=True),
     folk("sultan", 138, 576, 1.45, "grump", (1, .3), ((-46, -76), (86, -106)), bare=True), folk("man", 672, 582, 1.45, "oh", (-1, .4), ((-78, -124), (74, -126)))])

svg(17, "That's a lamp job",
    "At dusk, Aladdin sits by a river, one hand on the shining ring on his finger. The teal genie rises from it with one hand on his hip and the other held out, looking sorry. Reeds grow in the water.", DUSK,
    [torn("M-20 330 Q200 280 420 316 Q620 336 820 290 V640 H-20Z", "#6B4A8E"), torn("M-20 390 Q220 366 460 388 Q660 398 820 374 V640 H-20Z", "#3E7FA6"), stroke("M420 440 h90 M600 420 h70 M680 480 h80 M520 500 h60 M610 540 h110", "#BFE4EE", 5, .8),
     torn("M-20 470 Q150 446 330 490 Q440 520 470 640 H-20Z", "#4E8C62"), genie("ring", 306, 474, 1.0, "hmm", (-1, .6), ((-60, -160), (180, -224)), rot=26), folk("man", 214, 582, 1.55, "sad", (1, -.7), ((14, -58), (56, -66)), sit=True), ell(302, 478, 6, 6, GOLD_L) + burst(302, 476, 15, GOLD_L, 4),
     "".join(stroke(f"M{a} {b} q-4 -50 4 -{h}", "#2E6A4A", 6) + ell(a + 4, b - h, 6, 17, "#8A5430") for a, b, h in ((640, 590, 110), (668, 596, 140), (700, 592, 100), (738, 598, 130), (764, 594, 96)))])

svg(18, "Psst, psst, psst",
    "Inside the palace, the princess leans close and whispers a plan to Aladdin, one hand up beside her mouth, and he listens with wide eyes. A teapot stands between them. Through the window, far off among palm trees, walks the man in the purple coat.", DAY,
    room("#C75878", "#D9748F", "#5E3A72", "#1F7F86") + [window(400, 340, 270, 310, "#F9DCA0", torn("M278 270 Q340 256 400 268 Q470 276 522 262 V340 H278Z", "#E3AE62") + palm(312, 322, .72) + palm(494, 326, .6) + folk("magician", 400, 334, .46, "polite", (0, 0))),
     folk("princess", 286, 590, 1.6, "talk", (1, 0), ((-40, -80), (44, -168)), tilt=9), folk("man", 526, 592, 1.58, "oh", (-1, .1), ((-36, -84), (46, -74)), tilt=-8), rect(352, 520, 100, 16, GOLD, 6), stroke("M368 536 L360 600 M436 536 L444 600", "#A87420", 9), teapot(400, 520, .95)])

svg(19, "Tiptoe, tiptoe",
    "By lamplight the magician sleeps against a pile of cushions, his mouth open and his teacup tipped over. The princess leans in and lifts the old lamp out of his coat, a finger to her lips. Aladdin peeps round a curtain.", NIGHT,
    room("#3B2E78", "#4C3D90", "#6E2C55", "#1B6670") + [window(610, 300, 110, 200, "#141C4C", moon(610, 200, 20)), folk("man", 132, 566, 1.4, "oh", (1, .4), ((-40, -80), (46, -150))), path("M-20 -20 H100 Q80 200 104 330 Q120 480 84 620 H-20Z", RUBY), stroke("M20 -10 Q6 300 24 610 M58 -10 Q44 300 58 610", RUBY_D, 7), stroke("M-10 350 Q40 366 106 350", GOLD, 9), 
     cushion(690, 540, 90, TEAL), cushion(704, 494, 80, SAFFRON), cushion(700, 446, 66, RUBY), folk("magician", 568, 584, 1.6, "yawn", (0, 0), ((-70, -20), (72, -26)), sit=True, rot=6, tilt=17),
     folk("princess", 330, 580, 1.5, "smile", (1, .5), ((-4, -163), (100, -66)), front=lamp(112, -70, .7), rot=3), group(478, 594, 1.1, path("M-18 -10 Q-22 -30 0 -32 L14 -10 Q0 4 -18 -10Z", "#E3E8F2") + ell(26, -3, 20, 5, "#C98440", .8), shadow=False),
     word(690, 330, "z", 34, "#7A459F", 8), word(720, 290, "Z", 46, "#7A459F", 8), word(758, 238, "Z", 60, "#7A459F", 8)])

svg(20, "A very small island",
    "On a tiny island in a bright sea, the man in the purple coat, with no turban, sits and talks with one finger up. Four goats stand round him, and one is chewing his lilac turban. Far above, the smiling saffron genie carries the palace home.", DAY,
    [sun(80, 80, 38), cloud(330, 210, .8), cloud(720, 250, .7), genie("lamp", 566, 274, .4, "happy", (0, .3), ((-130, -374), (130, -374))), palace(566, 124, .27), torn("M-20 372 Q200 356 400 370 Q600 382 820 362 V640 H-20Z", "#2FA0BF"), stroke("M60 420 h80 M640 410 h90 M30 500 h50 M720 480 h60", "#D3F2F7", 5, .8),
     torn("M60 640 Q90 500 260 466 Q420 436 560 468 Q720 500 750 640Z", "#F0D08A"), torn("M170 640 Q220 520 400 500 Q590 510 650 640Z", "#7DB765"), palm(228, 500, 1.15), goat(566, 502, .95, "#C9A27C", True), folk("magician", 394, 576, 1.4, "talk", (.6, 0), ((-46, -40), (56, -128)), sit=True, bare=True),
     goat(166, 584, 1.1, "#F6EEDF"), goat(620, 590, 1.15, "#8E7C74", True, front=f'<g transform="translate(92 -66) rotate(30) scale(.72) translate(0 38)">{hat("magician")}</g>'), goat(282, 500, .8, "#F6EEDF")])

svg(21, "A nap for the genie",
    "On the palace roof at night, Aladdin and the princess sit close together on cushions. In front of them the saffron genie, small now, sleeps curled up by the old lamp. A crescent moon shines over the city and the big turquoise dome.", NIGHT,
    [stars(21, 50), moon(150, 120, 52), skyline(400, "#2B3378", "#FFD970"), dome(690, 440, 210, "#24A3A6", TEAL_D), rect(-20, 440, 840, 34, "#CFA6AC"), "".join(star8(a, 457, 11, TILE) for a in range(20, 800, 40)), torn("M-20 478 Q240 468 460 480 Q660 488 820 474 V640 H-20Z", "#5A4488"),
     cushion(270, 528, 104, TEAL), cushion(480, 528, 104, RUBY_D), folk("man", 280, 524, 1.42, "smile", (.6, .8), ((-40, -40), (30, -30)), sit=True, tilt=5), folk("princess", 462, 524, 1.42, "happy", (-.4, .8), ((-34, -30), (42, -40)), sit=True, tilt=-9),
     ell(378, 560, 130, 34, "#FFE08C", .2), group(350, 590, 1.22, path("M58 -14 C120 -4 120 -62 70 -60 C40 -84 -40 -84 -66 -50 C-110 -30 -90 6 -40 2 C0 8 30 4 58 -14Z", "#F09A2B") + curl(38, -34, 14, "#FFE09A", 5) + star8(4, -28, 13, "#FFE09A") + f'<g transform="translate(-54 -36) scale(.62) rotate(-14)">{path("M-34 -34 Q-52 -92 2 -100 Q-14 -126 24 -138 Q14 -116 36 -100 Q58 -78 36 -34Z", "#F09A2B")}{ell(0, 0, 52, 47, "#FFC062")}<g transform="scale(1.36)">{face("asleep", (0, 0), "#CB5F20")}</g></g>'),
     lamp(528, 592, .9, flip=True), word(206, 560, "z", 28, "#CB5F20", -8)])
