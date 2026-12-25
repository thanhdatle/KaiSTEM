#!/usr/bin/env python3
"""Generates the 13 flip-book SVGs for "The Ugly Duckling".

Usage: python3 duckling_gen.py <output-dir>

The cast is fixed: Mama duck is brown with a blue wing patch, there are always FIVE yellow ducklings,
and the hero grows page by page: grey fluff, lanky grey, half white, nearly white, swan.
Three white swans fly over in autumn, and the same three are on the lake in spring.
"""
import sys
from functools import partial
from typing import NamedTuple

from paper import BEASTS, CHEEK, INK, LIP, beast, cloud, craft, ell, group, path, person, rect, stroke, sun, torn, tufts, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "duckling")
BEASTS["cat"] = ("#E39A4C", "#B26A28", "#FFF1DC", "#F2B8A0", "point")
ORANGE, YELLOW, YELLOW_D = "#EE9433", "#F9D44E", "#E8B22E"
BARK, BEAM = "#6B4A38", "#7A4434"
THATCH, THATCH_D = "#D3AE68", "#9C7638"
SUMMER = [(0, "#7CC6DE"), (1, "#F7F3CF")]
DUSK = [(0, "#6C6BA8"), (.55, "#E59BA0"), (1, "#FBD9A8")]
AUTUMN = [(0, "#E8894A"), (.6, "#F8C978"), (1, "#FCE9B8")]
WINTER = [(0, "#8FA9D0"), (1, "#E9F0F8")]
SPRING = [(0, "#9AD3EA"), (1, "#FDEFF0")]
EVENING = [(0, "#F1A08E"), (.6, "#FBD0A6"), (1, "#FDEBC4")]


class Look(NamedTuple):
    """The hero's colours at one age. patches: grey fluff still showing on a whiter body."""
    body: str
    wing: tuple
    neck: str
    beak: str
    patches: str = ""


LANKY = Look("#A3A8B7", ("#747A8E", "#868C9E", "#9399AA"), "#A3A8B7", "#5B5D70")
HALF = Look("#E6E8EF", ("#8F95A7", "#C3C8D4", "#F3F5F9"), "#B4B9C6", "#8E6F6C", "#A3A8B7")
NEARLY = Look("#FBFBFD", ("#C9CFDC", "#E3E8F1", "#FFFFFF"), "#E4E7EE", "#DE8A4E", "#C2C7D3")
SWAN = Look("#FFFFFF", ("#CBD7E8", "#E0E8F3", "#F6F9FD"), "#FFFFFF", ORANGE)


# ---------------------------------------------------------------- birds
def lap(w: float, col: str) -> str:
    """Water closing over the bottom of a floating bird, with a white ripple. w: half its width."""
    return (path(f"M{-w} -7 Q{-w * .75:g} -15 {-w * .5:g} -9 T0 -9 T{w * .5:g} -9 T{w} -7 Q{w * .7:g} 12 0 13 Q{-w * .7:g} 12 {-w} -7Z", col, flat=True)
            + stroke(f"M{-w} -7 Q{-w * .75:g} -15 {-w * .5:g} -9 T0 -9 T{w * .5:g} -9 T{w} -7", "#FFFFFF", 3, .8) + stroke(f"M{-w * .6:g} 7 Q0 15 {w * .7:g} 6", "#FFFFFF", 2.4, .5))


def eye(x: float, y: float, r: float = 5, shut: bool = False) -> str:
    if shut:
        return stroke(f"M{x - r} {y} q{r} {r} {2 * r} 0", INK, 3)
    return ell(x, y, r, r, INK) + ell(x + r * .35, y - r * .4, r * .36, r * .36, "#fff")


def chick(x: float, y: float, s: float, grey: bool = False, talk: bool = False, swim: str = "", flip: bool = False, sad: bool = False) -> str:
    """A fluffy duckling from the side, facing right, 95 tall; grey: the big one, with a longer neck."""
    col, dark, beak = ("#A9AEBC", "#858B9E", "#55576A") if grey else (YELLOW, YELLOW_D, ORANGE)
    hy = -80 if grey else -68
    out = "" if swim else stroke("M-8 -8 V-1 h12 M12 -8 V-1 h12", beak, 5)
    out += path("M-30 -38 L-56 -54 Q-52 -30 -34 -18Z", dark) + ell(0, -32, 40, 27, col)
    out += path(f"M4 -40 L6 {hy} H40 L36 -30Z", col, flat=True) + ell(-2, -22, 26, 13, "#fff", .22)
    out += path("M12 -42 Q-14 -54 -36 -36 Q-26 -32 -28 -26 Q-18 -26 -16 -19 Q8 -18 12 -42Z", dark)
    if talk:
        out += path(f"M44 {hy - 5} Q58 {hy - 18} 70 {hy - 14} Q62 {hy - 2} 44 {hy + 2}Z M44 {hy + 4} Q58 {hy + 6} 64 {hy + 15} Q50 {hy + 16} 42 {hy + 9}Z", beak)
    else:
        out += path(f"M44 {hy - 6} Q58 {hy - 5} 70 {hy + 3} Q58 {hy + 13} 43 {hy + 9}Z", beak)
    out += ell(24, hy, 25, 23, col) + stroke(f"M18 {hy - 22} q-4 -9 -11 -10 M23 {hy - 23} q0 -9 -5 -14", dark, 3.6)
    out += eye(32, hy - 4, 5.4) + ell(24, hy + 9, 6.5, 4.6, CHEEK, .5) + (stroke(f"M24 {hy - 11} l13 -5", dark, 3) if sad else "")
    return group(x, y, s, out + (lap(54, swim) if swim else ""), flip, shadow=not swim)


def duck(x: float, y: float, s: float, col: str = "#BC8457", dark: str = "#8F5C39", patch: str = "#3E78B5", swim: str = "", talk: bool = False, flip: bool = False, legs: bool = True) -> str:
    """A grown duck from the side, facing right, about 140 tall. The default colours are Mama's."""
    out = "" if swim or not legs else stroke("M-10 -6 V12 h16 M16 -6 V12 h16", ORANGE, 7)
    out += path("M-96 -76 Q-74 -56 -50 -60 Q-10 -78 18 -74 Q32 -86 30 -112 L74 -108 Q68 -78 78 -52 Q82 -2 20 0 H-30 Q-84 -6 -96 -76Z", col)
    out += path("M30 -50 Q-20 -76 -84 -58 Q-76 -48 -66 -48 Q-66 -36 -50 -34 Q-46 -22 -26 -22 Q22 -14 30 -50Z", dark)
    out += path("M-16 -42 L-60 -46 Q-58 -36 -46 -33 L-14 -30Z", patch, flat=True) + stroke("M16 -46 Q0 -56 -20 -54 M12 -36 Q4 -42 -6 -42", col, 3.4)
    if talk:
        out += path("M72 -122 Q90 -136 108 -130 Q98 -116 72 -113Z M72 -111 Q90 -108 98 -98 Q82 -96 70 -104Z", ORANGE)
    else:
        out += path("M72 -124 Q92 -120 110 -110 Q94 -100 70 -104Z", ORANGE)
    out += ell(52, -116, 28, 26, col) + eye(60, -121, 5.6) + ell(50, -105, 7, 5, CHEEK, .5)
    return group(x, y, s, out + (lap(98, swim) if swim else ""), flip, shadow=not swim)


def folded(cols: tuple) -> str:
    """A closed wing: three overlapping layers of paper feathers."""
    return (path("M40 -66 Q-20 -88 -116 -70 Q-108 -58 -94 -57 Q-98 -46 -78 -44 Q-80 -32 -60 -30 Q-10 -14 30 -34Z", cols[0])
            + path("M42 -68 Q-10 -88 -74 -66 Q-68 -52 -52 -52 Q-54 -39 -34 -39 Q0 -26 32 -40Z", cols[1])
            + path("M44 -68 Q10 -84 -32 -66 Q-28 -52 -10 -52 Q-8 -42 10 -42 Q38 -42 44 -68Z", cols[2]))


def spread(x: float, y: float, cols: tuple, a0: float, a1: float, ln: float = 170) -> str:
    """An open wing: a fan of long feathers with shorter ones on top, from angle a0 to a1 (0 is straight up)."""
    out = ""
    for count, size, wide, col in ((8, 1, 17, cols[0]), (7, .74, 16, cols[1]), (5, .46, 14, cols[2])):
        for i in range(count):
            a, tall = a0 + (a1 - a0) * i / (count - 1), ln * size * (.78 + .22 * i / (count - 1))
            out += f'<g transform="rotate({a:g})">' + path(f"M-5 0 Q{-wide} {-tall * .7:g} 0 {-tall:g} Q{wide} {-tall * .7:g} 5 0Z", col) + "</g>"
    return f'<g transform="translate({x:g} {y:g})">{out}{ell(0, 0, 13, 12, cols[2])}</g>'


def swan(x: float, y: float, s: float, look: Look = SWAN, k: float = 1, bow: bool = False, wings: bool = False, swim: str = "", flip: bool = False, shut: bool = False) -> str:
    """The hero (or any swan) from the side, facing right. k: neck length (.4 lanky, 1 grown).
    bow: head bent down to the water. wings: both wings thrown open."""
    def up(v: float) -> str:
        return f"{-70 + (v + 70) * k:g}"
    out = spread(26, -66, look.wing, 6, 50, 176) if wings else ""
    out += "" if swim else stroke("M-14 -6 V20 h20 M22 -6 V20 h20", "#4A4A58", 8)
    out += path("M-128 -84 Q-96 -56 -66 -66 Q-20 -98 40 -86 Q96 -74 94 -38 Q88 0 20 0 H-40 Q-104 -4 -128 -84Z", look.body)
    if bow:
        out += path("M34 -84 C52 -132 78 -186 128 -184 C170 -180 182 -138 176 -104 L146 -100 C148 -128 142 -146 126 -146 C108 -142 108 -92 84 -34 Q50 -44 34 -84Z", look.neck)
        head = '<g transform="translate(160 -96) rotate(62)">'
    else:
        out += path(f"M30 -82 C64 {up(-92)} 68 {up(-118)} 58 {up(-148)} C42 {up(-192)} 64 {up(-236)} 104 {up(-234)} L112 {up(-196)} C82 {up(-196)} 86 {up(-168)} 96 {up(-144)} C114 {up(-100)} 106 -56 84 -34 Q50 -44 30 -82Z", look.neck)
        head = f'<g transform="translate(108 {up(-214)})">'
    head += path("M18 -10 Q40 -6 58 6 Q42 16 16 12Z", look.beak) + path("M14 -13 Q24 -14 28 -7 L18 3Z", "#3A3440", flat=True) + ell(0, 0, 26, 21, look.neck)
    out += head + eye(9, -4, 5.2, shut) + ell(0, 9, 7, 4.6, CHEEK, .5) + stroke("M20 9 q-4 5 -9 4", LIP, 2.2) + "</g>"
    if look.patches:
        out += "".join(ell(a, b, r, r * .7, look.patches) for a, b, r in ((66, -50, 13), (50, -24, 12), (-70, -20, 12), (10, -14, 11), (78, -30, 8)))
    out += spread(-6, -62, look.wing, -78, -14, 190) if wings else folded(look.wing)
    return group(x, y, s, out + (lap(122, swim) if swim else ""), flip, shadow=not swim)


def fly(x: float, y: float, s: float, rot: float = 0, high: bool = True) -> str:
    """A white swan in flight to the right, neck stretched out."""
    w = SWAN.wing
    out = spread(30, -10, (w[0],) * 3, 12, 48, 130) if high else ""
    out += path("M-128 4 Q-70 -22 0 -26 Q56 -28 92 -18 Q146 -16 176 -22 L180 2 Q130 6 88 14 Q30 34 -40 18 Q-86 14 -128 4Z", SWAN.body)
    out += path("M190 -18 Q210 -12 222 -2 Q206 4 188 2Z", ORANGE) + ell(180, -10, 18, 14, SWAN.body) + eye(185, -13, 3.8)
    return group(x, y, s, out + (spread(24, -8, w, -64, -4, 170) if high else spread(24, 0, w, -150, -100, 160)), rot=rot)


def hen(x: float, y: float, s: float, flip: bool = False) -> str:
    """A red-brown hen facing right, beak open."""
    out = stroke("M-8 -14 V-2 h12 M10 -14 V-2 h12", ORANGE, 4) + path("M-24 -40 L-54 -68 Q-46 -48 -58 -46 Q-46 -36 -50 -24 L-22 -20Z", "#8E4527")
    out += ell(24, -82, 6, 8, "#D4392E") + ell(34, -82, 6, 8, "#D4392E") + ell(-2, -34, 36, 26, "#C46B3C") + path("M10 -34 Q14 -78 30 -78 Q50 -74 42 -40Z", "#C46B3C", flat=True)
    out += path("M14 -40 Q-6 -54 -30 -38 Q-20 -32 -20 -26 Q8 -18 14 -40Z", "#8E4527") + path("M42 -70 L60 -72 L44 -62Z M42 -60 L56 -54 L41 -54Z", "#F0B040", flat=True)
    return group(x, y, s, out + eye(33, -66, 4.2) + ell(40, -47, 4, 8, "#D4392E"), flip)


def turkey(x: float, y: float, s: float, flip: bool = False) -> str:
    """A turkey with his tail fanned out, facing right."""
    out = "".join(f'<g transform="translate(-26 -70) rotate({a})">' + path("M-8 0 L-19 -96 Q0 -124 19 -96 L8 0Z", c) + path("M-17 -92 Q0 -118 17 -92 Q0 -82 -17 -92Z", "#F1D9A2", flat=True) + "</g>"
                  for a, c in zip(range(-84, 60, 20), ("#7E4A34", "#9C5F3E") * 4))
    out += stroke("M-12 -10 V0 h16 M18 -10 V0 h16", "#D98B5A", 6) + ell(6, -56, 52, 46, "#5C3A34") + path("M20 -60 Q-10 -84 -40 -58 Q-28 -52 -28 -42 Q-14 -42 -10 -32 Q18 -34 20 -60Z", "#8A5744")
    out += path("M26 -70 Q30 -110 48 -136 L72 -124 Q60 -96 60 -60Z", "#8FB4CC") + path("M80 -132 L106 -122 L80 -114Z", "#F0B040") + ell(64, -130, 22, 19, "#8FB4CC")
    return group(x, y, s, out + path("M78 -122 Q92 -108 82 -84 Q70 -92 72 -118Z", "#D4392E") + eye(68, -134, 5) + stroke("M58 -146 l18 5", INK, 3.4), flip)


# ---------------------------------------------------------------- plants, water, farm
def leaf(x: float, y: float, s: float, rot: float, a: str = "#4E9A57", b: str = "#6DB565") -> str:
    """A big burdock leaf, folded down the middle in two tones."""
    return group(x, y, s, path("M0 0 Q-70 -50 -52 -118 Q-36 -164 0 -190Z", a) + path("M0 0 Q70 -50 52 -118 Q36 -164 0 -190Z", b) + stroke("M0 14 V-180 M0 -50 L-34 -84 M0 -50 L34 -84 M0 -96 L-28 -126 M0 -96 L28 -126", "#D7EBB4", 3), rot=rot)


def reeds(x: float, y: float, s: float = 1, col: str = "#4F8E5B", dark: str = "#37704C", head: str = "#7C4E33", flip: bool = False) -> str:
    """A clump of paper reeds with brown bulrush heads."""
    out = path("M-30 0 Q-44 -120 -84 -190 Q-34 -130 -14 0Z M16 0 Q34 -130 82 -170 Q48 -100 34 0Z", dark) + stroke("M-14 0 Q-16 -120 -22 -214 M20 0 Q22 -100 30 -176", dark, 5)
    out += stroke("M-22 -206 L-25 -252 M30 -168 L34 -210", head, 17) + path("M-12 0 Q-4 -150 4 -240 Q16 -130 14 0Z M-40 0 Q-54 -70 -100 -104 Q-46 -84 -24 0Z M28 0 Q50 -60 92 -90 Q58 -50 46 0Z", col)
    return group(x, y, s, out, flip)


def lily(x: float, y: float, s: float = 1, bloom: str = "") -> str:
    out = path("M0 0 L46 -13 Q60 6 20 16 Q-34 20 -54 4 Q-56 -14 -10 -17 Q16 -18 30 -15Z", "#4E9A6B")
    if bloom:
        out += "".join(f'<g transform="translate(-10 -4) rotate({a})">' + path("M0 0 Q-13 -20 0 -38 Q13 -20 0 0Z", c) + "</g>" for a, c in ((-72, bloom), (72, bloom), (-38, "#FFFFFF"), (38, "#FFFFFF"), (0, bloom)))
        out += ell(-10, -6, 7, 4, "#F6C945")
    return group(x, y, s, out, shadow=False)


def water(y: float, cols: tuple, glint: str = "#FFFFFF") -> list:
    """Two or three torn sheets of water, the first at height y, the next ones lower and nearer."""
    gap = (620 - y) / len(cols)
    out = [torn(f"M-20 {y + i * gap:g} Q{160 + i * 60} {y + i * gap - 16:g} 360 {y + i * gap + 4:g} T820 {y + i * gap - 2:g} V660 H-20Z", c) for i, c in enumerate(cols)]
    marks = "".join(f"M{(i * 211 + 40) % 740} {y + 24 + i * (570 - y) / 9:.0f} q18 -7 36 0 t36 0 " for i in range(10))
    return out + [stroke(marks, glint, 3, .5)]


def farmhouse(x: float, y: float, s: float, wall: str = "#F6E2B4", snow: bool = False, lit: bool = False, stork: bool = False) -> str:
    """A long Danish farmhouse: dark timber frame, limed walls, deep thatched roof."""
    glass = "#FFD56B" if lit else "#BFE0EC"
    out = rect(-170, -100, 340, 100, wall) + stroke("M-166 -96 V-4 M-110 -96 V-4 M-54 -96 V-4 M54 -96 V-4 M110 -96 V-4 M166 -96 V-4 M-166 -50 H-54 M54 -50 H166 M-166 -4 H-30 M30 -4 H166 M-166 -4 L-110 -50 M166 -4 L110 -50", BEAM, 8)
    out += path("M-28 0 V-80 H28 V0Z", "#4C7F86") + stroke("M0 -78 V-2", "#35606A", 4) + "".join(rect(a, -90, 36, 34, glass) + stroke(f"M{a + 18} -88 V-58 M{a + 2} -73 H{a + 34}", "#fff", 4) for a in (-100, 64))
    roof, line = ("#F4F8FD", "#C6D4E6") if snow else (THATCH, THATCH_D)
    out += rect(70, -232, 32, 50, "#B4574A") + path("M-204 -86 Q-160 -150 -136 -206 H136 Q160 -150 204 -86 Q170 -96 136 -86 T68 -86 T0 -86 T-68 -86 T-136 -86 T-204 -86Z", roof)
    out += stroke("M-120 -190 L-150 -112 M-70 -190 L-86 -108 M-20 -190 L-26 -108 M30 -190 L34 -108 M80 -190 L94 -108 M124 -190 L150 -112", line, 4) + stroke("M-134 -206 H134", roof if snow else "#B98F49", 17)
    if stork:
        out += stroke("M-84 -216 V-250 M-74 -216 V-250", "#D8493A", 4) + path("M-122 -262 Q-90 -296 -58 -272 Q-50 -300 -56 -318 L-42 -318 Q-34 -270 -60 -250 Q-90 -240 -122 -262Z", "#fff") + path("M-126 -262 Q-106 -278 -80 -268 Q-92 -248 -126 -262Z", "#33303A")
        out += ell(-50, -320, 11, 10, "#fff") + path("M-42 -325 L-4 -314 L-42 -314Z", "#D8493A") + eye(-47, -322, 2.6)
    return group(x, y, s, out)


def tree(x: float, y: float, s: float, cols: tuple) -> str:
    """A round tree of overlapping paper discs. cols: three leaf colours."""
    return group(x, y, s, stroke("M0 0 V-100 M0 -60 L-28 -96 M0 -70 L26 -104", BARK, 16) + ell(-36, -112, 44, 40, cols[0]) + ell(36, -116, 44, 40, cols[1]) + ell(0, -154, 48, 44, cols[2]))


def blossom(pts: list, r: float = 9) -> str:
    """Five-petalled apple blossom at each (x, y)."""
    ring = ((0, -1), (.95, -.3), (.6, .8), (-.6, .8), (-.95, -.3))
    return "".join("".join(ell(x + a * r, y + b * r, r * .8, r * .8, "#FFFFFF" if i % 3 else "#F9C3D0") for a, b in ring) + ell(x, y, r * .5, r * .5, "#F2B24B") for i, (x, y) in enumerate(pts))


def bough(x: float, y: float, s: float = 1, flip: bool = False) -> str:
    """An apple branch reaching in from the top left corner."""
    out = stroke("M-40 -10 Q80 20 150 62 T300 104 M90 26 Q130 4 190 14 M170 72 Q180 104 220 136", BARK, 13)
    out += "".join(path(f"M{a} {b} q14 -18 34 -12 q-8 20 -34 12Z", "#8CC56B") for a, b in ((60, 24), (140, 50), (236, 92), (180, 96)))
    return group(x, y, s, out + blossom([(20, 20), (64, 2), (100, 48), (134, 10), (186, 22), (166, 74), (212, 78), (222, 130), (258, 106), (300, 104), (188, 116)], 13), flip)


def grass(y: float, col: str) -> str:
    return torn(f"M-20 {y} Q180 {y - 34} 400 {y - 6} T820 {y - 14} V660 H-20Z", col)


def egg(x: float, y: float, s: float = 1, col: str = "#FBF1DC", crack: bool = False) -> str:
    out = path("M0 -72 C28 -72 34 -34 32 -24 C28 2 -28 2 -32 -24 C-34 -34 -28 -72 0 -72Z", col) + ell(-11, -46, 6, 11, "#fff", .7)
    return group(x, y, s, out + (stroke("M-24 -44 l12 -9 l9 11 l11 -12 l12 10", "#8C7457", 3) if crack else ""))


def shell(x: float, y: float, s: float, col: str = "#FBF1DC", rot: float = 0) -> str:
    """The bottom half of a broken egg."""
    return group(x, y, s, path("M-34 -30 L-22 -40 L-11 -29 L0 -41 L11 -29 L22 -40 L34 -30 Q32 0 0 0 Q-32 0 -34 -30Z", col), rot=rot)


def nest(x: float, y: float, s: float) -> str:
    out = path("M-190 -52 Q0 -14 190 -52 Q176 20 90 26 H-90 Q-176 20 -190 -52Z", "#C99A4B")
    return group(x, y, s, out + stroke("M-196 -46 Q-60 -8 60 -22 M-120 -26 Q20 4 196 -48 M-168 -14 Q0 24 150 -16 M-130 12 Q10 22 160 2 M-186 -40 l-26 -14 M188 -42 l28 -10 M-160 0 l-30 6 M160 2 l28 10", "#EBC878", 7) + stroke("M-150 -30 Q-20 10 110 -20 M-90 18 Q40 6 140 -8", "#94692B", 4))


def word(x: float, y: float, text: str, size: int = 44, col: str = "#3D4A78", rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF9EA" stroke-width="7" paint-order="stroke">{text}</text>')


def flakes(pts: list) -> str:
    return "".join(ell(a, b, r, r, "#fff", .95) for a, b, r in pts)


def child(x: float, y: float, s: float, robe: str, dark: str, hair: str, style: str, arms: tuple) -> str:
    return person(x, y, s, robe=robe, robe_d=dark, hair=hair, style=style, mood="happy", arms=arms)


LEAVES = ("#4F9358", "#68AB62", "#82BF6C")
COPPER = ("#B9502F", "#D9762F", "#EBA03C")
PINK_TREE = ("#F4B6C6", "#FBD5DD", "#FFF3F4")
RIVER = ("#6DB9CC", "#4AA0BC", "#3587A8")

# ---------------------------------------------------------------- pages
svg(1, "The Ugly Duckling",
    "A big fluffy grey duckling swims in the middle of a blue pond. Five small yellow ducklings swim behind him, among green reeds and water lilies, with a thatched farmhouse on the bank.", SUMMER,
    [sun(120, 86, 42), cloud(560, 74, .9), grass(270, "#8CC174"), tree(80, 280, .9, LEAVES), farmhouse(560, 276, .72)] + water(290, RIVER)
    + [chick(x, y, .85, swim=RIVER[0], flip=f) for x, y, f in ((124, 346, False), (222, 382, False), (322, 342, False), (606, 350, True), (686, 384, True))]
    + [chick(384, 548, 2.5, True, swim=RIVER[2]), lily(170, 500, 1.1, "#F7B7CB"), lily(650, 520, 1.3, "#F7B7CB"), lily(600, 452, .8), reeds(30, 610, 1.25), reeds(776, 610, 1.2, flip=True)])

svg(2, "Six eggs in the nest",
    "A brown mother duck sits on a straw nest under big green leaves. In the nest are five small cream eggs and one very big egg. Behind her a stork stands on the roof of a thatched farmhouse.", SUMMER,
    [sun(690, 80, 40), cloud(420, 70, .7), torn("M-20 300 Q200 250 420 288 T820 270 V660 H-20Z", "#A9CF7B"), farmhouse(190, 318, .8, stork=True), grass(400, "#7DB765"),
     leaf(110, 560, 1.5, -24), leaf(690, 560, 1.7, 20), leaf(770, 590, 1.4, 38, "#3F8750", "#5AA75C"), leaf(30, 590, 1.3, -44, "#3F8750", "#5AA75C"),
     duck(384, 510, 2.0, legs=False), *[egg(x, 528, .95) for x in (244, 306, 494, 554, 612)], egg(402, 536, 1.45, "#E9E6DA"), nest(424, 552, 1.45), tufts([(90, 590), (740, 594)], "#4C8A45")])

svg(3, "Peep, peep, peep, peep, peep",
    "Five fluffy yellow ducklings stand in a row in front of their brown mother with their beaks open. Broken eggshells lie in the grass, and one very big egg is still whole in the nest.", SUMMER,
    [torn("M-20 200 Q240 150 480 190 T820 170 V660 H-20Z", "#B5D886"), leaf(40, 400, 1.7, -14), leaf(160, 360, 1.5, 8, "#3F8750", "#5AA75C"), leaf(760, 390, 1.8, 16), leaf(640, 350, 1.4, -8, "#3F8750", "#5AA75C"), grass(360, "#86BE6B"),
     duck(236, 430, 1.75, talk=True), egg(618, 424, 2.1, "#E9E6DA"), nest(618, 416, .8), word(440, 84, "Peep, peep, peep, peep, peep!", 42),
     *[chick(80 + i * 148, 548 + (i % 2) * 16, 1.2, talk=True) for i in range(5)], shell(152, 586, .8, rot=-14), shell(446, 588, .8, rot=12), shell(748, 590, .8, rot=-8)])

svg(4, "Honk?",
    "A big fluffy grey duckling stands in the bottom half of the very big egg with his beak open, and the top half flies off. His brown mother looks at him from the left, and five little yellow ducklings look at him from the right.", SUMMER,
    [torn("M-20 250 Q240 200 480 240 T820 210 V660 H-20Z", "#C3DE8E"), leaf(400, 410, 1.9, 0), leaf(270, 420, 1.7, -30, "#3F8750", "#5AA75C"), leaf(530, 420, 1.7, 30, "#3F8750", "#5AA75C"), grass(420, "#86BE6B"),
     duck(126, 484, 1.4), chick(392, 556, 2.4, True, True), shell(396, 588, 2.7, "#E9E6DA"), group(300, 176, 1.5, path("M-34 0 Q-30 -44 0 -44 Q30 -44 34 0 L22 10 L11 -1 L0 11 L-11 -1 L-22 10Z", "#E9E6DA"), rot=-16),
     word(570, 150, "Honk?", 66, rot=5), *[chick(x, y, .85, flip=True) for x, y in ((652, 448), (738, 454), (566, 566), (652, 560), (738, 568))]])

svg(5, "He can swim!",
    "On a wide blue river, the big grey duckling swims in front with a splash. Behind him five yellow ducklings swim in a line after their brown mother.", SUMMER,
    [torn("M-20 120 Q200 80 400 112 T820 90 V660 H-20Z", "#A9CF7B"), *[tree(x, 150, .8, LEAVES) for x in (60, 180, 640, 750)]] + water(166, RIVER, "#FFFFFF")
    + [lily(120, 214, .7, "#F7B7CB"), lily(350, 204, .6), duck(660, 298, 1.2, swim=RIVER[0], talk=True), *[chick(x, y, .82, swim=RIVER[0]) for x, y in ((60, 300), (166, 290), (272, 298), (378, 288), (484, 296))],
       chick(400, 566, 2.2, True, True, swim=RIVER[2]), stroke("M250 542 q-30 -30 -60 -22 M262 510 q-14 -36 -42 -44 M560 542 q22 -24 50 -18", "#fff", 8, .9), flakes([(180, 486, 8), (206, 440, 6), (158, 520, 6), (624, 500, 7), (600, 480, 5)]),
       lily(710, 560, 1.4, "#F7B7CB"), reeds(34, 640, 1.1)])

svg(6, "In the farmyard",
    "In a farmyard, a turkey with a big fan tail, a red-brown hen and a white duck all stare at the grey duckling, who looks down in the middle. His brown mother stands close behind him. Five yellow ducklings wait in a row by the farmhouse.", [(0, "#F3C987"), (1, "#FCEBC6")],
    [cloud(90, 70, .8, "#FFF7E6"), torn("M-20 250 Q240 210 480 240 T820 220 V660 H-20Z", "#9DBB68"), farmhouse(430, 302, 1.25), grass(330, "#E3C185"),
     *[chick(326 + i * 52, 364, .52) for i in range(5)], turkey(190, 556, 1.25), duck(416, 512, 1.0, talk=True), chick(440, 588, 1.35, True, sad=True), duck(690, 494, 1.1, "#FBFAF5", "#D5D8DE", "#EDEFF3", talk=True, flip=True), hen(650, 590, 1.2, flip=True),
     tufts([(40, 590), (300, 590), (770, 590)], "#8E9A4C")])

svg(7, "Alone on the marsh",
    "At dusk the grey duckling floats alone among tall dark reeds on a violet marsh, under a pale moon. Two brown and green wild ducks look at him from the other side of the water.", DUSK,
    [ell(610, 116, 52, 52, "#FFF1CF"), stroke("M90 96 H230 M140 122 H300", "#F7C5B8", 10, .6), torn("M-20 300 Q220 262 430 292 T820 276 V660 H-20Z", "#7E6F9E")] + water(330, ("#A98BB0", "#7F78AC", "#5B629A"), "#FFE3D0")
    + [stroke("M560 372 H664 M576 396 H648 M590 418 H636", "#FFF1CF", 7, .75), duck(560, 428, .8, "#9A7A62", "#6C5346", swim="#A98BB0", flip=True), duck(728, 480, .85, "#5F8A78", "#6C5346", swim="#7F78AC", flip=True),
       chick(290, 524, 1.9, True, sad=True, swim="#7F78AC"), lily(480, 556, 1.1, "#EBC3DA"),
       *[reeds(x, y, s, "#4D6076", "#36455F", "#4E3546", f) for x, y, s, f in ((60, 620, 1.75, False), (150, 640, 1.2, True), (806, 650, .9, True), (410, 330, .6, False))]])

svg(8, "Can you purr?",
    "Inside a little cottage, an old woman in a blue headscarf smiles beside a warm stove. An orange cat sits on the left and a red-brown hen stands by her egg on the right. Between them stands the grey duckling, now tall and lanky.", [(0, "#E9C99A"), (1, "#E9C99A")],
    [stroke("M0 40 H800 M250 40 V430 M566 40 V430", BEAM, 22), rect(52, 110, 150, 130, "#8FB9D6", 6), torn("M56 206 Q120 186 198 204 V236 H56Z", "#7DB765"), stroke("M52 110 H202 V240 H52Z M127 110 V240", "#FFF7E6", 9),
     rect(-20, 430, 840, 200, "#A8744F"), stroke("M0 474 H800 M0 526 H800", "#85573A", 4), rect(612, 190, 150, 256, "#5E6470", 10), rect(660, 30, 46, 170, "#4B505C"), path("M636 330 H738 V404 H636Z", "#33303A"), path("M646 402 Q650 352 670 368 Q682 328 700 364 Q722 354 728 402Z", "#F08A34"), path("M668 402 Q674 376 686 380 Q700 366 708 402Z", "#FFD766"),
     person(408, 468, 1.42, robe="#7D5A78", robe_d="#634460", hair="#4F7FA8", style="scarf", apron="#F7ECD8", arms=((-40, -92), (40, -92))),
     group(140, 576, 1.18, beast("cat", 0, 0, 1, "happy") + stroke("M-30 -124 L-66 -132 M-30 -118 L-68 -116 M30 -124 L66 -132 M30 -118 L68 -116", "#fff", 3) + stroke("M0 -183 V-168 M-13 -180 L-10 -168 M13 -180 L10 -168", "#B26A28", 5)),
     swan(372, 566, 1.15, LANKY, .5), hen(640, 566, 1.6, flip=True), egg(728, 580, .75)])

svg(9, "Three great white birds",
    "In a golden autumn sunset three big white birds with long necks fly across the sky. Far below, the lanky grey duckling floats on the lake between copper-coloured trees and looks up.", AUTUMN,
    [sun(420, 290, 50), torn("M-20 372 Q200 320 420 356 T820 330 V660 H-20Z", "#C9803C"), *[tree(x, y, s, COPPER) for x, y, s in ((50, 400, 1.2), (160, 384, .9), (560, 372, .7), (680, 384, 1.0), (780, 400, 1.25))]] + water(410, ("#E2A15E", "#B97B62", "#86607A"), "#FFE9BC")
    + [fly(124, 214, .74, -8), fly(372, 118, .78, -8, False), fly(616, 190, .74, -8), swan(300, 550, 1.05, LANKY, .72, swim="#B97B62"),
       *[path(f"M{a} {b} q12 -16 28 -8 q-6 18 -28 8Z", c) for a, b, c in ((80, 470, "#D9762F"), (520, 500, "#EBA03C"), (610, 460, "#B9502F"), (470, 580, "#D9762F"), (120, 580, "#EBA03C"), (480, 330, "#D9762F"), (250, 340, "#EBA03C"))],
       reeds(734, 640, 1.15, "#C58B3E", "#93612F", flip=True)])

svg(10, "A warm coat in winter",
    "On a snowy evening a farmer in a red cap and green coat carries the young bird in his arms across the snow. The bird is half grey and half white now. Behind them are a frozen pond with a hole in the ice and a farmhouse with glowing windows.", WINTER,
    [torn("M-20 290 Q200 240 420 276 T820 250 V660 H-20Z", "#C9D8EC"), *[tree(x, y, s, ("#DCE6F3", "#EEF3FA", "#FFFFFF")) for x, y, s in ((60, 300, .9), (400, 276, .7))], farmhouse(600, 318, 1.0, "#E9D3A8", True, True), torn("M-20 370 Q220 330 440 362 T820 344 V660 H-20Z", "#F2F6FC"),
     path("M-20 440 Q60 404 220 420 Q330 440 300 484 Q200 540 -20 526Z", "#A9CBE2"), path("M60 470 L96 446 L150 452 L190 474 L150 500 L86 496Z", "#4F7FA6"), stroke("M190 474 L250 462 M86 496 L50 514 M150 452 L170 432", "#fff", 4),
     person(470, 586, 1.5, robe="#4F7A5C", robe_d="#3A5F47", hair="#B8453A", style="cap", mood="smile", legs="#5C4A44", shoes="#C08A50", beard="#B98A5C", arms=((-52, -92), (46, -88)), front=swan(-4, -76, .62, HALF, .6)),
     flakes([(60, 90, 7), (150, 40, 5), (220, 150, 8), (320, 80, 6), (120, 210, 6), (560, 60, 8), (680, 110, 6), (750, 50, 7), (760, 230, 6), (280, 260, 6), (330, 400, 6), (660, 440, 8), (740, 520, 7), (620, 560, 6), (250, 570, 7), (100, 570, 6)])])

svg(11, "Spring, and big strong wings",
    "In spring sunshine the young bird stands on a green bank and throws his two great wings wide open. He is nearly all white, with a little grey left. Blossom trees stand behind him, and three white birds swim far away on the lake.", SPRING,
    [sun(700, 76, 40), torn("M-20 220 Q200 180 420 208 T820 190 V660 H-20Z", "#A8D38C"), *[tree(x, y, s, PINK_TREE) for x, y, s in ((60, 250, 1.1), (170, 226, .7), (570, 224, .7), (756, 240, 1.0))]] + water(266, ("#8CCFE0", "#6DBBD3"))
    + [*[swan(x, y, .31, swim="#8CCFE0", flip=True) for x, y in ((628, 336), (694, 360), (762, 330))], torn("M-20 470 Q200 420 430 452 T820 500 V660 H-20Z", "#7CBE68"), swan(300, 520, 1.55, NEARLY, .95, wings=True),
       blossom([(60, 540), (130, 580), (560, 566), (640, 540), (720, 584), (230, 588)], 8), tufts([(90, 520), (600, 590), (690, 560), (170, 550)], "#4C8A45")])

svg(12, "Who is that in the water?",
    "A beautiful white swan bends his long neck and looks down at the still blue water. A white swan just like him looks back up from the water. Apple blossom hangs above.", SPRING,
    [torn("M-20 210 Q200 160 420 196 T820 176 V660 H-20Z", "#B9DDA0"), torn("M-20 316 Q240 304 460 314 T820 310 V660 H-20Z", "#7CC3DA"), bough(0, 6, 1.1), bough(800, -14, .8, True),
     '<g transform="translate(330 326) scale(1.62 -1.36)" opacity=".74">' + swan(0, 0, 1, bow=True) + "</g>",
     stroke("M150 372 H300 M420 392 H640 M190 430 H330 M100 470 H230 M360 470 H500 M250 516 H420", "#CDEBF3", 5, .7), swan(330, 326, 1.62, bow=True, swim="#7CC3DA"),
     lily(100, 560, 1.3, "#F7B7CB"), lily(716, 420, 1.0, "#F7B7CB"), lily(720, 566, 1.3), blossom([(60, 420), (690, 360), (250, 582)], 7)])

svg(13, "A new one!",
    "In golden evening light three children stand on the bank among the flowers and cheer. Four white swans swim on the pink lake. The nearest and biggest one smiles with his eyes shut.", EVENING,
    [sun(560, 176, 54), torn("M-20 230 Q200 190 420 218 T820 200 V660 H-20Z", "#B7B878"), *[tree(x, y, s, PINK_TREE) for x, y, s in ((390, 236, .7), (740, 240, 1.1))]] + water(266, ("#F0B3A4", "#D793A4", "#A97BA0"), "#FFF1D2")
    + [swan(404, 366, .5, swim="#F0B3A4"), swan(534, 330, .5, swim="#F0B3A4"), swan(728, 316, .5, swim="#F0B3A4", flip=True), torn("M-20 380 Q120 350 240 400 Q330 470 350 660 H-20Z", "#7FAE62"),
       child(66, 500, .95, "#C9503F", "#A03C30", "#E7C06A", "braids", ((-40, -196), (52, -176))), child(160, 530, .85, "#3F78A8", "#2F5C84", "#8A5A38", "short", ((-46, -88), (66, -150))), child(248, 574, .7, "#EFB93E", "#CB9524", "#E7C06A", "short", ((-54, -196), (54, -196))),
       swan(560, 562, 1.02, swim="#A97BA0", shut=True), blossom([(40, 540), (110, 578), (190, 590)], 8), reeds(778, 640, .9, "#7F8E5C", "#5E7050", flip=True)])
