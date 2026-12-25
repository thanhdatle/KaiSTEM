#!/usr/bin/env python3
"""Generates the 20 flip-book SVGs for "The Elves and the Shoemaker".

Usage: python3 elves_gen.py <output-dir>

The cast is fixed: the shoemaker = teal shirt, leather apron, glasses, white moustache; his wife = mustard
dress, white cap; elf 0 = orange tuft, brown rags, later a red coat; elf 1 = dark curls, grey rags, later a
green coat. Nights are blue with amber candlelight, mornings are snowy and bright.
"""
import sys
from functools import partial

from paper import INK, craft, ell, group, hair_back, hair_front, human_face, path, person, rect, stroke, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "elves")
SKIN, SNOW, WOOD, WOOD_D, GOLD = "#F0C19C", "#F4F8FD", "#A8754A", "#6A4330", "#F2C14A"
RED, BLUE, YELLOW, GREEN = "#D2403C", "#3B76C4", "#F0B72F", "#3F9A5A"
EIGHT = [RED, BLUE, YELLOW, GREEN, "#8A55B0", "#EE8436", "#E77FA6", "#35A6A6"]
TEAL, TEAL_D, MUSTARD, MUSTARD_D = "#2F7F86", "#205E66", "#DE9F35", "#B27518"
NIGHT = [(0, "#141F4A"), (1, "#4C62A4")]
DAY = [(0, "#8CC4EA"), (1, "#EEF5F6")]
Arms = tuple[tuple[float, float], tuple[float, float]]
REST: Arms = ((-44, -88), (44, -88))


# ---------------------------------------------------------------- the shoemaker and his wife
def man_extras() -> str:
    """Round glasses and a white moustache."""
    specs = stroke("M-23 -2 a11 11 0 1 0 22 0 a11 11 0 1 0 -22 0 M1 -2 a11 11 0 1 0 22 0 a11 11 0 1 0 -22 0", "#7A5A2C", 2.4)
    return specs + path("M0 8 Q-11 3 -22 13 Q-10 18 0 13 Q10 18 22 13 Q11 3 0 8Z", "#fff", flat=True)


def cap() -> str:
    return path("M-35 0 Q-44 -46 0 -49 Q44 -46 35 0 Q28 -28 0 -29 Q-28 -28 -35 0Z", "#FFF9EC") + stroke("M-33 -8 Q-26 -31 0 -32 Q26 -31 33 -8", "#D9C9A8", 2.4)


def man(x: float, y: float, s: float, mood: str = "smile", arms: Arms = REST, front: str = "") -> str:
    return person(x, y, s, robe=TEAL, robe_d=TEAL_D, hair="#DAD6D0", style="tonsure", mood=mood, arms=arms, legs="#4A4A60", apron="#B9773F", front=front, hat=man_extras())


def wife(x: float, y: float, s: float, mood: str = "smile", arms: Arms = REST, front: str = "") -> str:
    return person(x, y, s, robe=MUSTARD, robe_d=MUSTARD_D, hair="#8A5638", style="short", mood=mood, arms=arms, apron="#FFF4DF", front=front, hat=cap())


def head(who: str, x: float, y: float, s: float, mood: str, rot: float = 0) -> str:
    """Just a head, for peeping and for sleeping."""
    style, hair, extra = ("tonsure", "#DAD6D0", man_extras()) if who == "man" else ("short", "#8A5638", cap())
    out = hair_back(style, hair) + ell(-32, 2, 6, 8, SKIN) + ell(32, 2, 6, 8, SKIN) + ell(0, 0, 32, 32, SKIN)
    return group(x, y, s, out + hair_front(style, hair) + human_face(mood, hair) + extra, rot=rot)


# ---------------------------------------------------------------- the elves
ELVES = [  # hair, rags, patches, coat, coat shade, trousers, shoes
    ("#E8792B", "#A98C66", ("#7F9A8A", "#C9A24F"), RED, "#A52C2E", BLUE, YELLOW),
    ("#3E2A24", "#8C98A8", ("#B98A62", "#6F7FA6"), GREEN, "#2B7341", YELLOW, RED),
]


def elf(x: float, y: float, s: float, who: int, mood: str = "smile", arms: Arms = ((-36, -56), (36, -56)), feet: Arms = ((-14, 0), (14, 0)),
        dressed: bool = False, sit: bool = False, front: str = "", rot: float = 0) -> str:
    """An elf facing us, about 175 units tall: barefoot in rags, or dressed in his new clothes."""
    hair, rag, patches, coat, coat_d, trousers, shoes = ELVES[who]
    skin, out = "#F5CBA6", ""
    if sit:
        out += stroke("M-14 -28 Q-52 -14 -6 -8 M14 -28 Q52 -14 6 -8", skin, 13) + ell(-14, -6, 12, 6.5, skin) + ell(14, -6, 12, 6.5, skin)
    for sgn, (fx, fy) in zip((-1, 1), () if sit else feet):
        leg = f"M{sgn * 10} -46 Q{sgn * 14 + fx * .3:g} {(-46 + fy) / 2:g} {fx} {fy - 10}"
        out += stroke(leg, trousers if dressed else skin, 17 if dressed else 12)
        if dressed:
            out += path(f"M{fx - sgn * 12} {fy} V{fy - 16} H{fx + sgn * 6} Q{fx + sgn * 14} {fy - 9} {fx + sgn * 24} {fy - 20} Q{fx + sgn * 30} {fy} {fx + sgn * 14} {fy}Z", shoes, flat=True) + ell(fx + sgn * 25, fy - 21, 3.6, 3.6, GOLD)
        else:
            out += ell(fx + sgn * 5, fy - 6, 13, 7, skin) + "".join(ell(fx + sgn * (9 + 4 * i), fy - 9 + i, 2.6, 2.6, "#E3A583") for i in range(3))
    top = ""
    if dressed:
        top += path("M-20 -94 Q-32 -62 -34 -36 Q0 -28 34 -36 Q32 -62 20 -94 Q0 -100 -20 -94Z", coat) + path("M-11 -94 L0 -66 L11 -94Z", "#fff", flat=True)
        top += stroke("M0 -66 V-34", coat_d, 3) + ell(7, -58, 3, 3, GOLD) + ell(7, -46, 3, 3, GOLD)
    else:
        top += path("M-20 -94 Q-30 -62 -35 -36 L-25 -43 L-17 -30 L-7 -41 L3 -30 L13 -42 L23 -31 L35 -38 Q30 -62 20 -94 Q0 -100 -20 -94Z", rag)
        top += path("M-22 -70 l17 -3 l2 17 l-17 3Z", patches[0]) + path("M8 -60 l14 2 l-2 14 l-14 -2Z", patches[1]) + stroke("M-24 -66 h5 M-23 -58 h5 M-7 -68 h5 M-6 -60 h5 M7 -52 h-4 M20 -50 h5", INK, 1.6)
    for sgn, (hx, hy) in zip((-1, 1), arms):
        qx, qy = (sgn * 18 + hx) / 2 + sgn * 8, (-86 + hy) / 2 + 6
        arm = f"M{sgn * 18} -86 Q{qx:g} {qy:g} {hx} {hy}"
        top += stroke(arm, coat_d, 16) + stroke(arm, coat, 13) if dressed else stroke(arm, skin, 11) + stroke(f"M{sgn * 18} -86 L{(sgn * 18 + qx) / 2:g} {(-86 + qy) / 2:g}", rag, 15)
    top += front + "".join(ell(hx, hy, 8, 8, skin) for hx, hy in arms)
    face = path("M-26 -6 Q-52 -30 -70 -30 Q-58 8 -26 14Z M26 -6 Q52 -30 70 -30 Q58 8 26 14Z", skin) + path("M-32 0 Q-48 -18 -60 -21 Q-50 2 -32 7Z M32 0 Q48 -18 60 -21 Q50 2 32 7Z", "#E39C86", flat=True) + ell(0, 0, 33, 31, skin)
    if who == 0:
        face += path("M-33 -4 Q-38 -35 -10 -36 Q-16 -58 12 -64 Q4 -48 16 -36 Q38 -32 33 -4 Q20 -21 0 -19 Q-20 -21 -33 -4Z", hair)
    else:
        face += "".join(ell(a, b, 12, 11, hair) for a, b in ((-29, -13), (29, -13), (-20, -26), (20, -26), (-7, -33), (8, -33), (0, -23)))
    top += f'<g transform="translate(0 -120)">{face}{human_face(mood, hair)}</g>'
    return group(x, y, s, out + (f'<g transform="translate(0 16)">{top}</g>' if sit else top), rot=rot)


# ---------------------------------------------------------------- shoes, leather, tools, clothes
def shoe(x: float, y: float, s: float, col: str, flip: bool = False, rot: float = 0) -> str:
    """One shoe from the side, toe to the right, about 95 wide and 58 tall."""
    out = path("M-42 -10 Q-46 -50 -38 -56 Q-20 -51 -8 -54 Q0 -32 28 -28 Q51 -24 51 -10Z", col) + ell(-23, -55, 15, 4, "#4A2C22") + path("M-44 -13 H52 Q54 -5 46 -5 H-16 V0 H-44Z", "#4A2C22", flat=True)
    out += stroke("M-36 -19 h6 M-24 -19 h6 M-12 -19 h6 M0 -19 h6 M12 -19 h6 M24 -19 h6 M36 -19 h6", "#FFF6E2", 2.2) + stroke("M-3 -42 l10 -5 l5 8 l-10 5Z", GOLD, 3.2)
    return group(x, y, s, out, flip, rot=rot)


def pair(x: float, y: float, s: float, col: str) -> str:
    """Two matching shoes, one a little behind the other."""
    return shoe(x + 20 * s, y - 13 * s, s, col) + shoe(x - 20 * s, y, s, col)


def hide(x: float, y: float, s: float, col: str = RED) -> str:
    return group(x, y, s, path("M-54 -30 Q-24 -42 0 -29 Q28 -44 54 -30 Q44 0 56 30 Q22 22 0 35 Q-26 22 -56 32 Q-42 0 -54 -30Z", col) + stroke("M-38 -20 Q-20 -26 -8 -20 M16 16 q12 -6 24 0", "#fff", 3, .3))


def pieces(x: float, y: float, s: float, col: str) -> str:
    """One pair, cut out and not yet sewn: two soles and two tops, lying flat."""
    sole = "M-30 0 Q-32 -12 -16 -11 Q0 -6 14 -12 Q34 -12 34 0 Q34 12 14 11 Q0 6 -16 11 Q-32 12 -30 0Z"
    top = "M-30 14 Q-34 -14 -14 -16 L-6 2 L6 2 L14 -16 Q34 -14 30 14 Q0 22 -30 14Z"
    return group(x, y, s, "".join(f'<g transform="translate({a} {b})">{path(d, c)}</g>' for a, b, d, c in ((-38, -18, sole, "#8A5A3A"), (38, -18, sole, "#8A5A3A"), (-38, 12, top, col), (38, 12, top, col))), shadow=False)


def hammer(x: float, y: float, s: float, rot: float = 0) -> str:
    """Held at (x, y), the bottom of the handle."""
    return group(x, y, s, stroke("M0 6 V-46", WOOD, 8) + path("M-20 -60 H14 Q24 -56 24 -46 H-20Z", "#7D8798", flat=True), rot=rot, shadow=False)


def scissors(x: float, y: float, s: float, rot: float = 0) -> str:
    return group(x, y, s, stroke("M0 0 L62 -12 M0 -8 L62 6", "#A9B3C4", 7) + stroke("M-8 6 a10 8 0 1 0 -20 2 a10 8 0 1 0 20 -2 M-8 -14 a10 8 0 1 0 -20 -2 a10 8 0 1 0 20 2", "#3B4258", 5) + ell(6, -3, 3, 3, INK), rot=rot, shadow=False)


def spool(x: float, y: float, s: float, col: str) -> str:
    return group(x, y, s, rect(-20, -52, 40, 44, col) + stroke("M-18 -42 H18 M-18 -32 H18 M-18 -22 H18", "#fff", 2, .5) + rect(-28, -60, 56, 11, WOOD) + rect(-28, -11, 56, 11, WOOD))


def coat(x: float, y: float, s: float, col: str, rot: float = 0, shirt: bool = False) -> str:
    out = path("M-20 -36 L-48 -16 L-37 3 L-25 -7 L-29 38 Q0 44 29 38 L25 -7 L37 3 L48 -16 L20 -36 Q0 -27 -20 -36Z", col)
    out += path("M-15 -36 L0 -14 L15 -36 Q0 -28 -15 -36Z", "#DCE6F2" if shirt else "#fff", flat=True)
    out += stroke("M0 -12 V38", "#C6D2E2" if shirt else "#1B1B33", 2.4, 1 if shirt else .35)
    return group(x, y, s, out + ("" if shirt else "".join(ell(7, b, 3.4, 3.4, GOLD) for b in (0, 13, 26))), rot=rot)


def trousers(x: float, y: float, s: float, col: str, rot: float = 0) -> str:
    return group(x, y, s, path("M-23 -34 H23 L29 36 H7 L0 -6 L-7 36 H-29Z", col) + stroke("M-22 -29 H22", "#5A3A2A", 6) + ell(0, -29, 4, 4, GOLD), rot=rot)


def candle(x: float, y: float, s: float = 1, tall: float = 60) -> str:
    glow = ell(0, -tall - 26, 210, 180, "#FFC65C", .12) + ell(0, -tall - 26, 130, 112, "#FFC65C", .18) + ell(0, -tall - 26, 62, 58, "#FFE08A", .3)
    out = glow + path("M-34 -10 H34 Q30 4 0 4 Q-30 4 -34 -10Z", "#C9924F") + rect(-12, -tall - 8, 24, tall, "#FFF6E2")
    return group(x, y, s, out + stroke(f"M0 {-tall - 8:g} v-8", INK, 3) + path(f"M0 {-tall - 52:g} Q18 {-tall - 24:g} 0 {-tall - 12:g} Q-18 {-tall - 24:g} 0 {-tall - 52:g}Z", "#FF9F33") + ell(0, -tall - 22, 5, 9, "#FFF1A8"), shadow=False)


# ---------------------------------------------------------------- places
def flakes(seed: int, count: int = 34) -> str:
    return "".join(ell((i * 197 + seed * 71) % 800, (i * 131 + seed * 53) % 560, 2.4 + i % 3 * 1.3, 2.4 + i % 3 * 1.3, "#fff", .85) for i in range(count))


def stars() -> str:
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in ((60, 60), (150, 120), (250, 44), (350, 90), (470, 40), (560, 110), (660, 56), (750, 130)))


def window(x: float, y: float, w: float, h: float, night: bool, inside: str = "", moon: bool = True) -> str:
    out = rect(x, y, w, h, "#22346F" if night else "#A9D4EE") + (ell(x + w * .74, y + h * .28, 15, 15, "#FFF3C4") if night and moon else "") + inside
    out += path(f"M{x + 4} {y + h} V{y + h * .8:g} Q{x + w * .3:g} {y + h * .66:g} {x + w * .55:g} {y + h * .8:g} Q{x + w * .8:g} {y + h * .68:g} {x + w - 4} {y + h * .78:g} V{y + h}Z", "#C9D8F2" if night else "#fff")
    return out + stroke(f"M{x} {y} H{x + w} V{y + h} H{x}Z M{x + w / 2:g} {y} V{y + h}", WOOD_D, 10) + stroke(f"M{x - 12} {y + h + 5} H{x + w + 12}", WOOD, 13)


def room(night: bool, floor: float = 450) -> list:
    """Inside the shop: plaster and timber, a torn panel and a torn floor."""
    wall, panel, ground, beam = ("#3A4A88", "#2C3970", "#5A4560", "#262C58") if night else ("#F6E2B8", "#8FBFB4", "#C08A58", "#8A5C3C")
    return [f'<rect width="800" height="600" fill="{wall}"/>', stroke("M-10 30 H810 M30 30 V460 M770 30 V460", beam, 24),
            torn(f"M-20 {floor - 90} H820 V640 H-20Z", panel), torn(f"M-20 {floor} H820 V640 H-20Z", ground)]


def table(y: float, x0: float = -20, x1: float = 820) -> str:
    """A thick bench top with its front edge towards us."""
    return rect(x0, y, x1 - x0, 34, WOOD, 6, True) + stroke(f"M{x0 + 30} {y + 12} H{x1 - 200} M{x0 + 240} {y + 23} H{x1 - 40}", WOOD_D, 3, .5) + rect(x0 + 30, y + 34, x1 - x0 - 60, 240, "#7C5034")


def curtain(x0: float, x1: float, y1: float) -> str:
    folds = range(int(x0) + 26, int(x1) - 10, 34)
    return path(f"M{x0} 40 H{x1} V{y1} Q{(x0 + x1) / 2:g} {y1 + 16} {x0} {y1}Z", "#A8404E", True) + stroke(" ".join(f"M{a} 56 Q{a + 8} {y1 / 2:g} {a} {y1 - 6}" for a in folds), "#7F2A3A", 6)


def shelf(x: float, y: float, w: float) -> str:
    return rect(x, y, w, 15, WOOD_D, 3, True)


def pine(x: float, y: float, s: float = 1) -> str:
    out = stroke("M0 0 V-24", WOOD_D, 16)
    for w, top, base in ((58, -110, -20), (46, -148, -66), (32, -184, -110)):
        out += path(f"M0 {top} L{w} {base} Q0 {base + 12} {-w} {base}Z", "#2F6B63") + path(f"M0 {top} L{w * .5:g} {(top + base) / 2:g} Q0 {(top + base) / 2 + 12:g} {-w * .5:g} {(top + base) / 2:g}Z", "#fff")
    return group(x, y, s, out)


def house(x: float, y: float, s: float, night: bool, inside: str = "", show: str = "", up: str = "") -> str:
    """The shop from outside. inside: drawn in the open doorway; show: in the shop window; up: by the bedroom window."""
    plaster, glass = ("#8E93BE", "#FFCB5E") if night else ("#FFF0CF", "#CFE8F2")
    out = rect(-150, -160, 300, 160, plaster) + rect(-162, -276, 324, 118, plaster)
    out += stroke("M-150 -4 V-156 M150 -4 V-156 M-158 -160 H158 M-158 -272 V-164 M158 -272 V-164 M-70 -272 V-164 M70 -272 V-164 M-150 -170 L-80 -266 M150 -170 L80 -266", WOOD_D, 11)
    out += path("M-190 -262 L-110 -376 H110 L190 -262Z", "#8C4A3C") + path("M-196 -266 L-116 -386 Q0 -402 116 -386 L196 -266 Q168 -246 140 -270 Q108 -248 74 -274 Q36 -252 4 -274 Q-32 -250 -68 -274 Q-104 -248 -136 -270 Q-166 -246 -196 -266Z", "#D5E0F5" if night else "#fff")
    out += rect(-44, -254, 88, 70, "#27356B" if night else glass) + up + stroke("M-44 -254 H44 V-184 H-44Z M0 -254 V-184", "#F3E3C2", 7)
    out += rect(-128, -122, 78, 122, ("#FFCB5E" if night else "#7A4B33") if inside else "#A5533C") + (inside or stroke("M-102 -116 V-6 M-76 -116 V-6", "#7F3B2B", 3) + ell(-60, -58, 4, 4, GOLD)) + stroke("M-128 0 V-122 H-50 V0", "#F3E3C2", 8)
    return group(x, y, s, out + rect(-22, -128, 156, 100, glass) + show + stroke("M-22 -128 H134 V-28 H-22Z", "#F3E3C2", 8))


def snow_land(night: bool) -> list:
    far, near = ("#7187C4", "#B4C5EA") if night else ("#BCD5EC", SNOW)
    return [torn("M-20 380 Q170 300 360 356 Q560 290 820 366 V640 H-20Z", far), torn("M-20 480 Q220 446 430 476 Q640 494 820 462 V640 H-20Z", near)]


def footprints(pts: list) -> str:
    """Tiny bare footprints in snow: (x, y, size)."""
    return "".join(ell(a, b, 6 * k, 9 * k, "#7F9CC9") + "".join(ell(a + d * k, b - 13 * k, 2.1 * k, 2.4 * k, "#7F9CC9") for d in (-5, 0, 5)) for a, b, k in pts)


def word(x: float, y: float, text: str, size: int = 40, rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="#8A3324" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


def needle(x: float, y: float, thread: str) -> str:
    """A needle held at (x, y), with its thread running along the given path."""
    return stroke(thread, "#FFF6E2", 3) + stroke(f"M{x - 4} {y + 8} L{x + 9} {y - 26}", "#C9D3E2", 4.5)


def peepers(x: float, y: float, s: float, mood: str) -> str:
    """A curtain in the background with two faces peeping round its edge."""
    return head("man", x, y, s, mood) + head("wife", x + 6, y + 74 * s, s, mood) + curtain(x + 32 * s, x + 170, 430)


# ---------------------------------------------------------------- pages
svg(1, "The Elves and the Shoemaker",
    "At night, two tiny barefoot elves in patched, ragged clothes work on a red shoe that is bigger than they are. One taps with a hammer and one holds a needle and thread. A shoemaker and his wife peep at them from behind a curtain.", NIGHT,
    room(True) + [peepers(612, 128, 1.05, "oh"), candle(90, 470, 1.5), table(470), shoe(390, 474, 4.1, RED),
     elf(226, 270, 1.0, 0, "happy", ((-40, -66), (44, -104)), sit=True, front=hammer(44, -104, 1, 24)),
     elf(676, 474, 1.35, 1, "happy", ((-58, -96), (40, -56)), front=needle(-58, -96, "M-54 -118 Q-84 -140 -98 -84"))])

svg(2, "The last piece of leather",
    "In a shop with empty shelves, a shoemaker with round glasses and a white moustache holds up one piece of red leather. His wife, in a mustard dress and a white cap, tips an empty tin upside down. Snow lies outside the window.", DAY,
    room(False) + [window(80, 110, 170, 150, False), shelf(420, 150, 310), shelf(420, 246, 310),
     man(270, 574, 1.4, "sad", ((-60, -116), (60, -116)), front=hide(0, -100, 1.12)),
     wife(590, 580, 1.36, "sad", ((-64, -112), (44, -88)), front=group(-78, -104, 1, path("M-20 -24 H20 L17 20 H-17Z", "#8FA0B5") + ell(0, 21, 17, 5, "#4A566B"), rot=-14))])

svg(3, "Snip, snip, snip",
    "By candlelight the shoemaker cuts red leather with his scissors. Two soles and two red shoe tops already lie on the bench.", NIGHT,
    room(True) + [window(90, 90, 180, 160, True), candle(680, 452, 1.5), man(430, 690, 2.0, "smile", ((-34, -100), (34, -100))), torn("M-20 440 H820 V640 H-20Z", WOOD),
     torn("M60 480 H740 V576 H60Z", "#E9D3A6"), pieces(200, 526, 1.4, RED), hide(476, 528, 1.15), scissors(596, 512, 1.35, 176),
     stroke("M384 420 Q340 476 410 508", TEAL_D, 40) + stroke("M384 420 Q340 476 410 508", TEAL, 32), ell(418, 512, 20, 18, SKIN), stroke("M478 420 Q580 410 610 486", TEAL_D, 40) + stroke("M478 420 Q580 410 610 486", TEAL, 32), ell(615, 506, 20, 18, SKIN)])

svg(4, "Somebody is awake",
    "It is a snowy night. The house is dark upstairs, but downstairs the shop window glows bright yellow.", NIGHT,
    [stars(), ell(120, 120, 46, 46, "#FFF3C4")] + snow_land(True) + [pine(60, 500, 1.1), pine(716, 560, .95), ell(460, 520, 170, 26, "#FFD98A", .55), house(376, 520, 1.18, True), flakes(4, 30),
     word(676, 330, "tap tap tap", 34, -6), word(398, 262, "z z z", 24, -8)])

svg(5, "Who made these?",
    "In bright morning light a finished pair of red shoes stands on the bench. The shoemaker and his wife stare at it with wide eyes and open mouths.", DAY,
    room(False) + [window(310, 80, 180, 150, False), man(134, 640, 1.75, "oh", ((-56, -150), (50, -112))), wife(674, 640, 1.7, "oh", ((-22, -132), (22, -132))), table(470), pair(400, 474, 2.15, RED),
     stroke("M280 330 l-16 -18 M404 304 v-24 M528 322 l16 -18", GOLD, 7)])

svg(6, "They fit!",
    "A customer in a purple coat and a big feathered hat leaps into the air in his new red shoes. The shoemaker smiles and holds out a hand full of gold coins.", DAY,
    room(False) + [shelf(480, 150, 260), ell(260, 566, 90, 13, "#5A3A2A", .3),
     group(0, 0, 1, person(270, 520, 1.45, robe="#8A55B0", robe_d="#683C8A", hair="#4A2E22", mood="happy", arms=((-74, -196), (74, -196)), legs="#FFF6E8", shoes=RED,
      front=shoe(-24, 4, .5, RED, True) + shoe(24, 4, .5, RED), hat=path("M-26 -18 Q-26 -62 0 -62 Q26 -62 26 -18Z", "#3B4A80") + path("M-54 -14 Q0 -36 54 -14 Q0 -4 -54 -14Z", "#2C3866") + path("M18 -34 Q58 -44 70 -80 Q30 -84 18 -34Z", YELLOW)), rot=-4, shadow=False),
     man(590, 584, 1.45, "happy", ((-66, -112), (44, -88)), front="".join(ell(a, b, 9, 8, GOLD) + ell(a, b, 5, 4, "#FFE08A") for a, b in ((-80, -121), (-66, -124), (-52, -121), (-73, -133), (-59, -133))))])

svg(7, "Two pairs",
    "In the morning the shoemaker holds up a pair of blue shoes and his wife holds up a pair of yellow shoes. They smile at us over the shoes. There are two pairs.", [(0, "#FFD9A0"), (1, "#FFF3DA")],
    [f'<rect width="800" height="600" fill="#F2B98A"/>', torn("M-20 210 Q200 150 420 196 Q640 160 820 200 V640 H-20Z", "#F9D9A6"), torn("M-20 500 H820 V640 H-20Z", "#C08A58"), window(330, 60, 140, 130, False),
     man(210, 700, 2.25, "happy", ((-34, -100), (34, -100)), front=pair(-2, -96, .8, BLUE)), wife(590, 700, 2.2, "happy", ((-34, -100), (34, -100)), front=pair(-2, -96, .8, YELLOW))])

svg(8, "Four pairs",
    "Snow falls on a sunny street. Four pairs of shoes, red, blue, yellow and green, stand in the shop window. The shoemaker waves from his doorway to three customers waiting in a line.", DAY,
    snow_land(False) + [pine(752, 440, 1.0), house(240, 548, 1.5, False, inside=man(-89, -2, .5, "happy", ((-44, -88), (42, -166))),
      show=rect(-18, -81, 148, 6, WOOD_D) + "".join(pair(a, b, .42, c) for a, b, c in ((20, -82, RED), (92, -82, BLUE), (20, -33, YELLOW), (92, -33, GREEN)))),
     person(524, 580, .98, robe="#5D6FB5", robe_d="#43528F", hair="#D2403C", style="scarf", mood="happy", arms=((-44, -100), (40, -88))),
     person(628, 584, 1.1, robe="#4E8C5A", robe_d="#356A41", hair="#8A5638", style="cap", mood="smile", arms=((-42, -90), (42, -90)), legs="#5A4A44"),
     person(730, 582, .8, robe="#E77FA6", robe_d="#BC5B82", hair="#E2A03A", style="braids", mood="happy", arms=((-50, -170), (42, -90))), flakes(6, 40)])

BACK = path("M300 470 Q290 320 430 306 Q590 310 590 470Z", TEAL)
SLEEPY = stroke("M322 458 Q400 474 480 452 M570 458 Q500 476 410 456", TEAL_D, 50) + stroke("M322 456 Q400 472 480 450 M570 456 Q500 474 410 454", TEAL, 42)
LOOKERS = "".join(path(f"M{a - 20} 206 Q{a - 22} 170 {a} 168 Q{a + 22} 170 {a + 20} 206Z M{a - 16} 182 L{a - 42} 166 L{a - 18} 198Z M{a + 16} 182 L{a + 42} 166 L{a + 18} 198Z", "#101A40") + stroke(f"M{a - 11} 187 q4 -6 8 0 M{a + 3} 187 q4 -6 8 0 M{a - 6} 195 q6 6 12 0", "#FFF3C4", 2.6) for a in (134, 226))
svg(9, "Wide awake? Fast asleep",
    "The shoemaker has fallen asleep at his bench with his head on his arms, beside a short candle and a pile of cut leather in many colours. Outside the dark window, two little shadows with pointed ears look in.", NIGHT,
    room(True) + [window(80, 80, 200, 170, True, LOOKERS), candle(690, 472, 1.2, 20), BACK, table(470), SLEEPY, head("man", 440, 404, 1.75, "asleep", -14),
     word(590, 270, "Zzzzz", 50, -10), *[hide(110 + (i % 2) * 14, 462 - i * 11, .95, c) for i, c in enumerate(EIGHT)]])

svg(10, "Eight pairs",
    "Eight pairs of shoes, each pair a different colour, stand on two long shelves with four pairs on each. The shoemaker, with a spotty duster round his shoulders, throws up his hands. His wife points at the shoes.", DAY,
    room(False, 500) + [shelf(70, 170, 660), shelf(70, 304, 660), *[pair(158 + (i % 4) * 162, 172 + (i // 4) * 134, 1.05, c) for i, c in enumerate(EIGHT)],
     man(250, 596, 1.12, "oh", ((-70, -160), (70, -160)), front=path("M-34 -154 Q0 -132 34 -154 L46 -112 Q0 -96 -46 -112Z", "#F7F1E2") + "".join(ell(a, b, 4, 4, RED) for a, b in ((-30, -130), (-12, -122), (8, -124), (28, -134), (-22, -114), (20, -112)))),
     wife(560, 598, 1.1, "happy", ((-44, -88), (62, -184)))])

FIRE = path("M330 470 Q318 390 356 372 Q360 400 374 396 Q372 326 412 292 Q410 350 440 368 Q450 356 446 336 Q492 392 470 470Z", "#EE6A2C") + path("M358 470 Q350 420 382 400 Q396 416 404 404 Q404 366 422 350 Q426 390 442 406 Q458 432 444 470Z", "#FFC04A")
svg(11, "A whisper by the fire",
    "The shoemaker and his wife sit close together in front of a glowing fire. She whispers behind her hand and he holds up one finger. Green fir branches with red berries hang along the mantelpiece.", NIGHT,
    [f'<rect width="800" height="600" fill="#3A4A88"/>', torn("M-20 380 H820 V640 H-20Z", "#2C3970"), rect(220, 170, 360, 400, "#9A5A48"), stroke("M226 230 H574 M226 290 H290 M510 290 H574 M226 350 H290 M510 350 H574 M250 174 V228 M340 174 V228 M430 174 V228 M520 174 V228", "#C98B70", 4),
     path("M290 560 V300 Q400 210 510 300 V560Z", "#33202A"), rect(290, 480, 220, 90, "#B8705A"), ell(400, 400, 260, 210, "#FFB53A", .2), FIRE, stroke("M322 474 L478 462 M322 460 L478 476", WOOD_D, 17), rect(190, 142, 420, 34, WOOD_D, 5, True),
     stroke("M200 146 Q300 196 400 150 Q500 196 600 146", "#2F6B4A", 20), "".join(ell(a, b, 7, 7, RED) for a, b in ((236, 160), (300, 174), (362, 162), (438, 162), (500, 174), (566, 160))), window(40, 90, 120, 150, True), window(650, 90, 120, 150, True, moon=False),
     man(200, 760, 2.25, "smile", ((-44, -100), (64, -132)), front=stroke("M64 -134 V-156", SKIN, 8)), wife(570, 760, 2.2, "talk", ((-42, -166), (44, -96)))])

CLOCK = ell(170, 150, 62, 62, WOOD_D) + ell(170, 150, 50, 50, "#FFF6E2") + stroke("M170 150 V108 M170 150 V122", INK, 6) + stroke("M170 104 v-1 M216 150 h1 M170 197 v1 M124 150 h-1", RED, 6)
svg(12, "Hide!",
    "The clock on the wall says twelve. A candle burns on a stool. Round the edge of a long red curtain peep two faces with big round eyes, the shoemaker above and his wife below.", NIGHT,
    room(True, 500) + [CLOCK, word(172, 262, "BONG!", 38, -5), rect(110, 440, 130, 22, WOOD, 5, True), stroke("M128 464 L114 570 M222 464 L236 570", WOOD_D, 14), candle(175, 440, 1.1),
     head("man", 440, 214, 2.1, "oh"), head("wife", 444, 384, 2.0, "oh"), curtain(496, 830, 590), *[ell(500, a, 19, 11, SKIN) for a in (478, 498, 518)]])

svg(13, "In they came",
    "Down on the floor, the door is open a crack and moonlight shines in. Two tiny barefoot elves in patched rags tiptoe across the floorboards, about as tall as the big boot beside them and far smaller than the stool.", NIGHT,
    [f'<rect width="800" height="600" fill="#2C3970"/>', rect(40, -20, 190, 450, "#8FA6E0"), ell(136, 90, 34, 34, "#FFF3C4"), path("M44 430 V350 Q110 320 226 352 V430Z", "#EAF1FF"), path("M-10 -20 H100 L70 450 H-10Z", "#7A4B33", True), ell(58, 230, 8, 8, GOLD), stroke("M240 -10 V426", "#1E2858", 24),
     torn("M-20 420 H820 V640 H-20Z", "#5A4560"), path("M120 436 H232 L520 600 H210Z", "#B8C8F2", flat=True).replace("/>", ' opacity=".35"/>'),
     rect(530, 130, 290, 40, WOOD, 6, True), stroke("M580 172 L556 560 M770 172 L784 560", WOOD_D, 32), group(690, 556, 1, path("M-54 0 V-190 H16 V-62 Q70 -58 74 -20 V0Z", "#6B4636") + path("M-56 -2 H76 V10 H-56Z", "#2B2320") + stroke("M-50 -172 H12", "#9A6C50", 9)),
     elf(284, 536, 1.25, 0, "happy", ((-46, -82), (46, -82)), ((-18, 0), (24, -20)), rot=5), elf(470, 576, 1.25, 1, "smile", ((-40, -60), (6, -88)), ((-22, -14), (16, 0)), rot=-4)])

svg(14, "Tap, tap, tap",
    "The two elves work fast on the bench. One sits cross-legged and hammers a green shoe. One stands and pulls a thread from an orange shoe. A purple pair and a pink pair are finished behind them, and two faces peep from the curtain.", NIGHT,
    room(True, 400) + [peepers(610, 110, .8, "happy"), candle(446, 408, 1.1), torn("M-20 396 H820 V640 H-20Z", WOOD), pair(350, 434, .9, EIGHT[4]), pair(540, 434, .85, EIGHT[6]),
     elf(170, 560, 1.5, 0, "happy", ((-44, -54), (48, -112)), sit=True, front=hammer(48, -112, 1.1, 40)), shoe(312, 566, 1.7, GREEN), spool(432, 584, .8, RED),
     shoe(546, 570, 1.7, EIGHT[5]), elf(698, 572, 1.4, 1, "smile", ((-60, -122), (-34, -56)), front=needle(-60, -122, "M-52 -146 Q-84 -170 -98 -54")), word(330, 190, "TAP! TAP! TAP!", 48, -4)])

svg(15, "Bare feet in the snow",
    "On a bright morning a line of tiny bare footprints runs from the shop door across the snow. The shoemaker opens his mouth in surprise. His wife looks sad and puts her hands to her cheeks.", DAY,
    snow_land(False) + [pine(716, 420, 1.1), pine(630, 400, .7), house(190, 470, 1.05, False, inside=" "),
     footprints([(140, 496, .8), (166, 510, .8), (196, 508, .9), (222, 526, .9), (256, 520, 1), (284, 542, 1), (322, 534, 1.1), (352, 558, 1.1), (394, 546, 1.2), (428, 572, 1.2), (474, 556, 1.3), (512, 582, 1.3)]),
     man(440, 502, 1.2, "oh", ((-62, -96), (44, -88))), wife(600, 530, 1.25, "sad", ((-30, -172), (30, -172))), flakes(9, 14)])


def big_hand(x: float, y: float, sleeve: str, shade: str, flip: bool = False) -> str:
    """An arm reaching in from the side of the page; finger and thumb pinch at (x, y)."""
    out = stroke("M-420 60 L-150 34", shade, 96) + stroke("M-420 56 L-150 30", sleeve, 84) + stroke("M-150 30 L-90 22", SKIN, 54) + ell(-76, 22, 48, 38, SKIN)
    out += stroke("M-58 40 Q-30 40 -22 30 M-60 2 Q-26 -14 2 -4", SKIN, 22) + stroke("M-60 26 Q-24 28 0 13", SKIN, 20) + stroke("M-56 14 Q-26 12 -8 4 M-46 40 Q-30 42 -20 38", "#D79A78", 3)
    return group(x, y, 1, out, flip)


svg(16, "Their turn to tap and stitch",
    "Seen from above, the shoemaker's hand holds one tiny yellow shoe and his wife's hand holds a needle over a tiny red coat. A tiny green coat, two little shirts, two pairs of trousers and three more tiny shoes lie on the table.", DAY,
    [f'<rect width="800" height="600" fill="{WOOD}"/>', stroke("M0 120 H800 M0 300 H800 M0 480 H800", WOOD_D, 5, .6), torn("M250 40 H790 V560 H250Z", "#F9EBCB"),
     coat(330, 118, 1.05, "#fff", -6, True), coat(460, 110, 1.05, "#fff", 5, True), coat(620, 118, 1.15, GREEN, 6), trousers(330, 480, 1.1, BLUE, -5), trousers(438, 486, 1.1, YELLOW, 6), coat(464, 306, 1.4, RED, -3),
     shoe(110, 214, .62, YELLOW), shoe(66, 520, .62, RED), shoe(150, 526, .62, RED), scissors(590, 500, 1.2, -20), spool(730, 200, 1.0, BLUE),
     shoe(236, 330, .62, YELLOW), big_hand(206, 318, TEAL, TEAL_D), stroke("M536 352 L500 378", "#8794AA", 6), stroke("M536 352 Q560 440 500 432 Q470 420 484 386", RED, 3), big_hand(540, 346, MUSTARD, MUSTARD_D, True)])

svg(17, "Where is the leather?",
    "At midnight the two ragged elves stand on the bench and stare with open mouths. In front of them lie two tiny shirts, a red coat, a green coat, two pairs of trousers and four tiny shoes.", NIGHT,
    room(True, 300) + [candle(690, 296, 1.3), torn("M-20 290 H820 V640 H-20Z", WOOD), torn("M330 330 H790 V580 H330Z", "#F9EBCB"),
     coat(400, 396, .92, "#fff", -3, True), coat(505, 396, .92, RED, 2), coat(610, 396, .92, GREEN, -2), coat(715, 396, .92, "#fff", 3, True), trousers(410, 510, .92, BLUE), trousers(505, 510, .92, YELLOW), shoe(592, 520, .5, YELLOW), shoe(644, 520, .5, YELLOW), shoe(698, 520, .5, RED), shoe(750, 520, .5, RED),
     elf(100, 476, 1.25, 0, "oh", ((-28, -98), (28, -98))), elf(228, 576, 1.35, 1, "oh", ((-36, -56), (62, -72)))])

svg(18, "Look at us!",
    "The elves dance on the bench in their new clothes, one in a red coat and blue trousers and one in a green coat and yellow trousers. Each throws one arm up high and kicks out one pointed shoe. From behind the curtains, the shoemaker and his wife smile.", [(0, "#F2A65E"), (1, "#FBE3B0")],
    [f'<rect width="800" height="600" fill="#5A4A8C"/>', ell(400, 330, 420, 330, "#FFB53A", .35), ell(400, 330, 300, 240, "#FFD98A", .35), head("man", 186, 120, .95, "happy"), head("wife", 616, 120, .95, "happy"), curtain(-20, 160, 440), curtain(642, 820, 440),
     torn("M-20 480 H820 V640 H-20Z", WOOD), candle(400, 486, 1.0), elf(236, 556, 2.0, 0, "happy", ((-84, -90), (56, -184)), ((-44, -26), (12, 0)), True, rot=-7), elf(566, 560, 2.0, 1, "happy", ((-56, -184), (84, -90)), ((-12, 0), (44, -26)), True, rot=7),
     stroke("M396 150 v-44 q16 4 20 18 M330 90 v-40 q14 4 18 16 M470 90 v-40 q14 4 18 16", "#FFF1C4", 5), ell(388, 152, 10, 7, "#FFF1C4"), ell(322, 92, 9, 7, "#FFF1C4"), ell(462, 92, 9, 7, "#FFF1C4")])

svg(19, "Over the snowy green",
    "Under a huge moon, the two elves in their red and green coats skip away over a snowy hill. Far behind them, small in the yellow doorway of the shop, the shoemaker and his wife watch them go.", NIGHT,
    [stars(), ell(560, 200, 176, 176, "#FFF3C4", .18), ell(560, 200, 136, 136, "#FFF3C4"), torn("M-20 380 Q170 330 360 390 Q560 420 820 340 V640 H-20Z", "#7187C4"), pine(330, 420, .7), pine(40, 420, .8),
     house(170, 470, .74, True, inside=man(-104, 0, .4, "smile") + wife(-74, 0, .38, "smile")), torn("M-20 500 Q160 470 340 450 Q560 330 820 400 V640 H-20Z", "#C6D4F4"),
     elf(500, 402, .95, 0, "happy", ((-56, -178), (76, -88)), ((-30, -14), (20, -4)), True, rot=8), elf(640, 384, .95, 1, "happy", ((-76, -88), (56, -178)), ((-20, -4), (32, -16)), True, rot=6), flakes(7, 26)])

PATCH = [RED, "#F7E3B4", BLUE, YELLOW, GREEN, "#F7E3B4", "#8A55B0", "#EE8436"]
svg(20, "Goodnight, shoemaker",
    "The shoemaker and his wife are fast asleep in bed under a patchwork quilt. Moonlight comes through the window, the candle is out, and two pairs of shoes wait side by side on the floor.", NIGHT,
    [f'<rect width="800" height="600" fill="#2F3D7C"/>', torn("M-20 470 H820 V640 H-20Z", "#3E3560"), window(560, 60, 170, 160, True), path("M572 226 H718 L560 470 H330Z", "#DCE6FF", flat=True).replace("/>", ' opacity=".12"/>'),
     rect(100, 200, 470, 250, WOOD_D, 30, True), rect(150, 270, 170, 90, "#F4F6FF", 24), rect(350, 270, 170, 90, "#F4F6FF", 24), head("man", 236, 312, 1.35, "asleep", 8), head("wife", 434, 312, 1.35, "asleep", -8),
     path("M96 372 Q330 342 574 372 L590 520 H80Z", "#F7E3B4", True), *[rect(98 + (i % 8) * 59.5, 388 + (i // 8) * 43, 56, 40, PATCH[(i + i // 8 * 3) % 8], 4) for i in range(24)], stroke("M98 374 Q330 346 572 374", "#fff", 16),
     stroke("M88 520 V552 M582 520 V552", WOOD_D, 20), rect(640, 372, 120, 16, WOOD, 4, True), stroke("M654 390 V500 M746 390 V500", WOOD_D, 12), path("M668 362 H732 Q728 372 700 372 Q672 372 668 362Z", "#C9924F"), rect(690, 326, 20, 36, "#FFF6E2"), stroke("M700 324 v-7", INK, 3),
     pair(240, 578, .8, "#8A5A3A"), pair(420, 578, .72, RED)])
