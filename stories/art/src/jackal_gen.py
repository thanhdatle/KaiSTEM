#!/usr/bin/env python3
"""Generates the 13 flip-book SVGs for "Lion, Jackal and the Rock".

Usage: python3 jackal_gen.py <output-dir>

The cast is fixed: Lion (gold, russet mane), Jackal (slim, tawny, black-and-silver back, very big ears),
Baboon (grey-brown, long muzzle), Leopard (spots), Hare (sandy, black ear tips) and Tortoise (domed shell).
"""
import sys
from functools import partial
from math import cos, pi, sin

from paper import CHEEK, INK, beast_face, cloud, craft, ell, group, path, stroke, sun, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "jackal")
OCHRE, SAND, ROCK, ROCK_D, ROCK_L = "#CF7B45", "#E3A468", "#B9523A", "#8C3829", "#D9785A"
PINK, SAGE, SAGE_D, FLOWER = "#DE9C8E", "#93A67C", "#66805F", "#F07A2B"
EARTH, EARTH_D, WATER, MUD = "#9A5636", "#5E3024", "#4F9DB0", "#A9744E"
SADDLE, SILVER = "#3B3742", "#C3C0CB"
HOT = [(0, "#F6C98B"), (1, "#FCEBC8")]
DAY = [(0, "#79BFD3"), (1, "#F8E3C4")]
STORM = [(0, "#3F3563"), (1, "#9A86B4")]
DAWN = [(0, "#F0A9A0"), (1, "#FCE3BE")]
SUNSET = [(0, "#C4527A"), (.55, "#F28E54"), (1, "#FBD27E")]
TWILIGHT = [(0, "#33406F"), (1, "#C98BA0")]
NIGHT = [(0, "#161F48"), (1, "#4E5590")]
# coat, dark, light, half body width, head size
KINDS = {
    "lion": ("#E9AE4E", "#C6842F", "#F9DFA8", 48, 1),
    "leopard": ("#EDC468", "#6B4526", "#FFF3D6", 43, .95),
    "baboon": ("#8E8068", "#675B49", "#B8A98C", 43, .95),
    "hare": ("#CDA67C", "#9C7650", "#F6E7D2", 36, .9),
    "jackal": ("#D99A58", "#B27238", "#FBEBD3", 35, .92),
}
DOWN, HIPS, CHEER = ((-44, -50), (44, -50)), ((-46, -66), (46, -66)), ((-98, -186), (98, -186))
ROOF, DIG, LAUGH = ((-78, -252), (78, -252)), ((-26, -84), (26, -84)), ((-20, -66), (24, -58))


# ---------------------------------------------------------------- faces and heads
def face(mood: str, look: float = 0) -> str:
    """beast_face with three more moods: strain (pushing hard), cross and asleep."""
    if mood not in ("strain", "cross", "asleep"):
        return beast_face(mood, look)
    out = ell(-31, 14, 9, 7, CHEEK, .6 if mood == "strain" else .35) + ell(31, 14, 9, 7, CHEEK, .6 if mood == "strain" else .35)
    if mood == "strain":
        out += stroke("M-30 -15 L-12 -7 L-29 0 M30 -15 L12 -7 L29 0", INK, 4) + stroke("M-32 -26 L-10 -19 M32 -26 L10 -19", INK, 4)
        out += '<rect x="-17" y="21" width="34" height="15" rx="6" fill="#fff" stroke="#7A2630" stroke-width="3"/>' + stroke("M-8 22 V35 M0 22 V35 M8 22 V35 M-16 28.500 H16", "#7A2630", 1.6)
    elif mood == "cross":
        out += "".join(ell(a, -6, 9, 9, "#fff") + ell(a + look, -5, 5.5, 5.5, INK) for a in (-19, 19))
        out += stroke("M-32 -22 L-10 -14 M32 -22 L10 -14", INK, 5) + stroke("M-12 30 q12 -9 24 0", INK, 3.4)
    else:
        out += stroke("M-27 -6 q8 7 16 0 M11 -6 q8 7 16 0", INK, 3.6) + stroke("M-9 22 q9 7 18 0", INK, 3)
    return out + path("M-9 6 H9 Q7 15 0 17 Q-7 15 -9 6Z", INK)


def spiky(r1: float, r2: float, n: int, col: str) -> str:
    """A star-edged disc: one layer of a cut-paper mane."""
    pts = [(r * sin(pi * i / n), -r * cos(pi * i / n)) for i in range(2 * n) for r in ((r1 if i % 2 else r2),)]
    return path("M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts) + "Z", col)


def head(kind: str, mood: str = "happy", look: float = 0) -> str:
    """A head facing us, centred on (0, 0)."""
    coat, dark, light, _, _ = KINDS[kind]
    if kind == "jackal":
        out = "".join(path(f"M{a * 39} -8 Q{a * 60} -60 {a * 47} -98 Q{a * 16} -74 {a * 5} -34Z", coat) + path(f"M{a * 37} -24 Q{a * 49} -58 {a * 43} -82 Q{a * 23} -62 {a * 16} -36Z", "#7A4A3C", flat=True) for a in (-1, 1))
        out += path("M-45 -12 Q-38 -42 0 -42 Q38 -42 45 -12 Q38 24 14 42 Q0 50 -14 42 Q-38 24 -45 -12Z", coat)
        out += path("M-42 4 Q-22 0 0 10 Q22 0 42 4 Q34 28 13 41 Q0 48 -13 41 Q-34 28 -42 4Z", light, flat=True)
        return out + path("M-9 -41 L0 -16 L9 -41Z", SADDLE, flat=True) + face(mood, look)
    if kind == "hare":
        out = "".join(path(f"M{a * 6} -30 Q{a * 4} -118 {a * 24} -132 Q{a * 46} -110 {a * 32} -26Z", coat) + path(f"M{a * 15} -36 Q{a * 14} -96 {a * 24} -110 Q{a * 34} -90 {a * 25} -34Z", "#EDB7A5", flat=True)
                      + path(f"M{a * 11} -112 Q{a * 15} -128 {a * 24} -132 Q{a * 34} -124 {a * 36} -108 Q{a * 24} -116 {a * 11} -112Z", INK, flat=True) for a in (-1, 1))
        return out + ell(0, 0, 43, 39, coat) + ell(0, 20, 25, 17, light) + face(mood, look) + (path("M-6 24 H6 V32 H-6Z", "#fff", flat=True) if mood == "happy" else "")
    if kind == "baboon":
        out = path("M-40 -40 Q0 -72 40 -40 Q76 -8 58 40 Q30 34 0 46 Q-30 34 -58 40 Q-76 -8 -40 -40Z", dark) + ell(-50, 0, 11, 13, "#A98573") + ell(50, 0, 11, 13, "#A98573")
        out += ell(0, -8, 45, 40, coat) + path("M-36 -16 Q-18 -32 0 -20 Q18 -32 36 -16 Q34 6 27 14 Q36 50 0 54 Q-36 50 -27 14 Q-34 6 -36 -16Z", "#C79E88")
        return out + stroke("M-33 -20 Q-18 -30 0 -21 Q18 -30 33 -20", dark, 7) + f'<g transform="translate(0 4) scale(.94)">{face(mood, look)}</g>'
    out = spiky(88, 74, 15, "#9C4524") + spiky(73, 61, 15, "#C2662E") if kind == "lion" else ""
    out += "".join(ell(a * 34, -36, 16, 16, coat) + ell(a * 34, -36, 8.5, 8.5, "#E6918A") for a in (-1, 1)) + ell(0, 0, 48, 42, coat) + ell(0, 20, 27, 20, light)
    if kind == "leopard":
        out += "".join(ell(a, b, 4, 3.4, dark) for a, b in [(0, -33), (-14, -29), (14, -29), (-41, 4), (41, 4), (-37, 18), (37, 18)])
    return out + face(mood, look)


# ---------------------------------------------------------------- bodies
def tail(kind: str) -> str:
    coat, dark, light, _, _ = KINDS[kind]
    if kind == "hare":
        return ell(38, -22, 14, 14, light)
    if kind == "jackal":
        return stroke("M26 -26 Q70 -24 76 -66", coat, 21) + stroke("M75 -56 L77 -74", SADDLE, 21)
    tip = {"lion": "#9C4524", "leopard": dark}.get(kind, coat)
    return stroke("M36 -20 Q92 -12 88 -70", coat, 13) + stroke("M88 -62 L88 -76", tip, 20 if kind == "lion" else 13)


def stand(kind: str, x: float, y: float, s: float, mood: str = "happy", arms: tuple = DOWN, look: float = 0,
          front: str = "", flip: bool = False, rot: float = 0) -> str:
    """An animal up on its hind legs, facing us, about 200 units tall. arms: the two paw positions."""
    coat, dark, light, w, hs = KINDS[kind]
    out = ("" if s > 2 else tail(kind)) + stroke("M-19 -28 V-10 M19 -28 V-10", dark, 25) + ell(-23, -7, 22, 10, coat) + ell(23, -7, 22, 10, coat)
    body = "M{0:g} -122 Q{1:g} -56 {2:g} -20 Q0 -2 {3:g} -20 Q{4:g} -56 {5:g} -122Z"
    out += path(body.format(-w * .62, -w * 1.3, -w, w, w * 1.3, w * .62), SADDLE if kind == "jackal" else coat)
    if kind == "jackal":
        out += stroke("M-34 -84 l-3 10 M-37 -62 l-2 10 M-34 -42 l1 9 M34 -84 l3 10 M37 -62 l2 10 M34 -42 l-1 9", SILVER, 3) + path("M-15 -122 Q-32 -58 -26 -17 Q0 -6 26 -17 Q32 -58 15 -122Z", coat)
    out += ell(0, -62, w * .52, 38, light)
    if kind == "leopard":
        out += "".join(ell(a, b, 5, 4.4, dark) for a, b in [(-34, -88), (34, -88), (-42, -60), (42, -60), (-38, -34), (38, -34), (-29, -46), (29, -74)])
    for sgn, (hx, hy) in zip((-1, 1), arms):
        ex, ey = (sgn * 112, -168) if hy < -170 else (sgn * (w + 18), (-104 + hy) / 2 + 8)
        d = f"M{sgn * w * .62:g} -104 Q{ex:g} {ey:g} {hx} {hy}"
        out += stroke(d, dark, 23) + stroke(d, coat, 18)
    paws = "".join(ell(hx, hy, 14, 12, coat) + stroke(f"M{hx - 6} {hy - 10} v-5 M{hx} {hy - 11} v-5 M{hx + 6} {hy - 10} v-5", INK if kind == "jackal" else dark, 2.6) for hx, hy in arms)
    return group(x, y, s, out + f'<g transform="translate(0 -148) scale({hs})">{head(kind, mood, look)}</g>' + front + paws, flip, rot=rot)


def run(kind: str, x: float, y: float, s: float, mood: str = "happy", look: float = 0, flip: bool = False, rot: float = 0, walk: bool = False) -> str:
    """Lion or Jackal on four legs, heading right (flip: left), face turned to us. walk: tiptoeing."""
    coat, dark, light, _, hs = KINDS[kind]
    slim = kind == "jackal"
    if slim:
        out = stroke("M-70 -78 Q-112 -84 -128 -52", coat, 22) + stroke("M-124 -62 L-131 -44", SADDLE, 22)
    else:
        out = stroke("M-70 -80 Q-116 -100 -134 -66", coat, 13) + stroke("M-131 -73 L-137 -60", "#9C4524", 22)
    far, near = ("M-46 -56 L-34 -8 M44 -56 L66 -30", "M-54 -56 L-66 -8 M52 -56 L46 -8") if walk else ("M-50 -56 Q-72 -34 -102 -26 M52 -54 Q80 -40 106 -34", "M-44 -52 Q-54 -22 -84 -8 M42 -52 Q66 -24 92 -10")
    leg = 19 if slim else 21
    out += stroke(far, dark, leg) + stroke(near, coat, leg) + ell(0, -72, 78, 30 if slim else 35, coat) + ell(4, -56, 52, 11, light, .85)
    if slim:
        out += path("M-72 -80 Q-50 -103 0 -101 Q46 -103 64 -86 Q40 -66 0 -72 Q-44 -64 -72 -80Z", SADDLE) + stroke("M-48 -86 l12 -3 M-24 -90 l12 -1 M0 -84 l12 0 M22 -90 l12 1 M-34 -78 l12 -2", SILVER, 3.4)
        out += stroke("M52 -78 L74 -104", coat, 36)
    return group(x, y, s, out + f'<g transform="translate({78 if slim else 76} {-122 if slim else -112}) scale({hs * .88:.2f})">{head(kind, mood, look)}</g>', flip, rot=rot)


def lie(kind: str, x: float, y: float, s: float, mood: str = "asleep", flip: bool = False) -> str:
    """An animal curled up on the ground, chin on its paws, head on the right."""
    coat, dark, light, _, hs = KINDS[kind]
    out = ell(-30, -40, 78, 40, coat)
    if kind == "jackal":
        out += path("M-104 -50 Q-84 -84 -30 -82 Q16 -82 30 -62 Q-10 -48 -40 -54 Q-80 -44 -104 -50Z", SADDLE) + stroke("M-78 -62 l12 -4 M-54 -68 l12 -2 M-30 -62 l12 0 M-8 -68 l12 2", SILVER, 3.4)
    elif kind == "leopard":
        out += "".join(ell(a, b, 6, 5, dark) for a, b in [(-84, -48), (-62, -64), (-40, -50), (-20, -68), (-66, -34), (-6, -48)])
    tip = SADDLE if kind == "jackal" else "#9C4524" if kind == "lion" else dark
    out += stroke("M-98 -26 Q-104 -6 -56 -8", coat, 18) + stroke("M-62 -8 h10", tip, 18) + ell(20, -9, 24, 10, coat) + ell(76, -9, 24, 10, coat)
    return group(x, y, s, out + ell(48, -20, 26, 14, light) + f'<g transform="translate(48 -52) scale({hs * .9:.2f})">{head(kind, mood)}</g>', flip)


def tortoise(x: float, y: float, s: float, mood: str = "smile", flip: bool = False, load: str = "") -> str:
    """Tortoise from the side, heading right (flip: left)."""
    skin = "#A9A05C"
    out = stroke("M-42 -20 V-7 M34 -20 V-7", "#7F7841", 20) + stroke("M-70 -20 l-14 6", skin, 9) + path("M46 -34 Q78 -32 78 -62 Q80 -92 106 -92 Q134 -90 132 -66 Q128 -48 104 -46 Q92 -14 46 -14Z", skin)
    out += load + path("M-76 -20 Q-72 -98 0 -100 Q66 -98 70 -20Z", "#8A6233") + path("M-20 -88 L16 -88 L28 -58 L0 -40 L-32 -58Z M-42 -56 L-14 -34 L-20 -24 H-62 Q-60 -46 -42 -56Z M40 -56 L12 -34 L18 -24 H56 Q56 -46 40 -56Z", "#D8AE5C", flat=True)
    out += stroke("M-78 -20 H72", "#6B4A28", 10)
    out += stroke("M104 -74 q6 -7 12 0", INK, 3.6) if mood in ("happy", "asleep") else ell(110, -74, 7, 7, "#fff") + ell(112, -74, 4, 4, INK)
    return group(x, y, s, out + (path("M108 -62 Q120 -58 130 -64 Q126 -50 114 -52Z", "#7A2630", flat=True) if mood == "happy" else stroke("M110 -58 q10 5 19 -3", INK, 3)) + ell(100, -60, 5, 4, CHEEK, .5), flip)


# ---------------------------------------------------------------- the dry country
def mesa(x: float, y: float, w: float, h: float, col: str, cap: str) -> str:
    """A flat-topped hill."""
    return path(f"M{x - w * .8:g} {y} L{x - w * .52:g} {y - h * .7:g} L{x - w / 2:g} {y - h} H{x + w / 2:g} L{x + w * .52:g} {y - h * .7:g} L{x + w * .84:g} {y}Z", col) + path(f"M{x - w * .52:g} {y - h * .7:g} L{x - w / 2:g} {y - h} H{x + w / 2:g} L{x + w * .52:g} {y - h * .7:g} Q{x:g} {y - h * .58:g} {x - w * .52:g} {y - h * .7:g}Z", cap, flat=True)


def land(y: float = 400, far: str = PINK, mid: str = OCHRE, near: str = SAND, hills: tuple = ((150, 190, 110), (590, 250, 80))) -> list:
    out = [mesa(x, y + 20, w, h, far, "#F3C6B2" if far == PINK else mid) for x, w, h in hills]
    return out + [torn(f"M-20 {y} Q180 {y - 34} 390 {y + 4} Q600 {y + 26} 820 {y - 16} V640 H-20Z", mid), torn(f"M-20 {y + 66} Q240 {y + 34} 460 {y + 62} Q660 {y + 80} 820 {y + 46} V640 H-20Z", near)]


def aloe(x: float, y: float, s: float = 1, flip: bool = False) -> str:
    """Grey-green spiky leaves and tall orange flower spikes."""
    out = stroke("M-6 -30 Q-10 -110 -26 -150 M8 -30 Q14 -110 22 -176", "#7A5A3C", 6)
    out += "".join(path(f"M{a - 11} {b} Q{a - 15} {b - 34} {a} {b - 66} Q{a + 15} {b - 34} {a + 11} {b}Z", FLOWER) + stroke(f"M{a - 7} {b - 12} L{a + 6} {b - 18} M{a - 7} {b - 28} L{a + 5} {b - 34}", "#FFC46B", 3) for a, b in ((-26, -136), (22, -160)))
    leaves = ((-78, -40), (-62, -76), (-30, -98), (78, -40), (62, -76), (30, -98), (0, -84))
    return group(x, y, s, out + "".join(path(f"M-13 0 Q{a * .4 - 12:g} {b * .7:g} {a} {b} Q{a * .5 + 14:g} {b * .5:g} 13 0Z", SAGE if i % 2 else SAGE_D) for i, (a, b) in enumerate(leaves)), flip)


def thorn(x: float, y: float, s: float = 1, col: str = SAGE, col2: str = SAGE_D) -> str:
    """A flat-topped thorn tree."""
    out = stroke("M0 0 Q-6 -60 4 -96 M2 -80 Q-30 -116 -66 -138 M4 -90 Q30 -120 62 -142 M2 -90 V-140", "#6B4634", 13)
    return group(x, y, s, out + ell(-58, -146, 62, 20, col2) + ell(58, -150, 66, 21, col2) + ell(0, -166, 82, 25, col) + ell(-14, -173, 44, 9, "#fff", .14))


def overhang(under: float, reach: float, wall: float = 110, flip: bool = False, back: bool = True) -> str:
    """A red sandstone cliff on the left whose top sticks out as a roof as far as reach; under: the height of its underside."""
    out = torn(f"M-20 {under - 20} H{reach * .74:g} Q{reach * .6:g} 380 {reach * .52:g} 640 H-20Z", ROCK_D, ROCK_D) if back else ""
    out += torn(f"M-20 -30 H{reach - 40} Q{reach + 24} {under * .4:g} {reach} {under} L{wall + 50} {under + 4} Q{wall} {under + 30} {wall} 380 Q{wall - 14} 500 {wall + 20} 640 H-20Z", ROCK, "#F6D3B8")
    for i, k in enumerate((.26, .52, .78)):
        out += stroke(f"M-10 {under * k:g} Q{reach * .3:g} {under * k + 12:g} {reach * .6:g} {under * k - 4:g} T{reach - 26} {under * k + 2:g}", ROCK_L if i % 2 else ROCK_D, 7, .8)
    out += stroke(f"M-10 330 Q{wall * .5:g} 340 {wall - 22} 326 M-10 420 Q{wall * .5:g} 408 {wall - 24} 424 M-10 510 Q{wall * .5:g} 522 {wall - 14} 508", ROCK_L, 7, .8)
    return f'<g transform="translate(800 0) scale(-1 1)">{out}</g>' if flip else out


def pool(x: float, y: float, rx: float, ry: float, col: str = WATER) -> str:
    return ell(x, y, rx + 26, ry + 16, EARTH) + ell(x, y + 3, rx, ry, col) + stroke(f"M{x - rx * .6:g} {y - ry * .3:g} q24 -8 48 0 M{x + rx * .2:g} {y + ry * .5:g} q28 -8 56 0", "#fff", 4, .55)


def dots(pts: list, col: str, r: float = 7) -> str:
    return "".join(ell(a, b, r + (i % 3) * 2, r + (i % 2) * 2, col) for i, (a, b) in enumerate(pts))


def stars(pts: list) -> str:
    return "".join(ell(a, b, 3 + i % 2, 3 + i % 2, "#FFF7D6") for i, (a, b) in enumerate(pts))


def word(x: float, y: float, text: str, size: int = 44, col: str = "#7A2F1C", rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


def drops(pts: list, col: str = "#8FD0E6", w: float = 7) -> str:
    return stroke(" ".join(f"M{a} {b} l{c} {d}" for a, b, c, d in pts), col, w)


# ---------------------------------------------------------------- pages
svg(1, "Lion, Jackal and the Rock",
    "Lion stands on his hind legs under a huge red rock and pushes up at it with both front paws, eyes squeezed shut. Beside him Jackal, slim and tawny with very big ears, strolls off with a sly smile. A small tortoise looks on.", DAY,
    [sun(712, 84, 40)] + land(410, hills=((640, 170, 120),)) + [overhang(180, 590, 60), aloe(520, 470, .7), stand("lion", 300, 566, 1.5, "strain", ROOF),
     run("jackal", 628, 574, 1.25, "sly", -3, walk=True), tortoise(100, 582, .8)])

svg(2, "No water!",
    "Under a hot sun the ground is dry and cracked. Six animals stand in a row: Baboon, Leopard, Lion, Hare, Jackal and little Tortoise.", HOT,
    [sun(400, 110, 62)] + land(350, hills=((120, 190, 110), (680, 210, 90))) + [thorn(60, 420, .8, "#B9A878", "#978A60"),
     stroke("M40 566 L130 548 L210 580 L330 560 L420 584 L540 556 L640 580 L770 552 M130 548 L110 520 M210 580 L200 606 M330 560 L350 536 M420 584 L436 606 M540 556 L520 532 M640 580 L660 606", EARTH, 5),
     stand("baboon", 84, 530, .88, "sad"), stand("leopard", 218, 534, .92, "sad"), stand("lion", 366, 540, 1.1, "hmm"), stand("hare", 510, 532, .7, "sad"), stand("jackal", 624, 536, .92, "hmm"), tortoise(716, 588, .56)])

svg(3, "Dig, dig, dig!",
    "Lion, Leopard and Baboon stand in a big hole and dig with their paws, and red earth flies up. Hare digs at the edge, and Tortoise carries earth away on his shell.", DAY,
    [cloud(640, 76, .7)] + land(300, hills=((400, 260, 90),)) + [ell(400, 446, 330, 74, EARTH_D),
     *[stand(k, x, y, s, "happy", DIG, front=ell(0, -92, 30, 17, EARTH)) for k, x, y, s in (("leopard", 226, 596, 1.08), ("baboon", 574, 596, 1.06), ("lion", 400, 606, 1.24))],
     torn("M-20 640 V452 Q50 440 84 470 Q220 562 400 562 Q580 562 716 470 Q750 440 820 452 V640Z", SAND),
     dots([(306, 300), (330, 250), (492, 290), (470, 236), (140, 330), (660, 330), (650, 270), (160, 280), (520, 220), (290, 216)], EARTH, 8),
     stand("hare", 716, 566, .8, "happy", DIG, front=ell(0, -92, 24, 15, EARTH)), tortoise(124, 576, .82, "happy", True, load=ell(0, -100, 46, 26, EARTH) + ell(-10, -118, 22, 14, "#B56A45"))])

svg(4, "My lovely nails",
    "Jackal leans on a rock beside an orange-flowered aloe, holds up one paw and admires his nails. Far behind him, Lion, Leopard and Baboon are digging in the hole.", DAY,
    [sun(110, 90, 38)] + land(330, hills=((300, 200, 90),)) + [ell(190, 400, 130, 26, EARTH_D), stand("leopard", 120, 446, .46, "happy", DIG), stand("baboon", 262, 446, .46, "happy", DIG), stand("lion", 190, 452, .52, "happy", DIG),
     path("M40 402 Q110 432 190 432 Q270 432 340 402 L356 470 H26Z", SAND, flat=True), dots([(90, 340), (150, 316), (236, 322), (292, 336)], EARTH, 5),
     aloe(722, 480, 1.5), path("M500 590 Q490 440 570 410 Q680 380 740 440 Q800 490 840 620 H500Z", ROCK, True), stroke("M530 500 Q620 470 790 500 M520 548 Q640 524 806 552", ROCK_D, 6, .8),
     stand("jackal", 470, 582, 1.8, "sly", ((-92, -140), (62, -70)), -5, rot=7), stroke("M262 246 l-14 -8 M284 220 l-6 -16 M310 214 l4 -16", "#FFF6D8", 6)])

svg(5, "Here comes the rain!",
    "Dark violet clouds pour with rain. The hole is filling with blue water, and Leopard, Lion, Baboon and Hare dance around it with their paws in the air while Tortoise smiles.", STORM,
    [mesa(620, 380, 220, 100, "#6D5A86", "#8671A0"), torn("M-20 -30 H820 V120 Q700 176 580 128 Q470 180 340 132 Q210 184 100 134 Q40 160 -20 130Z", "#4B3F70", "#BBAFD6"), torn("M-20 -30 H820 V56 Q690 104 560 62 Q400 110 250 60 Q120 100 -20 62Z", "#332A55", "#9D8FC0"),
     torn("M-20 370 Q200 336 420 366 Q640 386 820 352 V640 H-20Z", "#8B5A5E"), torn("M-20 440 Q240 412 460 436 Q660 450 820 420 V640 H-20Z", "#B0705A"),
     drops([(a, b, -10, 34) for a, b in ((40, 190), (120, 250), (190, 170), (300, 210), (420, 180), (500, 240), (600, 180), (690, 230), (770, 180), (60, 330), (330, 290), (560, 320), (740, 320), (240, 330), (440, 300), (20, 270), (210, 262), (410, 236), (620, 262), (780, 262), (560, 226), (90, 158), (350, 170), (660, 150))], "#C9DDF2", 5),
     stand("leopard", 116, 478, .88, "happy", CHEER, rot=-6), stand("lion", 312, 452, 1.0, "happy", CHEER, rot=3), stand("baboon", 522, 456, .84, "happy", CHEER, rot=-3), stand("hare", 690, 484, .74, "happy", CHEER, rot=7),
     pool(350, 528, 270, 50), stroke("M220 520 q16 -7 32 0 M330 548 q16 -7 32 0 M470 516 q16 -7 32 0 M540 540 q16 -7 32 0", "#fff", 4, .7), tortoise(728, 584, .62, "happy", True)])

svg(6, "Splish, splash, splosh!",
    "In the pink morning, Jackal splashes in the middle of the water hole with both paws up, and brown mud flies everywhere. Lion stands on the bank and frowns at him.", DAWN,
    [sun(690, 110, 40)] + land(330, hills=((480, 230, 90),)) + [thorn(330, 384, .7), pool(450, 498, 310, 74, MUD), stand("lion", 122, 510, 1.02, "cross", HIPS, 4), stand("jackal", 470, 556, 1.45, "happy", ((-92, -172), (92, -172))),
     path("M141 501 A310 74 0 0 0 759 501 Q450 512 141 501Z", MUD, flat=True), stroke("M390 512 Q470 532 550 512 M360 530 Q470 556 580 530", "#E3BE97", 5), stroke("M180 520 q24 -8 48 0 M640 520 q28 -8 56 0", "#E3BE97", 4),
     path("M352 508 L322 440 L356 468 L352 412 L384 462 L396 508Z M588 508 L618 440 L584 468 L588 412 L556 462 L544 508Z", "#C08C62"), dots([(300, 380), (262, 350), (640, 380), (686, 356), (330, 330), (620, 326), (240, 420), (706, 420), (680, 300)], "#8A5636", 8), word(470, 128, "SPLASH!", 56, rot=-3)])

svg(7, "Run, Jackal, run!",
    "Jackal races up a stony path below tall red cliffs, looking back with wide eyes. Lion bounds after him, and puffs of dust fly up behind.", DAY,
    [torn("M-20 210 L90 196 L112 130 H300 L330 200 L420 188 L440 90 H640 L668 40 H820 V640 H-20Z", ROCK, "#F6D3B8"), stroke("M-10 270 Q180 250 360 268 T810 200 M120 176 H296 M452 140 Q560 128 800 118 M-10 330 Q240 306 420 322 T810 264", ROCK_L, 8, .75), stroke("M-10 300 Q200 282 380 296 T810 232 M460 176 Q600 160 800 160", ROCK_D, 7, .75),
     torn("M-20 500 Q300 480 820 350 V640 H-20Z", OCHRE), torn("M-20 600 Q360 590 820 470 V640 H-20Z", SAND), aloe(760, 596, .72), aloe(60, 504, .55, True),
     run("lion", 214, 574, 1.18, "cross", 4, rot=-8), run("jackal", 566, 500, 1.08, "oh", -4, rot=-11), *[ell(a, b, r, r * .8, "#F8DFC0", .85) for a, b, r in ((56, 566, 20), (30, 540, 14), (404, 516, 17), (382, 494, 12), (430, 534, 11))]])

svg(8, "Help! The rock!",
    "Under a great overhanging rock, Jackal stands on tiptoe with both paws against the stone roof and shouts. Lion runs in from the left and stares up at it.", DAY,
    [cloud(130, 80, .7)] + land(390, hills=((130, 180, 100),)) + [overhang(190, 560, 70, flip=True), stand("jackal", 560, 566, 1.45, "oh", ROOF, -4), run("lion", 190, 578, 1.2, "oh", 4), word(154, 262, "HELP!", 60, rot=-6)])

svg(9, "Push! Push!",
    "Close up, Lion pushes the rock with both paws. His eyes are squeezed shut, his teeth are gritted and drops of sweat fly off. Behind him, small Jackal tiptoes away with a sly smile.", DAWN,
    land(400, hills=((690, 150, 110),)) + [overhang(120, 850, 40, back=False), run("jackal", 672, 516, .8, "sly", -4, walk=True), stand("lion", 310, 752, 2.5, "strain", ROOF),
     drops([(50, 262, -20, -12), (44, 306, -24, 0), (582, 262, 20, -12), (588, 306, 24, 0), (56, 220, -14, -18), (572, 220, 14, -18)], "#6FC0DD", 9)])

svg(10, "Let go and see",
    "The sun is setting. Lion, looking tired, still holds up the great red rock. Tortoise has come along the path and looks up at him.", SUNSET,
    [ell(590, 336, 74, 74, "#FFE08A")] + land(380, "#A8506A", "#A6503F", "#C8744A", ()) + [overhang(230, 480, 70), stand("lion", 290, 560, 1.3, "sad", ROOF, 5), thorn(740, 440, .7, "#7C6A5C", "#5F4F4C"), tortoise(626, 578, 1.35, "smile", True)])

svg(11, "It never was falling!",
    "In the evening light Lion has let go of the rock, and it stays exactly where it is. Lion holds his tummy and laughs, and Baboon, Leopard, Hare and Tortoise laugh with him.", TWILIGHT,
    [ell(716, 90, 36, 36, "#FFF3C4"), stars([(600, 60), (650, 170), (770, 190), (560, 130)])] + land(390, "#7C6590", "#8E4E58", "#B56C5C", ((690, 180, 90),)) + [overhang(130, 520, 50),
     stand("lion", 300, 540, 1.3, "happy", LAUGH, rot=-4), stand("baboon", 128, 566, .96, "happy", LAUGH, rot=5), stand("leopard", 472, 552, 1.0, "happy", LAUGH, rot=6), stand("hare", 612, 548, .84, "happy", LAUGH, rot=-5), tortoise(738, 584, .58, "happy", True), word(630, 270, "Ha ha ha!", 46, rot=-5)])

svg(12, "Jackal digs",
    "In the sunshine Jackal digs hard at the edge of the water hole, and earth flies up around him. Lion and Tortoise watch him and smile.", DAY,
    [cloud(560, 80, .8), sun(100, 90, 38)] + land(320, hills=((420, 220, 90),)) + [thorn(724, 400, .95), pool(210, 436, 180, 42), stand("lion", 650, 520, 1.12, "happy", HIPS, -4), ell(400, 512, 150, 40, EARTH_D),
     stand("jackal", 400, 606, 1.4, "smile", DIG, front=ell(0, -92, 34, 18, EARTH)), path("M236 506 Q300 556 400 556 Q500 556 564 506 L590 640 H210Z", SAND, flat=True), stroke("M250 518 Q310 557 400 557 Q490 557 550 518", EARTH, 8),
     dots([(286, 400), (262, 350), (310, 310), (520, 400), (540, 344), (500, 300), (244, 420), (560, 420)], EARTH, 8), tortoise(110, 586, .86, "happy")])

svg(13, "Goodnight, rock",
    "Under a sky full of stars the animals sleep around the water hole: Lion, Jackal, Leopard, Baboon, Hare and Tortoise. The moon shines in the water, and far away the big red rock stands all by itself.", NIGHT,
    [stars([(50, 70), (130, 130), (210, 50), (300, 110), (390, 60), (470, 140), (540, 50), (740, 60), (770, 160), (350, 180), (90, 210), (690, 200), (250, 190), (590, 170)]), ell(640, 100, 42, 42, "#FFF3C4"),
     path("M60 350 V290 Q50 236 110 230 H290 Q316 244 296 262 L176 270 Q160 300 172 350Z", "#7E4657", True), stroke("M74 296 Q110 304 160 294 M80 254 Q180 260 286 248", "#A86470", 5),
     torn("M-20 330 Q200 306 420 332 Q620 350 820 322 V640 H-20Z", "#5A4A73"), torn("M-20 396 Q240 370 460 392 Q660 406 820 380 V640 H-20Z", "#7A5570"), thorn(740, 380, .8, "#4E6A72", "#3B525F"),
     stand("baboon", 400, 436, .72, "asleep", LAUGH), stand("hare", 520, 436, .6, "asleep", LAUGH), lie("leopard", 128, 440, .84), pool(440, 490, 176, 40, "#33639A"), ell(480, 494, 34, 9, "#FFF3C4", .9),
     lie("lion", 170, 580, 1.0), lie("jackal", 662, 582, 1.0, flip=True), tortoise(690, 464, .62, "asleep", True)])
