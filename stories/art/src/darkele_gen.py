#!/usr/bin/env python3
"""Generates the 13 flip-book SVGs for "The Elephant in the Dark" (Rumi).

Usage: python3 darkele_gen.py <output-dir>

The cast is fixed (see CAST): gardener = turquoise robe, white turban (trunk, "pipe"); baker = saffron
robe, red headscarf (ear, "fan"); builder = pomegranate robe, yellow turban (leg, "pillar"); grandmother =
violet robe, turquoise headscarf (back, "throne"); donkey driver = green tunic, brown cap (tail, "rope");
a girl in orange with braids (the candle); two travellers, in blue and in rose.
Hands are given as page coordinates, so they can be put exactly on the thing they touch.
"""
import sys
from functools import partial

from paper import CHEEK, INK, craft, ell, group, path, person, rect, stroke, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "darkele")
ELE, ELE_D, ELE_L, EAR = "#A19CBF", "#7D779F", "#C9C5DC", "#DDA9B4"
TURQ, TURQ_D, SAFF, SAFF_D, POM, POM_D = "#2FA7A0", "#1F7F7C", "#EFAE33", "#C98820", "#B8324A", "#8C2238"
MUD, MUD_D, NMUD, NMUD_D = "#C99A6B", "#9C6F47", "#8A6A78", "#5E4660"
CREAM, WOOD, WOOD_D, HAY, HAY_D = "#FFF3D8", "#8A5A3A", "#5C3826", "#E3B54E", "#A97A26"
NIGHT = [(0, "#1B2259"), (1, "#5B5A9E")]
BLACK = [(0, "#191F4B"), (1, "#232A5C")]
GLOW = [(0, "#F6B84C"), (1, "#FCE3A4")]
DARK = "#0C1030"


# ---------------------------------------------------------------- light and dark
def dark(cx: float, cy: float, rx: float, ry: float, op: float = .93) -> str:
    """Night laid over the page, with one soft pool of moonlight left open in it."""
    stops = "".join(f'<stop offset="{o}" stop-color="{DARK}" stop-opacity="{a:g}"/>' for o, a in ((0, 0), (.5, .1), (.78, op * .66), (1, op)))
    return (f'<defs><radialGradient id="dk" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="1" gradientTransform="translate({cx} {cy}) scale({rx} {ry})">{stops}</radialGradient></defs>'
            '<rect width="800" height="600" fill="url(#dk)"/>')


def glow(x: float, y: float, r: float, op: float = .75) -> str:
    """Warm light around a flame."""
    stops = "".join(f'<stop offset="{o}" stop-color="#FFD36B" stop-opacity="{a}"/>' for o, a in ((0, 1), (.3, .55), (.65, .18), (1, 0)))
    return f'<defs><radialGradient id="gl">{stops}</radialGradient></defs><circle cx="{x}" cy="{y}" r="{r}" fill="url(#gl)" opacity="{op}"/>'


def candle(x: float, y: float, s: float = 1) -> str:
    """A lit candle; (x, y) is where the hand holds it."""
    out = glow(0, -52, 58) + f'<rect x="-6" y="-34" width="12" height="40" rx="3" fill="{CREAM}"/>' + stroke("M0 -34 V-40", INK, 2.4)
    out += path("M0 -70 Q13 -50 0 -38 Q-13 -50 0 -70Z", "#F58A2C", flat=True) + path("M0 -58 Q6 -48 0 -41 Q-6 -48 0 -58Z", "#FFF0A8", flat=True)
    return group(x, y, s, out, shadow=False)


def stars(pts: list) -> str:
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in pts)


def moon(x: float, y: float, r: float) -> str:
    return ell(x, y, r + 16, r + 16, "#FFF3C4", .16) + ell(x, y, r, r, "#FFF3C4")


# ---------------------------------------------------------------- people
def turban(col: str, fold: str) -> str:
    return path("M-37 -12 Q-46 -46 -8 -56 Q38 -58 38 -14 Q0 -30 -37 -12Z", col) + stroke("M-34 -18 Q-4 -50 32 -44 M-26 -40 Q8 -46 36 -22", fold, 3.4)


CAST = {
    "gardener": dict(robe=TURQ, robe_d=TURQ_D, hair="#E9E4DC", skin="#D9A071", beard="#E9E4DC", hat=turban("#FFFAEE", "#CFC6B6")),
    "baker": dict(robe=SAFF, robe_d=SAFF_D, hair=POM, style="scarf", skin="#E8B388", apron=CREAM),
    "builder": dict(robe=POM, robe_d=POM_D, hair="#33241F", skin="#B97B50", beard="#33241F", hat=turban("#F4C95A", SAFF_D)),
    "gran": dict(robe="#7F5AA6", robe_d="#5F3F85", hair="#49BDB4", style="scarf", skin="#D9A071"),
    "driver": dict(robe="#7FA650", robe_d="#5B7F37", hair="#8A4B2F", style="cap", skin="#C98B5E", legs="#EBDDBF"),
    "girl": dict(robe="#F07F3C", robe_d="#C75E22", hair="#2E211E", style="braids", skin="#D9A071", legs="#F6E6C2"),
    "blue": dict(robe="#4C74C4", robe_d="#34559C", hair="#2E211E", skin="#A66A42", hat=turban("#F2893F", "#BE5F20")),
    "rose": dict(robe="#D8648C", robe_d="#AE4268", hair="#F6D27A", style="scarf", skin="#A66A42"),
}


def who(name: str, x: float, y: float, s: float, mood: str = "smile", left: tuple = (), right: tuple = (), lit: str = "") -> str:
    """One of the cast. left, right: where each hand is on the page (default: at the side).
    lit: "L" or "R", the hand that holds a candle."""
    arms = [((p[0] - x) / s, (p[1] - y) / s) if p else (sgn * 46, -84) for p, sgn in ((left, -1), (right, 1))]
    front = candle(*arms[0 if lit == "L" else 1]) if lit else ""
    return person(x, y, s, mood=mood, arms=tuple(arms), front=front, **CAST[name])


# ---------------------------------------------------------------- the elephant
TRUNKS = {
    "down": ("M196 -296 Q264 -256 256 -150 Q252 -90 262 -60 Q270 -44 290 -54 Q304 -58 308 -40 Q300 -12 266 -14 Q226 -20 216 -70 Q208 -130 194 -168 Q180 -190 156 -196Z",
             "M222 -200 Q240 -206 255 -200 M217 -164 Q236 -170 254 -164 M214 -128 Q234 -134 252 -128 M216 -92 Q234 -98 252 -92 M224 -58 Q240 -66 258 -64"),
    "reach": ("M196 -296 Q262 -262 264 -206 Q268 -166 320 -164 Q350 -164 374 -184 L392 -160 Q358 -122 304 -124 Q232 -128 208 -172 Q188 -192 156 -196Z",
              "M226 -204 Q244 -214 262 -206 M236 -164 Q250 -180 268 -184 M270 -134 Q276 -150 290 -162 M312 -128 Q312 -146 322 -160"),
}


def elephant(x: float, y: float, s: float, trunk: str = "down", eye: str = "open", flip: bool = False, cloth: bool = False) -> str:
    """The elephant from the side, facing right, about 500 long and 310 tall."""
    out = stroke("M-166 -216 Q-206 -190 -196 -112", ELE_D, 13) + path("M-204 -116 Q-214 -82 -194 -66 Q-178 -84 -188 -116Z", "#4B4569")
    out += stroke("M-52 -120 V-32 M122 -120 V-32", ELE_D, 58)
    out += path("M-172 -120 Q-196 -294 -30 -306 Q120 -312 166 -210 Q170 -116 110 -98 Q-20 -72 -140 -96 Q-168 -102 -172 -120Z", ELE)
    out += stroke("M-108 -120 V-32 M76 -120 V-32", ELE, 64)
    out += path("M-139 -150 H-77 V-100 H-139Z M45 -150 H107 V-100 H45Z", ELE, flat=True)
    out += "".join(ell(a + d, -7, 8, 7, ELE_L) for a in (-108, 76) for d in (-20, 0, 20))
    out += stroke("M-126 -64 q18 7 36 0 M58 -64 q18 7 36 0", ELE_D, 3)
    if cloth:
        out += path("M-128 -286 Q-20 -324 60 -296 L70 -176 Q-20 -150 -134 -172Z", POM) + stroke("M-131 -186 Q-20 -164 68 -190", SAFF, 9)
        out += "".join(path(f"M{a} {b - 15} l13 15 l-13 15 l-13 -15Z", TURQ, flat=True) for a, b in ((-94, -238), (-34, -246), (26, -242), (-64, -208), (-4, -212)))
    out += ell(174, -176, 26, 19, ELE_D) + path("M186 -188 Q206 -168 234 -170 Q214 -150 186 -164Z", CREAM)
    d, folds = TRUNKS[trunk]
    out += path(d, ELE) + ell(146, -240, 80, 74, ELE) + path("M150 -180 L196 -292 Q236 -262 246 -210 L214 -172Z", ELE, flat=True) + stroke(folds, ELE_D, 3.4)
    out += path("M112 -302 Q34 -344 8 -266 Q-4 -186 54 -146 Q98 -132 114 -188 Q134 -248 112 -302Z", ELE_D) + path("M100 -284 Q46 -312 28 -258 Q18 -198 60 -168 Q88 -160 98 -200 Q114 -246 100 -284Z", EAR)
    if eye == "open":
        out += ell(180, -246, 12, 13, "#fff") + ell(182, -245, 8, 9, INK) + ell(185, -249, 2.8, 2.8, "#fff") + stroke("M166 -262 Q180 -274 194 -264", INK, 3.6)
    else:
        out += stroke("M166 -246 q14 11 28 0 M169 -241 l-5 6 M180 -238 v8 M191 -241 l5 6", INK, 3.6)
    return group(x, y, s, out + ell(164, -212, 14, 9, CHEEK, .4) + stroke("M160 -188 Q170 -176 186 -182", INK, 3.4), flip)


def elephant_face(x: float, y: float, s: float) -> str:
    """The elephant's head from the front, centred between the eyes, about 260 wide."""
    out = "".join(path(f"M{a * 40} -58 Q{a * 140} -104 {a * 136} -4 Q{a * 126} 74 {a * 40} 42Z", ELE_D) + path(f"M{a * 54} -44 Q{a * 118} -76 {a * 116} -6 Q{a * 108} 48 {a * 54} 28Z", EAR) for a in (-1, 1))
    out += path("M-66 -6 Q-66 -80 -20 -82 Q0 -72 20 -82 Q66 -80 66 -6 Q62 44 36 52 H-36 Q-62 44 -66 -6Z", ELE)
    out += path("M-40 36 q-2 30 -20 40 q24 6 34 -26Z M40 36 q2 30 20 40 q-24 6 -34 -26Z", CREAM)
    out += path("M-27 6 Q-20 60 -20 104 Q-18 142 18 138 Q42 134 40 114 Q26 116 21 104 Q20 60 27 6 Q0 -14 -27 6Z", ELE) + stroke("M-20 40 q20 8 40 0 M-19 62 q19 8 38 0 M-19 84 q19 8 38 0", ELE_D, 3)
    out += "".join(ell(a, -14, 12, 13, "#fff") + ell(a, -13, 8, 9, INK) + ell(a + 3, -17, 2.8, 2.8, "#fff") + ell(a * 1.25, 14, 11, 7, CHEEK, .4) for a in (-36, 36))
    return group(x, y, s, out + stroke("M-54 -28 Q-42 -42 -26 -38 M26 -38 Q42 -42 54 -28", INK, 3.4))


# ---------------------------------------------------------------- what they think it is
def pipe() -> str:
    out = stroke("M-62 -24 H4 Q24 -24 24 -4 V8", "#B5603F", 30) + stroke("M-34 -40 V-8 M-4 -40 V-8", "#8E4429", 5) + stroke("M8 12 H40", "#8E4429", 9)
    return out + stroke("M16 22 V50 M25 22 V58 M34 22 V48", "#3E9FD0", 6)


def fan() -> str:
    out = stroke("M0 8 V62", WOOD, 9) + path("M0 22 Q-62 14 -56 -30 Q-40 -66 0 -66 Q40 -66 56 -30 Q62 14 0 22Z", SAFF)
    return out + stroke("M0 18 L-44 -26 M0 18 L-24 -52 M0 18 V-60 M0 18 L24 -52 M0 18 L44 -26", POM, 4)


def pillar() -> str:
    out = rect(-22, -46, 44, 92, "#EBD6B0") + stroke("M-9 -38 V40 M9 -38 V40", "#C2A06C", 4)
    return out + rect(-38, -62, 76, 18, TURQ) + rect(-38, 44, 76, 18, TURQ)


def throne() -> str:
    out = path("M-34 20 V-44 Q-30 -60 -16 -52 Q0 -80 16 -52 Q30 -60 34 -44 V20Z", SAFF) + path("M-22 14 V-34 Q0 -56 22 -34 V14Z", POM, flat=True)
    return out + rect(-46, 10, 92, 20, POM) + stroke("M-42 -14 V56 M42 -14 V56", SAFF_D, 10) + ell(0, -60, 5, 5, TURQ)


def rope() -> str:
    out = "".join(f'<ellipse cx="0" cy="{b}" rx="44" ry="17" fill="none" stroke="{c}" stroke-width="{w}"/>' for b in (26, 10, -6) for c, w in (("#8A6230", 15), ("#D9AE6A", 10)))
    return out + stroke("M40 -8 Q46 -46 8 -52 Q-14 -54 -20 -38", "#8A6230", 15) + stroke("M40 -8 Q46 -46 8 -52 Q-14 -54 -20 -38", "#D9AE6A", 10)


def bubble(x: float, y: float, s: float, thing: str, dots: list) -> str:
    """A paper thought-bubble with one thing in it; dots lead back to the thinker."""
    cloud = path("M-70 58 Q-116 56 -106 16 Q-128 -22 -88 -42 Q-76 -86 -32 -76 Q0 -104 36 -78 Q82 -86 90 -42 Q126 -22 106 16 Q114 58 70 58 Q36 84 0 68 Q-36 84 -70 58Z", CREAM)
    return "".join(ell(a, b, r, r, CREAM) for a, b, r in dots) + group(x, y, s, cloud + f'<g transform="translate(0 -6) scale(.96)">{thing}</g>')


# ---------------------------------------------------------------- places
def arch(x: float, y: float, w: float, h: float, col: str) -> str:
    """A pointed archway standing on (x, y)."""
    return path(f"M{x - w} {y} V{y - h * .6:g} Q{x - w} {y - h * .86:g} {x} {y - h} Q{x + w} {y - h * .86:g} {x + w} {y - h * .6:g} V{y}Z", col)


def house(x: float, y: float, w: float, h: float, dome: str = "") -> str:
    """A mud-brick house with a tile band; dome: its colour, or "" for a flat roof."""
    out = (path(f"M{-w * .36:g} {-h + 4} Q{-w * .46:g} {-h - w * .42:g} 0 {-h - w * .56:g} Q{w * .46:g} {-h - w * .42:g} {w * .36:g} {-h + 4}Z", dome) + stroke(f"M0 {-h - w * .56:g} v-16", SAFF, 5)) if dome else ""
    out += rect(-w / 2, -h, w, h, NMUD) + stroke(f"M{-w / 2 + 6} {-h + 16} H{w / 2 - 6}", TURQ, 8)
    return group(x, y, 1, out + arch(-w * .2, -h * .34, w * .11, h * .3, "#FFD36B") + arch(w * .2, 0, w * .13, h * .5, NMUD_D))


def barn(x: float, y: float, s: float, inside: str = "") -> str:
    """The great barn from outside. inside: what shows in the doorway; if "", the doors are shut."""
    out = rect(-190, -290, 380, 290, MUD) + stroke("M-150 -238 h34 M-168 -200 h30 M128 -226 h34 M140 -178 h28 M-170 -90 h26 M146 -80 h26", MUD_D, 4)
    out += path("M-204 -284 H204 V-312 H176 V-330 H140 V-312 H88 V-330 H52 V-312 H-52 V-330 H-88 V-312 H-140 V-330 H-176 V-312 H-204Z", MUD_D)
    out += arch(0, 0, 134, 268, TURQ) + "".join(path(f"M{a} {b - 9} l9 9 l-9 9 l-9 -9Z", SAFF, flat=True) for a, b in ((-124, -20), (-124, -60), (-124, -100), (-124, -140), (124, -20), (124, -60), (124, -100), (124, -140), (-88, -214), (88, -214), (-46, -238), (46, -238)))
    out += arch(0, 0, 112, 236, "#151A42" if inside else WOOD)
    if not inside:
        out += stroke("M0 -230 V0", WOOD_D, 6) + stroke("M-74 -196 V-4 M-38 -214 V-4 M38 -214 V-4 M74 -196 V-4", WOOD_D, 3) + stroke("M-14 -96 v18 M14 -96 v18", SAFF, 7)
    return group(x, y, s, out + inside)


def inside_barn(win: tuple) -> list:
    """Inside: brick marks, one arched window with the moon in it, straw on the floor. win: its foot."""
    x, y = win
    marks = " ".join(f"M{40 + (i * 173) % 740} {50 + (i * 97) % 390} h36" for i in range(16))
    out = [f'<rect width="800" height="600" fill="#3C4384"/>', stroke(marks, "#565EA6", 4), arch(x, y, 52, 128, WOOD_D), arch(x, y - 6, 42, 112, "#2C3B80"), ell(x + 6, y - 52, 20, 20, "#FFF3C4")]
    return out + [torn("M-20 486 Q200 468 420 482 Q640 496 820 476 V640 H-20Z", "#3A3563"), straw([(60, 560), (210, 584), (420, 570), (620, 586), (740, 556)])]


def straw(pts: list) -> str:
    return stroke(" ".join(f"M{a} {b} l34 -7 M{a + 8} {b - 9} l28 10 M{a + 20} {b + 5} l30 -3" for a, b in pts), HAY, 4)


def sand(y: float, near: str = "#6E5B86", far: str = "#4C4A80") -> list:
    return [torn(f"M-20 {y - 50} Q180 {y - 110} 380 {y - 56} Q600 {y - 100} 820 {y - 44} V640 H-20Z", far), torn(f"M-20 {y} Q240 {y - 26} 460 {y} Q660 {y + 18} 820 {y - 10} V640 H-20Z", near)]


def ladder(x0: float, y0: float, x1: float, y1: float) -> str:
    rungs = " ".join(f"M{x0 + (x1 - x0) * t:g} {y0 + (y1 - y0) * t:g} h64" for t in (.1, .25, .4, .55, .7, .85))
    return stroke(rungs, "#B98452", 8) + stroke(f"M{x0} {y0} L{x1} {y1} M{x0 + 64} {y0} L{x1 + 64} {y1}", WOOD, 11)


def melon(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M-34 -8 H34 Q30 28 0 30 Q-30 28 -34 -8Z", "#4F9A55") + path("M-28 -8 H28 Q24 20 0 22 Q-24 20 -28 -8Z", "#F0605A", flat=True) + "".join(ell(a, b, 2.4, 3.4, INK) for a, b in ((-12, 0), (0, 8), (12, 0))))


# ---------------------------------------------------------------- pages
SKY = stars([(60, 60), (150, 130), (250, 50), (380, 90), (470, 40), (590, 110), (680, 50), (760, 140), (320, 160)])
NAMES = ("gardener", "baker", "builder", "gran", "driver")

svg(1, "The Elephant in the Dark",
    "At night, a girl in orange holds up a candle outside a big mud-brick barn with a turquoise arch. In the dark doorway behind her, a friendly elephant looks out.", NIGHT,
    [SKY, moon(90, 130, 42)] + sand(470) + [house(80, 470, 130, 130, TURQ), house(736, 466, 120, 150, POM), barn(420, 560, 1.55, inside=elephant_face(8, -112, .72)),
     who("girl", 190, 584, 1.15, "happy", right=(252, 446), lit="R")])

svg(2, "Something enormous",
    "Under the moon, a traveller in blue with a lantern and a traveller in rose walk towards a town of domes. Between them walks something enormous, hidden under a big patterned cloth, with only its round feet showing.", NIGHT,
    [SKY, moon(110, 100, 46), torn("M-20 380 Q180 310 380 366 Q600 320 820 370 V640 H-20Z", "#4C4A80"), house(560, 396, 90, 90, TURQ), house(650, 400, 110, 120), house(746, 400, 100, 100, POM),
     torn("M-20 460 Q240 430 460 456 Q660 474 820 446 V640 H-20Z", "#6E5B86"),
     group(356, 556, 1.0, stroke("M-110 -70 V-30 M-40 -70 V-30 M50 -70 V-30 M118 -70 V-30", ELE_D, 54) + "".join(ell(a + d, -8, 7, 6, ELE_L) for a in (-110, -40, 50, 118) for d in (-16, 0, 16))
           + path("M-172 -52 Q-206 -300 -40 -316 Q40 -322 84 -290 Q180 -320 204 -220 Q214 -120 196 -50 Q150 -70 110 -50 Q60 -72 14 -50 Q-40 -72 -84 -50 Q-130 -70 -172 -52Z", POM)
           + stroke("M-172 -84 Q0 -112 198 -84", SAFF, 10) + stroke("M84 -288 Q70 -220 82 -110", POM_D, 5)
           + "".join(path(f"M{a} {b - 20} l17 20 l-17 20 l-17 -20Z", c, flat=True) for a, b, c in ((-120, -220, TURQ), (-50, -250, SAFF), (20, -220, TURQ), (-120, -140, SAFF), (-50, -170, TURQ), (20, -140, SAFF), (140, -230, SAFF), (140, -150, TURQ)))),
     who("rose", 92, 576, .95, "smile"), glow(700, 420, 100), who("blue", 638, 580, 1.0, "happy", right=(700, 440)), group(700, 446, 1, stroke("M0 -4 V10", INK, 3) + rect(-13, 10, 26, 34, SAFF) + rect(-7, 16, 14, 22, "#FFF0A8"), shadow=False)])

svg(3, "Wait until morning?",
    "The barn doors are shut and the traveller in blue stands in front of them. Five townspeople and a girl in orange crowd up close, wide-eyed.", NIGHT,
    [SKY, moon(330, 90, 34)] + sand(450) + [house(70, 446, 120, 130, POM), house(210, 440, 120, 100), house(330, 444, 90, 120, TURQ), barn(590, 520, 1.12), who("blue", 630, 556, .88, "asleep", right=(670, 460)),
     *[who(n, x, y, .8, m) for n, x, y, m in (("driver", 60, 540, "oh"), ("gran", 146, 566, "talk"), ("builder", 238, 540, "oh"), ("baker", 326, 566, "oh"), ("gardener", 418, 542, "talk"))], who("girl", 510, 584, .6, "oh")])

svg(4, "A water pipe!",
    "In the dark, the gardener in turquoise touches something long and bendy that hangs down in the moonlight. In his thought-bubble, water runs out of a clay pipe.", BLACK,
    inside_barn((470, 210)) + [elephant(880, 640, 1.9, flip=True), who("gardener", 226, 584, 1.35, "oh", right=(402, 400)), dark(320, 400, 330, 290), bubble(190, 118, 1.05, pipe(), [(214, 216, 8), (208, 236, 5)])])

svg(5, "A fan!",
    "In the dark, the baker in a red headscarf reaches up and touches something wide, thin and floppy. In her thought-bubble there is a big yellow fan.", BLACK,
    inside_barn((60, 250)) + [elephant(400, 690, 1.9, flip=True), who("baker", 500, 590, 1.35, "happy", left=(388, 316)), dark(385, 330, 290, 300), bubble(652, 128, 1.05, fan(), [(566, 226, 9), (546, 250, 6)])])

svg(6, "A pillar!",
    "In the dark, the builder in dark red puts both hands on something thick, round and tall that stands on the floor. In his thought-bubble there is a stone pillar.", BLACK,
    inside_barn((110, 220)) + [elephant(290, 592, 2.6), who("builder", 306, 590, 1.35, "oh", left=(432, 450), right=(436, 384)), dark(385, 430, 270, 300), bubble(640, 140, 1.1, pillar(), [(500, 232, 10), (440, 262, 7), (396, 284, 5)])])

svg(7, "A throne!",
    "High on a ladder in the dark, the grandmother in violet lays her hand on something broad and smooth, like a hill. In her thought-bubble there is a golden throne.", BLACK,
    inside_barn((400, 200)) + [elephant(440, 900, 1.9), ladder(120, 620, 176, 300), who("gran", 204, 536, 1.2, "happy", right=(340, 350)), dark(270, 350, 290, 270), bubble(610, 140, 1.15, throne(), [(446, 216, 10), (390, 240, 7), (340, 258, 5)])])

svg(8, "A rope!",
    "In the dark, the donkey driver in green holds something long and thin with a tuft at the end. In his thought-bubble there is a coil of rope.", BLACK,
    inside_barn((730, 230)) + [elephant(110, 650, 1.9, flip=True), who("driver", 610, 586, 1.4, "happy", left=(486, 410)), dark(540, 400, 320, 290), bubble(400, 118, 1.05, rope(), [(512, 206, 9), (546, 236, 6)])])

svg(9, "Pipe! Fan! Pillar!",
    "Outside in the moonlight five townspeople argue, all talking at once. Above them float five bubbles: a pipe, a fan, a pillar, a throne and a rope.", NIGHT,
    [stars([(30, 40), (160, 28), (400, 24), (560, 30), (770, 40)])] + sand(400) + [house(400, 412, 170, 120), house(60, 410, 120, 100), house(740, 406, 130, 110),
     *[who(n, x, y, 1.0, m, left=(x - 58, y - ly), right=(x + 58, y - ry)) for n, x, y, m, ly, ry in (("baker", 242, 520, "talk", 160, 96), ("gran", 558, 520, "talk", 96, 160), ("gardener", 90, 584, "grump", 96, 160), ("builder", 400, 588, "grump", 160, 160), ("driver", 712, 584, "talk", 160, 96))],
     *[bubble(x, y, .64, t, [(dx, dy, 6)]) for x, y, t, dx, dy in ((90, 236, pipe(), 90, 298), (242, 170, fan(), 242, 234), (400, 236, pillar(), 400, 300), (558, 170, throne(), 558, 234), (712, 236, rope(), 712, 298))]])

svg(10, "One little candle",
    "A girl in orange stands in the middle, holding one lit candle. Five townspeople stand quietly on both sides of her in its warm light.", NIGHT,
    [SKY] + sand(440) + [glow(526, 350, 420), *[who(n, x, y, k, m) for n, x, y, k, m in (("driver", 306, 500, .95, "smile"), ("builder", 626, 510, 1.05, "smile"), ("gardener", 78, 552, 1.05, "oh"), ("gran", 726, 566, 1.05, "happy"), ("baker", 200, 588, 1.05, "oh"))],
     who("girl", 440, 588, 1.5, "talk", right=(526, 414), lit="R")])

svg(11, "Look behind you!",
    "Six people in the dark barn hold six lit candles. Behind them, very big and very quiet, two kind eyes look out of a huge grey shape.", BLACK,
    inside_barn((90, 220)) + [elephant_face(410, 210, 2.1), f'<rect width="800" height="600" fill="{DARK}" opacity=".62"/>', glow(400, 520, 460, .55),
     *[ell(410 + a * 75.6, 180.6, 25, 27, "#fff") + ell(410 + a * 75.6, 183, 17, 19, INK) + ell(416 + a * 75.6, 174, 6, 6, "#fff") for a in (-1, 1)],
     *[who(n, x, y, s, m, right=(x + 44, y - 128 * s), lit="R") for n, x, y, s, m in (("gardener", 70, 580, .86, "smile"), ("baker", 202, 590, .86, "smile"), ("builder", 334, 580, .86, "smile"), ("girl", 462, 590, .66, "happy"), ("gran", 586, 590, .86, "smile"), ("driver", 712, 580, .86, "smile"))]])

RAYS = "".join(path(f"M400 330 L{a} {b} L{c} {d}Z", "#FFF0BE", flat=True) for a, b, c, d in ((-40, 60, -40, 190), (60, -40, 190, -40), (330, -40, 460, -40), (600, -40, 730, -40), (840, 60, 840, 190), (840, 320, 840, 440), (-40, 320, -40, 440)))
svg(12, "An elephant!",
    "Golden light fills the barn and shows a whole smiling elephant. The gardener touches its trunk, the baker its ear, the builder its leg and the driver its tail. The grandmother sits on its back, and the girl holds up a candle.", GLOW,
    [f'<g opacity=".6">{RAYS}</g>', torn("M-20 480 Q200 462 420 476 Q640 490 820 470 V640 H-20Z", "#D08B45"), straw([(40, 590), (420, 592), (640, 592)]), who("gran", 262, 262, .74, "happy", left=(214, 150), lit="L"),
     elephant(352, 562, 1.15), who("driver", 56, 580, .74, "happy", right=(126, 420)), who("builder", 170, 588, .74, "smile", right=(228, 484)),
     group(334, 584, 1, rect(-52, -96, 104, 96, HAY) + stroke("M-40 -70 h50 M-20 -48 h56 M-44 -24 h48", HAY_D, 4) + stroke("M-26 -94 V-2 M26 -94 V-2", POM, 5)), who("baker", 334, 492, .74, "happy", right=(386, 336)),
     who("gardener", 556, 588, .74, "happy", right=(620, 440)), who("girl", 738, 586, .66, "happy", left=(700, 466), lit="L")])

svg(13, "Goodnight, elephant",
    "The sleepy elephant, a red patterned cloth on its back, reaches out its trunk for a slice of melon that the girl holds up. In the starry doorway five townspeople smile goodnight.", NIGHT,
    ['<rect width="800" height="600" fill="#A8695A"/>', stroke(" ".join(f"M{40 + (i * 173) % 480} {40 + (i * 97) % 330} h36" for i in range(12)), "#8A4F4C", 4), glow(200, 120, 300, .6), arch(640, 398, 158, 330, TURQ), arch(640, 398, 140, 300, "#26306E"),
     stars([(580, 190), (640, 150), (700, 200), (612, 226), (668, 236)]), torn("M-20 412 Q200 398 420 408 Q640 418 820 402 V640 H-20Z", "#C98A50"),
     *[who(n, 544 + i * 48, 400, .46, "happy") for i, n in enumerate(NAMES)], straw([(40, 590), (300, 590), (520, 580)]),
     elephant(250, 572, 1.0, "reach", "asleep", cloth=True), who("girl", 716, 584, .84, "happy", left=(652, 424)), melon(652, 404, .9), ell(560, 580, 24, 7, TURQ_D), candle(560, 574, .9)])
