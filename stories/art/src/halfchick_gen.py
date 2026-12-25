#!/usr/bin/env python3
"""Generates the 13 flip-book SVGs for "Half-Chick" (Medio Pollito, Spain).

Usage: python3 halfchick_gen.py <output-dir>

The cast is fixed: Half-Chick = gold, teal wing, red comb, always in profile (one leg, one wing, one eye);
Mama = a black hen; Water = a blue wave; Fire = an orange flame; Wind = a lilac swirl; the cook = tall white hat;
the King = red robe, grey beard, crown.
"""
import sys
from functools import partial

from paper import CHEEK, INK, LIP, burst, cloud, craft, ell, group, path, person, rect, stroke, sun, torn, tufts, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "halfchick")
GOLD, GOLD_D, ORANGE = "#F7BC3B", "#DB8F22", "#EE7F2D"
TEAL, TEAL_D, RED = "#1F8F8E", "#14686B", "#D8392F"
TERRA, TERRA_D, WHITE, SHADE = "#C9623D", "#99432A", "#FBF3E2", "#E6D6BA"
OCHRE, OCHRE_D, OLIVE, OLIVE_D = "#E3B04F", "#C98F38", "#93A052", "#5F7340"
WATER, WATER_D, WIND, WIND_D = "#3E9FD6", "#2272AE", "#E4E1F7", "#A9A3D6"
WOOD, WOOD_D = "#9A6840", "#66422A"
DAY = [(0, "#2E93D8"), (1, "#C9EBF2")]
DUSK = [(0, "#3A2F63"), (.6, "#B0597A"), (1, "#F2A56B")]
MORNING = [(0, "#79BFE6"), (.6, "#FBDDB9"), (1, "#FFD09A")]
GOLDEN = [(0, "#E9804A"), (.55, "#F9BF62"), (1, "#FFE9AE")]
NIGHT = [(0, "#1B2558"), (1, "#5C5C9E")]


# ---------------------------------------------------------------- Half-Chick and his family
def half_chick(x: float, y: float, s: float = 1, mood: str = "bold", wing: str = "down", leg: str = "stand", flip: bool = False, rot: float = 0) -> str:
    """Half-Chick in profile, facing right, about 205 units tall. leg: stand, hop (kicked back) or none (in the pot)."""
    out = path("M-26 -90 Q-84 -110 -92 -176 Q-48 -156 -16 -106Z", TEAL_D) + path("M-26 -82 Q-108 -84 -126 -140 Q-72 -132 -20 -100Z", RED)
    out += path("M-28 -70 Q-92 -48 -124 -88 Q-76 -100 -22 -88Z", TEAL)
    if leg == "stand":
        out += stroke("M4 -48 V-7 M-16 -2 L4 -9 L28 -2 M4 -9 L6 -1", ORANGE, 8)
    elif leg == "hop":
        out += stroke("M4 -48 L-18 -20 M-42 -18 L-18 -20 L-10 0 M-18 -20 L-32 -3", ORANGE, 8)
    out += "".join(ell(a, b, 12, 15, RED) for a, b in ((14, -184), (34, -193), (54, -185)))
    out += path("M-44 -96 Q-42 -42 4 -40 Q54 -42 56 -92 Q56 -124 66 -152 L6 -154 Q8 -112 -44 -96Z", GOLD)
    out += ell(36, -154, 33, 32, GOLD) + ell(62, -126, 8, 13, RED)
    if mood in ("oh", "happy", "sorry"):
        out += path("M64 -168 L101 -162 L66 -150Z", ORANGE) + path("M64 -149 L90 -138 L62 -138Z", GOLD_D)
    else:
        out += path("M64 -168 L101 -152 L64 -142Z", ORANGE) + stroke("M66 -153 L92 -152", GOLD_D, 2.6)
    out += path("M4 -130 Q34 -114 64 -128 L58 -98 L47 -110 L36 -92 L24 -108 L8 -96Z", ORANGE)
    if mood in ("happy", "asleep"):
        out += stroke("M34 -160 q10 -12 20 0" if mood == "happy" else "M34 -162 q10 9 20 0", INK, 4.4)
    else:
        r = 14 if mood == "oh" else 12
        dy = 4 if mood == "sorry" else 0
        out += f'<circle cx="44" cy="-162" r="{r}" fill="#fff"/>' + ell(48, -161 + dy, 6.4, 6.4, INK) + ell(50, -164 + dy, 2, 2, "#fff")
        out += stroke({"bold": "M30 -180 L56 -176", "sorry": "M30 -174 L54 -184"}.get(mood, "M32 -182 q12 -6 22 0"), GOLD_D, 4)
    out += ell(34, -142, 8, 5, CHEEK, .55)
    if wing == "up":
        out += path("M-22 -72 Q-66 -112 -62 -170 Q-42 -160 -34 -146 Q-30 -156 -22 -158 Q-14 -146 -10 -132 Q-4 -140 2 -138 Q26 -104 14 -72 Q-4 -58 -22 -72Z", TEAL)
        out += stroke("M-46 -140 Q-40 -108 -14 -84 M-20 -132 Q-14 -106 0 -86", TEAL_D, 4)
    else:
        out += path("M-20 -98 Q22 -106 32 -82 Q22 -52 -34 -52 L-22 -62 L-42 -68 L-26 -76 L-42 -86Z", TEAL)
        out += stroke("M-14 -86 Q6 -90 18 -80 M-14 -70 Q4 -72 16 -68", TEAL_D, 4)
    return group(x, y, s, out, flip, rot=rot)


def mama(x: float, y: float, s: float = 1, wave: bool = False, flip: bool = False) -> str:
    """The black Spanish hen, in profile, facing right."""
    black, sheen = "#34303F", "#5A5570"
    out = stroke("M-10 -34 V-4 M16 -34 V-4 M-24 -1 H0 M4 -1 H30", ORANGE, 7)
    out += path("M-40 -76 L-98 -124 Q-88 -94 -104 -86 Q-88 -66 -92 -48 L-36 -44Z", sheen) + ell(-2, -66, 62, 44, black)
    out += "".join(ell(a, b, 10, 12, RED) for a, b in ((36, -164), (52, -168)))
    out += path("M14 -76 Q22 -154 48 -154 Q78 -150 72 -104 Q62 -64 20 -58Z", black) + path("M72 -132 L98 -122 L71 -113Z", GOLD) + ell(72, -102, 7, 12, RED)
    out += ell(56, -130, 9, 10, "#fff") + ell(59, -129, 5, 5, INK) + ell(50, -114, 7, 4, CHEEK, .7)
    out += path("M-34 -76 Q-40 -130 -8 -164 Q4 -120 16 -78 Q-10 -58 -34 -76Z" if wave else "M-36 -82 Q4 -92 22 -66 Q6 -40 -44 -48Z", sheen)
    return group(x, y, s, out, flip)


def chick(x: float, y: float, s: float = 1, flip: bool = False) -> str:
    """One of the fluffy brothers and sisters."""
    out = stroke("M-6 -14 V-2 M8 -14 V-2 M-13 0 H-2 M2 0 H15", ORANGE, 4) + ell(-2, -28, 26, 20, "#FCE48F") + ell(14, -52, 18, 17, "#FCE48F")
    out += path("M30 -56 L44 -50 L30 -45Z", ORANGE) + ell(19, -55, 3.6, 3.6, INK) + ell(10, -46, 5, 3, CHEEK, .5) + path("M-18 -34 Q2 -38 8 -26 Q-4 -14 -22 -22Z", "#EFC95C")
    return group(x, y, s, out, flip)


# ---------------------------------------------------------------- Water, Fire and Wind
def face(x: float, y: float, s: float, mood: str, look: float = 0) -> str:
    """A friendly printed face. mood: smile, happy, sad, oh, blow or asleep. look: pupils left (-) or right (+)."""
    out = ell(-31, 13, 9, 6, CHEEK, .6) + ell(31, 13, 9, 6, CHEEK, .6)
    if mood in ("happy", "blow"):
        out += stroke("M-26 -4 q8 -10 16 0 M10 -4 q8 -10 16 0", INK, 4)
    elif mood == "asleep":
        out += stroke("M-26 -6 q8 8 16 0 M10 -6 q8 8 16 0", INK, 4)
    else:
        out += "".join(ell(a, -6, 10, 11, "#fff") + ell(a + look, -5, 5.6, 5.6, INK) + ell(a + look + 2, -7, 1.8, 1.8, "#fff") for a in (-18, 18))
    if mood == "sad":
        out += stroke("M-30 -20 L-12 -26 M30 -20 L12 -26", INK, 3.4) + stroke("M-9 22 q9 -8 18 0", LIP, 4)
    elif mood in ("oh", "blow"):
        out += ell(0, 20, 7, 8, LIP)
    elif mood == "happy":
        out += path("M-13 12 Q0 16 13 12 Q10 29 0 29 Q-10 29 -13 12Z", LIP, flat=True)
    else:
        out += stroke("M-9 14 q9 9 18 0", LIP, 4)
    return f'<g transform="translate({x:g} {y:g}) scale({s:g})">{out}</g>'


def water(x: float, y: float, s: float, mood: str, look: float = 0, flip: bool = False) -> str:
    """Water: a curling wave with a face. (x, y) is the middle of its foot."""
    out = path("M-96 0 Q-88 -64 -44 -104 Q4 -142 58 -118 Q92 -100 82 -66 Q66 -88 50 -72 Q50 -34 96 0 Q0 14 -96 0Z", WATER)
    out += stroke("M-66 -66 Q-36 -110 8 -118 Q52 -120 70 -92", "#fff", 7, .85) + stroke("M-74 -10 q18 -12 34 0 M44 -10 q14 -12 28 0", WATER_D, 5)
    return group(x, y, s, out + face(-6, -56, 1, mood, look), flip)


def fire(x: float, y: float, s: float, mood: str, look: float = 0) -> str:
    """Fire: a two-tone paper flame with a face."""
    out = path("M-50 0 Q-80 -50 -44 -96 Q-38 -70 -26 -68 Q-28 -118 10 -152 Q8 -112 30 -96 Q42 -104 40 -124 Q80 -62 50 0 Q0 12 -50 0Z", ORANGE)
    return group(x, y, s, out + path("M-38 0 Q-56 -36 -26 -66 Q-10 -58 0 -88 Q48 -52 38 0 Q0 8 -38 0Z", "#FFD45C") + face(0, -34, .82, mood, look))


def wind(x: float, y: float, s: float, mood: str, look: float = 0, flip: bool = False, tail: bool = True) -> str:
    """Wind: a lilac paper swirl with a face, blowing to the right; its tail streams out behind."""
    out = stroke("M-70 -14 Q-130 -40 -164 -12 q-14 26 12 28 q18 -4 8 -18 M-74 16 Q-116 14 -138 40 q-2 20 16 14", WIND, 14) if tail else ""
    out += path("M-66 40 Q-112 32 -98 -8 Q-86 -38 -56 -32 Q-42 -78 6 -70 Q46 -74 60 -36 Q100 -34 96 4 Q92 40 56 40Z", WIND)
    out += stroke("M-46 -30 Q-32 -58 2 -56 M54 -22 Q80 -20 80 2", WIND_D, 5)
    return group(x, y, s, out + face(4, -8, 1, mood, look), flip)


def gust(x: float, y: float, s: float = 1, flip: bool = False) -> str:
    return group(x, y, s, stroke("M0 0 Q60 -22 120 -4 T230 -8 q26 -8 22 -26 q-12 -14 -22 0 M10 30 Q80 14 150 32 T250 24 M0 60 Q60 50 110 68 T200 62", "#fff", 9, .92), flip, shadow=False)


# ---------------------------------------------------------------- people
def cook(x: float, y: float, s: float, mood: str, arms: tuple) -> str:
    hat = path("M-28 -26 L-30 -52 Q-58 -66 -40 -86 Q-20 -104 0 -92 Q20 -104 40 -86 Q58 -66 30 -52 L28 -26 Q0 -34 -28 -26Z", "#fff")
    return person(x, y, s, robe="#F4F1EA", robe_d="#D3CCBE", hair="#4A3022", skin="#D9A077", mood=mood, arms=arms, legs="#4C6A8C", apron="#6FA7C7", hat=hat)


def king(x: float, y: float, s: float, arms: tuple) -> str:
    crown = path("M-30 -24 L-36 -64 L-17 -44 L0 -70 L17 -44 L36 -64 L30 -24 Q0 -34 -30 -24Z", "#FFD24A") + ell(0, -40, 5, 5, RED)
    return person(x, y, s, robe="#B3283A", robe_d="#811C2B", hair="#8D8680", beard="#A8A19A", skin="#E2AE86", mood="happy", arms=arms, hat=crown)


def guard(x: float, y: float, s: float) -> str:
    hat = path("M-40 -20 Q0 -36 40 -20 L22 -54 Q0 -62 -22 -54Z", "#2C3A66") + stroke("M14 -50 Q30 -80 44 -66", RED, 8)
    return person(x, y, s, robe="#34518F", robe_d="#243A6B", hair="#3A2A20", skin="#D9A077", legs=WHITE, arms=((-46, -88), (46, -110)), hat=hat, front=stroke("M46 0 V-240", WOOD_D, 7) + path("M46 -276 L58 -240 H34Z", "#C9CED8"))


# ---------------------------------------------------------------- scenery
def roof(x: float, y: float, w: float, h: float) -> str:
    """A terracotta roof sitting on the line y, with ribs of tile."""
    ribs = " ".join(f"M{x + w * i / 8:g} {y - 3:g} L{x + w * (.18 + .64 * i / 8):g} {y - h + 3:g}" for i in range(1, 8))
    return path(f"M{x} {y} L{x + w * .18:g} {y - h} H{x + w * .82:g} L{x + w} {y}Z", TERRA) + stroke(ribs, TERRA_D, 3.4)


def casa(x: float, y: float, s: float = 1, lit: bool = False) -> str:
    """A whitewashed farmhouse with a tiled roof."""
    glass = "#FFD970" if lit else "#3F7FA8"
    out = rect(-100, -110, 200, 110, WHITE) + roof(-122, -104, 244, 64) + path("M-22 0 V-54 Q0 -80 22 -54 V0Z", TEAL_D)
    return group(x, y, s, out + rect(-76, -78, 34, 38, glass) + rect(44, -78, 34, 38, glass) + stroke("M-80 -36 H-38 M40 -36 H82", TERRA_D, 6))


def spire(x: float, y: float, s: float, h: float = 200, wall: str = WHITE, lit: bool = False) -> str:
    """A tower with a bell arch and a pointed tiled top; the point is h + 90 above its foot."""
    glass = "#FFD970" if lit else "#5A4A55"
    out = rect(-36, -h, 72, h, wall) + path(f"M-46 {-h} L0 {-h - 90} L46 {-h}Z", TERRA) + path(f"M0 {-h - 90} L46 {-h} H8Z", TERRA_D, flat=True)
    return group(x, y, s, out + path(f"M-15 {-h + 74} V{-h + 38} Q0 {-h + 14} 15 {-h + 38} V{-h + 74}Z", glass, flat=True) + stroke(f"M-36 {-h + 90} H36", TERRA, 7))


def madrid(x: float, y: float, s: float, lit: bool = False) -> str:
    """The far-off town: roofs, towers and a dome."""
    out = spire(-90, 0, .8, 150, SHADE, lit) + spire(20, 0, 1, 190, WHITE, lit) + ell(108, -96, 44, 44, TERRA) + rect(64, -96, 88, 96, SHADE)
    return group(x, y, s, out + casa(-150, 4, .6, lit) + casa(-20, 8, .7, lit) + casa(150, 6, .62, lit))


def olive(x: float, y: float, s: float = 1, col: str = OLIVE_D) -> str:
    out = stroke("M0 0 Q-12 -34 4 -60 M2 -40 Q22 -56 30 -76", WOOD_D, 15) + ell(-32, -86, 38, 28, col) + ell(34, -92, 40, 30, col) + ell(0, -114, 42, 30, col)
    return group(x, y, s, out + "".join(ell(a, b, 4, 6, "#33402A") for a, b in ((-40, -84), (-16, -112), (22, -96), (46, -84), (6, -124))))


def country(far: str = OCHRE_D, near: str = OCHRE, road: bool = True) -> list:
    out = [torn("M-20 372 Q120 306 300 356 Q520 300 820 366 V640 H-20Z", far), torn("M-20 436 Q220 396 430 428 Q640 452 820 416 V640 H-20Z", near)]
    return out + ([path("M-10 530 Q220 492 420 520 Q620 544 810 512 V580 Q620 610 420 588 Q220 562 -10 598Z", "#F6E2B6")] if road else [])


def hops(x: float, y: float) -> str:
    """Two bouncing arcs left behind by a hopper."""
    return f'<path d="M{x - 170} {y} q35 -70 70 0 q35 -70 70 0" stroke="#fff" stroke-width="6" stroke-dasharray="2 15" stroke-linecap="round" fill="none"/>' + ell(x, y, 42, 7, "#5A3A20", .25)


def stars(pts: list) -> str:
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in pts)


def word(x: float, y: float, text: str, size: int = 50, rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{TERRA_D}" stroke="#FFF6E2" stroke-width="8" paint-order="stroke">{text}</text>')


def kitchen() -> list:
    """The palace kitchen: whitewash, a band of blue tiles, a hearth in the middle and an open window on the right."""
    out = [f'<rect width="800" height="600" fill="{WHITE}"/>', rect(-10, 330, 820, 150, "#D7E8EE", 0)]
    out += ["".join(path(f"M{a} 344 l24 28 l-24 28 l-24 -28Z M{a} 408 l24 28 l-24 28 l-24 -28Z", "#3C7FB4", flat=True) for a in range(20, 820, 60))]
    out += [rect(-10, 478, 820, 140, TERRA, 0), stroke("M0 530 H800 M100 480 L60 600 M260 480 L240 600 M540 480 L560 600 M700 480 L740 600", TERRA_D, 4)]
    out += [path("M210 480 V210 Q400 60 590 210 V480Z", SHADE, True), path("M250 480 V240 Q400 120 550 240 V480Z", "#4A3230")]
    return out + [rect(636, 110, 136, 170, "#5DB4E4"), cloud(704, 170, .55), stroke("M636 110 H772 V280 H636Z", WOOD, 11), stroke("M624 286 H784", WOOD_D, 13)]


def pot(x: float, y: float, s: float, inside: str = "") -> str:
    """A wide copper pot, 160 tall; inside is drawn behind its front wall. The rim is at y - 160 s."""
    out = ell(0, -160, 150, 26, "#7C3F24") + ell(0, -156, 138, 19, WATER) + inside
    out += path("M-150 -160 Q0 -112 150 -160 Q172 -40 96 0 H-96 Q-172 -40 -150 -160Z", "#C77B45") + stroke("M-150 -158 Q0 -110 150 -158", "#E9A467", 11)
    return group(x, y, s, out + stroke("M-122 -104 Q-120 -56 -92 -28", "#F0BC86", 9, .7) + stroke("M-152 -130 q-34 6 -16 40 M152 -130 q34 6 16 40", "#8E4E29", 11))


def logs(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, stroke("M-70 0 L60 -16 M-60 -16 L70 0", WOOD_D, 17) + stroke("M-64 -2 L56 -16", WOOD, 7))


def steam(x: float, y: float) -> str:
    return stroke(f"M{x} {y} q-14 -18 0 -36 q14 -18 0 -36 M{x + 40} {y - 8} q-12 -16 0 -32 q12 -16 0 -32", "#fff", 7, .8)


# ---------------------------------------------------------------- pages
svg(1, "Half-Chick",
    "Half-Chick, a golden young cockerel with one leg, one wing, one eye and a bright red comb, hops along a pale road under a blue sky. Behind him are ochre hills and the towers of a town.", DAY,
    [sun(96, 92, 44), cloud(330, 84, .8), torn("M-20 372 Q120 306 300 356 Q520 300 820 366 V640 H-20Z", OCHRE_D), madrid(676, 380, .56)] + country()[1:]
    + [olive(70, 440, .8), hops(370, 566), half_chick(360, 544, 1.75, "happy", "up", "hop", rot=5), tufts([(60, 590), (640, 480), (740, 594)], OLIVE_D, 4)])

svg(2, "One leg, one wing, one eye",
    "In a farmyard with a white house and a tiled roof, Half-Chick leaps high in the air on his one leg. A black mother hen and five fluffy yellow chicks stand below.", DAY,
    [sun(700, 84, 40), cloud(120, 70, .7)] + country(OLIVE, OCHRE, False) + [olive(744, 440, 1.1), casa(196, 448, 1.3), hops(560, 540), half_chick(550, 420, 1.35, "happy", "up", "hop", rot=-6),
     mama(150, 560, 1.1), *[chick(a, b, 1.05) for a, b in ((280, 526), (340, 580), (412, 532))], chick(690, 580, 1.05, True), chick(742, 530, 1.05, True)])

svg(3, "Off to Madrid",
    "Half-Chick hops away along the road with his beak in the air. Behind him, by the white farmhouse, his black mother hen lifts a wing and calls.", DAY,
    [cloud(560, 80, .9), cloud(260, 60, .6), torn("M-20 330 Q200 250 420 310 Q620 270 820 320 V640 H-20Z", OLIVE), torn("M-20 380 Q260 340 520 384 Q680 400 820 372 V640 H-20Z", OCHRE),
     path("M196 372 Q330 400 300 440 Q250 520 480 620 H820 V560 Q470 500 400 440 Q360 380 226 366Z", "#F6E2B6"), casa(120, 376, .95), olive(300, 344, .7), mama(196, 470, .82, True),
     hops(590, 584), half_chick(590, 562, 1.6, "bold", "down", "hop", rot=4), tufts([(60, 540), (120, 580), (330, 590)], OLIVE_D, 4)])

svg(4, "Water is stuck",
    "Water, a blue wave with a sad face, is stuck in a stream choked with tangled green weeds. Half-Chick hops past on the bank with his beak in the air.", DAY,
    [sun(90, 86, 40), cloud(420, 80, .8)] + country(OLIVE, "#C9B455", False) + [torn("M-20 500 Q160 462 330 484 Q440 500 500 640 H-20Z", WATER_D), water(212, 540, 1.45, "sad", 4),
     stroke("M50 600 Q40 520 84 470 M110 604 Q130 540 96 500 M300 604 Q290 540 336 486 M360 606 Q380 550 350 510 M200 606 Q180 570 214 540 M250 606 Q276 570 262 544", "#3F7A3E", 13),
     stroke("M40 560 Q200 600 390 550 M70 590 Q220 540 380 590", "#6FA04A", 11), *[ell(a, b, 17, 9, "#6FA04A") for a, b in ((84, 470), (96, 500), (336, 486), (350, 510), (150, 580), (290, 580))],
     hops(640, 566), half_chick(630, 544, 1.4, "bold", "down", "hop", rot=5)])

svg(5, "Fire is nearly out",
    "In a dusky wood, Fire, a very small orange flame with a sad face, sits on two sticks in a ring of stones. Half-Chick hops by and does not stop.", DUSK,
    [stars([(80, 60), (220, 110), (400, 50), (560, 120), (700, 60)]), torn("M-20 380 Q200 330 420 372 Q640 340 820 380 V640 H-20Z", "#5B4668"),
     *[stroke(f"M{a} 470 V-20", c, w) for a, c, w in ((60, "#3B2B45", 44), (300, "#4A3654", 30), (470, "#4A3654", 26), (792, "#3B2B45", 50))], torn("M-20 460 Q220 430 430 456 Q640 470 820 446 V640 H-20Z", "#6E5A55"),
     ell(250, 540, 150, 40, "#F2A04A", .3), logs(250, 556, 1.1), fire(250, 548, .58, "sad", 4), *[ell(a, b, 24, 16, "#A79AA0") for a, b in ((140, 560), (188, 580), (250, 588), (312, 580), (360, 560))],
     hops(610, 566), half_chick(600, 544, 1.45, "bold", "down", "hop", rot=5)])

svg(6, "Wind is caught",
    "On a pink and gold morning, Wind, a lilac swirl with a sad face, is caught in the branches of a big chestnut tree. Half-Chick hops past below, towards the far towers of Madrid.", MORNING,
    [torn("M-20 372 Q120 306 300 356 Q520 300 820 366 V640 H-20Z", OCHRE_D), madrid(708, 366, .42)] + country(near=OLIVE)[1:] + [path("M190 250 Q200 420 150 506 Q190 494 222 510 Q250 494 292 504 Q240 420 250 250Z", WOOD_D), stroke("M218 340 Q120 280 70 190 M224 330 Q330 280 390 180 M220 270 Q210 170 230 80", WOOD_D, 26),
     *[ell(a, b, r, r * .8, c) for a, b, r, c in ((50, 170, 74, "#5E8A45"), (400, 160, 72, "#5E8A45"), (120, 70, 80, "#6F9A4C"), (330, 60, 84, "#6F9A4C"), (226, 40, 74, "#5E8A45"))],
     wind(228, 190, 1.05, "sad", 4), stroke("M112 262 Q170 214 146 150 M326 262 Q296 220 324 146 M150 246 Q220 262 300 244", WOOD_D, 11), *[ell(a, b, 14, 14, "#A9B84A") + burst(a, b, 13, "#7E8C32", 3) for a, b in ((60, 200), (400, 206), (120, 104), (356, 96))],
     hops(500, 576), half_chick(490, 554, 1.2, "bold", "down", "hop", rot=5)])

svg(7, "The palace",
    "Half-Chick stands in front of a grand white palace with red tiled roofs. Two guards in blue stand at the gate, and a cook in a tall white hat looks out of a side window.", DAY,
    [cloud(90, 80, .7), spire(330, 300, 1.0, 180), spire(610, 300, 1.0, 180), rect(180, 210, 600, 270, WHITE, 3, True), roof(160, 214, 640, 70), *[rect(a, 236, 44, 60, "#3F7FA8") for a in (220, 310, 586, 690)],
     path("M400 480 V330 Q470 250 540 330 V480Z", WOOD_D), stroke("M470 296 V480 M400 396 H540", GOLD_D, 6), rect(650, 336, 120, 104, "#4A3230"),
     f'<svg x="650" y="336" width="120" height="104" viewBox="650 336 120 104">{cook(710, 546, .75, "oh", ((-46, -88), (46, -88)))}</svg>', stroke("M650 336 H770 V440 H650Z", TERRA, 9),
     torn("M-20 484 Q300 470 820 482 V640 H-20Z", "#EBCB90"), guard(372, 530, .92), guard(574, 530, .92), half_chick(160, 576, 1.15, "happy", "up")])

svg(8, "Into the pot",
    "In the palace kitchen, the smiling cook in the tall white hat holds Half-Chick over a big copper pot on the hearth. Half-Chick looks surprised.", DAY,
    kitchen() + [logs(420, 566, 1.2), fire(420, 564, .55, "smile"), pot(420, 520, 1.0), half_chick(400, 354, 1.0, "oh", "up"), cook(196, 584, 1.6, "happy", ((-46, -88), (106, -192))), word(692, 356, "Plop!", 58, -6)])

svg(9, "Help!",
    "Half-Chick sits in the big copper pot with a worried look and his beak open. Water, a blue wave with a kind face, is in the pot beside him, and Fire, a small smiling flame, is underneath.", DAY,
    [f'<rect width="800" height="600" fill="#5A3B36"/>', path("M-20 600 V170 Q400 -120 820 170 V-20 H-20Z", SHADE, True), ell(400, 520, 330, 130, ORANGE, .25), logs(400, 594, 1.9), fire(400, 592, .95, "smile"),
     pot(400, 480, 1.55, inside=half_chick(-66, -92, .98, "sorry", leg="none") + water(66, -128, .76, "smile", -4)), steam(56, 170), steam(690, 170)])

svg(10, "Sploosh!",
    "Water leaps out of the copper pot in a big happy splash with Half-Chick riding on top. Underneath, Fire has curled down very small, and the cook throws up his hands.", DAY,
    kitchen() + [logs(400, 584, 1.2), fire(400, 580, .36, "happy"), pot(400, 520, .95, inside=water(8, -122, 1.42, "happy")), half_chick(400, 236, .98, "happy", "up", rot=-6),
     *[ell(a, b, 9, 12, WATER) for a, b in ((250, 250), (226, 310), (270, 190), (560, 220), (590, 300), (548, 160), (240, 400))], cook(116, 588, 1.35, "oh", ((-60, -196), (60, -196))), word(668, 362, "SPLOOSH!", 44, -6)])

svg(11, "Up, up, up",
    "In a golden evening sky, Half-Chick rides on the back of Wind, the smiling lilac swirl, high above the tiled roofs and towers of Madrid.", GOLDEN,
    [sun(664, 130, 54), cloud(110, 90, .7, "#FFF1D8"), torn("M-20 450 Q200 410 420 440 Q640 410 820 450 V640 H-20Z", "#D98A4A"), spire(90, 620, 1.0, 180), spire(710, 620, 1.1, 210), casa(230, 610, 1.0, True), casa(420, 640, 1.1, True), casa(590, 616, .9, True),
     gust(20, 200, .6), wind(400, 350, 1.35, "happy"), half_chick(404, 268, 1.1, "happy", "up", rot=-6)])

svg(12, "The weathercock",
    "On top of the highest tower, Half-Chick stands on one leg on a weathervane, his beak pointing towards Wind, who is blowing from the left. On a balcony the King, in a red robe and a gold crown, waves up at him.", DAY,
    [sun(706, 84, 40), torn("M-20 500 Q200 466 420 494 Q640 470 820 500 V640 H-20Z", OCHRE), casa(80, 610, 1.0), spire(400, 760, 1.7, 160), stroke("M400 344 V262", INK, 9), stroke("M336 306 H464 M336 306 l12 -9 M336 306 l12 9 M464 306 l-12 -9 M464 306 l-12 9", INK, 7), ell(400, 262, 9, 9, GOLD_D),
     half_chick(400, 258, 1.05, "happy", flip=True), wind(120, 200, .95, "blow", tail=False), gust(216, 196, .34), rect(590, 330, 230, 290, WHITE, 3, True), roof(570, 336, 270, 54), path("M632 520 V410 Q700 350 768 410 V520Z", "#5A4A55"),
     king(700, 590, .92, ((-62, -214), (46, -88))), rect(596, 508, 220, 16, TERRA), stroke(" ".join(f"M{a} 526 V590" for a in range(610, 812, 24)), WOOD_D, 8), rect(596, 586, 220, 18, TERRA)])

svg(13, "Goodnight, Half-Chick",
    "At night, Half-Chick sleeps on one leg on top of the tower under a big moon, with Wind asleep beside him. In the square below, Water sleeps in a stone fountain and Fire glows softly in a lamp.", NIGHT,
    [stars([(60, 80), (150, 40), (250, 130), (330, 60), (640, 50), (740, 110), (60, 240), (700, 260)]), ell(476, 150, 104, 104, "#FFF3C4", .25), ell(476, 150, 84, 84, "#FFF3C4"), torn("M-20 420 Q200 384 420 414 Q640 390 820 420 V640 H-20Z", "#474A86"),
     casa(90, 480, 1.0, True), casa(700, 480, 1.05, True), spire(476, 520, 1.05, 170, "#DCD6E6", True), torn("M-20 480 Q300 462 820 478 V640 H-20Z", "#6F6796"), half_chick(476, 246, .72, "asleep"), wind(250, 226, .74, "asleep"),
     path("M226 530 H274 L282 574 H218Z", "#9C94B4"), rect(180, 570, 140, 20, "#B9B2CC", 6), water(250, 508, .84, "asleep"), path("M130 498 Q250 524 370 498 Q350 552 250 554 Q150 552 130 498Z", "#B9B2CC", True), stroke("M126 498 Q250 526 374 498", "#DAD5E6", 13),
     stroke("M640 588 V440 M610 588 H670", INK, 11), ell(640, 384, 82, 82, "#FFD45C", .25), path("M598 334 L640 306 L682 334 L672 436 H608Z", "#FFF0B8"), fire(640, 430, .56, "asleep"), stroke("M598 334 L608 436 H672 L682 334Z M598 334 L640 306 L682 334", INK, 6)])
