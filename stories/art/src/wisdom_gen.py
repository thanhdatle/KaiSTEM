#!/usr/bin/env python3
"""Generates the 17 flip-book SVGs for "Anansi and the Pot of Wisdom".

Usage: python3 wisdom_gen.py <output-dir>

The cast is fixed: Father Anansi (dark brown spider, orange-red striped scarf, as in book 4), his small son
Kweku Tsin (lighter brown, green scarf), Grandmother (purple headscarf, gold dress), the farmer (green tunic),
a girl (red dress, hair in a bun) and a boy (blue tunic). The borders are our own shapes, not a real cloth pattern.
"""
import sys
from functools import partial

from paper import CHEEK, INK, LIP, burst, cloud, craft, ell, group, path, person, rect, stroke, sun, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "wisdom")
GOLD, GOLD_L, GREEN, RED, BLACK = "#F0B429", "#FFE08A", "#2F7D4F", "#C8402F", "#2B2320"
CLAY, CLAY_D, CREAM = "#C26A3F", "#8F4527", "#F8E6C4"
WALL, WALL_D, THATCH, THATCH_D = "#D98F57", "#A9623A", "#D9B25F", "#A37B34"
BARK, BARK_D, BARK_L = "#8A6248", "#5F4030", "#A98061"
LEAF, LEAF_D, DEEP = "#4E9A5B", "#2E7048", "#1F5545"
EARTH, EARTH_L = "#C9804E", "#E0A469"
DAY = [(0, "#7CC7D6"), (1, "#FBEBC2")]
FOREST = [(0, "#4FA08A"), (1, "#D5E8B4")]
DAWN = [(0, "#8E9CC9"), (.6, "#F2B9A8"), (1, "#FBE0B8")]
SUNSET = [(0, "#D65A52"), (.55, "#F59A4C"), (1, "#FCD784")]
DUSK = [(0, "#2F6573"), (1, "#E9B98A")]
NIGHT = [(0, "#1B2350"), (1, "#5B5797")]
Pt = tuple  # a foot: (x, y), or (x, y, bend x, bend y) to steer the knee


# ---------------------------------------------------------------- spiders
FEET_L, FEET_R = [(-90, -8), (-66, 0), (-38, 2)], [(90, -8), (66, 0), (38, 2)]


def legs(left: Pt, right: Pt) -> list:
    """The usual standing pose: six feet on the ground and two free arms."""
    return [left, *FEET_L, right, *FEET_R]


def spider_face(mood: str, look: Pt) -> str:
    """Two big round eyes and a mouth on a head centred on (0, 0)."""
    lx, ly = look
    line = "#F6E7D0"
    out = ell(-23, 9, 6, 4.5, CHEEK, .55) + ell(23, 9, 6, 4.5, CHEEK, .55)
    for a in (-13, 13):
        if mood in ("happy", "asleep") or (mood == "peep" and a < 0):
            out += stroke(f"M{a - 8} -4 q8 {-10 if mood == 'happy' else 8} 16 0", line, 3.4)
        else:
            r = 14.5 if mood == "oh" else 12.8
            out += ell(a, -5, r, r, "#fff") + ell(a + lx * 5, -5 + ly * 5, 6.4, 6.4, INK) + ell(a + lx * 5 + 2, -7.5 + ly * 5, 2, 2, "#fff")
    if mood == "grump":
        out += path("M-29 -20 L-2 -9 L-2 -21 L-27 -28Z M29 -20 L2 -9 L2 -21 L27 -28Z", "#24140E", flat=True) + stroke("M-9 20 q9 -8 18 0", line, 3.2)
    elif mood == "oh":
        out += ell(0, 19, 5.5, 7, LIP) + stroke("M-24 -25 q9 -6 16 -2 M24 -25 q-9 -6 -16 -2", line, 2.6)
    elif mood == "happy":
        out += path("M-12 11 Q0 14 12 11 Q10 25 0 25 Q-10 25 -12 11Z", LIP, flat=True) + stroke("M-12 11 Q0 14 12 11", line, 2)
    elif mood == "hmm":
        out += stroke("M-7 18 q6 -4 14 -1", line, 3.2)
    else:
        out += stroke("M-9 13 q9 9 18 0", line, 3.2)
    return out


def spider(x: float, y: float, s: float, feet: list, mood: str = "smile", look: Pt = (0, 0), kid: bool = False, front: str = "",
           over: tuple = (), flip: bool = False, rot: float = 0) -> str:
    """A spider facing us, about 150 units tall, feet at y = 0. feet: 4 left then 4 right, top to bottom.
    front: things held or worn in front; over: which legs go in front of those things."""
    coat, dark, light, scarf = ("#96613F", "#6E432B", "#C08D63", "#3E9B5C") if kid else ("#4A2E22", "#3A241B", "#75493A", "#E4572E")
    drawn = []
    for i, foot in enumerate(feet):
        sgn = -1 if i < 4 else 1
        hx, hy = sgn * 24, -84 + (i % 4) * 11
        ex, ey = foot[:2]
        if len(foot) == 4:
            bx, by = foot[2:]
        elif ey > -30:
            bx, by = ex * 1.12, hy - 26
        else:
            bx, by = (hx + ex) / 2 + sgn * 20, max(hy, ey) + 8
        drawn.append(stroke(f"M{hx} {hy} Q{bx:g} {by:g} {ex:g} {ey:g}", dark, 9.5) + ell(ex, ey, 6.5, 6, light))
    out = "".join(d for i, d in enumerate(drawn) if i not in over)
    out += ell(0, -56, 36, 38, coat) + ell(0, -48, 21, 23, light)
    head = ell(0, 0, 34, 32, coat) + stroke("M-7 -31 q-3 -9 -10 -10 M2 -32 q1 -10 7 -13", dark, 3.4) + spider_face(mood, look)
    out += f'<g transform="translate(0 -118) scale({1.12 if kid else 1})">{head}</g>'
    out += path("M-29 -98 Q0 -80 29 -98 L27 -82 Q0 -65 -27 -82Z", scarf) + path("M12 -80 L28 -85 L42 -56 L27 -50Z", scarf)
    out += stroke("M-14 -89 l-2 12 M0 -86 v12 M14 -89 l2 12 M23 -68 l11 -5", CREAM, 3.2)
    return group(x, y, s, out + front + "".join(drawn[i] for i in over), flip, rot=rot)


# ---------------------------------------------------------------- the pot and the wisdom
def pot(x: float, y: float, s: float = 1, lid: bool = True) -> str:
    """The great clay pot, 124 wide and 122 tall, origin at the middle of its base."""
    out = path("M-26 0 Q-62 -14 -62 -54 Q-62 -90 -32 -98 L-36 -112 H36 L32 -98 Q62 -90 62 -54 Q62 -14 26 0Z", CLAY)
    out += path("M-52 -26 Q-62 -40 -62 -54 Q-62 -90 -32 -98 Q-50 -66 -30 -10Z", CLAY_D, flat=True).replace('/>', ' opacity=".35"/>')
    out += stroke("M-58 -72 Q0 -60 58 -72 M-59 -40 Q0 -26 59 -40", CREAM, 3.4) + stroke("M-54 -46 L-42 -62 L-28 -42 L-14 -58 L0 -38 L14 -58 L28 -42 L42 -62 L54 -46", CREAM, 4)
    if lid:
        out += path("M-44 -106 Q-30 -130 0 -128 Q30 -130 44 -106 L30 -98 L14 -106 L0 -97 L-14 -106 L-30 -98Z", LEAF) + stroke("M0 -126 V-104 M-6 -124 L-24 -106 M6 -124 L24 -106", LEAF_D, 2.6)
        out += stroke("M-37 -103 Q0 -94 37 -103", CREAM, 5)
    else:
        out += ell(0, -112, 36, 9, "#4A2415") + ell(0, -111, 25, 5, GOLD_L, .9)
    return group(x, y, s, out, shadow=False)


def worn_pot(s: float = .68) -> str:
    """The pot hung round Anansi's neck, resting on his tummy."""
    return stroke("M-24 -92 Q-32 -80 -22 -70 M24 -92 Q32 -80 22 -70", CREAM, 5) + pot(0, -4, s)


ICONS = {  # printed on the golden bits of wisdom
    "knot": stroke("M-16 9 Q-2 9 5 -3 Q12 -14 2 -14 Q-9 -14 -4 -2 Q3 10 16 9", RED, 5),
    "soup": path("M-15 -2 H15 Q13 13 0 13 Q-13 13 -15 -2Z", RED, flat=True) + stroke("M-6 -8 q-4 -4 0 -8 M5 -8 q-4 -4 0 -8", CLAY_D, 2.8),
    "drum": path("M-12 -11 H12 L6 13 H-6Z", GREEN, flat=True) + ell(0, -11, 13, 5, CLAY) + stroke("M-10 -4 L-3 11 L0 -5 L3 11 L10 -4", CREAM, 2),
    "fish": path("M-15 0 Q-2 -14 9 0 L17 -8 V8 L9 0 Q-2 14 -15 0Z", "#2F6FA0", flat=True) + ell(-8, -2, 1.8, 1.8, "#fff"),
    "sandal": path("M-6 15 Q-12 0 -8 -10 Q0 -20 8 -10 Q12 0 6 15 Q0 19 -6 15Z", CLAY_D, flat=True) + stroke("M0 -10 L-7 2 M0 -10 L7 2", GOLD_L, 3),
}


def wise(x: float, y: float, kind: str, s: float = 1, rot: float = 0) -> str:
    """One shining bit of wisdom."""
    inner = ell(0, 0, 38, 38, GOLD_L, .35) + ell(0, 0, 25, 25, GOLD) + ell(0, 0, 20.5, 20.5, "#FFF0BC") + ICONS[kind]
    return group(x, y, s, inner, shadow=False, rot=rot)


def sparks(pts: list, col: str = GOLD_L) -> str:
    return "".join(path(f"M{x} {y - r} L{x + r * .28:g} {y - r * .28:g} L{x + r} {y} L{x + r * .28:g} {y + r * .28:g} L{x} {y + r} L{x - r * .28:g} {y + r * .28:g} L{x - r} {y} L{x - r * .28:g} {y - r * .28:g}Z", col, flat=True) for x, y, r in pts)


# ---------------------------------------------------------------- people
def band(y: float, w: float, col: str) -> str:
    """A zigzag printed near the hem of a cloth."""
    n = 6
    step = 2 * w / n
    return stroke(f"M{-w:g} {y} " + " ".join(f"l{step / 2:g} -9 l{step / 2:g} 9" for _ in range(n)), col, 3.4)


GRAN = dict(robe="#E3A22E", robe_d="#B97A1C", hair="#6B4A8E", style="scarf", skin="#8F5B3C")
FARMER = dict(robe="#3E8A57", robe_d="#2B6841", hair="#2A1D18", skin="#7A4A30", legs="#C9A06A")
GIRL = dict(robe="#C8402F", robe_d="#9C2F23", hair="#2A1D18", style="bun", skin="#9A6442")
BOY = dict(robe="#3A78B0", robe_d="#295A87", hair="#2A1D18", skin="#85522F", legs="#E3C48E")


def villager(who: dict, x: float, y: float, s: float, mood: str = "smile", arms: tuple = ((-46, -88), (46, -88)), front: str = "", hat: str = "") -> str:
    trim = band(-86, 34, GOLD_L) if who.get("legs") else band(-26, 43, CREAM)
    return person(x, y, s, mood=mood, arms=arms, front=trim + front, hat=hat, shoes="#5A3A28", **who)


def bowl(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M-32 -24 H32 Q28 2 0 2 Q-28 2 -32 -24Z", CLAY_D) + ell(0, -24, 32, 8, "#F08A3C") + stroke("M-10 -38 q-8 -10 0 -20 M10 -38 q-8 -10 0 -20", "#fff", 4, .85), shadow=False)


def basket(x: float, y: float, s: float = 1, upside: bool = False) -> str:
    inner = path("M-36 -40 H36 L26 0 H-26Z", THATCH) + stroke("M-33 -28 H33 M-30 -14 H30 M-18 -38 L-13 -2 M0 -38 V-2 M18 -38 L13 -2", THATCH_D, 3) + stroke("M-37 -40 H37", THATCH_D, 7)
    return group(x, y, s, inner, shadow=False, rot=180 if upside else 0)


def fish(x: float, y: float, s: float, rot: float) -> str:
    inner = path("M-52 0 Q-16 -30 30 0 L56 -20 V20 L30 0 Q-16 30 -52 0Z", "#6FA9C4") + ell(-32, -4, 5, 5, "#fff") + ell(-32, -4, 2.6, 2.6, INK) + stroke("M-16 -10 q6 10 0 20 M-2 -10 q6 10 0 20", "#3F7893", 3)
    return group(x, y, s, inner, shadow=False, rot=rot)


def sandal(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    return group(x, y, s, path("M-10 26 Q-20 0 -13 -18 Q0 -34 13 -18 Q20 0 10 26 Q0 33 -10 26Z", CLAY_D) + stroke("M0 -18 L-13 4 M0 -18 L13 4", GOLD, 5), shadow=False, rot=rot)


def stool(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    """A carved wooden stool with a curved seat."""
    inner = path("M-46 -8 H46 V0 H-46Z", BARK_D) + path("M-24 -8 Q-10 -26 -24 -42 H24 Q10 -26 24 -8Z", BARK) + path("M-58 -60 Q0 -34 58 -60 L54 -44 Q0 -24 -54 -44Z", BARK_L)
    return group(x, y, s, inner, rot=rot)


# ---------------------------------------------------------------- places
def border(y: float, h: float = 30) -> str:
    """A strip of cut-paper blocks in gold, green, red and black."""
    out, w = "", 50
    for i in range(16):
        x, c, d = i * w, (GOLD, GREEN, RED, BLACK)[i % 4], (RED, GOLD, BLACK, GOLD)[i % 4]
        out += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'
        out += path(f"M{x + 6} {y + h - 5} L{x + 25} {y + 5} L{x + 44} {y + h - 5}Z" if i % 2 else f"M{x + 25} {y + 4} L{x + 42} {y + h / 2} L{x + 25} {y + h - 4} L{x + 8} {y + h / 2}Z", d, flat=True)
    return f'<g filter="url(#p)">{out}</g>' + stroke(f"M0 {y} H800 M0 {y + h} H800", CREAM, 3)


def house(x: float, y: float, s: float = 1, lit: bool = False) -> str:
    """An earth-walled house with a thatched roof."""
    out = rect(-84, -100, 168, 100, WALL) + stroke("M-84 -14 H84", WALL_D, 9)
    out += rect(-20, -72, 40, 72, "#5A3524", 5) + rect(40, -74, 28, 26, "#FFD970" if lit else "#5A3524", 3) + rect(-68, -74, 28, 26, "#FFD970" if lit else "#5A3524", 3)
    out += path("M-110 -88 L-62 -170 H62 L110 -88 L88 -80 L66 -90 L44 -80 L22 -90 L0 -80 L-22 -90 L-44 -80 L-66 -90 L-88 -80Z", THATCH)
    return group(x, y, s, out + stroke("M-50 -162 L-82 -98 M-24 -162 L-38 -98 M0 -162 V-96 M24 -162 L38 -98 M50 -162 L82 -98", THATCH_D, 3.4))


def palm(x: float, y: float, s: float = 1, flip: bool = False) -> str:
    out = stroke("M0 0 Q-8 -90 12 -180", BARK, 18) + stroke("M-10 -30 h16 M-11 -62 h16 M-9 -94 h16 M-5 -126 h16 M2 -156 h14", BARK_D, 3)
    for dx, dy, c in ((-100, 30, LEAF_D), (100, 36, LEAF_D), (-96, -34, LEAF), (104, -26, LEAF), (-34, -84, LEAF), (54, -78, LEAF)):
        mx, my = 12 + dx * .5, -180 + dy * .5 - 34
        out += path(f"M12 -184 Q{mx:g} {my - 16:g} {12 + dx} {-180 + dy} Q{mx:g} {my + 26:g} 12 -174Z", c)
    return group(x, y, s, out + ell(4, -172, 9, 9, "#D9622E") + ell(20, -170, 9, 9, "#D9622E"), flip)


def fronds(x: float, y: float, s: float = 1, col: str = LEAF, vein: str = LEAF_D) -> str:
    """A clump of broad forest leaves growing from (x, y)."""
    out = ""
    for r, ln in ((-58, .8), (54, .85), (-26, 1), (24, 1.05), (0, 1.15)):
        out += f'<g transform="rotate({r}) scale({ln})">' + path("M0 0 Q-34 -60 0 -130 Q34 -60 0 0Z", col) + stroke("M0 -6 V-114 M0 -40 l-12 -14 M0 -40 l12 -14 M0 -70 l-10 -14 M0 -70 l10 -14", vein, 2.6) + "</g>"
    return group(x, y, s, out)


def village(far: str = "#7FB07A", ground: str = EARTH_L, lit: bool = False) -> list:
    """A forest edge, a green rise with houses, and a bare earth yard."""
    return [torn("M-20 300 Q100 230 240 280 Q400 220 560 280 Q700 230 820 290 V640 H-20Z", far),
            palm(60, 392, .95), palm(748, 384, .95, True), house(210, 404, .92, lit), house(596, 400, .92, lit), house(404, 384, .72, lit),
            torn("M-20 404 Q200 380 400 402 Q620 420 820 392 V640 H-20Z", ground)]


def deep_forest(far: str = "#7DB58A", mid: str = LEAF_D, ground: str = LEAF) -> list:
    """Pale far-off trunks, a dark leafy roof along the top, and the forest floor."""
    trunks = "".join(stroke(f"M{x} -20 V470", far, w) for x, w in ((40, 34), (170, 24), (300, 30), (640, 26), (748, 38)))
    roof = "".join(ell(x, y, r, r * .72, mid) for x, y, r in ((40, 0, 110), (190, -20, 100), (340, -24, 90), (500, -24, 100), (650, -14, 105), (790, 0, 100)))
    return [trunks, roof, torn("M-20 440 Q200 400 400 432 Q620 462 820 424 V640 H-20Z", mid), torn("M-20 510 Q220 480 430 506 Q640 526 820 500 V640 H-20Z", ground)]


def great_trunk(x: float, w: float, base: float) -> str:
    """The trunk of the tallest tree, running off the top of the page, with tall buttress roots. x: its middle."""
    h = w / 2
    out = path(f"M{x - h} -20 H{x + h} V{base - 170} Q{x + h + 10} {base - 50} {x + h + 100} {base} Q{x + h + 20} {base + 6} {x + h * .5} {base - 14} Q{x} {base + 26} {x - h * .5} {base - 14} "
               f"Q{x - h - 10} {base + 6} {x - h - 80} {base} Q{x - h - 6} {base - 50} {x - h} {base - 170}Z", BARK, True)
    marks = " ".join(f"M{x - h * .6 + (i * 37 % int(w * .7)):g} {30 + i * 52} v26" for i in range(int((base - 90) // 52)))
    return out + stroke(f"M{x + h * .45} {base - 160} Q{x + h * .5} {base - 60} {x + h + 26} {base - 16} M{x - h * .45} {base - 160} Q{x - h * .5} {base - 60} {x - h - 20} {base - 14}", BARK_D, 5) + stroke(marks, BARK_L, 5)


def room(night: bool) -> list:
    """Inside Anansi's house: an earth wall, a window, a patterned strip and a floor."""
    glass = "#25306A" if night else "#F59A4C"
    wall, floor = ("#8D5A4C", "#6B4038") if night else ("#D08A56", "#A9623A")
    inside = "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in ((590, 110), (690, 190), (606, 196))) + ell(662, 136, 18, 18, "#FFF3C4") if night else sun(640, 170, 26)
    return [f'<rect width="800" height="600" fill="{wall}"/>', border(262, 26), rect(560, 74, 160, 150, glass, 8), inside, stroke("M560 74 H720 V224 H560Z", BARK_D, 11),
            torn("M-20 456 Q200 446 400 456 Q620 464 820 450 V640 H-20Z", floor)]


def night_sky(moon: Pt) -> list:
    pts = [(60, 60), (150, 120), (260, 50), (340, 130), (470, 60), (560, 150), (720, 50), (770, 170), (40, 200)]
    return ["".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in pts), ell(*moon, 62, 62, "#FFF3C4", .25), ell(*moon, 44, 44, "#FFF3C4")]


def bird(x: float, y: float, s: float = 1, col: str = CREAM) -> str:
    return group(x, y, s, stroke("M-20 -8 Q-10 -20 0 0 Q10 -20 20 -8", col, 6), shadow=False)


def word(x: float, y: float, text: str, size: int = 44, col: str = "#7A2F1C", rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


def climber(x: float, y: float, s: float, mood: str, look: Pt = (1, -.4), swing: float = 0) -> str:
    """Anansi hanging on to a trunk whose left side is 122 units right of x, the pot stuck in between."""
    feet = [(-74, -150), (-88, -66), (-70, -8, -84, -70), (-34, 12, -50, -30), (128, -150, 70, -166), (126, -132, 74, -140), (126, -2, 60, 6), (124, 14, 40, 22)]
    hang = stroke("M14 -92 Q46 -124 68 -108", CREAM, 5) + f'<g transform="rotate({swing} 66 -110)">{pot(70, -14, .76)}</g>'
    return spider(x, y, s, feet, mood, look, front=hang, over=(4, 5))


# ---------------------------------------------------------------- pages
svg(1, "Anansi and the Pot of Wisdom",
    "Anansi, a brown spider in a striped orange scarf, clings to the trunk of a huge tree with a big clay pot hanging in front of him. On the ground his small son Kweku, in a green scarf, points up at him.", FOREST,
    deep_forest() + [great_trunk(610, 170, 540), fronds(760, 580, 1.0), climber(330, 350, 1.6, "oh"), sparks([(486, 100, 16), (300, 60, 10), (440, 400, 13), (560, 60, 11)]),
     spider(150, 548, 1.15, legs((-60, -60), (74, -158)), "happy", kid=True), fronds(24, 590, .8, "#5DAE6A"), border(566, 34)])

svg(2, "Ask Anansi",
    "In a village yard, Anansi the spider sits up on a wooden stool. Grandmother, in a purple headscarf, holds out a steaming bowl of soup. Behind her wait a girl with a piece of rope and a farmer with a basket.", DAY,
    [sun(120, 80, 38), cloud(520, 80, .8)] + village() + [villager(FARMER, 92, 560, .98, "smile", ((-34, -104), (34, -104)), front=basket(0, -92, 1)),
     villager(GIRL, 246, 566, .84, "smile", ((-34, -106), (38, -100)), front=stroke("M-34 -106 Q-10 -70 4 -92 Q18 -114 38 -100 M38 -100 Q56 -80 46 -54 M-34 -106 Q-50 -84 -40 -62", CREAM, 6)),
     villager(GRAN, 412, 572, 1.04, "oh", ((-10, -116), (62, -116)), front=bowl(26, -102, 1)),
     stool(644, 572, 1.5), spider(644, 490, 1.3, [(-72, -112), (-86, 6), (-58, 14), (-32, 18), (62, -44), (86, 6), (58, 14), (32, 18)], "smile", (-1, .1))])

svg(3, "Bump!",
    "Anansi has landed upside down on the ground beside his tipped-over stool, with his legs waving in the air. The farmer, the girl and the boy all laugh.", DAY,
    [cloud(140, 80, .8), cloud(650, 70, .7), torn("M-20 300 Q160 240 340 290 Q560 230 820 290 V640 H-20Z", "#8DBB78"), house(120, 400, 1.15), palm(700, 410, 1.2), torn("M-20 396 Q240 370 420 392 Q640 412 820 384 V640 H-20Z", EARTH_L),
     villager(FARMER, 410, 516, 1.12, "happy", ((-22, -100), (22, -98))), villager(GIRL, 556, 524, .98, "happy", ((-52, -92), (20, -152))), villager(BOY, 696, 536, .98, "happy", ((-58, -118), (24, -96))),
     stool(346, 500, 1.05, -84), spider(160, 372, 1.25, [(-74, -150), (-96, -96, -70, -60), (-94, -34, -70, -30), (-60, 28, -60, -20), (74, -150), (96, -96, 70, -60), (94, -34, 70, -30), (60, 28, 60, -20)], "oh", (0, -.6), rot=172),
     stroke("M66 520 l-22 -12 M62 552 l-26 2 M258 552 l24 4", CREAM, 6), word(330, 190, "BUMP!", 62, rot=-8)])

svg(4, "Stamp, stamp, stamp",
    "Inside his house at sunset, Anansi frowns, with one leg up in the air and one on his biggest pot. The clay pot is open and empty.", SUNSET,
    room(False) + [pot(560, 560, 2.0, False).replace(GOLD_L, "#4A2415"), spider(270, 562, 2.2, [(-76, -128), (-92, -10), (-66, 0), (-38, 2), (88, -92, 70, -58), (90, -8), (66, 0), (38, 2)], "grump", (.9, .3)),
     stroke("M60 560 l-22 -10 M56 580 l-26 4 M462 574 l20 8", CREAM, 6)])

svg(5, "In goes the wisdom",
    "At sunset Anansi holds a shining gold circle over his open pot. Five shining circles show a knot, a bowl of soup, a drum, a fish and a sandal. The village stands on the hill behind.", SUNSET,
    [torn("M-20 330 Q200 250 420 300 Q620 250 820 310 V640 H-20Z", "#B5743F"), house(110, 372, .6), house(236, 352, .55), palm(330, 352, .55), torn("M-20 450 Q220 420 420 446 Q640 470 820 436 V640 H-20Z", "#8C4A3A"),
     pot(550, 572, 1.9, False), spider(252, 566, 1.65, [(-64, -52), (-90, -8), (-66, 0), (-38, 2), (106, -138, 70, -84), (90, -8), (66, 0), (38, 2)], "smile", (1, -.3), front=wise(116, -162, "knot", .85)),
     wise(550, 300, "soup", 1.35, -8), wise(650, 224, "drum", 1.35, 10), wise(530, 176, "fish", 1.35, -6), wise(636, 96, "sandal", 1.35, 12), sparks([(480, 250, 12), (720, 150, 14), (590, 60, 9), (720, 300, 11), (460, 110, 10)])])

svg(6, "A terrible muddle",
    "In the village yard the farmer wears his basket upside down on his head, Grandmother sweeps the ground with a blue fish, and the boy holds up both hands with sandals on them. All three look puzzled.", DAY,
    [sun(690, 76, 36), cloud(300, 70, .8)] + village("#8DBB78", "#E6B277") + [
     villager(FARMER, 142, 570, 1.18, "sad", ((-50, -96), (50, -96)), hat=basket(0, -56, 1.05, True)),
     villager(GRAN, 390, 566, 1.18, "oh", ((20, -122), (62, -92)), front=stroke("M10 -140 L84 -52", BARK_D, 8) + fish(104, -26, .85, 228)),
     villager(BOY, 652, 572, 1.18, "oh", ((-66, -144), (66, -144)), front=sandal(-68, -164, .95, -14) + sandal(68, -164, .95, 14)),
     stroke("M470 582 q16 -10 30 0 M520 590 q14 -8 26 0", CREAM, 5)])

svg(7, "One eye open",
    "At night, Anansi stands beside his big pot, which now has a leaf lid tied on. Behind him on a sleeping mat, little Kweku lies under a patterned blanket with one eye shut and one eye open.", NIGHT,
    room(True) + [f'<ellipse cx="560" cy="430" rx="230" ry="170" fill="{GOLD_L}" opacity=".12"/>',
     group(180, 520, 1, path("M-150 0 H190 L170 34 H-170Z", THATCH) + stroke("M-150 12 H180 M-158 24 H174", THATCH_D, 3), shadow=True),
     spider(196, 532, 1.25, [(-34, -70)] * 4 + [(34, -70)] * 4, "peep", (.6, -.6), kid=True, rot=-50),
     group(212, 552, .84, path("M-128 -44 Q-20 -82 100 -60 Q152 -48 150 0 H-128Z", "#2F6FA0") + stroke("M-116 -24 l14 -14 l14 14 l14 -14 l14 14 l14 -14 l14 14 l14 -14 l14 14 l14 -14 l14 14 l14 -14 l14 14 l14 -14 l14 14 l14 -14 l14 14 l14 -14", GOLD, 5), shadow=True),
     pot(630, 570, 1.75), spider(436, 566, 1.55, [(-60, -54), (-90, -8), (-66, 0), (-38, 2), (102, -126, 70, -84), (84, -100, 60, -60), (66, 0), (38, 2)], "smile", (1, .1), over=(4, 5))])

svg(8, "Tip, tip, tip",
    "In the misty early morning Anansi tiptoes through the forest with the pot hanging round his neck, in front of him. Behind him, little Kweku peeps out from a clump of big leaves.", DAWN,
    ["".join(stroke(f"M{x} -20 V480", "#B9A0B8", w) for x, w in ((60, 30), (220, 40), (420, 26), (560, 44), (740, 34))), torn("M-20 380 Q200 340 420 376 Q640 400 820 360 V640 H-20Z", "#A9A7B4"), torn("M-20 460 Q220 430 430 456 Q640 476 820 446 V640 H-20Z", "#6F9080"),
     stroke("M330 -20 V500", BARK, 62), stroke("M318 40 v40 M340 130 v44 M316 240 v36 M338 340 v40", BARK_L, 5), torn("M-20 520 Q220 500 430 520 Q640 536 820 510 V640 H-20Z", "#4C7A62"),
     spider(586, 556, 1.6, [(-70, -122), (-96, -14), (-70, 0), (-42, -6), (70, -122), (96, -4), (74, -20), (42, 2)], "smile", (1, 0), front=worn_pot(), rot=4),
     spider(172, 566, 1.15, legs((-58, -60), (58, -98)), "smile", (1, 0), kid=True), fronds(118, 610, 1.05), fronds(220, 622, .72, "#5DAE6A"),
     stroke("M440 580 h22 M400 584 h18 M352 580 h16", CREAM, 5, .8)])

svg(9, "The tallest tree",
    "An enormous tree rises from the forest floor past flying birds to a green crown among the clouds. At its foot stands tiny Anansi with the pot on his tummy, looking up. Kweku hides behind a clump of leaves.", FOREST,
    [cloud(130, 110, 1.0), cloud(690, 150, 1.0), torn("M-20 430 Q100 370 230 410 Q420 350 600 404 Q720 370 820 410 V640 H-20Z", "#6FA97A"), palm(90, 470, .6), palm(716, 462, .6, True), torn("M-20 500 Q220 470 430 496 Q640 516 820 486 V640 H-20Z", LEAF_D),
     path("M392 120 H452 L478 420 Q490 510 590 560 Q500 566 456 540 Q424 578 388 540 Q340 566 254 560 Q352 510 366 420Z", BARK, True), stroke("M412 170 v34 M436 230 v34 M404 290 v36 M446 340 v36 M414 400 v36 M456 430 Q470 506 520 540 M386 430 Q374 506 322 540", BARK_L, 5),
     stroke("M400 210 Q340 190 300 150 M448 200 Q510 180 548 140", BARK, 20), *[ell(x, y, r, r * .66, c) for x, y, r, c in ((270, 120, 92, LEAF_D), (580, 112, 92, LEAF_D), (350, 70, 104, LEAF), (500, 64, 104, LEAF), (424, 26, 110, "#6CB56F"))],
     cloud(424, 34, 1.0), bird(640, 270), bird(690, 300, .8), bird(220, 280, .9), spider(300, 580, .68, legs((-66, -110), (66, -110)), "oh", (.5, -1), front=worn_pot()),
     spider(622, 580, .5, legs((-56, -60), (56, -60)), "smile", (-1, 0), kid=True), fronds(664, 596, .55, "#5DAE6A"), fronds(60, 610, .8, "#5DAE6A")])

svg(10, "Clonk! Oof!",
    "Close up, Anansi tries to climb the great trunk. The clay pot is stuck between his tummy and the tree, and only the tips of four legs can reach the bark.", FOREST,
    ["".join(stroke(f"M{x} -20 V620", "#7DB58A", w) for x, w in ((50, 44), (190, 30), (330, 38))), torn("M-20 520 Q160 470 330 500 Q560 540 820 500 V640 H-20Z", LEAF_D),
     rect(560, -30, 300, 680, BARK, 4, True), stroke("M610 40 v60 M680 110 v70 M630 220 v60 M720 280 v70 M650 380 v60 M700 470 v60 M740 60 v50", BARK_L, 8), stroke("M590 300 q14 40 0 80 M770 160 q-14 50 0 90", BARK_D, 6),
     climber(262, 480, 2.45, "oh", (1, .5)), burst(556, 384, 20, CREAM, 7), word(420, 74, "Clonk!", 54, rot=-6)])

svg(11, "Wheeee!",
    "Anansi tumbles upside down through the air beside the tree, legs stretched out and eyes wide, with the pot swinging on its rope. From the foot of the tree, Kweku watches with his mouth open.", DAY,
    deep_forest("#A9CFA4", LEAF_D, "#6CB56F") + [great_trunk(150, 130, 548),
     stroke("M262 96 Q360 30 480 70", CREAM, 7, .8), stroke("M290 130 Q370 76 450 100", CREAM, 6, .7),
     spider(424, 190, 1.5, [(-92, -140), (-108, -84), (-100, -30, -80, -60), (-60, 16, -60, -30), (92, -140), (108, -84), (100, -30, 80, -60), (60, 16, 60, -30)], "oh", (.4, .6), rot=158),
     stroke("M500 306 Q580 280 634 262", CREAM, 7), group(706, 252, 1.12, pot(0, 56, 1), rot=-82),
     spider(300, 572, .95, legs((-56, -70), (50, -90)), "oh", (1, -.8), kid=True), fronds(742, 604, .9, "#5DAE6A"), word(650, 116, "Wheeee!", 50, rot=8)])

svg(12, "Higher than ever",
    "At sunset, Anansi is small and very high up on the dark tree, with the pot between him and the trunk. Far below on the ground, tiny Kweku looks up.", SUNSET,
    [ell(210, 330, 104, 104, "#FFE9A8", .5), ell(210, 330, 80, 80, "#FFD05A"), torn("M-20 460 Q120 400 260 440 Q460 390 640 446 Q740 420 820 440 V640 H-20Z", "#A84B4A"), palm(70, 510, .7).replace(LEAF_D, "#6B2F40").replace(LEAF, "#7E3947").replace(BARK, "#6B2F40"),
     torn("M-20 540 Q220 510 430 532 Q640 550 820 520 V640 H-20Z", "#5B2A3D"), great_trunk(560, 120, 566).replace(BARK_L, "#7A4650").replace(BARK_D, "#38192B").replace(BARK, "#4A2236"),
     stroke("M610 96 Q700 70 790 90 M510 330 Q440 316 390 270", "#4A2236", 22), *[ell(x, y, r, r * .55, "#6B2F40") for x, y, r in ((390, 262, 54), (780, 84, 76), (560, -10, 170), (360, 4, 80))],
     climber(413, 214, .72, "hmm", swing=6), spider(236, 574, .5, legs((-40, -112), (40, -112)), "oh", (1, -1), kid=True), bird(130, 150, 1, "#7E3947"), bird(180, 180, .8, "#7E3947")])

svg(13, "On your back!",
    "Anansi sits in a heap of leaves at the foot of the tree with the pot in his lap, looking surprised. In front of him stands little Kweku, calling out, with one leg pointing round to his own back.", DUSK,
    deep_forest("#4F8A83", DEEP, "#3F7F5A") + [great_trunk(90, 150, 540),
     spider(330, 566, 1.7, [(-78, -104), (-116, -20, -76, -78), (-104, 4, -70, -44), (-72, 14, -50, -20), (78, -104), (116, -20, 76, -78), (104, 4, 70, -44), (72, 14, 50, -20)], "oh", (1, .2), front=worn_pot(.74)),
     *[path(f"M{x} {y} q{w} -26 {2 * w} 0 q{-w} 24 {-2 * w} 0Z", c) for x, y, w, c in ((170, 556, 34, "#D98B34"), (238, 560, 32, "#C8602F"), (300, 556, 34, "#E3B04A"), (366, 560, 32, "#D98B34"), (422, 558, 32, "#C8602F"), (130, 578, 36, "#E3B04A"), (200, 580, 36, "#D98B34"), (268, 582, 36, "#C8602F"), (338, 580, 36, "#E3B04A"), (406, 582, 36, "#C8602F"), (464, 578, 28, "#D98B34"))],
     spider(664, 566, 1.4, [(-66, -128), (-90, -8), (-66, 0), (-38, 2), (40, -52, 96, -96), (90, -8), (66, 0), (38, 2)], "happy", kid=True, over=(4,)), stroke("M744 474 q20 12 12 36 M762 460 q28 20 18 58", GOLD_L, 6), stroke("M550 360 l-24 -12 M546 390 l-28 0", CREAM, 6)])

svg(14, "The quiet forest",
    "In the blue evening forest, very close, Anansi and little Kweku look at each other over the pot. Kweku taps his own head with one leg. Fireflies glow around them.", [(0, "#234A66"), (1, "#7FA9A0")],
    ["".join(stroke(f"M{x} -20 V500", "#3E6E7C", w) for x, w in ((60, 50), (250, 34), (520, 40), (730, 54))), torn("M-20 470 Q220 430 430 460 Q640 480 820 446 V640 H-20Z", "#24524E"),
     spider(228, 582, 2.6, [(-70, -50), (-84, -8), (-62, 0), (-36, 2), (64, -40), (78, -6), (60, 0), (36, 2)], "hmm", (1, .35)), spider(630, 580, 1.85, [(-60, -48), (-78, -8), (-60, 0), (-36, 2), (36, -146, 92, -110), (80, -8), (62, 0), (36, 2)], "smile", (-1, -.3), kid=True, over=(4,)),
     pot(438, 582, 1.25), "".join(ell(a, b, 11, 11, GOLD_L, .35) + ell(a, b, 4.5, 4.5, GOLD_L) for a, b in ((90, 130), (400, 90), (470, 250), (560, 160), (740, 240), (420, 370), (330, 60)))])

svg(15, "Crash!",
    "The clay pot has smashed to pieces on a great grey rock. Shining circles of wisdom shoot up out of it in every direction. Anansi, on the left, throws his legs in the air, and Kweku, on the right, stares up.", DUSK,
    deep_forest("#4F8A83", DEEP, "#3F7F5A") + [ell(400, 380, 230, 210, GOLD_L, .25), ell(400, 380, 140, 130, GOLD_L, .4),
     path("M236 580 Q240 480 320 462 Q400 436 486 464 Q566 486 572 580Z", "#8C93A0", True), path("M260 560 Q272 496 330 478 Q300 520 306 574Z", "#B4BAC4", flat=True),
     stroke("M400 420 L400 250 M372 424 L270 270 M428 424 L530 270 M352 438 L230 370 M448 438 L570 370", GOLD, 9, .75),
     path("M330 470 L312 420 L346 432 L366 408 L384 474Z", CLAY), path("M400 474 L412 424 L444 440 L470 410 L478 470Z", CLAY), path("M296 480 l-34 -16 l14 -28 l34 22Z", CLAY_D), path("M500 474 l36 -20 l6 30 l-30 12Z", CLAY_D), stroke("M328 452 l14 -8 l14 12 M424 456 l14 -8 l16 8", CREAM, 4),
     wise(400, 210, "soup", 1.3, -6), wise(270, 240, "drum", 1.2, -14), wise(536, 238, "fish", 1.2, 12), wise(330, 110, "sandal", 1.15, -10), wise(480, 116, "knot", 1.2, 10), sparks([(210, 330, 14), (590, 330, 15), (400, 320, 16), (240, 150, 11), (570, 150, 12)]),
     spider(134, 566, 1.25, legs((-66, -158), (70, -150)), "oh", (1, -.1)), spider(690, 566, 1.1, legs((-58, -70), (58, -70)), "oh", (-1, -.6), kid=True), word(400, 552, "CRASH!", 62, rot=-3)])

svg(16, "Catch it!",
    "Shining circles of wisdom float down over the village. The farmer, Grandmother, the girl and the boy reach up and catch them. Each one holds a circle.", DAY,
    [torn("M-20 330 Q160 270 340 316 Q560 260 820 320 V640 H-20Z", "#8DBB78"), house(400, 420, .8), palm(30, 430, .9), palm(770, 420, .9, True), torn("M-20 420 Q240 394 420 414 Q640 434 820 404 V640 H-20Z", EARTH_L),
     stroke("M-10 90 Q160 20 330 90 T660 80 M60 190 Q240 130 420 176 T800 150", "#fff", 7, .6), wise(110, 90, "drum", 1.2, -10), wise(300, 130, "fish", 1.2, 8), wise(480, 70, "drum", 1.1, 14), wise(690, 110, "fish", 1.1, -8), sparks([(200, 60, 12), (390, 60, 10), (590, 150, 13), (750, 200, 11), (40, 180, 11)]),
     villager(FARMER, 128, 566, 1.08, "happy", ((-50, -96), (46, -258)), front=wise(48, -280, "knot", 1.0)),
     villager(GRAN, 322, 582, 1.06, "happy", ((-44, -252), (44, -92)), front=wise(-46, -274, "soup", 1.0)),
     villager(GIRL, 506, 562, .94, "happy", ((-40, -256), (40, -256)), front=wise(0, -272, "drum", 1.1)),
     villager(BOY, 682, 582, 1.0, "happy", ((-46, -256), (54, -96)), front=wise(-48, -278, "sandal", 1.0))])

svg(17, "Everybody has a bit",
    "Under a big moon, Anansi and little Kweku sit side by side on a hill, smiling with their eyes shut, with Anansi hugging Kweku. Lights glow in the village behind them.", NIGHT,
    night_sky((620, 120)) + [torn("M-20 350 Q160 290 340 336 Q560 286 820 340 V640 H-20Z", "#3B4A78"), house(120, 392, .62, True), house(270, 376, .54, True), house(690, 384, .62, True), palm(40, 390, .6), palm(560, 372, .55), torn("M-20 460 Q220 390 420 400 Q640 400 820 470 V640 H-20Z", "#2C4F5C"),
     spider(516, 536, 1.25, legs((-50, -50), (56, -50)), "happy", kid=True),
     spider(340, 540, 1.7, [(-70, -60), (-90, -8), (-66, 0), (-38, 2), (112, -44, 60, -52), (100, -26, 58, -34), (66, 0), (38, 2)], "happy", rot=3),
     wise(446, 262, "soup", .9, -8), sparks([(390, 226, 9), (506, 232, 11), (470, 320, 8)]), border(566, 34)])
