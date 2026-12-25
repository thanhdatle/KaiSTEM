#!/usr/bin/env python3
"""Generates the 20 flip-book SVGs for "The Tiger, the Brahman and the Jackal".

Usage: python3 tigerjackal_gen.py <output-dir>

The cast is fixed: Tiger (marigold orange, dark stripes; a green leaf bib when he expects dinner), the
Brahman (an old man with a white beard, white dhoti and white shawl with turquoise edges, a staff), Jackal
(grey-brown, turquoise scarf, one bent ear), Buffalo (slate blue, big swept-back horns), the pipal tree and
the road (both with faces). The cage has bars 66 apart, so a face between two bars is never hidden.
"""
import sys
from functools import partial
from math import cos, pi, sin

from paper import CHEEK, INK, LIP, beast_face, cloud, craft, ell, group, path, rect, stroke, torn, tufts, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "tigerjackal")
MARI, MARI_D, TURQ, TURQ_D, TERRA, TERRA_D = "#F6B02C", "#E0871B", "#1FA39C", "#13716F", "#C9603C", "#973F27"
COAT, COAT_D, STRIPE, CREAM = "#F28A2A", "#C9651A", "#3D241C", "#FFF3DC"
JACK, JACK_D, SKIN, SKIN_D, WHITE, FOLD = "#AD8A66", "#6B5240", "#B0734A", "#8E5736", "#FFFDF5", "#D5CDBE"
WOOD, WOOD_D, SLATE, SLATE_D = "#A8703F", "#6A4226", "#66708A", "#454D66"
LEAF, LEAF_D, LEAF_L = "#3F9A5B", "#25704A", "#7DBB57"
DAY = [(0, "#5FC3C4"), (1, "#FDEFC4")]
NOON = [(0, "#F9CF72"), (1, "#FFF3CF")]
SUNSET = [(0, "#C94F62"), (.5, "#F3894B"), (1, "#FCD57A")]
DUSK = [(0, "#5B4A8C"), (1, "#F2A07A")]
NIGHT = [(0, "#142A55"), (1, "#3F7F92")]
DAWN = [(0, "#F6A98F"), (1, "#FFF0C2")]
GREENS, EARTHS, DARKS = ("#4FA57A", "#8CBF5A", "#EBC06A"), ("#D98A55", "#E9AE5E", "#F3CC7E"), ("#2C5F6B", "#2F7560", "#4B8A5B")
Arms = tuple[tuple[float, float], tuple[float, float]]


# ---------------------------------------------------------------- paper shapes and block prints
def scallop(x: float, y: float, rx: float, ry: float, n: int, col: str, bump: float = .22) -> str:
    """A disc with a petal edge: marigolds, the sun, tree tops, thought bubbles."""
    d = f"M{x:.1f} {y - ry:.1f}"
    for i in range(n):
        a, b = 2 * pi * (i + .5) / n, 2 * pi * (i + 1) / n
        k = 1 + 2 * bump
        d += f" Q{x + rx * k * sin(a):.1f} {y - ry * k * cos(a):.1f} {x + rx * sin(b):.1f} {y - ry * cos(b):.1f}"
    return path(d + "Z", col)


def sun(x: float, y: float, r: float = 46) -> str:
    return scallop(x, y, r + 18, r + 18, 18, "#FFDF8C", .12) + scallop(x, y, r, r, 14, MARI, .1) + ell(x, y, r * .62, r * .62, "#FFD45E")


def marigold(x: float, y: float, r: float = 12) -> str:
    return scallop(x, y, r, r, 9, MARI_D) + scallop(x, y, r * .6, r * .6, 7, "#FFD45E")


def prints(y0: int, col: str, op: float = .4) -> str:
    """Little printed sprigs in rows, like block-printed cloth."""
    out = ""
    for r, y in enumerate(range(y0, 610, 46)):
        out += "".join(f"M{x} {y} q-9 -8 0 -20 q9 12 0 20Z M{x - 4} {y + 2} q-12 0 -15 -10 q12 0 15 10Z M{x + 4} {y + 2} q12 0 15 -10 q-12 0 -15 10Z " for x in range(20 + 42 * (r % 2), 800, 84))
    return f'<g opacity="{op}">{path(out, col, flat=True)}</g>'


def land(y: int, cols: tuple = GREENS, ink: str = "#FFF3CF") -> list:
    """Three torn sheets of country, the nearest one block-printed."""
    return [torn(f"M-20 {y} Q150 {y - 60} 330 {y - 6} Q540 {y - 70} 820 {y - 10} V640 H-20Z", cols[0]), torn(f"M-20 {y + 50} Q240 {y + 14} 440 {y + 44} Q650 {y + 70} 820 {y + 30} V640 H-20Z", cols[1]),
            torn(f"M-20 {y + 118} Q200 {y + 92} 420 {y + 112} Q640 {y + 128} 820 {y + 96} V640 H-20Z", cols[2]), prints(y + 160, ink)]


def leaf(x: float, y: float, s: float = 1, rot: float = 0, col: str = LEAF_L) -> str:
    """A pipal leaf: a heart with a long thin tip."""
    return group(x, y, s, path("M0 -14 C-8 -26 -26 -18 -20 0 C-16 12 -4 16 0 38 C4 16 16 12 20 0 C26 -18 8 -26 0 -14Z", col) + stroke("M0 -24 V26 M0 2 L-11 -6 M0 2 L11 -6", "#FFF3CF", 2, .6), shadow=False, rot=rot)


def bush(x: float, y: float, s: float = 1, col: str = LEAF) -> str:
    return group(x, y, s, scallop(0, -28, 72, 40, 11, col) + "".join(leaf(a, b, .5, r, LEAF_L) for a, b, r in ((-36, -34, 30), (4, -48, 0), (40, -30, -30), (-6, -16, 10))))


def tree_top(x: float, y: float, s: float = 1, dark: bool = False) -> str:
    a, b, c = ("#1F5B52", "#28705A", "#4B9568") if dark else (LEAF_D, LEAF, LEAF_L)
    out = scallop(-120, 14, 104, 74, 12, a) + scallop(124, 10, 110, 76, 12, a) + scallop(0, -44, 136, 90, 14, b)
    pts = ((-176, 10, 20), (-126, 40, 0), (-96, -20, 30), (-60, -80, 15), (-34, -14, 10), (10, -96, 0), (30, -36, -10), (76, -74, -20), (98, 34, 5), (140, -16, -25), (184, 22, -15), (-150, -34, 25))
    return group(x, y, s, out + "".join(leaf(p, q, .72, r, c) for p, q, r in pts))


def pipal(x: float, y: float, s: float = 1, face: str = "", dark: bool = False, h: float = 250) -> str:
    """A pipal tree; face is drawn on the trunk. h: height of the trunk."""
    col = "#5B4438" if dark else "#94694A"
    out = path(f"M-84 6 Q-40 -20 -44 -100 Q-42 {-h * .7:g} -72 {-h - 10:g} L-40 {-h - 20:g} L-8 {-h * .84:g} L30 {-h - 30:g} L66 {-h - 10:g} Q40 {-h * .7:g} 46 -100 Q44 -20 90 6 Q46 -4 30 8 Q0 -8 -28 8 Q-50 -4 -84 6Z", col, True)
    return group(x, y, s, out + stroke("M-28 -40 Q-22 -70 -28 -92 M30 -30 Q24 -60 30 -84", "#4A352A", 4, .6) + face) + tree_top(x, y - (h + 50) * s, s, dark)


def stars() -> str:
    pts = ((60, 60), (140, 120), (230, 50), (330, 104), (420, 44), (520, 96), (610, 40), (700, 120), (760, 60), (280, 170), (470, 160), (90, 190), (660, 190))
    return "".join(marigold(a, b, 4 + i % 3) if i % 3 == 0 else ell(a, b, 3, 3, "#FFF7D6") for i, (a, b) in enumerate(pts))


def moon(x: float, y: float, r: float = 44) -> str:
    return scallop(x, y, r + 12, r + 12, 16, "#8FC3C4", .1) + ell(x, y, r, r, "#FFF3C4")


def word(x: float, y: float, text: str, size: int = 44, col: str = TERRA_D, rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


def swirl(x: float, y: float, s: float = 1, col: str = TURQ_D) -> str:
    return group(x, y, s, stroke("M0 0 q8 -10 14 2 q2 16 -16 14 q-20 -6 -12 -26 q14 -20 36 -6", col, 5), shadow=False)


# ---------------------------------------------------------------- faces
def face(mood: str, look: float = 0) -> str:
    """beast_face with four more moods: cry, dizzy, wink and cross."""
    if mood == "cross":
        return beast_face("talk", look) + stroke("M-32 -25 L-9 -17 M32 -25 L9 -17", INK, 4.6)
    if mood not in ("cry", "dizzy", "wink"):
        return beast_face(mood, look)
    out = ell(-30, 14, 8, 6, CHEEK, .4) + ell(30, 14, 8, 6, CHEEK, .4) + path("M-9 6 H9 Q7 15 0 17 Q-7 15 -9 6Z", INK)
    if mood == "cry":
        out += path("M-27 -2 Q-34 20 -30 44 Q-22 50 -16 42 Q-18 18 -13 -2Z M27 -2 Q34 20 30 44 Q22 50 16 42 Q18 18 13 -2Z", "#7FCFE6", flat=True)
        out += stroke("M-28 -7 q8 7 16 0 M12 -7 q8 7 16 0", INK, 4) + stroke("M-30 -18 L-12 -26 M30 -18 L12 -26", INK, 3.6) + path("M-11 36 Q0 18 11 36 Q0 30 -11 36Z", "#7A2630", flat=True)
    elif mood == "dizzy":
        for a in (-19, 19):
            out += ell(a, -7, 12, 12, "#fff") + stroke(f"M{a} -7 q4 -4 6 1 q0 7 -7 6 q-8 -3 -5 -11 q6 -7 13 -1", INK, 2.4)
        out += stroke("M-14 27 q5 -7 9 0 q5 7 10 0 q4 -7 9 0", INK, 3.2)
    else:
        out += ell(-19, -7, 9.5, 9.5, "#fff") + ell(-19 + look, -7, 6, 6, INK) + ell(-17 + look, -9, 1.8, 1.8, "#fff") + stroke("M11 -7 q8 7 16 0", INK, 4) + stroke("M-14 21 q16 14 28 -3", INK, 3.4)
    return out


def thing_face(mood: str, look: float = 0) -> str:
    """The face of a tree or a road: heavy lids when it is grumpy, a smile when it is glad."""
    out = ell(-34, 16, 11, 7, CHEEK, .4) + ell(34, 16, 11, 7, CHEEK, .4)
    if mood == "glad":
        return out + stroke("M-30 -6 q9 -11 18 0 M12 -6 q9 -11 18 0 M-18 24 q18 18 36 0", INK, 5)
    out += "".join(ell(a, -4, 13, 13, "#fff") + ell(a + look, -1, 6, 6, INK) + path(f"M{a - 15} -4 Q{a} -30 {a + 15} -4Z", "#5A3E2E", flat=True) for a in (-22, 22))
    return out + stroke("M-40 -28 L-10 -16 M40 -28 L10 -16", INK, 6) + path("M-7 8 Q0 -2 7 8 Q10 18 0 18 Q-10 18 -7 8Z", "#5A3E2E", flat=True) + stroke("M-18 38 q18 -16 36 0", INK, 5)


# ---------------------------------------------------------------- tiger
def tiger_head(mood: str = "smile", look: float = 0) -> str:
    out = "".join(ell(a * 36, -38, 17, 17, COAT) + ell(a * 36, -38, 9, 9, "#F6C0A8") for a in (-1, 1))
    out += path("M-34 -8 L-66 4 L-54 13 L-64 27 L-48 28 L-48 43 L0 40 L48 43 L48 28 L64 27 L54 13 L66 4 L34 -8Z", CREAM) + ell(0, 0, 50, 44, COAT)
    out += ell(-19, -14, 15, 13, CREAM) + ell(19, -14, 15, 13, CREAM) + ell(0, 21, 28, 20, CREAM)
    out += path("M-5 -44 L0 -20 L5 -44Z M-20 -41 L-9 -29 L-12 -43Z M20 -41 L9 -29 L12 -43Z M-50 -10 L-35 -3 L-50 0Z M50 -10 L35 -3 L50 0Z M-49 8 L-33 9 L-45 19Z M49 8 L33 9 L45 19Z", STRIPE, flat=True)
    return out + face(mood, look)


def bib() -> str:
    """The leaf he ties round his neck for dinner."""
    return stroke("M-36 -106 Q0 -90 36 -106", LEAF_D, 7) + group(0, -78, 1.5, path("M0 -14 C-8 -26 -26 -18 -20 0 C-16 12 -4 16 0 34 C4 16 16 12 20 0 C26 -18 8 -26 0 -14Z", LEAF_L) + stroke("M0 -20 V24", LEAF_D, 2), shadow=False)


def tiger(x: float, y: float, s: float, mood: str = "smile", look: float = 0, arms: Arms = ((-20, -12), (20, -12)),
          flip: bool = False, bibbed: bool = False) -> str:
    """Tiger sitting up and facing us, about 200 tall. arms: where the two front paws are."""
    out = stroke("M40 -16 Q104 -8 94 -78", COAT, 18) + stroke("M66 -22 l5 14 M84 -36 l14 7 M87 -56 l17 1", STRIPE, 5) + stroke("M94 -74 L94 -84", STRIPE, 18)
    out += path("M-36 -122 Q-70 -44 -60 -8 Q-50 2 0 2 Q50 2 60 -8 Q70 -44 36 -122Z", COAT) + ell(0, -62, 29, 46, CREAM)
    out += path("M-46 -96 L-28 -88 L-50 -84Z M46 -96 L28 -88 L50 -84Z M-56 -70 L-32 -66 L-58 -58Z M56 -70 L32 -66 L58 -58Z", STRIPE, flat=True)
    out += ell(-45, -20, 25, 22, COAT) + ell(45, -20, 25, 22, COAT) + path("M-70 -26 L-46 -26 L-69 -16Z M70 -26 L46 -26 L69 -16Z", STRIPE, flat=True) + ell(-44, -4, 21, 9, CREAM) + ell(44, -4, 21, 9, CREAM) + (bib() if bibbed else "")
    for sgn, (hx, hy) in zip((-1, 1), arms):
        ex, ey = (sgn * 26 + hx) / 2 + sgn * (14 if abs(hx) > 24 else 0), (-96 + hy) / 2 + 8
        out += stroke(f"M{sgn * 26} -96 Q{ex:g} {ey:g} {hx} {hy}", COAT_D, 27) + stroke(f"M{sgn * 26} -96 Q{ex:g} {ey:g} {hx} {hy}", COAT, 22) + stroke(f"M{ex - 9:g} {ey:g} h12", STRIPE, 5)
    out += "".join(ell(hx, hy, 16, 14, CREAM) + stroke(f"M{hx - 6} {hy - 3} v-7 M{hx} {hy - 4} v-7 M{hx + 6} {hy - 3} v-7", STRIPE, 2.6) for hx, hy in arms)
    return group(x, y, s, out + f'<g transform="translate(0 -148)">{tiger_head(mood, look)}</g>', flip)


def tiger_walk(x: float, y: float, s: float, mood: str = "smile", look: float = 0, flip: bool = False, rot: float = 0, leap: bool = False) -> str:
    """Tiger on four legs, heading right (flip: left), face turned to us."""
    out = stroke("M-78 -84 Q-130 -84 -128 -140", COAT, 17) + stroke("M-108 -92 l-6 14 M-124 -110 l-14 5", STRIPE, 5) + stroke("M-128 -134 L-127 -146", STRIPE, 17)
    far, near = ("M-46 -60 Q-74 -34 -108 -30 M56 -62 Q92 -62 122 -84", "M-58 -56 Q-80 -22 -118 -8 M50 -54 Q92 -40 128 -52") if leap else ("M-42 -60 L-30 -12 M46 -60 L62 -14", "M-62 -56 L-68 -10 M58 -56 L44 -10")
    out += stroke(far, COAT_D, 25) + stroke(near, COAT, 26) + ell(0, -80, 88, 40, COAT) + ell(4, -60, 58, 14, CREAM, .85)
    out += path("M-62 -108 L-52 -72 L-46 -114Z M-34 -117 L-24 -78 L-18 -119Z M-4 -120 L4 -82 L12 -119Z M24 -117 L30 -86 L40 -112Z M-86 -86 L-68 -80 L-84 -72Z", STRIPE, flat=True)
    return group(x, y, s, out + f'<g transform="translate(82 -118)">{tiger_head(mood, look)}</g>', flip, rot=rot)


# ---------------------------------------------------------------- the Brahman
def old_face(mood: str, look: float) -> str:
    out = ell(-20, 9, 7, 5, CHEEK, .45) + ell(20, 9, 7, 5, CHEEK, .45)
    if mood == "happy":
        out += stroke("M-19 -2 q7 -8 14 0 M5 -2 q7 -8 14 0", INK, 3.2)
    elif mood == "shut":
        out += stroke("M-19 -3 q7 6 14 0 M5 -3 q7 6 14 0", INK, 3.2)
    else:
        r = 8.5 if mood == "oh" else 7
        out += "".join(ell(a, -3, r, r, "#fff") + ell(a + look, -3, 4.2, 4.2, INK) + ell(a + look + 1.4, -4.6, 1.3, 1.3, "#fff") for a in (-12, 12))
    brow = {"sad": "M-22 -11 L-6 -18 M22 -11 L6 -18", "oh": "M-20 -18 q8 -8 15 -1 M20 -18 q-8 -8 -15 -1"}.get(mood, "M-21 -14 q8 -7 15 0 M21 -14 q-8 -7 -15 0")
    out += stroke(brow, WHITE, 5) + path("M-29 6 Q-32 40 -14 56 L0 74 L14 56 Q32 40 29 6 Q16 20 0 15 Q-16 20 -29 6Z", WHITE) + ell(0, 7, 6, 5, SKIN_D)
    out += stroke("M-14 17 q7 -7 14 -1 q7 -6 14 1", FOLD, 4)
    if mood == "oh":
        return out + ell(0, 28, 6, 8, LIP)
    return out + (stroke("M-7 30 q7 -6 14 0", LIP, 3) if mood in ("sad", "shut") else path("M-9 23 Q0 27 9 23 Q7 34 0 34 Q-7 34 -9 23Z", LIP))


def brahman(x: float, y: float, s: float, mood: str = "smile", arms: Arms = ((-46, -92), (46, -92)), look: float = 0,
            flip: bool = False, rot: float = 0, staff: bool = True, front: str = "", one_leg: bool = False) -> str:
    """The Brahman, facing us, about 225 tall. staff: he holds it in the hand on the left (flip: the right)."""
    legs = "M13 -52 V-8 M-13 -52 L-30 -34 L-14 -26" if one_leg else "M-14 -52 V-8 M14 -52 V-8"
    out = stroke(legs, SKIN, 13) + (ell(-12, -24, 12, 6, TERRA_D) + ell(15, -4, 15, 6, TERRA_D) if one_leg else ell(-17, -4, 15, 6, TERRA_D) + ell(17, -4, 15, 6, TERRA_D))
    out += path("M-28 -112 Q-46 -70 -42 -38 Q-20 -30 0 -40 Q20 -30 42 -38 Q46 -70 28 -112Z", WHITE) + stroke("M0 -104 Q-6 -70 0 -44 M-16 -100 Q-28 -70 -26 -44 M16 -100 Q28 -70 26 -44", FOLD, 3) + stroke("M-41 -42 Q-20 -34 0 -44 Q20 -34 41 -42", TURQ, 5)
    out += path("M-28 -148 Q0 -160 28 -148 L31 -102 Q0 -94 -31 -102Z", SKIN)
    for sgn, (hx, hy) in zip((-1, 1), arms):
        out += stroke(f"M{sgn * 26} -138 Q{(sgn * 26 + hx) / 2 + sgn * 12:g} {(-138 + hy) / 2 + 10:g} {hx} {hy}", SKIN, 15)
    out += path("M-36 -146 Q-10 -164 34 -148 L44 -112 Q28 -108 18 -128 Q-6 -98 -30 -84 L-40 -96 Q-44 -124 -36 -146Z", WHITE) + stroke("M18 -128 Q-6 -98 -30 -84", TURQ, 5) + stroke("M28 -110 Q38 -108 43 -114", TURQ, 5)
    out += f'<rect x="-8" y="-164" width="16" height="16" fill="{SKIN_D}"/>' + front
    if staff:
        out += stroke(f"M{arms[0][0] - 3} {-2 if arms[0][1] > -150 else arms[0][1] + 90:g} L{arms[0][0] + 2} {arms[0][1] - 84}", WOOD_D, 8)
    out += "".join(ell(hx, hy, 10, 10, SKIN) for hx, hy in arms)
    head = ell(-33, 0, 7, 9, SKIN) + ell(33, 0, 7, 9, SKIN) + scallop(0, -2, 34, 32, 10, WHITE, .1) + ell(0, 0, 31, 32, SKIN) + old_face(mood, look)
    return group(x, y, s, out + f'<g transform="translate(0 -190)">{head}</g>', flip, rot=rot)


# ---------------------------------------------------------------- the jackal
def jackal_head(mood: str, look: float = 0) -> str:
    out = path("M-42 -10 Q-58 -56 -44 -88 Q-16 -66 -6 -34Z", JACK) + path("M-38 -26 Q-48 -56 -41 -74 Q-24 -58 -18 -38Z", "#E3B49C", flat=True)
    out += path("M42 -10 Q58 -40 50 -66 Q24 -60 6 -34Z", JACK) + path("M50 -66 Q80 -66 82 -32 Q58 -38 42 -50Z", JACK_D)
    out += path("M-46 -10 Q-40 -42 0 -42 Q40 -42 46 -10 Q56 6 58 16 Q36 22 16 42 Q0 52 -16 42 Q-36 22 -58 16 Q-56 6 -46 -10Z", JACK) + path("M-52 13 Q-26 -4 0 10 Q26 -4 52 13 Q34 20 15 40 Q0 49 -15 40 Q-34 20 -52 13Z", CREAM, flat=True)
    return out + path("M-10 -41 Q0 -8 10 -41Z", JACK_D, flat=True) + face(mood, look)


def jackal(x: float, y: float, s: float, mood: str = "smile", arms: Arms = ((-42, -56), (42, -56)), look: float = 0,
           flip: bool = False, rot: float = 0, front: str = "") -> str:
    """Jackal up on his hind legs, facing us, about 190 tall. arms: the two paws."""
    out = stroke("M24 -26 Q74 -20 80 -62", JACK, 24) + stroke("M79 -54 L81 -74", JACK_D, 24)
    out += stroke("M-16 -30 V-10 M16 -30 V-10", JACK_D, 20) + ell(-20, -6, 19, 9, JACK_D) + ell(20, -6, 19, 9, JACK_D)
    out += path("M-21 -118 Q-46 -56 -34 -20 Q0 -4 34 -20 Q46 -56 21 -118Z", JACK) + ell(0, -58, 19, 36, CREAM)
    for sgn, (hx, hy) in zip((-1, 1), arms):
        ex, ey = (sgn * 78, -120) if hy < -150 else ((sgn * 22 + hx) / 2 + sgn * 14, (-100 + hy) / 2 + 8)
        out += stroke(f"M{sgn * 22} -100 Q{ex:g} {ey:g} {hx} {hy}", JACK_D, 19) + stroke(f"M{sgn * 22} -100 Q{ex:g} {ey:g} {hx} {hy}", JACK, 15)
    scarf = path("M-30 -118 Q0 -98 30 -118 L28 -100 Q0 -82 -28 -100Z", TURQ) + path("M12 -102 L30 -106 L38 -66 L18 -68Z", TURQ_D) + ell(-14, -103, 3, 3, "#FFE29A") + ell(4, -98, 3, 3, "#FFE29A") + ell(27, -80, 3, 3, "#FFE29A")
    paws = "".join(ell(hx, hy, 11, 10, JACK_D) for hx, hy in arms)
    return group(x, y, s, out + scarf + front + f'<g transform="translate(0 -146) scale(.92)">{jackal_head(mood, look)}</g>' + paws, flip, rot=rot)


# ---------------------------------------------------------------- the buffalo
def buffalo(x: float, y: float, s: float, mood: str = "grump", flip: bool = False, look: float = 0, lying: bool = False, extra: str = "") -> str:
    """Buffalo side-on, heading right (flip: left), face turned to us. extra: a yoke or a garland, on the shoulders."""
    out = stroke("M-104 -120 Q-134 -96 -124 -56", SLATE_D, 8) + ell(-124, -48, 9, 15, INK)
    if not lying:
        out += "".join(stroke(f"M{a} -80 V-14", c, 27) + rect(a - 15, -15, 30, 15, INK, 5) for a, c in ((-52, SLATE_D), (40, SLATE_D), (-78, SLATE), (64, SLATE)))
    out += path("M-110 -100 Q-108 -156 -40 -150 Q20 -174 74 -146 Q104 -110 84 -68 Q-10 -44 -96 -62 Q-112 -74 -110 -100Z", SLATE) + ell(-20, -76, 60, 13, "#8E98B0", .5) + extra
    head = "".join(path(f"M{a * 14} -34 Q{a * 60} -34 {a * 84} -66 Q{a * 92} -88 {a * 74} -104 Q{a * 108} -96 {a * 108} -62 Q{a * 92} -14 {a * 20} -14Z", "#3A3A48") + path(f"M{a * 34} -12 Q{a * 62} -18 {a * 72} 4 Q{a * 50} 14 {a * 32} 4Z", SLATE_D) for a in (-1, 1))
    head += path("M-36 -28 Q0 -46 36 -28 Q42 10 30 40 Q0 62 -30 40 Q-42 10 -36 -28Z", SLATE) + ell(0, 34, 32, 22, "#AEB6C8") + ell(-12, 28, 5, 6, SLATE_D) + ell(12, 28, 5, 6, SLATE_D)
    if mood == "glad":
        head += stroke("M-26 -4 q8 -9 16 0 M10 -4 q8 -9 16 0", INK, 4) + stroke("M-14 42 q14 11 28 0", INK, 3.6)
    else:
        head += "".join(ell(a, -5, 10, 10, "#fff") + ell(a + look, -3, 5, 5, INK) + path(f"M{a - 12} -5 Q{a} -24 {a + 12} -5Z", SLATE_D, flat=True) for a in (-18, 18)) + stroke("M-13 48 q13 -10 26 0", INK, 3.6)
    return group(x, y, s, out + f'<g transform="translate(92 -138)">{head}</g>', flip)


# ---------------------------------------------------------------- the cage
def padlock(x: float, y: float, s: float = 1, shut: bool = True) -> str:
    return group(x, y, s, stroke("M-10 -4 V-18 Q-10 -32 1 -32 Q12 -32 12 -18 V-4" if shut else "M-10 -4 V-22 Q-10 -36 1 -36 Q12 -36 12 -24", "#5B6472", 6) + rect(-18, -6, 38, 32, MARI, 6) + ell(1, 7, 4.5, 4.5, INK) + stroke("M1 8 V16", INK, 4))


def cage(x: float, y: float, s: float, inside: str = "", door: str = "shut", front: str = "", lock: bool = True, lock_y: float = -52, shadow: bool = True) -> str:
    """The cage, 350 wide and 290 tall, bars 66 apart; the door is the right-hand two gaps.
    inside: drawn behind the bars (ground at y = -16). front: drawn over them. door: shut or open."""
    out = path("M-165 -270 H165 V-10 H-165Z", "#3A2A2E", flat=True).replace("/>", ' opacity=".28"/>') + stroke(" ".join(f"M{a} -262 V-20" for a in range(-132, 150, 66)), WOOD_D, 7, .55)
    out += rect(-178, -22, 356, 24, WOOD_D, 5) + inside
    xs = [-165, -99, -33, 33, 165] + ([99] if door == "shut" else [])
    out += stroke(" ".join(f"M{a} -266 V-12" for a in xs), WOOD_D, 14) + stroke(" ".join(f"M{a - 2} -264 V-14" for a in xs), WOOD, 8)
    if door == "shut":
        out += stroke("M40 -246 H158 M40 -32 H158", WOOD, 9)
    else:
        out += stroke("M165 -252 L262 -276 V0 L165 -28 M213 -262 V-14", WOOD_D, 14) + stroke("M165 -252 L262 -276 V0 L165 -28 M213 -262 V-14", WOOD, 8)
    out += rect(-184, -290, 368, 30, WOOD, 6) + rect(-184, -14, 368, 22, WOOD, 6) + stroke(" ".join(f"M{a - 9} -286 l18 22 M{a + 9} -286 l-18 22" for a in (-165, -33, 33, 165)), MARI, 5)
    return group(x, y, s, out + (padlock(33, lock_y) if lock else "") + front, shadow=shadow)


def grip(a: float = 33, y: float = -104) -> str:
    """Tiger's two paws holding the middle bars, drawn over them."""
    return "".join(ell(k * a, y, 18, 14, COAT) + stroke(f"M{k * a - 8} {y + 2} v9 M{k * a} {y + 3} v10 M{k * a + 8} {y + 2} v9", STRIPE, 3) for k in (-1, 1))


def bowl(x: float, y: float, s: float, col: str = TURQ) -> str:
    out = scallop(0, -46, 50, 22, 11, "#FFF7E0") + "".join(ell(a, b, 9, 6, c) for a, b, c in ((-24, -54, MARI), (4, -62, TERRA), (26, -52, LEAF_L)))
    return group(x, y, s, out + path("M-62 -46 H62 Q54 0 20 0 H-20 Q-54 0 -62 -46Z", col) + stroke("M-50 -30 Q0 -18 50 -30", "#FFE29A", 5) + stroke("M-16 -82 q-9 -11 0 -22 M14 -82 q-9 -11 0 -22", "#fff", 4, .8))


def lantern(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, ell(0, -34, 74, 74, "#FFD978", .22) + stroke("M-14 -60 Q0 -88 14 -60", INK, 4) + rect(-20, -62, 40, 58, TERRA, 6) + rect(-12, -52, 24, 38, "#FFE48F", 4) + path("M0 -48 Q12 -30 0 -20 Q-12 -30 0 -48Z", MARI_D, flat=True), shadow=False)


JUNGLE = [bush(40, 470, 1.2), bush(770, 460, 1.3, LEAF_D)]
CAGED: Arms = ((-28, -78), (28, -78))
SCRATCH: Arms = ((-36, -190), (42, -56))
POOR: Arms = ((-44, -164), (44, -160))
PLEAD: Arms = ((-9, -112), (9, -112))


def well(x: float, y: float) -> str:
    """A well-wheel hung with clay pots, seen from the side, pouring into a trough."""
    out = rect(-96, -40, 192, 60, TERRA, 8) + stroke("M-92 -18 H92 M-50 -38 V-18 M0 -38 V-18 M50 -38 V-18 M-24 -18 V16 M28 -18 V16", TERRA_D, 4)
    out += stroke("M-70 -40 V-170 M70 -40 V-170", WOOD_D, 13) + ell(0, -150, 82, 82, WOOD_D) + ell(0, -150, 66, 66, "#CDE8DA") + stroke("M-66 -150 H66 M0 -216 V-84 M-46 -196 L46 -104 M46 -196 L-46 -104", WOOD, 10) + ell(0, -150, 16, 16, MARI)
    for i in range(8):
        a = i * pi / 4 + .39
        out += group(92 * cos(a), -150 + 92 * sin(a), 1, path("M-9 -16 H9 L7 -9 Q22 0 14 14 Q0 22 -14 14 Q-22 0 -7 -9Z", TERRA) + stroke("M-13 4 H13", "#FFE29A", 3), shadow=False)
    return group(x, y, 1, out + stroke("M96 -128 Q122 -110 122 -46", "#7FD3DA", 12) + path("M92 -48 H168 L158 -8 H102Z", WOOD) + ell(130, -48, 38, 8, "#7FD3DA"))


# ---------------------------------------------------------------- pages
svg(1, "The Tiger, the Brahman and the Jackal",
    "A big orange tiger holds the bars of a wooden cage. On the left stands an old man with a white beard, a white shawl and a staff. On the right a small jackal in a turquoise scarf scratches his head.", DAY,
    [sun(400, 150, 120)] + land(380) + JUNGLE + [cage(400, 520, 1.12, tiger(0, -16, 1.1, "talk", 0, CAGED), front=grip()), brahman(116, 580, 1.36, "smile", ((-46, -100), (48, -84)), 3), jackal(684, 584, 1.4, "dizzy", SCRATCH, flip=True), swirl(598, 260, .9), swirl(770, 250, .7), marigold(250, 584, 14), marigold(520, 588, 12)])

svg(2, "Click!",
    "Close up, a cross tiger sits inside a wooden cage among big green leaves. He grips two of the bars and shakes them. A yellow padlock hangs on the door.", [(0, "#7CC6A0"), (1, "#E9F2BC")],
    [tree_top(90, 110, 1.1), tree_top(720, 90, 1.1)] + land(420, ("#3F9A6B", "#6FB25A", "#A9C95C")) + [cage(400, 562, 1.66, tiger(0, -16, 1.16, "roar", 0, CAGED), front=grip(33, -110)), word(400, 60, "RATTLE! RATTLE!", 46, rot=-3), stroke("M70 250 l-24 -10 M66 300 h-28 M70 350 l-24 12 M730 250 l24 -10 M734 300 h28 M730 350 l24 12", WHITE, 8), leaf(60, 540, 1.3, -30), leaf(752, 540, 1.3, 30)])

svg(3, "Along came a Brahman",
    "On a morning road an old man with a white beard, white clothes and a staff stops and looks round. Beyond him, at the edge of the trees, a tiger in a cage reaches one paw out through the bars.", DAWN,
    [sun(130, 100, 46), cloud(380, 90, .8)] + land(330, EARTHS) + [path("M-10 500 Q240 456 460 500 Q640 536 810 500 V590 Q640 616 440 584 Q220 550 -10 596Z", "#FBE6B4"), pipal(716, 420, .86), bush(420, 412, .8),
     cage(570, 482, .74, tiger(0, -16, 1.1, "talk", -5, ((-28, -78), (28, -78))), front=stroke("M-40 -96 Q-90 -130 -196 -126", COAT, 24) + stroke("M-110 -134 v18 M-140 -136 v18", STRIPE, 5) + ell(-204, -126, 18, 15, CREAM)),
     brahman(200, 578, 1.42, "smile", ((-48, -100), (50, -120)), 5), marigold(330, 584, 11), marigold(720, 578, 12)])

svg(4, "Big fat tears",
    "Very close, the tiger cries behind the bars. Big blue tears stream down his cheeks and make a puddle. The old man stands beside the cage with one hand on his heart and looks sad for him.", DAY,
    land(300) + [cage(270, 690, 2.0, tiger(0, -6, 1.1, "cry", 0, CAGED), front=grip(33, -108), lock=False), ell(300, 584, 190, 24, "#7FCFE6"), stroke("M190 580 q18 -7 36 0 M330 588 q18 -7 36 0", WHITE, 4, .8),
     *[path(f"M{a} {b} q12 18 0 26 q-12 -8 0 -26Z", "#4DB4D8") for a, b in ((170, 520), (372, 510), (410, 545), (138, 548))], brahman(676, 592, 1.62, "sad", ((-22, -120), (50, -92)), -4, staff=False)])

svg(5, "Out popped the tiger!",
    "The cage door hangs open and the tiger has leapt out with a huge grin. The old man jumps back with his arms up and his eyes wide.", NOON,
    [cloud(620, 80, .9)] + land(360) + [bush(40, 450, 1.1), cage(176, 500, .92, door="open", lock=False), padlock(300, 566, 1, False), tiger_walk(430, 500, 1.3, "happy", 5, rot=-9, leap=True),
     brahman(676, 580, 1.26, "oh", ((-56, -176), (56, -176)), -4, rot=9, staff=False), stroke("M560 586 L650 560", WOOD_D, 11)])

svg(6, "That's not fair!",
    "The tiger, very big, sits with a green leaf tied round his neck like a bib and licks his lips over the small old man. The old man looks up at him and holds his hands together.", [(0, "#F3A25C"), (1, "#FFE7AE")],
    [scallop(560, 250, 210, 210, 24, "#FFD98A", .08)] + land(400, EARTHS) + [tiger(280, 590, 2.35, "sly", 5, ((-26, -14), (62, -104)), bibbed=True), path("M284 296 q24 -2 22 20 q-14 12 -22 -4Z", "#E8697A"), brahman(640, 584, 1.12, "sad", PLEAD, -5, staff=False), bush(780, 440, 1)])

svg(7, "The pipal tree",
    "A tall pipal tree with heart-shaped leaves and a grumpy face on its trunk fills the page. Some of its branches are broken off. The old man stands small at its roots and looks up.", DAY,
    land(430) + [pipal(470, 566, 1.62, group(0, -116, .92, thing_face("grump", -6), shadow=False), h=196), stroke("M398 330 L330 372 M548 330 L622 356", "#94694A", 26), ell(326, 374, 10, 13, "#F0D3A0"), ell(626, 358, 10, 13, "#F0D3A0"),
     brahman(176, 582, 1.12, "sad", ((-46, -100), (52, -132)), 5), *[leaf(a, b, .9, r, LEAF) for a, b, r in ((300, 566, 80), (660, 560, -70), (724, 584, 40), (264, 420, 24))], stroke("M600 590 L690 574", "#94694A", 11)])

svg(8, "Round and round",
    "A grey buffalo with great curved horns walks along a round path, tied to a beam that turns a well-wheel hung with clay pots. Water pours out. The old man holds his staff and listens.", NOON,
    [sun(90, 90, 42)] + land(310, EARTHS) + [ell(410, 506, 360, 84, "#D79A57"), ell(410, 496, 250, 44, "#F3CC7E"), well(604, 452), brahman(110, 520, 1.14, "sad", ((-46, -100), (46, -92)), 5), stroke("M348 428 L560 330", WOOD_D, 16), stroke("M346 426 L558 328", WOOD, 9),
     buffalo(350, 584, 1.24, "grump", look=-4, extra=stroke("M36 -160 Q28 -120 44 -80", WOOD_D, 14) + stroke("M36 -160 Q28 -120 44 -80", MARI, 6)), stroke("M560 566 q40 -4 70 -18 M600 584 q50 -6 84 -26", WHITE, 7, .8)])

svg(9, "The road",
    "Seen from high up, a long pale road winds away between green and orange fields. It has a grumpy face, and footprints all over it. The old man tries to stand on one leg.", [(0, "#8CBF5A"), (1, "#8CBF5A")],
    [torn("M-20 -20 H350 Q250 120 300 230 Q120 330 -20 330Z", "#E9AE5E"), torn("M820 -20 H470 Q400 90 470 190 Q640 240 820 200Z", "#4FA57A"), torn("M820 230 Q640 250 620 380 Q640 520 820 560Z", "#F0A046"), prints(60, "#FFF3CF", .35),
     path("M400 -20 H452 Q380 90 470 190 Q700 330 640 620 H60 Q120 420 270 300 Q360 200 356 110 Q360 30 400 -20Z", "#F8DDA6", True),
     *[group(a, b, k, ell(0, 0, 9, 15, "#C99A5E") + ell(0, -20, 6, 6, "#C99A5E"), shadow=False, rot=r) for a, b, k, r in ((408, 60, .5, 20), (392, 100, .5, -5), (420, 150, .6, -20), (400, 196, .7, -30), (450, 236, .8, -30), (236, 402, .9, 24), (180, 470, 1, 14), (150, 560, 1.1, 10), (330, 270, .8, 24))],
     group(332, 446, 2.0, thing_face("grump", 6), shadow=False), brahman(560, 520, 1.12, "oh", ((-62, -128), (62, -128)), -5, one_leg=True, staff=False), bush(90, 230, .7), bush(740, 130, .8, LEAF_D), bush(752, 470, .8), *[marigold(a, b, 11) for a, b in ((60, 90), (180, 130), (610, 60), (700, 330), (740, 360))]])

svg(10, "As sad as a fish out of water",
    "The sun is setting, huge and gold. The old man trudges home with his head bent. A small jackal in a turquoise scarf pops up from behind a bush and waves.", SUNSET,
    [scallop(330, 330, 190, 190, 24, "#FFD45E", .07), ell(330, 330, 150, 150, "#FFE695")] + land(390, ("#9C4A5E", "#A85543", "#C9743F"), "#FFD98A") + [brahman(300, 566, 1.4, "sad", ((-50, -92), (30, -70)), 3, rot=6), jackal(610, 560, 1.3, "smile", ((-92, -160), (40, -60)), -5), bush(610, 590, 1.35, "#5D7A45"), tufts([(70, 540), (130, 580), (470, 560), (760, 530)], "#7A3E2C", 4)])

svg(11, "Oh, my poor brain!",
    "The jackal holds his head with both paws and looks dizzy. A big thought bubble shows what he is thinking: a buffalo squeezed inside the cage. The old man shuts his eyes and sighs.", [(0, "#F2A07A"), (1, "#FFE3A8")],
    land(430, ("#C9743F", "#DB9250", "#EDB765"), "#FFF3CF") + [scallop(300, 190, 236, 150, 18, "#FFFDF3", .09), ell(438, 352, 20, 15, "#FFFDF3"), ell(474, 382, 13, 10, "#FFFDF3"), cage(300, 304, .76, buffalo(-26, -16, 1.0, "grump"), shadow=False, lock=False),
     jackal(604, 582, 1.72, "dizzy", POOR), swirl(730, 230, 1), swirl(516, 262, .7), brahman(170, 588, 1.12, "shut")])

svg(12, "You have been AGES",
    "In the purple evening the tiger, with his leaf bib on, sharpens his claws on a stone beside the open cage, and sparks fly. The old man and the jackal come up the path. The old man's eyes are wide.", DUSK,
    [moon(700, 90, 32)] + land(350, ("#6B5B8E", "#4F7F6E", "#7FA05F")) + [cage(150, 480, .84, door="open", lock=False), path("M330 588 Q324 528 382 520 Q446 516 458 588Z", "#8A8FA6", True), tiger(272, 588, 1.45, "sly", -5, ((-78, -58), (24, -12)), flip=True, bibbed=True),
     stroke("M392 500 l12 -22 M412 506 l22 -14 M376 494 l-2 -24", "#FFE48F", 6), brahman(566, 566, 1.12, "oh", ((-46, -100), (44, -84)), -5), jackal(702, 580, 1.1, "wink", ((-42, -56), (42, -56)), -4)])

svg(13, "Who was in the cage?",
    "The jackal stands in the middle, dizzy, holding his head. On the left the tiger, in his leaf bib, frowns and points at himself. On the right the old man looks on in surprise.", DUSK,
    [stars()] + land(380, ("#54639A", "#3F7A78", "#6E9A62")) + [tree_top(70, 60, .9, True), tree_top(760, 50, .9, True), tiger(190, 584, 1.66, "cross", -6, ((-4, -84), (22, -12)), flip=True, bibbed=True), brahman(664, 588, 1.5, "oh", ((-46, -100), (46, -92)), -5),
     jackal(420, 592, 1.42, "dizzy", POOR), swirl(420, 258, 1, "#FFE29A"), swirl(330, 300, .7, "#FFE29A"), swirl(510, 296, .7, "#FFE29A")])

svg(14, "The cage came walking by",
    "Inside a giant thought bubble, a wooden cage strolls along on two legs in sandals. The old man looks down at a little tiger peeping out of the front of his shawl. The jackal sits below, dreaming it all up.", [(0, "#1FA39C"), (1, "#7ACBB4")],
    [prints(60, "#FFF3CF", .28), scallop(410, 250, 340, 206, 22, "#FFF6DA", .09), ell(196, 470, 22, 16, "#FFF6DA"), ell(166, 506, 14, 10, "#FFF6DA"), path("M196 404 Q400 380 640 404 Q560 436 410 438 Q260 436 196 404Z", "#F6C9A0"),
     stroke("M514 330 L494 398 M592 330 L622 394", SKIN, 17), ell(486, 404, 25, 9, TERRA_D), ell(634, 400, 25, 9, TERRA_D), cage(554, 346, .74), stroke("M700 180 l24 -8 M704 220 h26 M700 262 l24 8", TURQ, 7),
     brahman(286, 426, 1.36, "oh", ((-46, -88), (46, -88)), 0, staff=False, front=ell(0, -92, 44, 40, WHITE) + f'<g transform="translate(0 -100) scale(.62)">{tiger_head("smile")}</g>' + path("M-44 -88 Q0 -56 44 -88 Q40 -50 0 -50 Q-40 -50 -44 -88Z", WHITE) + stroke("M-43 -86 Q0 -56 43 -86", TURQ, 5)),
     jackal(96, 596, .82, "dizzy", SCRATCH)])

svg(15, "How did you get in?",
    "The tiger's huge face roars on the left, eyebrows down and mouth wide open. On the right the little jackal looks up at him and lifts one paw to ask a question.", [(0, "#8E3B52"), (1, "#EE8A4E")],
    [scallop(270, 290, 300, 290, 20, "#F6B02C", .1), scallop(270, 290, 262, 252, 20, "#F9C964", .1), torn("M-20 520 Q240 490 460 514 Q660 530 820 500 V640 H-20Z", "#5E7A4A"), group(270, 340, 4.1, tiger_head("roar", 6)), jackal(664, 580, 1.2, "scared", ((-40, -56), (66, -160)), -6),
     stroke("M520 250 l40 -14 M526 310 h44 M520 370 l38 14", WHITE, 9), word(640, 110, "GRRR!", 62, rot=6)])

svg(16, "CLICK!",
    "Under the stars the tiger sits inside the cage again with his chin up, looking very sure of himself. The jackal pushes the door shut and holds the yellow padlock. The old man throws both arms in the air.", NIGHT,
    [stars()] + land(400, DARKS, "#9FD0B0") + [cage(350, 552, 1.36, tiger(-66, -16, 1.12, "squint", 0, bibbed=True), lock=False), padlock(397, 366, 1.6), jackal(588, 586, 1.34, "sly", ((-134, -160), (-70, -84)), -6), brahman(92, 584, 1.1, "happy", ((-56, -176), (56, -176)), staff=False), word(560, 120, "CLICK!", 72, rot=-4)])

svg(17, "Oh",
    "The tiger looks out between the bars with round eyes and a small round mouth. Outside, the jackal rests one paw on the padlock, dangles a key from the other, and winks.", NIGHT,
    [moon(690, 110, 48), stars()] + land(430, DARKS, "#9FD0B0") + [cage(236, 660, 1.94, tiger(0, -10, .92, "oh", 4, ((-24, -60), (24, -60)), bibbed=True), front=padlock(132, -150, .9), lock=False),
     jackal(636, 586, 1.66, "wink", ((-60, -112), (74, -128)), -5, rot=-5, front=stroke("M74 -122 V-92", "#FFE29A", 3) + stroke("M74 -72 V-44 M74 -46 h11 M74 -56 h9", MARI, 6) + ell(74, -82, 11, 11, MARI) + ell(74, -82, 4.5, 4.5, "#2F7560"))])

svg(18, "Dinner for everybody",
    "By lantern light the tiger smiles inside the locked cage behind a huge steaming bowl of rice. The old man and the jackal stand outside, each with a small bowl of their own.", NIGHT,
    [moon(110, 100, 36), stars()] + land(390, DARKS, "#9FD0B0") + [pipal(760, 470, .9, dark=True), cage(238, 556, 1.26, tiger(-66, -16, 1.12, "happy", 0, ((-40, -40), (40, -40))) + bowl(-66, -16, 1.1), lock_y=-150), lantern(508, 578, 1.0),
     brahman(604, 582, 1.14, "happy", ((-28, -92), (28, -92)), staff=False, front=bowl(0, -80, .56, TERRA)), jackal(712, 590, 1.04, "happy", ((-26, -62), (26, -62)), front=bowl(0, -48, .54, MARI_D))])

svg(19, "Thank you, thank you, thank you",
    "In the pink morning the old man sweeps the smiling road with a broom. The jackal waters the smiling pipal tree from a clay pot. The buffalo rests in a pond, smiling, with a garland of marigolds.", DAWN,
    [sun(400, 96, 44)] + land(300) + [path("M250 330 Q330 330 300 400 Q200 480 60 640 H620 Q600 480 430 410 Q360 380 380 326Z", "#F8DDA6", True), group(262, 520, 1.3, thing_face("glad"), shadow=False), pipal(110, 440, .84, group(0, -120, .78, thing_face("glad"), shadow=False), h=210),
     jackal(222, 420, .74, "happy", ((-72, -88), (-40, -66)), front=group(-66, -80, 1.3, path("M-9 -16 H9 L7 -9 Q22 0 14 14 Q0 22 -14 14 Q-22 0 -7 -9Z", TERRA), rot=-70, shadow=False) + stroke("M-88 -76 Q-104 -60 -104 -14 M-86 -70 Q-96 -56 -94 -20", "#5FC3DA", 5)),
     ell(640, 430, 160, 44, "#3DB3BF"), buffalo(622, 468, .84, "glad", lying=True, extra="".join(marigold(a, b, 11) for a, b in ((40, -158), (34, -138), (36, -116), (44, -96), (56, -80)))), path("M484 424 Q640 444 798 424 Q800 474 640 474 Q482 474 484 424Z", "#3DB3BF"), stroke("M540 446 q18 -7 36 0 M660 452 q18 -7 36 0", WHITE, 4, .7),
     brahman(478, 590, .98, "happy", ((-46, -104), (-30, -76)), staff=False, front=stroke("M-24 -140 L-74 -20", WOOD_D, 7) + path("M-80 -30 L-62 -24 L-74 6 L-112 0Z", MARI)), stroke("M352 584 q-14 -10 -26 0 M356 562 q-14 -12 -28 -4", "#C99A5E", 5)])

svg(20, "The usual way",
    "At night the old man and the jackal stand on a branch of the pipal tree. The jackal holds a long string tied to the open cage door. Below them the tiger walks away and looks back with a smile.", NIGHT,
    [moon(610, 130, 60), stars()] + land(420, DARKS, "#9FD0B0") + [pipal(90, 580, 1.2, dark=True, h=330), stroke("M110 336 Q240 318 420 330", "#5B4438", 26), cage(330, 548, .62, door="open", lock=False),
     brahman(238, 336, .86, "smile", ((-42, -92), (52, -104)), 5, staff=False), jackal(352, 334, .84, "happy", ((-42, -56), (62, -98))), stroke("M404 252 Q486 300 492 378", "#FFE29A", 4), tiger_walk(640, 566, 1.0, "smile", -6)])
