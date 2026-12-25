#!/usr/bin/env python3
"""Generates the 20 flip-book SVGs for "The Boy Who Wanted More Cheese".

Usage: python3 cheese_gen.py <output-dir>

The cast is fixed: Klaas = thick carrot-blond hair cut level, blue blouse, red neckerchief, wide brown
breeches, yellow wooden shoes; Mama = Delft blue dress, white winged cap; Papa = dark blue cap, grey beard;
three sisters in rose, green and lilac; a grey cat; fairies in pastel folk clothes who glow like lamps.
Nights are deep Delft blue against cheese yellow and Edam red; days are pale blue and white.
"""
import sys
from functools import partial
from math import cos, sin

from paper import CHEEK, INK, LIP, cloud, craft, ell, group, path, person, rect, stroke, sun, torn, tufts, write_svg

craft()
_write = partial(write_svg, sys.argv[1], "cheese")
SKIN, HAIR, HAIR_D = "#F3C6A2", "#E99A45", "#C4762A"
BLUE, BLUE_D, DELFT, NAVY = "#4C82C3", "#325F9C", "#2C5AA0", "#1C2F66"
BREECH, BREECH_D, CLOG, CLOG_D = "#7A5340", "#5B3B2D", "#F0C255", "#BF8A2C"
EDAM, EDAM_D, GOUDA, GOUDA_D, LEIDEN, LEIDEN_D = "#D4413A", "#A12B2B", "#F5C445", "#D2942A", "#B9B3A6", "#8C8577"
PASTE, HOLE, CREAM, WOOD, WOOD_D = "#FBDD7C", "#E3AE3F", "#FFF6E2", "#A8754A", "#6A4330"
DAY = [(0, "#8EC5E8"), (1, "#F3F6EA")]
NIGHT = [(0, "#132154"), (1, "#4A66AE")]
DEEP = [(0, "#0F1A47"), (1, "#2D4588")]
DAWN = [(0, "#F6A98A"), (.55, "#FBD9A6"), (1, "#FFF2D2")]
GLOW = ('<defs><radialGradient id="gl"><stop offset="0" stop-color="#FFF3B8" stop-opacity=".95"/><stop offset=".4" stop-color="#FFE48A" stop-opacity=".45"/>'
        '<stop offset="1" stop-color="#FFE48A" stop-opacity="0"/></radialGradient></defs>')
Point = tuple[float, float]
Arms = tuple[Point, Point]
REST: Arms = ((-50, -84), (50, -84))


def svg(n: int, title: str, desc: str, sky: list, body: list) -> None:
    _write(n, title, desc, sky, [GLOW] + body)


def glow(x: float, y: float, r: float, op: float = 1) -> str:
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="url(#gl)" opacity="{op}"/>'


# ---------------------------------------------------------------- Klaas
def clog(x: float, y: float, side: int = 1, rot: float = 0) -> str:
    """A wooden shoe with a turned-up toe, seen from the side. side: 1 toe to the right, -1 to the left."""
    out = path("M-19 -2 Q-24 -22 -12 -23 H4 Q12 -13 26 -20 Q34 -24 32 -15 Q30 2 16 2 H-14Z", CLOG) + stroke("M-15 -20 Q-4 -15 5 -20", CLOG_D, 3) + ell(15, -9, 3, 2.4, EDAM)
    return f'<g transform="translate({x:g} {y:g}) rotate({rot:g}) scale({side} 1)">{out}</g>'


def boy_face(mood: str, look: Point) -> str:
    """Klaas's face. mood: smile, happy, oh, munch, worried, asleep, shout, grump. look: moves his gaze."""
    out = ell(-21, 11, 8, 6, CHEEK, .45) + ell(21, 11, 8, 6, CHEEK, .45)
    if mood == "munch":
        out = ell(-24, 13, 15, 14, "#F7B596") + ell(24, 13, 15, 14, "#F7B596") + ell(-25, 13, 8, 6, CHEEK, .5) + ell(25, 13, 8, 6, CHEEK, .5)
    if mood in ("happy", "shout"):
        out += stroke("M-19 -3 q6 -7 12 0 M7 -3 q6 -7 12 0" if mood == "happy" else "M-20 -8 l10 5 l-10 4 M20 -8 l-10 5 l10 4", INK, 3.4)
    elif mood == "asleep":
        out += stroke("M-19 -3 q6 6 12 0 M7 -3 q6 6 12 0", INK, 3.4)
    else:
        r = 9 if mood in ("oh", "worried", "munch") else 7.5
        lx, ly = look
        out += "".join(ell(a, -3, r, r, "#fff") + ell(a + lx, -3 + ly, 4.8, 4.8, INK) + ell(a + lx + 1.6, -5 + ly, 1.5, 1.5, "#fff") for a in (-13, 13))
    brow = {"worried": "M-22 -13 L-8 -18 M22 -13 L8 -18", "grump": "M-22 -17 L-7 -12 M22 -17 L7 -12"}.get(mood, "M-20 -16 q7 -4 13 0 M7 -16 q7 -4 13 0")
    out += stroke(brow, HAIR_D, 3) + ell(0, 6, 4, 3, "#E59C7C")
    if mood == "happy":
        return out + path("M-11 14 Q0 17 11 14 Q9 27 0 27 Q-9 27 -11 14Z", LIP)
    if mood == "shout":
        return out + path("M-14 13 Q0 8 14 13 Q17 33 0 34 Q-17 33 -14 13Z", LIP) + ell(0, 28, 8, 4, "#E87A86")
    if mood == "oh":
        return out + ell(0, 20, 5.5, 7, LIP)
    if mood in ("worried", "grump"):
        return out + stroke("M-7 22 q7 -6 14 0", LIP, 3)
    if mood == "munch":
        return out + stroke("M-7 19 q4 5 7 0 q4 5 7 0", LIP, 3)
    return out + stroke("M-9 16 q9 9 18 0", LIP, 3)


def boy_head(mood: str = "smile", look: Point = (0, 0)) -> str:
    """Head centred on (0, 0), about 90 wide, hair cut level all the way round."""
    out = path("M-45 16 Q-52 -48 0 -50 Q52 -48 45 16Z", HAIR_D) + ell(0, 0, 36, 36, SKIN)
    out += path("M-46 17 Q-54 -50 0 -52 Q54 -50 46 17 L31 17 Q35 -4 29 -15 H-29 Q-35 -4 -31 17Z", HAIR)
    out += stroke("M-14 -46 Q-20 -32 -19 -19 M2 -48 V-19 M17 -46 Q22 -32 20 -19 M-39 -14 V10 M39 -14 V10", HAIR_D, 2.4)
    return out + boy_face(mood, look)


def klaas(x: float, y: float, s: float = 1, mood: str = "smile", arms: Arms = REST, pose: str = "stand", look: Point = (0, 0),
          front: str = "", flip: bool = False, rot: float = 0, tilt: float = 0) -> str:
    """Klaas, about 235 units tall standing. pose: stand, step, run, sit. arms: hand positions (sitting: 44 lower on the page)."""
    legs = {"stand": ((-20, 0), (20, 0)), "step": ((-32, 0), (26, -10)), "run": ((-56, -18), (50, -6)), "sit": ((-44, -4), (44, -4))}[pose]
    drop, out, lap = (44 if pose == "sit" else 0), "", ""
    for sgn, (fx, fy) in zip((-1, 1), legs):
        if pose == "sit":
            lap += stroke(f"M{sgn * 17} -36 Q{sgn * 36} -44 {fx} -26", BREECH if sgn > 0 else BREECH_D, 30) + ell(fx, fy - 10, 17, 19, CLOG) + ell(fx, fy - 8, 9, 11, CLOG_D, .45)
            continue
        kx, ky = sgn * 14 + (fx - sgn * 14) * .5, -40 + fy * .5
        out += stroke(f"M{kx:g} {ky:g} L{fx} {fy - 16}", "#F4EBDD", 13)
        out += path(f"M{sgn * 14 - 16} -86 H{sgn * 14 + 16} L{kx + 23:g} {ky + 6:g} Q{kx:g} {ky + 14:g} {kx - 23:g} {ky + 6:g}Z", BREECH if sgn > 0 else BREECH_D)
        out += clog(fx, fy, 1 if pose in ("run", "step") else sgn, {"run": 34 if sgn < 0 else -12, "step": 0}.get(pose, 0))
    top = path("M-27 -146 Q-42 -110 -40 -72 Q0 -62 40 -72 Q42 -110 27 -146 Q0 -156 -27 -146Z", BLUE) + stroke("M0 -132 V-70", BLUE_D, 3) + ell(7, -112, 3, 3, CREAM) + ell(7, -92, 3, 3, CREAM)
    if lap:
        top += f'<g transform="translate(0 {-drop})">{lap}</g>'
    for sgn, (hx, hy) in zip((-1, 1), arms):
        qx, qy = (sgn * 26 + hx) / 2 + sgn * 14, (-134 + hy) / 2 + 12
        d = f"M{sgn * 26} -134 Q{qx:g} {qy:g} {hx} {hy}"
        top += stroke(d, BLUE_D, 21) + stroke(d, BLUE, 17)
    top += path("M-24 -150 Q0 -136 24 -150 L20 -136 Q0 -122 -20 -136Z M-6 -134 L6 -134 L13 -112 L0 -118 L-12 -112Z", EDAM)
    head = f'<g transform="translate(0 -186) rotate({tilt:g})">{boy_head(mood, look)}</g>'
    top += head + front + "".join(ell(hx, hy, 10.5, 10.5, SKIN) for hx, hy in arms)
    return group(x, y, s, out + f'<g transform="translate(0 {drop})">{top}</g>', flip, rot=rot)


# ---------------------------------------------------------------- the family, the animals
def dutch_cap() -> str:
    """A white cap with little wings that turn up at the sides."""
    return (path("M-34 -2 Q-44 2 -56 -12 Q-50 -20 -38 -16Z M34 -2 Q44 2 56 -12 Q50 -20 38 -16Z", "#fff")
            + path("M-36 0 Q-40 -34 0 -58 Q40 -34 36 0 Q28 -24 0 -26 Q-28 -24 -36 0Z", "#fff") + stroke("M-32 -9 Q-24 -28 0 -30 Q24 -28 32 -9", "#A9C1E2", 2.6))


def mama(x: float, y: float, s: float, mood: str = "smile", arms: Arms = REST, front: str = "") -> str:
    return person(x, y, s, robe=DELFT, robe_d="#1F437D", hair=HAIR_D, skin=SKIN, mood=mood, arms=arms, apron="#fff", front=front, hat=dutch_cap(), shoes=CLOG)


def papa(x: float, y: float, s: float, mood: str = "smile", arms: Arms = REST, front: str = "") -> str:
    return person(x, y, s, robe="#5E6E8C", robe_d="#46536E", hair=NAVY, style="cap", skin=SKIN, mood=mood, arms=arms, legs="#3B3F56", beard="#C9C4BC", front=front, shoes=CLOG)


def sister(who: int, x: float, y: float, s: float, mood: str = "happy", arms: Arms = REST, front: str = "") -> str:
    robe, dark = (("#E58AA0", "#C0647D"), ("#7DB58A", "#578F66"), ("#A894D0", "#7F6BAC"))[who]
    return person(x, y, s, robe=robe, robe_d=dark, hair=HAIR, style="braids", skin=SKIN, mood=mood, arms=arms, apron="#fff", front=front, hat=dutch_cap(), shoes=CLOG)


def cow(x: float, y: float, s: float, flip: bool = False, grass: bool = False) -> str:
    """A black-and-white cow from the side, facing right, head turned to us."""
    white, black = "#FBF8F2", "#38343F"
    out = stroke("M-92 -112 Q-116 -90 -108 -44", white, 7) + ell(-108, -38, 8, 12, black)
    out += stroke("M-56 -50 V-8 M52 -50 V-8", "#DAD5CC", 20) + stroke("M-74 -50 V-6 M70 -50 V-6", white, 20) + stroke("M-74 -4 v2 M70 -4 v2 M-56 -6 v2 M52 -6 v2", black, 19)
    out += ell(-34, -40, 20, 14, "#F2B3AC") + path("M-92 -122 Q-40 -136 70 -124 Q98 -110 90 -62 Q50 -36 -72 -44 Q-104 -70 -92 -122Z", white)
    out += path("M-60 -128 Q-22 -134 -14 -112 Q-22 -78 -52 -84 Q-78 -100 -60 -128Z M20 -126 Q56 -130 58 -104 Q46 -78 26 -88 Q8 -108 20 -126Z", black, flat=True)
    head = path("M-28 -30 Q-58 -44 -64 -24 Q-52 -8 -28 -14Z M28 -30 Q58 -44 64 -24 Q52 -8 28 -14Z", black) + path("M-22 -38 Q-34 -54 -26 -62 Q-16 -54 -12 -42Z M22 -38 Q34 -54 26 -62 Q16 -54 12 -42Z", "#E9D9B4")
    head += path("M-34 -30 Q0 -52 34 -30 Q38 6 26 34 H-26 Q-38 6 -34 -30Z", white) + path("M-34 -30 Q-22 -42 -8 -42 Q-4 -10 -20 6 Q-36 2 -34 -30Z", black, flat=True)
    head += "".join(ell(a, -10, 9, 9, "#fff") + ell(a - 3, -9, 5, 5, INK) + ell(a - 1.5, -11, 1.6, 1.6, "#fff") for a in (-16, 16)) + ell(0, 32, 32, 19, "#F2B3AC") + ell(-11, 28, 4, 5, "#A8605C") + ell(11, 28, 4, 5, "#A8605C") + stroke("M-9 42 q9 5 18 0", "#A8605C", 3)
    if grass:
        head += stroke("M8 43 q14 4 20 16 M8 43 q18 0 28 6 M8 43 q8 10 8 20", "#5E9A46", 4)
    return group(x, y, s, out + f'<g transform="translate(96 -136)">{head}</g>', flip)


def cat(x: float, y: float, s: float, night: bool = False, flip: bool = False) -> str:
    """The grey cat sitting. night: a dark shape with two shining eyes."""
    coat, dark, eye = ("#2B3868", "#1C2750", "#FFD94A") if night else ("#98A0B4", "#737C93", "#F2D25A")
    out = stroke("M30 -10 Q74 -8 66 -56 Q64 -70 74 -76", dark, 13) + path("M-20 -84 Q-46 -30 -38 0 H38 Q46 -30 20 -84Z", coat) + ell(-16, -4, 14, 8, coat) + ell(16, -4, 14, 8, coat)
    out += path("M-34 -100 L-34 -140 L-10 -122Z M34 -100 L34 -140 L10 -122Z", coat) + ell(0, -98, 37, 30, coat) + stroke("M-8 -126 v9 M0 -128 v11 M8 -126 v9", dark, 4)
    out += "".join(ell(a, -102, 9, 10, eye) + ell(a, -102, 3, 8, INK) for a in (-15, 15)) + path("M-5 -90 H5 L0 -84Z", "#E8909A", flat=True)
    out += stroke("M-9 -81 q5 5 9 0 q4 5 9 0", INK if not night else "#8FA3DD", 2.6) + stroke("M-24 -88 h-22 M-24 -83 l-20 6 M24 -88 h22 M24 -83 l20 6", "#E7EBF5", 1.8, .7)
    return group(x, y, s, out, flip)


# ---------------------------------------------------------------- fairies
FOLK = [("#F7B7C4", "#DE8DA0"), ("#A9DCC9", "#7BBBA4"), ("#C9B8EC", "#A08CCF"), ("#FBD3A0", "#E0AC6C"), ("#A8D3F2", "#7BAFD8"), ("#F6E79C", "#DCC665")]
TONES = [("#F6CFAE", "#8A5638"), ("#C98F66", "#3A2720"), ("#F3C6A2", "#D98A3A"), ("#A86F4A", "#2B201E")]


def fairy(x: float, y: float, s: float, who: int, arms: Arms = ((-34, -70), (34, -70)), mood: str = "happy", flip: bool = False, rot: float = 0, front: str = "", fly: bool = False) -> str:
    """A glowing fairy, about 130 units tall. Even numbers wear a skirt and winged cap, odd ones breeches and a round cap."""
    robe, dark = FOLK[who % 6]
    skin, hair = TONES[who % 4]
    out = path("M-8 -72 Q-62 -128 -72 -84 Q-70 -58 -8 -60Z M8 -72 Q62 -128 72 -84 Q70 -58 8 -60Z", "#FFF8DA") + path("M-8 -62 Q-52 -52 -46 -28 Q-28 -20 -6 -50Z M8 -62 Q52 -52 46 -28 Q28 -20 6 -50Z", "#FFEFB4")
    feet = "M-9 -28 L-20 -6 M9 -28 L-4 -4" if fly else "M-10 -28 V-6 M10 -28 V-6"
    out += stroke(feet, skin, 8) + "".join(ell(a, b, 10, 5.5, CLOG) for a, b in (((-23, -3), (-7, -1)) if fly else ((-13, -4), (13, -4))))
    if who % 2:
        out += path("M-20 -52 H20 L25 -18 H4 L0 -34 L-4 -18 H-25Z", dark) + path("M-15 -82 Q-24 -62 -21 -44 H21 Q24 -62 15 -82Z", robe)
    else:
        out += path("M-14 -82 Q-20 -54 -34 -20 Q0 -10 34 -20 Q20 -54 14 -82Z", robe) + path("M-12 -56 H12 L18 -20 Q0 -15 -18 -20Z", "#fff", flat=True) + stroke("M-15 -57 H15", dark, 5)
    for sgn, (hx, hy) in zip((-1, 1), arms):
        out += stroke(f"M{sgn * 14} -76 Q{(sgn * 14 + hx) / 2 + sgn * 5:g} {(-76 + hy) / 2 + 6:g} {hx} {hy}", dark, 10)
    head = ell(0, 0, 25, 24, skin) + path("M-25 -2 Q-26 -26 0 -26 Q26 -26 25 -2 Q16 -15 0 -15 Q-16 -15 -25 -2Z", hair, flat=True)
    if who % 2:
        head += path("M-27 -9 Q-26 -38 0 -38 Q26 -38 27 -9 Q0 -20 -27 -9Z", dark)
    else:
        head += path("M-26 -4 Q-42 0 -44 -15 Q-30 -40 0 -42 Q30 -40 44 -15 Q42 0 26 -4 Q18 -20 0 -20 Q-18 -20 -26 -4Z", "#fff")
    head += ell(-15, 8, 5, 4, CHEEK, .5) + ell(15, 8, 5, 4, CHEEK, .5)
    if mood == "happy":
        head += stroke("M-14 -1 q4 -5 9 0 M5 -1 q4 -5 9 0", INK, 2.6) + path("M-7 8 Q0 10 7 8 Q6 17 0 17 Q-6 17 -7 8Z", LIP, flat=True)
    else:
        head += "".join(ell(a, -1, 4.6, 4.6, INK) + ell(a + 1.4, -2.6, 1.4, 1.4, "#fff") for a in (-9, 9)) + ell(0, 12, 4, 5, LIP)
    out += f'<g transform="translate(0 -102)">{head}</g>' + front + "".join(ell(hx, hy, 6.5, 6.5, skin) for hx, hy in arms)
    return glow(x, y - 66 * s, 104 * s, .8) + group(x, y, s, out, flip, rot=rot)


def spark(x: float, y: float, r: float = 34) -> str:
    """A fairy seen far off: only a light."""
    return glow(x, y, r) + ell(x, y, r * .2, r * .2, "#FFFBE0")


# ---------------------------------------------------------------- cheese
def ball(x: float, y: float, r: float, col: str = EDAM) -> str:
    dark = {EDAM: EDAM_D, GOUDA: GOUDA_D}[col]
    out = ell(0, 0, r, r * .95, col) + path(f"M{-r * .9:g} {r * .3:g} Q0 {r * 1.15:g} {r * .9:g} {r * .3:g} Q{r * .6:g} {r * .95:g} 0 {r * .95:g} Q{-r * .6:g} {r * .95:g} {-r * .9:g} {r * .3:g}Z", dark, flat=True)
    return group(x, y, 1, out + ell(-r * .36, -r * .42, r * .24, r * .15, "#fff", .5))


def drum(x: float, y: float, w: float, h: float, col: str = GOUDA) -> str:
    """A round flat cheese lying down; (x, y) is the middle of its bottom edge, w is half its width."""
    dark = {EDAM: EDAM_D, GOUDA: GOUDA_D, LEIDEN: LEIDEN_D}[col]
    e = w * .24
    out = path(f"M{-w} {-h} Q{-w * 1.12:g} {-h / 2:g} {-w} 0 Q0 {e * 1.5:g} {w} 0 Q{w * 1.12:g} {-h / 2:g} {w} {-h}Z", dark) + ell(0, -h, w, e, col) + ell(-w * .3, -h - e * .2, w * .36, e * .3, "#fff", .3)
    return group(x, y, 1, out)


def loaf(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    """A grey cheese shaped like a loaf."""
    out = path("M-50 0 Q-60 -44 -30 -48 H30 Q60 -44 50 0Z", LEIDEN) + path("M-52 -14 Q0 -4 52 -14 L50 0 H-50Z", LEIDEN_D, flat=True) + stroke("M-24 -38 l8 12 M-2 -40 l8 12 M20 -38 l8 12", LEIDEN_D, 4)
    return group(x, y, s, out, rot=rot)


def wheel(x: float, y: float, r: float, rot: float = 0) -> str:
    """A giant cheese on its edge, seen from the front: (x, y) is its centre."""
    out = ell(r * .13, 0, r, r, GOUDA_D) + ell(0, 0, r, r, GOUDA) + ell(0, 0, r * .84, r * .84, PASTE)
    out += "".join(ell(a * r, b * r, c * r, c * r * .9, HOLE) for a, b, c in ((-.4, -.36, .13), (.3, -.45, .09), (.46, .1, .14), (-.1, .06, .1), (-.5, .24, .08), (.08, .5, .13), (-.3, .58, .06)))
    return group(x, y, 1, out, rot=rot)


def wedge(x: float, y: float, s: float = 1, rot: float = 0, flip: bool = False) -> str:
    out = path("M-56 0 V-30 L52 -56 V-24 L40 0Z", PASTE) + path("M-56 -30 L20 -68 Q48 -68 52 -56Z", "#FFEBA6") + path("M-56 0 H40 L52 -24 V-15 L44 9 H-56Z", EDAM)
    return group(x, y, s, out + ell(-26, -16, 7, 6, HOLE) + ell(4, -26, 9, 8, HOLE) + ell(30, -14, 6, 5, HOLE), flip, rot=rot)


def slice_(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    return group(x, y, s, path("M-28 -14 L28 -18 L30 14 L-27 17Z", PASTE) + ell(-10, -3, 5, 4, HOLE) + ell(9, 5, 6, 5, HOLE) + ell(13, -9, 3, 3, HOLE), rot=rot, shadow=False)


# ---------------------------------------------------------------- places
def stars(pts: list) -> str:
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in pts)


def moon(x: float, y: float, r: float) -> str:
    return ell(x, y, r * 1.35, r * 1.35, "#FFF3C4", .14) + ell(x, y, r, r, "#FFEFB0") + ell(x - r * .3, y - r * .2, r * .16, r * .14, "#F2D88A") + ell(x + r * .32, y + r * .28, r * .2, r * .17, "#F2D88A")


def windmill(x: float, y: float, s: float = 1, rot: float = 18, dark: bool = False) -> str:
    body, fold, cap_, arm, sail = ("#1B2A5E", "#152250", "#121C44", "#121C44", "#3A5296") if dark else ("#F5EBD8", "#D9C9AE", DELFT, WOOD_D, "#fff")
    out = path("M-46 0 L-28 -170 H28 L46 0Z", body) + path("M8 0 L4 -170 H28 L46 0Z", fold) + path("M-34 -166 Q-30 -204 0 -208 Q30 -204 34 -166Z", cap_) + rect(-14, -40, 28, 40, cap_ if dark else BLUE_D) + ell(-8, -104, 9, 11, "#FFD970" if not dark else "#22356F")
    blades = "".join(f'<g transform="rotate({a})">{path("M4 -24 H34 V-136 H4Z", sail)}{stroke("M4 -52 H34 M4 -80 H34 M4 -108 H34", arm, 2.6)}{stroke("M0 0 V-140", arm, 7)}</g>' for a in (0, 90, 180, 270))
    return group(x, y, s, out + f'<g transform="translate(0 -178) rotate({rot})">{blades}</g>' + ell(0, -178, 9, 9, EDAM))


def pine(x: float, y: float, s: float = 1, col: str = "#24507A") -> str:
    out = stroke("M0 0 V-40", "#3A2A3E", 16)
    for w, b in ((66, -30), (54, -80), (40, -128)):
        out += path(f"M{-w} {b} L0 {b - 88} L{w} {b} Q0 {b + 14} {-w} {b}Z", col) + path(f"M0 {b - 88} L{w} {b} Q{w / 2} {b + 8} 0 {b + 7}Z", "#1B1B33", flat=True).replace("/>", ' opacity=".16"/>')
    return group(x, y, s, out)


def farmhouse(x: float, y: float, s: float = 1, night: bool = False) -> str:
    wall, roof, line, glass = ("#8C9CCB", "#7D3650", "#5C2540", "#FFD970") if night else (CREAM, "#D05A43", "#A53F30", "#BFE0EC")
    out = rect(70, -236, 30, 60, line) + rect(-120, -100, 240, 100, wall) + path("M-146 -94 L-96 -212 H96 L146 -94Z", roof) + stroke("M-132 -122 H132 M-120 -150 H120 M-108 -180 H108", line, 4)
    out += rect(-18, -74, 38, 74, DELFT) + "".join(rect(a, -72, 44, 38, "#fff") + rect(a + 5, -67, 34, 28, glass) + rect(a - 13, -72, 11, 38, "#3F7D5C") + rect(a + 46, -72, 11, 38, "#3F7D5C") for a in (-94, 50))
    return group(x, y, s, out)


def wood_floor(ring: bool = True) -> list:
    """The clearing in the pine wood at night, with the fairy ring worn in the grass."""
    out = [stars([(60, 60), (210, 40), (330, 90), (560, 50), (740, 80), (470, 130)]), torn("M-20 330 Q200 290 420 322 Q640 290 820 326 V640 H-20Z", "#23457A")]
    out += [pine(a, b, c, d) for a, b, c, d in ((50, 390, 1.1, "#24507A"), (170, 356, .85, "#2E6088"), (640, 354, .85, "#2E6088"), (756, 392, 1.15, "#24507A"))]
    out.append(torn("M-20 384 Q240 350 430 366 Q640 352 820 388 V640 H-20Z", "#3F8078"))
    return out + ([ell(400, 488, 340, 92, "#79B78A"), ell(400, 488, 292, 72, "#4A8E80")] if ring else [])


def tiles(y0: int, rows: int, night: bool = False) -> str:
    """A wall band of white tiles, each with a small blue flower."""
    base, ink = ("#7C92CC", "#40599F") if night else ("#F8FBFF", "#4C7DBE")
    out = f'<rect y="{y0}" width="800" height="{rows * 50}" fill="{base}"/>'
    lines = " ".join(f"M0 {y0 + i * 50} H800" for i in range(rows + 1)) + " " + " ".join(f"M{a} {y0} V{y0 + rows * 50}" for a in range(0, 801, 50))
    marks = " ".join(f"M{a} {b - 9} V{b + 9} M{a - 9} {b} H{a + 9} M{a - 21} {b - 16} l5 -5 M{a + 21} {b + 16} l-5 5" for i in range(rows) for a in range(25, 800, 50) for b in (y0 + 25 + i * 50,))
    return out + stroke(lines, "#C4D3EA" if not night else "#6A80BD", 2.4) + stroke(marks, ink, 3.4, .75)


def kitchen() -> list:
    return ['<rect width="800" height="320" fill="#DCE9F5"/>', tiles(170, 5), f'<rect y="410" width="800" height="200" fill="{EDAM_D}"/>', stroke("M0 440 H800 M0 480 H800 M0 530 H800", "#7E2226", 3), rect(-10, 156, 820, 16, WOOD)]


def wall_plates(xs: list) -> str:
    """Blue-and-white plates standing on a shelf high on the wall."""
    return "".join(ell(a, 112, 38, 38, "#fff") + ell(a, 112, 28, 28, "#BFD5F0") + stroke(f"M{a} 94 V130 M{a - 18} 112 H{a + 18} M{a - 11} 101 L{a + 11} 123 M{a + 11} 101 L{a - 11} 123", DELFT, 4) for a in xs)


def window(x: float, y: float, w: float, h: float, col: str, inside: str = "") -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}"/>' + inside + stroke(f"M{x} {y} H{x + w} V{y + h} H{x}Z M{x + w / 2} {y} V{y + h}", "#fff", 9)


def table(y: float, h: float = 150) -> str:
    return rect(-10, y + 14, 820, h, "#3C6CB0") + rect(-10, y, 820, 26, "#fff", shadow=True) + stroke(" ".join(f"M{a} {y + 50} l14 14 l14 -14 l-14 -14Z" for a in range(20, 800, 70)), "#fff", 3.4, .75)


def plate(x: float, y: float, s: float = 1, inner: str = "") -> str:
    return group(x, y, s, ell(0, 0, 60, 18, "#fff") + stroke("M-46 0 a46 12 0 1 0 92 0 a46 12 0 1 0 -92 0", DELFT, 3) + inner)


def word(x: float, y: float, text: str, size: int = 44, col: str = NAVY, rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF6E2" stroke-width="8" paint-order="stroke">{text}</text>')


def bed(x: float, y: float, s: float, mood: str, look: Point = (0, 0), flip: bool = False, cat_too: bool = False) -> str:
    """Klaas in his wooden bed from the side, head on the pillow at the left, one hand on his round-blanketed tummy."""
    out = rect(-210, -190, 26, 190, WOOD_D) + rect(190, -130, 26, 130, WOOD_D) + rect(-190, -56, 390, 40, WOOD) + rect(-186, -84, 378, 34, "#FFF9EC")
    out += path("M-184 -84 Q-190 -134 -140 -132 Q-84 -134 -88 -84Z", "#fff")
    out += f'<g transform="translate(-126 -128) rotate(-24)">{boy_head(mood, look)}</g>'
    out += path("M-92 -70 Q-94 -112 -58 -118 Q-10 -150 44 -122 Q120 -104 168 -112 Q192 -108 190 -56 H-92Z", DELFT) + stroke("M-60 -98 l10 10 l10 -10 l-10 -10Z M10 -108 l10 10 l10 -10 l-10 -10Z M80 -92 l10 10 l10 -10 l-10 -10Z M140 -86 l10 10 l10 -10 l-10 -10Z M-24 -76 l10 10 l10 -10 l-10 -10Z M46 -76 l10 10 l10 -10 l-10 -10Z", "#fff", 3)
    out += path("M-96 -76 Q-96 -114 -62 -120 L-46 -114 Q-76 -104 -76 -70Z", "#fff") + stroke("M-84 -106 Q-60 -152 -14 -138", BLUE_D, 21) + stroke("M-84 -106 Q-60 -152 -14 -138", BLUE, 17) + ell(-8, -137, 11, 10, SKIN)
    return group(x, y, s, out + (cat(122, -106, .62) if cat_too else ""), flip)


def attic() -> list:
    """The room under the roof at night: beams, slope and boards."""
    return ['<rect width="800" height="600" fill="#33498C"/>', path("M-20 -20 H820 V60 L400 -10 L-20 330Z", "#4A2F4C"), path("M820 -20 V330 L400 -10Z", "#5B3A55"), stroke("M400 -10 L-20 330 M400 -10 L820 330", "#2C1D38", 20),
            torn("M-20 470 Q200 458 420 470 Q640 460 820 472 V640 H-20Z", "#6B4A62", "#A98AA0"), stroke("M-10 520 H810 M-10 565 H810", "#513650", 4)]


# ---------------------------------------------------------------- pages
svg(1, "The Boy Who Wanted More Cheese",
    "By moonlight, a boy with thick orange hair and a blue blouse sits on top of a giant round cheese, holding a wedge of cheese up high. Four small glowing fairies fly around him carrying cheeses, and a windmill stands behind.", NIGHT,
    [stars([(60, 60), (180, 120), (330, 40), (500, 70), (40, 230), (770, 210)]), moon(664, 116, 62), torn("M-20 440 Q200 400 420 430 Q620 400 820 436 V640 H-20Z", "#2F5F8E"), windmill(110, 470, 1.05, 24), torn("M-20 510 Q240 480 420 500 Q640 480 820 512 V640 H-20Z", "#3F8078"),
     drum(400, 580, 200, 130), ball(600, 566, 46), ball(214, 572, 40), loaf(700, 584, .95), klaas(400, 462, 1.35, "happy", ((-58, -60), (74, -190)), "sit", front=wedge(82, -196, .72)),
     fairy(272, 210, .9, 0, fly=True, rot=12, front=ball(0, -44, 20), arms=((-18, -44), (18, -44))), fairy(640, 330, .95, 1, fly=True, rot=-8, flip=True, front=slice_(0, -46), arms=((-24, -46), (24, -46))),
     fairy(716, 480, .9, 2, fly=True, rot=-10, flip=True, front=ball(0, -44, 20, GOUDA), arms=((-18, -44), (18, -44))), fairy(252, 446, .85, 3, fly=True, rot=8, front=loaf(0, -36, .5), arms=((-24, -44), (24, -44)))])

svg(2, "Clip, clop!",
    "A sunny flat green land with a windmill, a red-roofed farmhouse and a long straight canal. Klaas, in a blue blouse and yellow wooden shoes, walks along a brick path, and a black-and-white cow watches him.", DAY,
    [sun(90, 84, 38), cloud(300, 90, 1), cloud(560, 60, .7), torn("M-20 330 H820 V640 H-20Z", "#9CC985"), windmill(330, 346, .8, 30), farmhouse(676, 366, .95), torn("M-20 372 Q400 362 820 376 V640 H-20Z", "#7DB865"),
     path("M-20 404 L820 392 V440 L-20 456Z", "#6FB1DC"), stroke("M60 428 h70 M240 416 h90 M480 424 h70 M640 412 h80", "#fff", 4, .7), path("M-20 516 L820 500 V566 L-20 590Z", "#D08A66"),
     stroke(" ".join(f"M{a} {516 - a * .02 + 6:g} l-10 58 " for a in range(20, 820, 44)) + "M-20 552 L820 532", "#AF6A4C", 3), cow(150, 512, 1.05), klaas(470, 566, 1.25, "happy", ((-56, -96), (54, -100)), "step"),
     word(672, 480, "Clip, clop!", 40, rot=-5), tufts([(60, 590), (300, 594), (740, 590), (420, 484)], "#4E8C45")])

svg(3, "Hello, cheese",
    "In the pantry, Klaas throws his arms up in front of wooden shelves full of cheese. On the low shelf are a big round wheel, a red ball and a pointed wedge.", DAY,
    ['<rect width="800" height="600" fill="#C9DDF0"/>', tiles(-20, 11), f'<rect y="530" width="800" height="80" fill="{EDAM_D}"/>', rect(256, 20, 530, 516, "#86583A"), rect(276, 36, 490, 484, "#5C3A2A"),
     *[drum(a, 142, 44, 34, c) for a, c in ((340, GOUDA), (446, LEIDEN), (690, GOUDA))], drum(340, 106, 40, 30), *[ball(a, 116, 27) for a in (538, 596)], rect(262, 144, 518, 18, WOOD, shadow=True),
     *[ball(a, 264, 32, c) for a, c in ((330, EDAM), (400, GOUDA), (470, EDAM))], loaf(576, 294, .95), loaf(690, 294, .95), loaf(634, 252, .85), rect(262, 296, 518, 18, WOOD, shadow=True),
     wheel(398, 426, 86), ball(556, 456, 54), wedge(692, 506, 1.25), rect(262, 512, 518, 22, WOOD, shadow=True), klaas(130, 584, 1.5, "happy", ((-62, -200), (64, -206)))])

svg(4, "One thin slice",
    "Supper time. Papa, Mama, Klaas and his three sisters sit in a row behind a table with a bowl of potatoes and a loaf of rye bread. Klaas holds up one thin slice of cheese and looks at it.", DAY,
    kitchen() + [window(330, 24, 140, 116, "#F6B98A"), wall_plates([70, 160, 250, 550, 640, 730]), papa(84, 580, 1.25, "smile", ((-40, -80), (46, -76))), mama(220, 580, 1.2, "smile"), klaas(372, 590, 1.3, "oh", ((-46, -84), (60, -176)), look=(4, 0), front=slice_(62, -196, .95, 4)),
     sister(0, 520, 580, 1.05), sister(1, 628, 590, .96), sister(2, 730, 590, .86), table(470), *[plate(a, 474, .8) for a in (92, 226, 372, 520, 628, 730)],
     group(296, 484, .9, path("M-44 -34 H44 Q38 4 0 4 Q-38 4 -44 -34Z", DELFT) + "".join(ell(a, b, 15, 13, "#F7E3A6") for a, b in ((-24, -38), (24, -38), (0, -44), (0, -36)))), group(452, 482, .8, path("M-60 0 Q-70 -38 -36 -40 H36 Q70 -38 60 0Z", "#6E4631") + stroke("M-28 -30 l8 12 M0 -32 l8 12 M28 -30 l8 12", "#A8754A", 4))])

svg(5, "One, two, three, four",
    "Close up at the table, Klaas sits with full round cheeks and four slices of cheese on the plate in front of him. His three sisters, in rose, green and lilac, watch him and smile.", DAY,
    kitchen() + [window(80, 24, 130, 112, "#F0A07E"), wall_plates([440, 540, 640, 740]), sister(0, 478, 700, 1.62, "smile"), sister(1, 608, 690, 1.42, "happy"), sister(2, 720, 680, 1.24, "smile"), klaas(230, 740, 2.15, "munch", ((-60, -120), (60, -120)), look=(2, 5)), table(500, 120),
     group(236, 512, 1, ell(0, 0, 186, 34, "#fff") + stroke("M-164 0 a164 26 0 1 0 328 0 a164 26 0 1 0 -328 0", DELFT, 4)), *[slice_(a, 494, 1.25, r) for a, r in ((116, -5), (196, 4), (276, -3), (356, 5))]])

svg(6, "Humph",
    "At night in a room under the roof, Klaas lies in a wooden bed with a blue blanket. He looks grumpy, and one hand rests on his round tummy. The moon shines through a small window in the slope of the roof.", NIGHT,
    attic() + [group(196, 176, 1, '<g transform="rotate(-39)">' + '<rect x="-56" y="-42" width="112" height="84" fill="#1B2C68"/>' + ell(6, 0, 26, 26, "#FFEFB0") + stroke("M-56 -42 H56 V42 H-56Z", WOOD, 11) + "</g>"),
     path("M160 214 L246 146 L560 470 L250 470Z", "#FFF3C4", flat=True).replace("/>", ' opacity=".13"/>'), bed(400, 540, 1.42, "grump", (3, -3)), clog(92, 566), clog(134, 572), group(754, 566, .9, rect(-34, -70, 68, 10, WOOD) + stroke("M-24 -60 L-30 0 M24 -60 L30 0", WOOD_D, 9))])

svg(7, "A little light",
    "Seen from outside at night, Klaas pokes his head and hands out of a hole in the red tiled roof. A small bright light has flown a looping path around the chimney, and he watches it.", NIGHT,
    [stars([(70, 70), (190, 130), (330, 60), (480, 110), (90, 250), (740, 60)]), moon(120, 190, 50), path("M-20 470 L180 280 H820 V640 H-20Z", "#A63F44"),
     stroke(" ".join(f"M{a - (40 if r % 2 else 0)} {300 + r * 46} q20 26 40 0 q20 26 40 0" for r in range(7) for a in range(240 - r * 48 - (r * 48) % 80, 860, 80) if a > 200 - r * 46), "#7D2A38", 5), stroke("M180 280 H820", "#D8655C", 16),
     rect(566, 110, 96, 230, "#8E3440"), stroke("M566 160 H662 M566 210 H662 M566 260 H662 M614 110 V160 M590 160 V210 M640 160 V210 M614 210 V260", "#C77A72", 3.4), rect(552, 94, 124, 24, "#6B2433"),
     rect(258, 366, 170, 128, "#2A1A34"), stroke("M258 366 H428 V494 H258Z", WOOD, 12), group(343, 440, 1.3, boy_head("oh", (4, -4)), shadow=False), path("M290 494 Q296 474 343 476 Q390 474 396 494Z", BLUE), rect(250, 486, 186, 18, WOOD), ell(286, 484, 15, 13, SKIN), ell(400, 484, 15, 13, SKIN),
     f'<path d="M470 420 Q700 400 716 300 Q700 230 610 236 Q500 250 520 180 Q560 60 700 90 Q750 120 726 190" fill="none" stroke="#FFF3B8" stroke-width="5" stroke-dasharray="2 14" stroke-linecap="round"/>', glow(470, 420, 64), fairy(476, 440, .42, 4, fly=True)])

svg(8, "Only the cat",
    "In the dark kitchen Klaas, in his wooden shoes, jumps with wide eyes and hands in the air. A dark cat with two shining yellow eyes sits by his legs. Moonlight shows round the door.", DEEP,
    ['<rect width="800" height="600" fill="#22336F"/>', tiles(230, 4, True), '<rect y="430" width="800" height="180" fill="#3B2B50"/>', stroke("M0 470 H800 M0 525 H800", "#2B1F40", 4), rect(548, 120, 200, 330, "#FFF3C4"), rect(560, 134, 176, 316, "#31549A"), stroke("M560 290 H736 M648 134 V450", "#24407C", 6), ell(584, 306, 8, 8, GOUDA),
     path("M548 450 H748 L800 600 H470Z", "#FFF3C4", flat=True).replace("/>", ' opacity=".16"/>'), *[rect(24, 132 + i * 34, 170, 14, WOOD_D) for i in (0,)], *[plate(60 + i * 50, 122, .42) for i in range(3)], ell(330, 566, 90, 14, "#1B1B33", .3), klaas(330, 540, 1.6, "oh", ((-68, -190), (68, -190)), look=(4, 5)), cat(474, 574, 1.15, True)])

svg(9, "Clip, clop, clip, clop",
    "A wide night scene. Klaas runs along a grassy bank beside a canal, past a dark windmill and a huge moon. Three little lights fly ahead of him towards a dark pine wood.", NIGHT,
    [stars([(50, 60), (150, 140), (520, 40), (640, 110), (760, 50), (440, 130)]), moon(300, 170, 104), torn("M-20 366 Q300 350 820 362 V640 H-20Z", "#26467F"), windmill(110, 392, 1.25, 40, True), *[pine(a, b, c, "#1D3F68") for a, b, c in ((640, 420, 1.05), (780, 424, 1.3), (712, 440, 1.2))],
     torn("M-20 410 Q300 398 820 416 V640 H-20Z", "#2F6C73"), path("M-20 516 Q400 500 820 520 V640 H-20Z", "#3A5FB0"), stroke("M210 548 h150 M240 566 h110 M260 584 h70", "#FFEFB0", 7, .75), stroke("M40 550 h80 M480 560 h100 M640 580 h90", "#8CA8E6", 4, .6),
     klaas(330, 502, .98, "happy", ((-58, -130), (60, -120)), "run", look=(4, 0)), spark(470, 330, 44), spark(548, 284, 38), spark(600, 356, 46), word(150, 480, "Clip, clop!", 34, rot=-4)])

RING = [(262, 446, ((-50, -96), (27, -95))), (538, 446, ((-27, -95), (50, -96))), (124, 492, ((-46, -122), (56, -92))), (676, 492, ((-56, -92), (46, -122))),
        (206, 588, ((-50, -92), (56, -76))), (336, 596, ((-56, -80), (56, -80))), (464, 596, ((-56, -80), (56, -80))), (594, 588, ((-56, -76), (50, -92)))]
svg(10, "Dance with us!",
    "In a clearing in the pine wood at night, eight small glowing fairies in pastel clothes dance in a ring on the grass. Klaas dances with them, holding hands with the fairy on each side.", NIGHT,
    wood_floor() + [fairy(a, b, .92, k, arms=hands) for k, (a, b, hands) in enumerate(RING[:4])] + [klaas(400, 462, 1.12, "happy", ((-102, -92), (102, -92)), "step", tilt=-6)]
    + [fairy(a, b, 1.12, k, arms=hands) for k, (a, b, hands) in enumerate(RING[4:], 4)])

svg(11, "Now, cheese!",
    "Klaas sits on the grass with round full cheeks. One fairy holds a slice of cheese up to him, another cuts a big cheese with a golden knife, and a third brings a red ball of cheese.", NIGHT,
    wood_floor(False) + [ell(400, 560, 330, 60, "#4A8E80"), klaas(330, 566, 1.75, "munch", ((-60, -66), (58, -60)), "sit", look=(5, 1)), fairy(496, 462, 1.12, 2, fly=True, flip=True, arms=((-20, -60), (44, -78)), front=slice_(56, -84, .9, 6)),
     drum(640, 572, 96, 74), slice_(560, 556, 1, 12), fairy(676, 474, 1.2, 1, arms=((-46, -40), (30, -62)), front=group(-46, -40, 1, path("M-6 -8 L-10 58 Q8 52 8 -8Z", "#FFD24A") + stroke("M1 -10 V-28", "#C98A1E", 9), shadow=False)), fairy(110, 490, 1.15, 4, arms=((-20, -46), (20, -46)), front=ball(0, -46, 25))])

svg(12, "Cheese from the sky",
    "Klaas stands on the grass with his arms wide, looking up and laughing. Red balls, yellow cheeses and grey loaf-shaped cheeses fall from the night sky all round him, and three fairies fly in with more.", DEEP,
    [stars([(60, 40), (300, 30), (420, 90), (560, 40), (760, 100), (240, 210), (560, 230)]), torn("M-20 500 Q240 470 430 486 Q640 470 820 502 V640 H-20Z", "#3F8078"), klaas(400, 580, 1.2, "happy", ((-84, -196), (84, -196))),
     *[stroke(f"M{a} {b} v-34 M{a - 16} {b + 6} v-22 M{a + 16} {b + 6} v-22", "#BFD0F6", 3, .6) for a, b in ((110, 250), (222, 366), (330, 130), (486, 146), (580, 340), (694, 278))],
     ball(110, 296, 36), ball(222, 408, 32, GOUDA), loaf(330, 194, .95, -10), ball(486, 188, 34), loaf(580, 404, .95, 12), ball(694, 320, 36, GOUDA), drum(110, 566, 70, 42), ball(214, 560, 30), loaf(690, 574, 1.1), ball(610, 566, 28), ball(674, 498, 28, GOUDA),
     fairy(170, 190, .95, 0, fly=True, rot=12, arms=((-20, -40), (20, -40)), front=drum(0, -26, 26, 18)), fairy(650, 180, .95, 3, fly=True, rot=-12, flip=True, arms=((-18, -42), (18, -42)), front=ball(0, -42, 21)), fairy(746, 480, .8, 4, fly=True, flip=True, arms=((-24, -44), (24, -44)), front=loaf(0, -36, .48))])

svg(13, "Mo more, mank moo",
    "Very close up, Klaas looks out over full, puffed cheeks with worried eyes, both hands on his tummy. Three smiling fairies crowd round him, each holding out another slice of cheese.", NIGHT,
    [stars([(60, 50), (250, 40), (560, 60), (740, 40)]), torn("M-20 400 Q240 360 430 380 Q640 360 820 396 V640 H-20Z", "#2F6C73"), klaas(400, 836, 3.0, "munch", ((-22, -100), (22, -98)), look=(4, 0), tilt=-4),
     fairy(120, 330, 1.35, 5, fly=True, arms=((-22, -60), (50, -84)), front=slice_(62, -90, .9, -6)), fairy(690, 320, 1.35, 0, fly=True, flip=True, arms=((-22, -60), (50, -80)), front=slice_(62, -86, .9, 6)), fairy(664, 570, 1.3, 3, fly=True, flip=True, arms=((-22, -60), (48, -92)), front=slice_(58, -102, .9))])

svg(14, "Rumble, rumble!",
    "Three giant cheeses as tall as cart wheels roll down a moonlit hill. Three fairies fly along behind them, tapping them with sticks. At the bottom Klaas looks up at them with wide eyes.", NIGHT,
    [stars([(420, 50), (540, 120), (600, 40), (330, 60)]), moon(706, 110, 48), torn("M-20 150 C200 240 330 320 470 420 Q600 500 820 500 V640 H-20Z", "#2F5F8E"), torn("M-20 226 C150 306 300 384 420 466 Q560 556 700 560 L820 560 V640 H-20Z", "#3F8078"),
     wheel(196, 256, 72, -20), wheel(376, 356, 78, 30), wheel(566, 464, 86, 80), stroke("M40 214 q26 10 44 22 M252 318 q18 10 34 24 M438 432 q14 10 26 24", "#fff", 5, .6),
     *[fairy(a, b, 1.0, k, fly=True, rot=10, arms=((-36, -84), (38, -66)), front=stroke("M34 -78 L62 6", WOOD, 7)) for a, b, k in ((136, 182, 1), (314, 276, 2), (500, 380, 5))],
     klaas(728, 584, 1.12, "oh", ((-56, -172), (50, -168)), look=(-5, -3)), word(560, 226, "Rumble!", 46, rot=28)])

svg(15, "A house of cheese",
    "Klaas sits at the bottom of a deep well made of piled-up cheeses, holding his nose, beside a very smelly brown cheese. High above, four fairies look down from a round gap full of stars.", DEEP,
    [*[ball(20 + i * 76 + (j % 2) * 38, 20 + j * 62, 44, GOUDA if (i + j) % 3 else EDAM) for j in range(10) for i in range(11)], '<rect width="800" height="600" fill="#5A3210" opacity=".62"/>', ell(400, 120, 190, 104, "#16235A"), stars([(300, 110), (360, 70), (450, 60), (500, 120), (420, 130)]),
     *[fairy(a, b, .62, k, mood="happy") for a, b, k in ((276, 162, 0), (360, 140, 1), (446, 140, 2), (530, 162, 3))],
     *[ball(400 + 226 * cos(t), 126 + 128 * sin(t), 36, EDAM if k % 2 else GOUDA) for k, t in ((k, .35 + k * .4) for k in range(7))],
     *[drum(a, b, 78, 58, c) for a, b, c in ((60, 130, GOUDA), (740, 130, LEIDEN), (110, 226, LEIDEN), (690, 226, GOUDA), (50, 322, GOUDA), (222, 316, GOUDA), (576, 316, LEIDEN), (750, 322, GOUDA))],
     *[ball(a, b, 46, c) for a, b, c in ((356, 300, EDAM), (452, 302, GOUDA), (64, 384, EDAM), (168, 380, GOUDA), (640, 382, EDAM), (738, 384, EDAM))],
     drum(100, 500, 104, 70, LEIDEN), drum(700, 500, 104, 70), wheel(58, 560, 62), ball(180, 560, 50), ball(740, 566, 50, GOUDA), path("M150 640 Q170 540 400 536 Q640 540 660 640Z", "#5C3A1C", flat=True),
     klaas(366, 596, 1.35, "worried", ((-58, -62), (4, -174)), "sit", look=(5, 2), front=stroke("M46 -112 Q46 -146 14 -168", BLUE_D, 21) + stroke("M46 -112 Q46 -146 14 -168", BLUE, 17) + ell(4, -174, 13, 13, HAIR_D)), drum(566, 588, 58, 44, LEIDEN).replace(LEIDEN_D, "#A5642E").replace(LEIDEN, "#C98544"), stroke("M536 520 q-14 -16 0 -32 q14 -16 0 -32 M566 512 q-14 -16 0 -32 q14 -16 0 -32 M596 520 q-14 -16 0 -32 q14 -16 0 -32", "#B7D36B", 6)])

svg(16, "No more cheese, please!",
    "Klaas stands with his arms flung wide and shouts. On each side a tall tower of cheeses leans and wobbles, and four surprised fairies float back from him with round mouths.", DEEP,
    [stars([(300, 40), (400, 90), (500, 40), (330, 160), (480, 170)]), torn("M-20 500 Q240 470 430 486 Q640 470 820 502 V640 H-20Z", "#3F8078"),
     *[f'<g transform="rotate({r} {cx} 580)">' + drum(cx, 590, 92, 66, GOUDA) + drum(cx + d * 6, 510, 84, 58, LEIDEN) + ball(cx - 38, 400, 38) + ball(cx + 38, 402, 38, GOUDA) + drum(cx + d * 10, 358, 78, 54, GOUDA) + loaf(cx + d * 14, 292, 1.2) + ball(cx + d * 20, 200, 40) + "</g>" for cx, r, d in ((104, 5, 1), (696, -5, -1))],
     *[stroke(d, "#fff", 6, .75) for d in ("M40 150 q-12 16 -8 34 M22 134 q-18 26 -12 56", "M760 150 q12 16 8 34 M778 134 q18 26 12 56")],
     klaas(400, 584, 1.6, "shout", ((-92, -150), (92, -150))), word(400, 80, "NO MORE!", 62, EDAM_D), fairy(290, 250, .85, 0, mood="oh", fly=True, rot=-16, arms=((-34, -104), (34, -104))), fairy(510, 250, .85, 1, mood="oh", fly=True, rot=16, arms=((-34, -104), (34, -104))),
     fairy(256, 556, .85, 3, mood="oh", rot=-8, arms=((-34, -104), (34, -104))), fairy(546, 556, .85, 2, mood="oh", rot=8, arms=((-34, -104), (34, -104)))])

svg(17, "Over and over and over",
    "Klaas tumbles gently upside down through a big soft swirl of blue, with his eyes shut and a small smile. Cheeses of every shape float round him.", DEEP,
    [*[ell(400, 300, a, b, c) for a, b, c in ((470, 380, "#243A7E"), (380, 300, "#31509B"), (292, 230, "#446AB6"), (204, 164, "#6A8FD2"))], stroke("M400 300 m-40 120 q-190 -10 -190 -140 q10 -170 220 -170 q240 10 250 200 q-10 210 -260 230", "#C8D8F7", 7, .55),
     klaas(340, 128, 1.5, "asleep", ((-76, -180), (76, -176)), "step", rot=162), wheel(130, 150, 70, 20), ball(300, 70, 34), wedge(560, 96, .95, 24), loaf(690, 200, 1, 40), ball(690, 370, 46, GOUDA), wheel(600, 510, 62, 60), wedge(326, 560, .8, -20), ball(214, 500, 42), loaf(96, 380, 1.05, -30), ball(52, 540, 28, GOUDA)])

BLADES = "M0 -167 Q30 -174 48 -194 M0 -167 Q32 -174 60 -174 M0 -167 Q32 -164 56 -150 M0 -167 Q24 -156 46 -132 M0 -167 Q-14 -166 -26 -156"
svg(18, "Munch, munch… moo?",
    "At sunrise Klaas sits on the grass with a bunch of green grass sticking out of his mouth. A black-and-white cow stands close and stares at him. There is no cheese and there are no fairies.", DAWN,
    [sun(420, 230, 64), torn("M-20 300 Q160 250 330 296 Q560 250 820 300 V640 H-20Z", "#F0D29A"), pine(60, 340, .8, "#5E9A78"), pine(740, 330, .85, "#5E9A78"), pine(670, 322, .6, "#7BB08A"), torn("M-20 372 Q300 340 820 380 V640 H-20Z", "#9CC977"), ell(520, 520, 260, 64, "#6FAE5C"), ell(520, 520, 222, 48, "#8CC070"),
     cow(200, 540, 1.45, grass=True), klaas(566, 566, 1.6, "munch", ((-60, -62), (58, -62)), "sit", look=(-5, 0), front=stroke(BLADES, "#2F6B34", 7) + stroke(BLADES, "#7CC653", 4)),
     tufts([(60, 584), (330, 580), (740, 560), (430, 588), (690, 590)], "#4E8C45", 4), *[ell(a, b, 3.4, 4.4, "#EAF7FF") for a, b in ((410, 560), (700, 520), (470, 590), (648, 586), (756, 590), (100, 570))]])

svg(19, "One slice, please",
    "In the bright tiled kitchen, Mama holds a board with a big yellow cheese on it. Klaas, with one hand on his tummy, holds up one finger. The grey cat sits on the floor between them.", DAY,
    kitchen() + [window(330, 20, 150, 120, "#A9D8F2", cloud(400, 90, .4)), mama(590, 584, 1.72, "happy", ((-62, -92), (46, -92)), front=rect(-96, -98, 156, 12, WOOD) + drum(-18, -98, 50, 32)), klaas(196, 584, 1.6, "smile", ((-8, -96), (66, -168)), look=(5, 0), front=stroke("M66 -172 V-192", SKIN, 8)), cat(386, 586, .85)])

svg(20, "Just right",
    "Close up at night, Klaas sleeps in his bed with a small smile and one hand on his tummy. The grey cat sits at the end of the bed, and one little light shines at the window in the roof.", DEEP,
    ['<rect width="800" height="600" fill="#2A3F82"/>', path("M820 -20 H200 L820 380Z", "#4A2F4C"), stroke("M190 -26 L830 386", "#2C1D38", 22), torn("M-20 520 Q200 508 420 520 Q640 510 820 522 V640 H-20Z", "#6B4A62", "#A98AA0"),
     group(520, 150, 1, '<g transform="rotate(33)">' + '<rect x="-78" y="-56" width="156" height="112" fill="#15225A"/>' + stars([(-50, -30), (52, 30), (40, -34)]) + stroke("M-78 -56 H78 V56 H-78Z", WOOD, 13) + "</g>"), spark(512, 156, 74), path("M430 150 L590 200 L520 500 L160 480Z", "#FFF3C4", flat=True).replace("/>", ' opacity=".1"/>'),
     bed(390, 580, 1.75, "asleep", cat_too=True)])
