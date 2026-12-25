#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "The Moon Princess".

Usage: python3 moonprincess_gen.py <output-dir>

The cast is fixed: Moonlight = plum robe over rose, gold and mint layers, very long black hair (pale gold robe and
bobbed hair while she is little); the old man = green jacket, brown trousers, soft black cap, white beard; the old
woman = russet robe, cream apron, grey hair tied back; five knights in tall black hats: blue, green, orange,
yellow (the one who sneezes) and pink; the moon people = silver robes and silver hair.
Robes close left side over right (a "y" to the viewer), so people are never mirrored: turn them with `look`.
The moon always has soft rings, never rays. A growing moon is lit on its right side.
"""
import sys
from functools import partial

from paper import INK, craft, ell, group, human_face, path, rect, stroke, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "moonprincess")
Arms = tuple[tuple[float, float], tuple[float, float]]
PLUM = ("#7B3F78", "#D98BA5", "#F2CF86", "#BFE0D2")
LILAC = ("#A99BD0", "#D9CDEB", "#F2CF86", "#BFE0D2")
FEATHER = ("#FBFAF6", "#DDE4F2", "#C5CDE6", "#A99BD0")
SILVER = ("#C9D3EA", "#A9B6DA", "#EEF2FB", "#F2DFA6")
LITTLE = ("#F4DC9A", "#FFF6DC")
HAIR, SKIN, MOONSKIN, GREY = "#23202E", "#F3CBA6", "#F7E9DC", "#C9C7CF"
STALK, STALK_D, STALK_L = "#4F9C8B", "#2F6E6A", "#8CC7AE"
WOOD, WOOD_D, FLOOR, STRAW, STRAW_D = "#A87A58", "#5E4238", "#C99B70", "#E0C27A", "#AD8A45"
GOLD, GOLD_D, CREAM, MOON = "#EFC35A", "#C08E32", "#FBF1DC", "#FFF1C2"
KNIGHTS = {"blue": ("#4C78B8", "#34568C"), "green": ("#5D9E6B", "#40744D"), "orange": ("#DE8248", "#B56030"),
           "yellow": ("#E6BC4C", "#BC9230"), "pink": ("#D9849A", "#B4617A")}
MORNING = [(0, "#A9DAD2"), (1, "#F6F1D2")]
DAY = [(0, "#8CCBD8"), (1, "#F5F0D8")]
SHADE = [(0, "#143C4C"), (1, "#2F6F70")]
NIGHT = [(0, "#1B2350"), (1, "#5B5E9E")]
DEEP = [(0, "#141A40"), (1, "#3F4A86")]
SNOW = [(0, "#8FA6C6"), (1, "#E6ECF2")]
STORM = [(0, "#3E4A6E"), (1, "#8E9CBC")]
DOWN, UP, HOLD = ((-46, -86), (46, -86)), ((-54, -212), (54, -212)), ((-16, -112), (16, -112))


# ---------------------------------------------------------------- people
def neck(skin: str) -> str:
    return f'<rect x="-8" y="-168" width="16" height="18" fill="{skin}"/>'


def tears() -> str:
    return "".join(path(f"M{a} 5 q-5 9 0 11 q5 -2 0 -11Z", "#8CCBEA") for a in (-15, 15))


def lady_head(mood: str, look: float, hair: str, skin: str, young: bool, tear: bool) -> str:
    """Hair with a centre parting; the long hair behind belongs to lady()."""
    out = ell(0, 0, 32, 32, skin)
    out += f'<g transform="translate({look} 4)">{human_face(mood, "#8E93B5" if hair != HAIR else hair)}{tears() if tear else ""}</g>'
    side = 24 if young else 14
    out += path(f"M1 -36 Q-42 -38 -36 {side} Q-28 {side + 2} -28 0 Q-22 -20 1 -27Z M-1 -36 Q42 -38 36 {side} Q28 {side + 2} 28 0 Q22 -20 -1 -27Z", hair)
    return out


def lady(x: float, y: float, s: float, mood: str = "smile", arms: Arms = HOLD, look: float = 0, layers: tuple = PLUM, sit: bool = False,
         young: bool = False, front: str = "", tear: bool = False, hair: str = HAIR, skin: str = SKIN, crown: bool = False) -> str:
    """A lady in court robes, about 230 units tall, many layers showing at hem, sleeves and collar.
    layers: outside first. sit: kneeling in a pool of robes, everything above the lap 66 lower."""
    n, base = len(layers), ""
    if sit:
        base = path("M-34 -130 Q-60 -70 -58 -20 H58 Q60 -70 34 -130Z", hair)
        for i in range(n - 1, -1, -1):
            w = 82 + i * 9
            base += path(f"M{-w} {i * 3 - 6} Q{-w + 14} -52 -30 -76 H30 Q{w - 14} -52 {w} {i * 3 - 6} Q0 {i * 3 + 8} {-w} {i * 3 - 6}Z", layers[i])
        base += "".join(path(f"M0 -74 L{i * 11 - 45} {-4 + i} Q0 4 {45 - i * 11} {-4 + i}Z", layers[i], flat=True) for i in range(1, n))
    up = "" if young or sit else path("M-34 -196 Q-56 -130 -52 -34 Q0 -20 52 -34 Q56 -130 34 -196Z", hair)
    if young:
        up += path("M-35 -196 Q-44 -168 -37 -152 H37 Q44 -168 35 -196Z", hair)
    if not sit:
        for i in range(n - 1, -1, -1):
            w = (46 if young else 60) + i * 7
            up += path(f"M-26 -152 Q-38 -96 {-w} {i * 3 - 12} Q0 {i * 3 + 4} {w} {i * 3 - 12} Q38 -96 26 -152 Q0 -162 -26 -152Z", layers[i])
    else:
        up += path("M-26 -152 Q-38 -120 -42 -112 V-96 H42 V-112 Q38 -120 26 -152 Q0 -162 -26 -152Z", layers[0])
    if not sit:  # the robes part in front and show what is beneath
        for i in range(1, n):
            w = 34 - i * 8
            up += path(f"M0 -118 L{-w} {-5 - i} Q0 -1 {w} {-5 - i}Z", layers[i], flat=True)
    for i in range(n - 1, 0, -1):
        o = (i - 1) * 4
        up += stroke(f"M{-14 - o} -153 L{-1 - o * .4:g} {-130 + o}", layers[i], 7) + stroke(f"M{14 + o} -153 L{-9 + o * .5:g} {-110 + o}", layers[i], 7)
    up += neck(skin)
    if young:
        up += path("M-32 -112 Q0 -104 32 -112 L34 -98 Q0 -90 -34 -98Z", "#D98BA5", flat=True)
    hands = ""
    for sg, (hx, hy) in zip((-1, 1), arms):
        for i in range(n - 1, -1, -1):
            d, drop = i * 5, 24 if young else 44
            up += path(f"M{sg * 18} -154 Q{(sg * 34 + hx) / 2 + sg * 14:g} {(-150 + hy) / 2 - 8:g} {hx + sg * 2} {hy - 11} "
                       f"L{hx + sg * (8 + d)} {hy + drop + d} Q{(sg * 40 + hx) / 2:g} {(hy - 100) / 2 + drop + 10 + d:g} {sg * 22} -108Z", layers[i])
        hands += ell(hx, hy, 9, 9, skin)
    up += front + hands
    if not young:
        up += stroke("M-31 -186 Q-36 -150 -30 -112 M31 -186 Q36 -150 30 -112", hair, 8)
    up += f'<g transform="translate(0 -188)">{lady_head(mood, look, hair, skin, young, tear)}</g>'
    if crown:
        up += path("M-22 -218 L-26 -240 L-10 -228 L0 -248 L10 -228 L26 -240 L22 -218 Q0 -226 -22 -218Z", GOLD)
    return group(x, y, s, base + (f'<g transform="translate(0 66)">{up}</g>' if sit else up))


def lady_back(x: float, y: float, s: float) -> str:
    """Moonlight kneeling with her back to us, hair flowing down over her robes."""
    out = "".join(path(f"M{-96 - i * 10} {i * 3 - 6} Q{-70 - i * 8} -46 -34 -84 H34 Q{70 + i * 8} -46 {96 + i * 10} {i * 3 - 6} Q0 {i * 3 + 10} {-96 - i * 10} {i * 3 - 6}Z", PLUM[i]) for i in (3, 2, 1, 0))
    out += path("M-24 -90 Q-54 -70 -62 -28 Q-30 -20 0 -24 Q30 -20 62 -28 Q54 -70 24 -90Z", "#6A3468")
    out += path("M0 -166 Q-40 -164 -36 -120 Q-34 -98 -23 -84 Q-20 -50 -42 -2 Q-20 10 0 6 Q20 10 42 -2 Q20 -50 23 -84 Q34 -98 36 -120 Q40 -164 0 -166Z", HAIR)
    out += stroke("M0 -162 V-130 M-10 -72 Q-10 -40 -20 -6 M10 -72 Q10 -40 20 -6 M0 -72 V-4", "#4A4668", 2.6)
    return group(x, y, s, out + stroke("M-20 -82 H20", "#D98BA5", 7))


def limb(x0: float, y0: float, hand: tuple, bend: float, skin: str, sleeve: str, w: float) -> str:
    """An arm from shoulder to hand, with a sleeve of width w over the top two thirds."""
    hx, hy = hand
    ex, ey = (x0 + hx) / 2 + bend, (y0 + hy) / 2 + 10
    qx, qy = x0 + (ex - x0) * .7, y0 + (ey - y0) * .7
    mx, my = .09 * x0 + .42 * ex + .49 * hx, .09 * y0 + .42 * ey + .49 * hy
    return stroke(f"M{x0} {y0} Q{ex:g} {ey:g} {hx} {hy}", skin, 11) + stroke(f"M{x0} {y0} Q{qx:g} {qy:g} {mx:g} {my:g}", sleeve, w)


def folk(x: float, y: float, s: float, who: str, mood: str = "smile", arms: Arms = DOWN, look: float = 0, front: str = "",
         sit: bool = False, tear: bool = False, rot: float = 0, nose: str = "") -> str:
    """The old man ("pa"), the old woman ("ma"), a knight (by colour) or a "worker"; about 230 units tall."""
    knight = who in KNIGHTS
    robe, robe_d = KNIGHTS.get(who) or {"pa": ("#5C8A6A", "#406650"), "ma": ("#B9603F", "#8F452C")}.get(who, ("#8C7B6B", "#6C5D50"))
    legs = "" if who == "ma" else "#E9E4D6" if knight else "#7A5A45"
    base, up = "", ""
    if sit:
        base = path("M-60 0 Q-68 -40 -26 -60 H26 Q68 -40 60 0Z", legs or robe_d) + stroke("M0 -34 V-4", INK, 2.4, .3)
    else:
        for fx in (-15, 15):
            base += ell(fx, -6, 14, 7, "#3A3038" if knight else SKIN) + ("" if knight else path(f"M{fx - 17} -3 h34 v5 h-34Z", STRAW_D))
            if legs:
                base += stroke(f"M{fx} -80 L{fx * 1.1:g} -24", legs, 27 if knight else 20)
    hem, wide = (-112, 36) if sit else (-58, 45) if knight else (-66, 38) if legs else (-14, 45)
    up += path(f"M-27 -152 Q-36 -110 {-wide} {hem} Q0 {hem + 8} {wide} {hem} Q36 -110 27 -152 Q0 -162 -27 -152Z", robe)
    if who == "ma" and not sit:
        up += path("M-22 -104 H22 L28 -24 Q0 -18 -28 -24Z", CREAM)
    if knight:
        up += stroke("M-15 -152 Q0 -138 15 -152", "#FFF8EA", 7) + stroke("M12 -146 L10 -114", robe_d, 4)
    else:
        up += stroke("M-15 -153 L0 -128", CREAM, 7) + stroke("M15 -153 L-13 -108", CREAM, 7)
    up += path("M-34 -112 Q0 -104 34 -112 L35 -99 Q0 -91 -35 -99Z", "#FFF8EA" if knight else robe_d, flat=True) + neck(SKIN)
    up += "".join(limb(sg * 24, -142, h, sg * 12, SKIN, robe_d, 32 if knight else 24) for sg, h in zip((-1, 1), arms))
    up += front + "".join(ell(hx, hy, 9.5, 9.5, SKIN) for hx, hy in arms)
    up += f'<g transform="translate(0 -188)">{folk_head(who, mood, look, tear, nose)}</g>'
    return group(x, y, s, base + (f'<g transform="translate(0 66)">{up}</g>' if sit else up), rot=rot)


def folk_head(who: str, mood: str, look: float, tear: bool = False, nose: str = "") -> str:
    """A head centred on (0, 0). nose: a colour for a sore, sneezy nose."""
    ears = ell(-32, 2, 6, 8, SKIN) + ell(32, 2, 6, 8, SKIN)
    if who == "ma":
        out = stroke("M-20 16 Q-34 40 -24 62", GREY, 13) + ears + ell(0, 0, 32, 32, SKIN)
        out += path("M0 -37 Q-40 -38 -34 8 Q-28 -12 0 -25 Q28 -12 34 8 Q40 -38 0 -37Z", GREY) + stroke("M0 -35 V-27", "#A5A2AE", 2.4)
        brow = "#8E8890"
    else:
        hair = "#F1EFEA" if who == "pa" else HAIR
        out = ell(-29, -2, 9, 14, hair) + ell(29, -2, 9, 14, hair) + ears + ell(0, 0, 32, 32, SKIN)
        brow = "#FFFFFF" if who == "pa" else hair
    out += f'<g transform="translate({look} 3)">{human_face(mood, brow)}{tears() if tear else ""}{ell(0, 7, 6, 5, nose) if nose else ""}</g>'
    if who == "pa":
        out += path(f"M{look - 10} 29 Q{look} 25 {look + 10} 29 Q{look + 6} 50 {look} 56 Q{look - 6} 50 {look - 10} 29Z", "#F1EFEA")
        out += path("M-33 -10 Q-36 -40 -10 -48 Q20 -62 38 -44 Q28 -38 33 -10 Q0 -22 -33 -10Z", "#38343F")
    elif who == "ma":
        out += stroke("M-30 40 L-18 44", "#D98BA5", 6)
    elif who in KNIGHTS:
        out += path("M-31 -12 Q-34 -36 -20 -50 L-15 -92 Q4 -106 19 -88 L22 -50 Q34 -36 31 -12 Q0 -24 -31 -12Z", "#2C2A36") + stroke("M-22 -48 Q0 -56 22 -48", "#5A5870", 3)
    else:
        out += path("M-33 -8 Q-36 -38 0 -38 Q36 -38 33 -8 Q0 -26 -33 -8Z", HAIR) + path("M-34 -20 Q0 -34 34 -20 L34 -10 Q0 -24 -34 -10Z", CREAM)
    return out


# ---------------------------------------------------------------- sky and woods
def glow(x: float, y: float, r: float, col: str = "#FFF3C4", op: float = .16) -> str:
    """Soft rings of light."""
    return "".join(ell(x, y, r * k, r * k, col, op) for k in (1, .76, .54))


def moon(x: float, y: float, r: float, phase: str = "full") -> str:
    """The moon in soft rings. phase: thin, half (both growing, so lit on the right) or full."""
    if phase == "full":
        out = glow(x, y, r * 1.5, op=.13) + ell(x, y, r, r, MOON)
        return out + "".join(ell(x + a * r, y + b * r, c * r, d * r, "#EBCF8E", .38) for a, b, c, d in ((-.36, -.34, .24, .17), (.3, -.12, .17, .22), (-.2, .36, .3, .15), (.46, .42, .12, .1)))
    inner = f"A{r * .72:g} {r} 0 0 0 {x} {y - r}Z" if phase == "thin" else "Z"
    return glow(x, y, r * 1.5, op=.08) + ell(x, y, r, r, "#8E95C4", .3) + path(f"M{x} {y - r} A{r} {r} 0 0 1 {x} {y + r} {inner}", MOON)


def stars(pts: list) -> str:
    return "".join(ell(a, b, 2.8, 2.8, "#FFF7D6") for a, b in pts)


SKYFUL = [(60, 60), (150, 120), (240, 50), (330, 110), (500, 60), (590, 130), (690, 60), (760, 150), (90, 210), (720, 250)]


def leaves(x: float, y: float, s: float, col: str = STALK, flip: bool = False) -> str:
    blade = "".join(f"M0 0 Q{a * .4 - b * .16:g} {b * .4 + a * .16:g} {a} {b} Q{a * .4 + b * .1:g} {b * .4 - a * .1:g} 0 0Z " for a, b in ((74, -14), (66, 26), (40, 56), (8, 66)))
    return group(x, y, s, path(blade, col), flip, shadow=False)


def bamboo(x: float, w: float = 26, col: str = STALK, dark: str = STALK_D, top: float = -30, foot: float = 640, step: int = 120, shift: int = 40) -> str:
    """One stalk from foot up to top, with its joints."""
    out = rect(x - w / 2, top, w, foot - top, col) + rect(x + w * .16, top, w * .34, foot - top, dark, 1) if w >= 20 else stroke(f"M{x} {top} V{foot}", col, w)
    joints = " ".join(f"M{x - w * .54:g} {j} h{w * 1.08:g}" for j in range(int(top) + shift, int(foot) - 10, step))
    return out + stroke(joints, dark, max(3, w * .2)) + stroke(" ".join(f"M{x - w * .44:g} {j + w * .26:g} h{w * .8:g}" for j in range(int(top) + shift, int(foot) - 10, step)), STALK_L, max(1.6, w * .07), .7)


def grove(xs: list, w: float, col: str, dark: str, foot: float = 640) -> str:
    return "".join(bamboo(x, w, col, dark, foot=foot, shift=30 + (x * 7) % 90) for x in xs)


# ---------------------------------------------------------------- houses and rooms
def screen(x: float, y: float, w: float, h: float, lit: bool = True, bars: int = 3) -> str:
    out = rect(x, y, w, h, "#FFE7A6" if lit else "#D9DDEA")
    lines = "".join(f"M{x + w * i / bars:g} {y} v{h} " for i in range(1, bars)) + "".join(f"M{x} {y + h * i / 4:g} h{w} " for i in range(1, 4))
    return out + stroke(lines, WOOD, 2.6) + stroke(f"M{x} {y} h{w} v{h} h{-w}Z", WOOD_D, 6)


def manor(x: float, y: float, s: float, door: str = "", lit: bool = True) -> str:
    """The fine new house, 560 wide: raised floor, wide bark roof. door: what the open middle shows ("" = shut)."""
    out = "".join(rect(a, -34, 16, 34, WOOD_D) for a in (-250, -130, 114, 234)) + rect(-250, -190, 500, 150, WOOD)
    out += "".join(screen(a, -176, 100, 134, lit) for a in (-236, -130, 30, 136) if not (door and a in (-130, 30)))
    if door:
        out += screen(-150, -176, 40, 134, lit, 2) + screen(110, -176, 40, 134, lit, 2) + rect(-104, -178, 208, 138, "#FFF0B8") + door
    else:
        out += rect(-26, -176, 52, 134, WOOD_D)
    out += rect(-282, -46, 564, 15, FLOOR)
    out += path("M-320 -176 Q-230 -214 -176 -306 H176 Q230 -214 320 -176 Q0 -200 -320 -176Z", "#5F4A52") + stroke("M-180 -306 H180", "#3F3140", 18)
    return group(x, y, s, out + stroke("M-120 -290 Q-150 -230 -210 -194 M-44 -290 Q-52 -240 -70 -198 M44 -290 Q52 -240 70 -198 M120 -290 Q150 -230 210 -194", "#7C6470", 4))


def room(wall: str, floor: str, line: str) -> list:
    return [rect(-10, -10, 820, 450, wall, 1), rect(-10, 430, 820, 190, floor, 1), stroke("M0 484 H800 M0 546 H800", line, 3.4), rect(-10, 418, 820, 16, WOOD_D, 1), rect(-10, -10, 820, 40, WOOD_D, 1)]


# ---------------------------------------------------------------- props
def coins(pts: list) -> str:
    return "".join(ell(a, b, 11, 8, GOLD_D) + ell(a - .5, b - 2, 10, 7, GOLD) for a, b in pts)


def basket(x: float, y: float, s: float, inside: str = "") -> str:
    out = ell(0, -62, 82, 18, "#8F6E36") + inside + path("M-84 -64 Q0 -40 84 -64 Q80 -4 54 0 H-54 Q-80 -4 -84 -64Z", STRAW)
    out += stroke("M-80 -44 Q0 -20 80 -44 M-74 -24 Q0 0 74 -24", STRAW_D, 4) + stroke(" ".join(f"M{a} -52 L{a * .74:g} -4" for a in range(-60, 61, 20)), STRAW_D, 3)
    return group(x, y, s, out)


def bowl(x: float, y: float, s: float) -> str:
    out = path("M-70 -14 L0 -30 L74 -12 L52 14 L6 6 L-50 16Z", GOLD) + path("M-50 -56 H50 Q46 -4 20 0 H-20 Q-46 -4 -50 -56Z", "#8E929C")
    return group(x, y, s, out + ell(0, -56, 50, 12, "#5F636E") + stroke("M-30 -34 l12 10 l-4 10", "#6B6F7A", 3))


def branch(s: float = 1, rot: float = 0, x: float = 0, y: float = 0) -> str:
    """The jewelled branch: gold twigs, white jewels, silver at the cut end."""
    out = stroke("M0 0 Q6 -60 -4 -130 M2 -40 Q30 -58 44 -88 M2 -66 Q-28 -78 -44 -106 M0 -96 Q18 -110 24 -134", GOLD, 8) + stroke("M0 6 L1 -14", "#D5DBE6", 11)
    jewels = ((-4, -138), (48, -94), (-48, -112), (27, -142), (24, -64), (-24, -84))
    return group(x, y, s, out + "".join(ell(a, b, 11, 11, "#C9D3EA") + ell(a, b, 8.5, 8.5, "#FFFFFF") + ell(a - 3, b - 3, 2.6, 2.6, "#B8A9DC") for a, b in jewels), shadow=False, rot=rot)


def flame(x: float, y: float, s: float) -> str:
    out = path("M-70 0 Q-96 -60 -60 -100 Q-54 -70 -40 -76 Q-46 -140 -4 -178 Q0 -130 26 -120 Q36 -140 34 -156 Q78 -100 66 -58 Q76 -64 78 -76 Q98 -30 66 0Z", "#E8703A")
    return group(x, y, s, out + path("M-44 0 Q-60 -44 -30 -72 Q-24 -52 -14 -58 Q-14 -96 8 -116 Q12 -78 32 -66 Q52 -36 40 0Z", "#F7B64A") + path("M-20 0 Q-26 -30 0 -56 Q24 -30 18 0Z", "#FFF0B0"))


def coat(x: float, y: float, s: float, col: str = "#B8502F") -> str:
    out = path("M-20 -60 L-64 -40 L-54 -12 L-34 -20 L-38 46 H38 L34 -20 L54 -12 L64 -40 L20 -60 L0 -44Z", col)
    return group(x, y, s, out + stroke("M0 -44 V44 M-26 30 l5 8 M20 4 l5 8 M-20 -8 l5 8 M22 28 l5 8", "#7E3320", 3.4), shadow=False)


def puff(x: float, y: float, s: float, col: str = "#F4F1FA") -> str:
    """A rolling bank of cloud for the chariot."""
    out = "".join(ell(a, b, r, r * .72, col) for a, b, r in ((-150, 6, 52), (150, 6, 52), (-92, -14, 60), (92, -14, 60), (0, -4, 78), (-46, 22, 60), (52, 22, 60)))
    return group(x, y, s, out + stroke("M-160 6 q16 -22 36 -6 q8 16 -10 18 M110 8 q16 -22 38 -6 q8 16 -10 18 M-24 20 q18 -22 40 -4 q8 16 -12 18", "#C3C6E4", 5))


def chariot(x: float, y: float, s: float, riders: str) -> str:
    """The moon chariot on its cloud, riders standing behind the rail."""
    out = "".join(rect(a, -250, 12, 180, GOLD_D) for a in (-126, 114)) + rect(-118, -236, 236, 170, "#5E5C9C") + riders
    out += rect(-138, -112, 276, 58, GOLD) + stroke("M-124 -98 H124 M-124 -68 H124", GOLD_D, 4) + "".join(ell(a, -83, 9, 9, "#FFF6DC") for a in (-90, -45, 0, 45, 90))
    out += path("M-172 -234 Q-100 -252 -84 -304 Q0 -330 84 -304 Q100 -252 172 -234 Q0 -262 -172 -234Z", GOLD) + ell(0, -318, 15, 15, "#FFF6DC")
    for a in (-96, 96):
        out += ell(a, -40, 40, 40, GOLD_D) + ell(a, -40, 30, 30, "#8A7FC0") + stroke(f"M{a - 30} -40 h60 M{a} -70 v60", GOLD, 6) + ell(a, -40, 9, 9, GOLD)
    return group(x, y, s, out + puff(0, 0, 1.12))


def letter(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    return group(x, y, s, rect(-24, -16, 48, 32, "#FFFDF4") + stroke("M-14 -8 v16 M-4 -8 v12 M6 -8 v15 M15 -8 v9", "#6B6480", 2.6), shadow=False, rot=rot)


def folded_robe(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, "".join(rect(-48 - i * 3, -22 + i * 9, 96 + i * 6, 15, PLUM[i], 6) for i in (3, 2, 1, 0)) + stroke("M-14 -20 L4 -8 L18 -20", PLUM[2], 4), shadow=False)


def word(x: float, y: float, text: str, size: int = 44, col: str = "#4A2A5E", rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF8E6" stroke-width="7" paint-order="stroke">{text}</text>')


def broom(x: float, y: float, rot: float = 0, s: float = 1) -> str:
    return group(x, y, s, stroke("M0 60 V-90", WOOD, 7) + path("M-8 -86 L-26 -146 H26 L8 -86Z", STRAW) + stroke("M-12 -96 L-16 -140 M0 -92 V-140 M12 -96 L16 -140", STRAW_D, 3), shadow=False, rot=rot)


def pan(x: float, y: float, rot: float = 0) -> str:
    return group(x, y, 1, stroke("M0 0 V-34", "#4A4652", 8) + ell(0, -58, 28, 28, "#4A4652") + ell(0, -58, 20, 20, "#6B6676"), shadow=False, rot=rot)


def ladder(x: float, y: float, h: float, lean: float) -> str:
    rungs = " ".join(f"M{-22} {-r} H22" for r in range(24, int(h) - 10, 34))
    return group(x, y, 1, stroke(f"M-22 0 V{-h} M22 0 V{-h}", "#D3A872", 8) + stroke(rungs, "#D3A872", 6), rot=lean)


# ---------------------------------------------------------------- pages
NIGHTWOOD, NIGHTWOOD_D = "#2C6470", "#1D4654"
svg(1, "The Moon Princess",
    "In front of an enormous golden moon, a princess with very long black hair stands in layered plum robes. An old man in a green jacket and an old woman in a russet robe stand smiling on either side of her. Tall bamboo frames the night.", NIGHT,
    [stars(SKYFUL), moon(400, 276, 226), torn("M-20 500 Q200 452 420 470 Q640 454 820 500 V640 H-20Z", "#2F5F6C"), grove([30, 96, 716, 776], 30, STALK, STALK_D),
     leaves(110, 90, 1.5, STALK_L), leaves(690, 70, 1.5, STALK_L, True), leaves(40, 250, 1.3), leaves(766, 236, 1.3, STALK, True),
     torn("M-20 552 Q300 516 820 548 V640 H-20Z", "#3F7F78"), lady(400, 580, 1.72, "happy"),
     folk(208, 584, 1.16, "pa", "happy", ((-46, -86), (30, -120)), 7), folk(596, 584, 1.12, "ma", "happy", ((-30, -120), (46, -86)), -7)])

svg(2, "Chop, chop, chop",
    "On a misty green morning in a bamboo wood, an old man in a green jacket and a soft black cap swings a small axe at a tall stalk. A basket of cut bamboo stands beside him.", MORNING,
    [grove([60, 170, 330, 470, 640, 740], 16, "#A8D3BE", "#86BBA6"), torn("M-20 470 Q260 430 520 462 Q700 440 820 470 V640 H-20Z", "#8CC19B"),
     grove([110, 700], 34, "#6FB59C", "#4C9180"), bamboo(476, 40), leaves(120, 120, 1.7, "#6FB59C"), leaves(690, 60, 1.8, STALK, True), leaves(490, 40, 1.6), leaves(462, 170, 1.4, "#6FB59C", True),
     torn("M-20 548 Q360 510 820 552 V640 H-20Z", "#5FA27C"), path("M452 398 L482 386 L484 414Z", CREAM),
     group(640, 580, 1.0, stroke("M-34 -60 L-46 -176 M-8 -60 L-10 -196 M18 -60 L24 -184 M38 -60 L56 -164", STALK, 17), shadow=False), basket(640, 584, 1.0),
     folk(290, 578, 1.62, "pa", "smile", ((38, -96), (72, -122)), 7, front=stroke("M22 -88 L98 -134", WOOD_D, 8) + path("M84 -138 L100 -148 L122 -120 L104 -108Z", "#AEB7C6")), word(560, 250, "Chop!", 50, "#2F6E5A", -6)])

svg(3, "One bamboo was glowing",
    "The bamboo wood is deep blue-green and shady, but one stalk shines with soft silver-gold light. Far to one side the old man stands with his arms out and his mouth open, his axe on the ground.", SHADE,
    [grove([40, 130, 220, 400, 640, 700], 14, "#2C6A70", "#225560"), glow(300, 330, 300, op=.12), torn("M-20 500 Q260 468 520 492 Q700 474 820 500 V640 H-20Z", "#22565C"),
     grove([80, 480, 770], 30, NIGHTWOOD, NIGHTWOOD_D), bamboo(300, 46, "#FFF0B4", "#F2D584"), glow(300, 380, 110, "#FFFFFF", .22),
     leaves(90, 60, 1.9, NIGHTWOOD), leaves(760, 90, 2, NIGHTWOOD, True), leaves(490, 130, 1.5, NIGHTWOOD), leaves(316, 120, 1.4, "#F2E3A0"), leaves(286, 230, 1.2, "#F2E3A0", True),
     torn("M-20 552 Q360 524 820 556 V640 H-20Z", "#1B474F"), folk(620, 574, .98, "pa", "oh", ((-62, -120), (60, -118)), -8),
     group(520, 584, 1, stroke("M-30 0 L26 -8", WOOD, 7) + path("M20 -20 L38 -22 L42 6 L24 8Z", "#AEB7C6"), shadow=False)])

svg(4, "Lost or found?",
    "Close up: inside a hollow in the thick green stalk stands a tiny girl in a pale gold robe, shining. The old man bends near with wide eyes and holds out his flat hand beside her.", SHADE,
    [grove([30, 120, 700, 780], 22, "#2C6A70", "#225560"), glow(280, 320, 290, op=.15), bamboo(280, 230, top=-40, shift=130, step=470),
     path("M196 180 Q280 128 364 180 V420 Q280 462 196 420Z", "#FFF6D0"), glow(280, 310, 80, "#FFFFFF", .3), lady(280, 428, 1.0, "happy", ((-40, -100), (44, -112)), 5, LITTLE, young=True),
     leaves(400, 40, 1.8, STALK), folk(596, 770, 2.35, "pa", "oh", ((-104, -140), (52, -60)), -8, front=path("M-128 -148 Q-104 -154 -88 -146 Q-88 -132 -104 -131 Q-124 -134 -128 -148Z", SKIN))])

svg(5, "The softest basket",
    "At night in a little wooden hut, the old man and the old woman kneel on either side of a woven basket and smile down. The tiny girl sits up in it, holding an acorn cup, and her light fills the room.", DEEP,
    room("#6E5A62", "#8A6A58", "#6A4E42") + [rect(70, 90, 130, 120, "#232C5C"), stars([(96, 120), (170, 150), (120, 184)]), stroke("M70 90 H200 V210 H70Z M135 90 V210", WOOD_D, 8),
     stroke("M640 20 L598 172 M640 20 L682 172", WOOD_D, 4), basket(640, 206, .56), glow(400, 370, 330, op=.13), rect(290, 520, 220, 18, WOOD), rect(306, 536, 18, 40, WOOD_D), rect(476, 536, 18, 40, WOOD_D),
     basket(400, 524, 1.35, path("M-66 -58 Q-60 -90 -20 -78 Q20 -96 60 -76 L68 -56Z", "#F6D5DC") + lady(0, 2, .72, "happy", ((-12, -122), (12, -122)), 0, LITTLE, young=True, front=path("M-15 -138 H15 Q13 -118 0 -116 Q-13 -118 -15 -138Z", "#9A6B3E"))),
     folk(160, 578, 1.5, "pa", "happy", ((-34, -100), (52, -118)), 8, sit=True), folk(640, 578, 1.45, "ma", "happy", ((-52, -118), (34, -100)), -8, sit=True)])

svg(6, "Clink!",
    "In the sunshine the old man tips up a cut piece of bamboo and gold coins tumble out. The old woman holds out her basket to catch them. Behind them stands a fine new house with a wide dark roof.", DAY,
    [torn("M-20 330 Q220 262 460 318 Q640 270 820 330 V640 H-20Z", "#A9CFC0"), manor(420, 440, .92, lit=False), torn("M-20 440 Q300 414 820 446 V640 H-20Z", "#8CC19B"),
     grove([24, 780], 26, STALK, STALK_D, 520), leaves(40, 110, 1.4), leaves(764, 90, 1.4, STALK, True), torn("M-20 520 Q300 498 820 528 V640 H-20Z", "#6BAA80"),
     folk(250, 584, 1.45, "pa", "oh", ((36, -148), (84, -166)), 8, front=stroke("M12 -140 L112 -176", STALK, 32) + stroke("M44 -168 L54 -138", STALK_D, 5) + ell(113, -176, 9, 15, "#F6F0C6")),
     coins([(430, 334), (448, 362), (436, 392), (462, 408), (446, 434), (470, 384)]), folk(556, 584, 1.45, "ma", "happy", ((-104, -72), (-12, -72)), -8, front=basket(-58, -36, .64, coins([(-30, -68), (0, -72), (30, -68)]))),
     coins([(400, 580), (436, 590), (372, 592)]), word(420, 112, "Clink!", 48, "#8A5A14", -5)])

svg(7, "One moon, two moons, three moons",
    "Three tall blue panels, each with a full moon. In the first the shining girl is as small as a rice pot, in the second she is as tall as a big water jar, and in the third she is grown up, with long black hair and plum robes.", NIGHT,
    [rect(18, 18, 240, 564, "#3A4A86", 14, True), rect(280, 18, 240, 564, "#4B5596", 14, True), rect(542, 18, 240, 564, "#6462A6", 14, True),
     *[moon(a, 110, 48) for a in (138, 400, 662)], *[rect(a, 536, 240, 46, "#2F6B70", 12) for a in (18, 280, 542)],
     glow(98, 490, 90), lady(98, 548, .5, "happy", ((-40, -100), (40, -100)), 5, LITTLE, young=True), group(190, 548, 1, ell(0, -46, 50, 46, "#4A4652") + rect(-58, -90, 116, 16, WOOD, 6) + rect(-14, -104, 28, 16, WOOD_D, 5)),
     glow(346, 440, 130), lady(346, 550, 1.0, "smile", ((-12, -116), (12, -116)), 6, LITTLE, young=True), group(462, 550, 1, path("M-34 -206 H34 Q64 -150 46 -60 Q38 0 24 0 H-24 Q-38 0 -46 -60 Q-64 -150 -34 -206Z", "#8E5A48") + ell(0, -206, 36, 10, "#5E3A30") + path("M-50 -146 Q0 -124 52 -146 L52 -124 Q0 -102 -51 -124Z", "#C98B62")),
     glow(662, 380, 190), lady(662, 556, 1.55, "happy", ((-36, -98), (36, -98)), -5)])

svg(8, "A house like a lantern",
    "Night. The big house glows gold through its paper screens, and the princess stands shining in the open doorway. In the garden the old man and the old woman dance with their arms in the air, under strings of lanterns.", DEEP,
    [stars(SKYFUL), glow(400, 330, 380, op=.12), torn("M-20 420 Q240 380 820 424 V640 H-20Z", "#24505C"), manor(400, 470, 1.24, door=lady(0, -46, .56, "happy", ((-40, -96), (40, -96)))),
     torn("M-20 500 Q300 476 820 506 V640 H-20Z", "#2F6B66"), grove([14, 786], 28, NIGHTWOOD, NIGHTWOOD_D),
     stroke("M20 90 Q200 190 400 70 Q600 190 780 90", "#D9C9A0", 3), *[group(a, b, 1, ell(0, 20, 17, 21, c) + stroke("M-8 0 H8 M-8 40 H8", WOOD_D, 5), shadow=False) for a, b, c in ((110, 128, "#F0A26A"), (210, 138, "#F2CF86"), (590, 138, "#F2CF86"), (690, 128, "#F0A26A"))],
     folk(186, 586, .96, "pa", "happy", UP, 6, rot=-6), folk(614, 586, .94, "ma", "happy", ((-62, -196), (58, -150)), -6, rot=6)])


def peeper(x: float, y: float, who: str, mood: str, look: float, nose: str = "") -> str:
    """A knight's face at a round hole in the fence, his tall hat sticking up above it."""
    cid = f"h{x:g}"
    hat = path("M-24 0 L-15 -72 Q4 -86 19 -68 L26 0Z", "#2C2A36") + path("M-16 -66 Q4 -88 20 -64 Q4 -72 -16 -66Z", "#FFFFFF")
    face = f'<clipPath id="{cid}"><circle r="42"/></clipPath>' + ell(0, 0, 48, 48, WOOD_D) + f'<g clip-path="url(#{cid})"><circle r="42" fill="{KNIGHTS[who][0]}"/><g transform="translate(0 2) scale(1.3)">{folk_head(who, mood, look, nose=nose)}</g></g>'
    return group(x, 266, 1.1, hat, shadow=False), group(x, y, 1, face, shadow=False)


HOLES = [peeper(82, 356, "blue", "smile", 5), peeper(240, 344, "green", "happy", 4), peeper(400, 360, "orange", "oh", 3), peeper(560, 344, "yellow", "sad", -3, "#E0564A"), peeper(718, 356, "pink", "smile", -5)]
svg(9, "Five knights at the fence",
    "Snow is falling. Five knights peep through five round holes in a wooden fence, and the tops of their tall black hats stick up behind it, each with snow on it. One has a red nose. In front, the old man sweeps the snow.", SNOW,
    [torn("M-20 220 Q220 150 460 200 Q640 160 820 220 V640 H-20Z", "#B9C9DC"), *[h[0] for h in HOLES], *[rect(a, 250, 78, 236, "#B58A66" if (a // 80) % 2 else "#A67B58") for a in range(0, 800, 80)],
     rect(-10, 240, 820, 20, WOOD_D), torn("M-20 240 Q200 226 400 236 Q600 226 820 240 V250 H-20Z", "#FFFFFF"), rect(-10, 432, 820, 18, WOOD_D), *[h[1] for h in HOLES], torn("M-20 480 Q300 462 820 484 V640 H-20Z", "#F6F8FC"),
     group(344, 588, 1.0, stroke("M66 -150 L6 -40", WOOD, 8) + path("M14 -46 L-6 -56 L-46 2 L6 6Z", STRAW), shadow=False), folk(460, 590, .8, "pa", "grump", ((-88, -142), (-70, -104)), -5),
     *[ell(a, b, 4.5, 4.5, "#fff") for a, b in ((40, 90), (120, 170), (190, 60), (270, 140), (340, 40), (430, 110), (500, 50), (590, 130), (660, 40), (740, 120), (780, 200), (60, 520), (650, 540), (740, 500), (180, 540), (320, 180), (480, 190))]])


def card(x: float, y: float, inner: str) -> str:
    return group(x, y, 1, ell(0, 0, 64, 64, GOLD) + ell(0, 0, 57, 57, "#3D4078") + inner)


svg(10, "Five impossible things",
    "The princess kneels in the middle of a room and holds up one finger, smiling a little. Around her float five round pictures: a shining bowl, a jewelled branch, a red coat, a dragon with a rainbow stone on its head, and a swallow with a shell.", DAY,
    room("#E9D9BE", "#C8B77E", "#A99A62") + [*[path(f"M{a} 150 L{a + 80} {150 + b} V{430 + b} L{a} 430Z", c) for a, b, c in ((240, 16, "#6FB0A4"), (320, 0, "#83BFB0"), (400, 0, "#6FB0A4"), (480, 0, "#83BFB0"))],
     card(96, 330, ell(0, 4, 48, 40, "#FFF0B0", .35) + path("M-34 -12 H34 Q30 26 12 28 H-12 Q-30 26 -34 -12Z", "#C9CDD8") + ell(0, -12, 34, 8, "#FFF6CF")),
     card(178, 150, branch(.68, 0, 0, 44)), card(400, 104, coat(0, 4, .74)),
     card(622, 150, path("M-44 32 Q-54 -6 -22 -14 Q-14 -34 12 -28 Q40 -30 48 -2 Q46 14 18 14 Q-4 14 -8 32Z", "#5FA98C") + stroke("M-14 -24 l-14 -14 M2 -29 l-6 -17", "#F2CF86", 5) + ell(14, -12, 6, 6, "#fff") + ell(16, -12, 3, 3, INK) + stroke("M40 2 q8 14 0 24", "#F2CF86", 3) + ell(20, -36, 11, 11, "#E57A86") + ell(20, -36, 8, 8, "#F2CF86") + ell(20, -36, 5, 5, "#7FC4E8")),
     card(704, 330, path("M-46 -18 Q-18 -28 0 -8 Q14 -40 46 -44 Q34 -10 14 4 Q0 18 -22 8 L-52 16 L-34 0Z", "#3A4C8C") + ell(10, 0, 11, 9, "#F0E9DC") + ell(22, -6, 10, 9, "#C8583F") + ell(24, -9, 2.4, 2.4, INK) + path("M31 -8 L42 -2 L30 0Z", GOLD) + path("M-6 40 Q-16 22 8 18 Q30 24 20 42 Q8 48 -6 40Z", "#F6D5DC") + stroke("M8 20 L2 40 M8 20 L14 40", "#D98BA5", 3)),
     glow(400, 420, 210, op=.18), lady(400, 580, 1.62, "smile", ((-34, -100), (58, -146)), 0, sit=True, front=stroke("M58 -148 V-168", SKIN, 7))])

svg(11, "Does it shine?",
    "In a dark room, the blue knight kneels beside a plain grey stone bowl on a gold cloth and grins hopefully. The bowl is dull. The princess, kneeling opposite, is the only thing glowing, and she looks sideways at him.", DEEP,
    room("#2B2E58", "#3B3A62", "#2A2A50") + [group(372, 470, 1, stroke("M-24 0 H24 M0 0 V-130", "#77739C", 9) + rect(-28, -196, 56, 66, "#5C5A86") + stroke("M-6 -204 q-10 -16 2 -30 q12 -12 0 -26", "#A9ABCB", 5, .8)),
     glow(620, 370, 270, op=.14), lady(620, 582, 1.62, "smile", ((-60, -96), (20, -104)), -8, sit=True), bowl(356, 580, 1.0),
     folk(160, 584, 1.5, "blue", "happy", ((-50, -96), (74, -78)), 8, sit=True)])

svg(12, "Knock, knock",
    "The green knight stands in the middle holding up a gold branch covered in white jewels, but his mouth has fallen open. Six jewellers in brown jackets crowd in at the door with their hands out. The princess watches from the other side.", DAY,
    room("#EBDCC6", "#C89F78", "#A67E5A") + [rect(500, 110, 300, 322, "#9CD3DC"), torn("M500 340 Q650 300 820 330 V432 H500Z", "#8CC19B"), stroke("M500 432 V110 H800", WOOD_D, 14), screen(40, 120, 150, 300, True), glow(130, 380, 180, op=.2),
     *[folk(a, 474, .88, "worker", "talk", ((-40, -86), (40, -86)), -6) for a in (560, 650, 740)], lady(134, 584, 1.4, "smile", HOLD, 8),
     folk(352, 586, 1.42, "green", "oh", ((-54, -92), (56, -188)), 8, front=branch(.82, 8, 56, -178)),
     *[folk(a, 588, .96, "worker", m, ((-52, -116), (44, -84)), -7) for a, m in ((534, "talk"), (636, "smile"), (738, "talk"))]])

svg(13, "FWOOSH!",
    "A red coat goes up in tall orange flames above a square hearth. The orange knight throws up his arms with his mouth wide open. The princess, kneeling on the other side, watches calmly. An empty box lies by the knight.", DEEP,
    room("#5B3F56", "#6D4A4C", "#533638") + [glow(400, 360, 330, "#FFB45A", .16), rect(270, 520, 260, 56, "#4A3A40"), rect(284, 508, 232, 26, "#8E8078"), flame(400, 524, 1.75), coat(400, 392, 1.05, "#8E3A28"), flame(352, 526, .62), flame(452, 526, .6),
     stroke("M330 200 q-16 -22 0 -40 q14 -18 0 -36 M470 190 q16 -22 0 -40 q-14 -18 0 -34", "#B9A3B4", 6, .7), lady(140, 584, 1.42, "smile", HOLD, 8, sit=True),
     group(560, 592, 1, path("M-36 -30 H36 L30 0 H-30Z", "#6B2F3A") + stroke("M-36 -30 H36", GOLD, 5)), folk(676, 584, 1.42, "orange", "oh", UP, -8), word(400, 96, "FWOOSH!", 56, "#A63A1E")])


def wave(y: int, amp: int, col: str, start: int) -> str:
    crest = f"M-40 {y} " + "".join(f"Q{a + 45} {y - amp} {a + 100} {y - amp * .35:g} Q{a + 80} {y + 6} {a + 150} {y} " for a in range(start, 860, 150))
    return torn(crest + "V660 H-40Z", col)


svg(14, "ATCHOO!",
    "A tiny wooden boat tips on huge dark blue waves in the rain. The yellow knight, with a red nose, clings to the mast and sneezes. A swallow flies past and looks at him. There is no dragon anywhere.", STORM,
    [*[group(a, b, c, "".join(ell(p, q, r, r * .7, "#59658A") for p, q, r in ((-70, 0, 46), (0, -14, 62), (70, 2, 48)))) for a, b, c in ((130, 60, 1.3), (430, 30, 1.4), (700, 70, 1.3))],
     stroke(" ".join(f"M{a} {b} l-14 40" for a, b in ((70, 170), (170, 220), (250, 140), (600, 180), (690, 240), (760, 160), (520, 120), (120, 300), (650, 320))), "#C9D5EA", 4, .7), wave(400, 80, "#4C6C9C", -100),
     group(410, 470, 1.25, stroke("M-46 -40 V-250", WOOD_D, 11) + path("M-52 -238 Q-150 -214 -140 -110 L-52 -118Z", CREAM) + stroke("M-60 -200 Q-110 -186 -136 -166 M-56 -160 L-138 -138", "#D9C9A0", 3)
           + folk(20, -10, .82, "yellow", "oh", ((-74, -122), (-70, -96)), 5, nose="#E0564A") + path("M-160 -66 Q0 -26 160 -70 Q140 14 84 20 H-90 Q-140 14 -160 -66Z", WOOD) + stroke("M-148 -38 Q0 -2 148 -42", WOOD_D, 4), rot=-9),
     wave(520, 90, "#35588C", -60), wave(590, 60, "#27467A", -130), word(610, 214, "ATCHOO!", 50, "#7A3B1E", 6),
     group(172, 236, 1.15, path("M-60 -14 Q-26 -34 0 -10 Q16 -52 56 -58 Q42 -14 18 4 Q0 20 -26 10 L-68 24 L-44 4Z", "#26346E") + ell(10, 2, 14, 11, "#F0E9DC") + ell(27, -8, 13, 12, "#C8583F") + ell(30, -12, 5, 5, "#fff") + ell(31.5, -12, 2.8, 2.8, INK) + path("M38 -12 L54 -5 L38 -1Z", GOLD), shadow=False)])

svg(15, "A moon as thin as a fingernail",
    "Seen from behind, the princess sits alone at the edge of the veranda with her long black hair flowing down over her plum robes. She looks up at a thin new moon. The old man and the old woman stand by a sliding screen, worried, with a rice ball for her.", DEEP,
    [stars(SKYFUL + [(300, 240)]), moon(420, 140, 66, "thin"), torn("M-20 380 Q200 312 420 366 Q620 318 820 372 V640 H-20Z", "#2A4670"), torn("M-20 430 Q300 404 820 436 V640 H-20Z", "#23505E"),
     *[stroke(f"M{a} 460 Q{a + 6} 400 {a + b} 350", NIGHTWOOD, 5) for a, b in ((250, -14), (266, 10), (282, 28))], rect(-10, 470, 820, 150, "#8A6A62"), stroke("M0 512 H800 M0 560 H800", "#6A4E50", 4), rect(-10, 462, 820, 14, WOOD_D),
     rect(-10, -10, 820, 30, WOOD_D), rect(150, -10, 18, 482, WOOD_D), lady_back(350, 556, 1.5), folk(690, 584, 1.12, "pa", "sad", ((-52, -104), (40, -90)), -8), folk(592, 592, 1.0, "ma", "sad", ((-28, -112), (24, -112)), -8, front=path("M-24 -114 Q-20 -126 -6 -146 Q0 -152 6 -146 Q20 -126 24 -114Z", "#FFFFFF") + rect(-10, -128, 20, 15, "#2F4A44", 2) + rect(-34, -115, 68, 9, WOOD_D)),
     screen(728, 40, 110, 552, False), rect(0, 40, 130, 424, "#6E7BA8"), stroke("M0 146 H130 M0 252 H130 M0 358 H130 M65 40 V464", WOOD_D, 3)])

svg(16, "When the moon was half",
    "A half moon shines in the big open window. The princess kneels in the middle with tears on her cheeks. The old man and the old woman kneel close on either side holding on to her, crying a little too.", NIGHT,
    room("#544A72", "#7E6478", "#5F4A62") + [ell(400, 210, 196, 196, WOOD_D), ell(400, 210, 184, 184, "#222C5E"), stars([(280, 130), (310, 270), (520, 120), (540, 250), (360, 80)]), moon(400, 170, 74, "half"),
     glow(400, 430, 250, op=.14), lady(400, 586, 1.72, "sad", HOLD, 0, sit=True, tear=True),
     folk(232, 590, 1.56, "pa", "sad", ((-26, -92), (74, -118)), 8, sit=True, tear=True), folk(570, 590, 1.5, "ma", "sad", ((-78, -116), (26, -92)), -8, sit=True, tear=True)])

svg(17, "Guarding the house",
    "A huge yellow full moon rises behind the house. On the roof stand the old man with a broom and two neighbours with pans. Ladders lean on both sides. In front of the shut doors the old woman holds up a ladle, with five knights in a row on either side of her.", NIGHT,
    [stars(SKYFUL), moon(400, 190, 170), torn("M-20 430 Q240 400 820 434 V640 H-20Z", "#24505C"),
     folk(400, 214, .72, "pa", "grump", ((-50, -96), (62, -128)), 0, front=broom(62, -130)), folk(292, 212, .66, "worker", "smile", ((-58, -176), (44, -88)), 5, front=pan(-58, -172, -12)), folk(508, 212, .66, "worker", "oh", ((-44, -88), (58, -176)), -5, front=pan(58, -172, 12)),
     manor(400, 516, 1.0), torn("M-20 508 Q300 490 820 512 V640 H-20Z", "#2F6B66"), ladder(104, 530, 220, 12), ladder(696, 530, 220, -12),
     *[folk(a, 590, .72, k, m, r, v, nose=c) for a, k, m, r, v, c in ((66, "blue", "grump", ((-44, -88), (48, -150)), 4, ""), (196, "green", "smile", ((-48, -150), (44, -88)), 4, ""), (508, "orange", "oh", ((-46, -90), (50, -152)), -4, ""), (622, "yellow", "sad", HOLD, 0, "#E0564A"), (736, "pink", "grump", ((-50, -150), (46, -90)), -4, ""))],
     folk(352, 592, .92, "ma", "grump", ((-44, -88), (58, -150)), 0, front=stroke("M58 -130 V-206", WOOD, 7) + ell(58, -214, 17, 14, WOOD_D))])

MOONFOLK = {"layers": SILVER, "hair": "#E4E8F4", "skin": MOONSKIN}
svg(18, "Down rolled the cloud",
    "A golden chariot full of silver-robed moon people rides down from the full moon on a big pale cloud. Below, the old man lowers his broom and the old woman looks up. The doors of the house have slid open, and the princess stands shining inside.", DEEP,
    [stars(SKYFUL), moon(120, 112, 84), *[puff(a, b, c, "#CFCFEA") for a, b, c in ((150, 190, .36), (214, 236, .46))], torn("M-20 470 Q240 440 820 474 V640 H-20Z", "#24505C"),
     glow(326, 270, 230, op=.12), chariot(330, 380, .92, lady(-66, -46, .74, "smile", **MOONFOLK) + lady(66, -46, .74, "smile", **MOONFOLK) + lady(0, -44, .82, "smile", crown=True, **MOONFOLK)),
     glow(690, 420, 170, op=.16), rect(560, 220, 250, 340, WOOD), rect(596, 260, 190, 288, "#FFF0B8"), screen(566, 256, 40, 292, True, 1), screen(770, 256, 40, 292, True, 1), path("M508 240 Q580 200 610 110 H830 V236 Q660 214 508 240Z", "#5F4A52"), rect(540, 546, 280, 18, FLOOR),
     lady(690, 552, 1.24, "sad", HOLD, -8), torn("M-20 556 Q300 534 820 566 V640 H-20Z", "#2F6B66"),
     folk(110, 592, .82, "pa", "oh", ((-46, -90), (54, -92)), 6, front=broom(58, -116, 180, .8)), folk(478, 594, .78, "ma", "oh", ((-44, -92), (44, -92)), -4)])

svg(19, "Wait a little",
    "The princess, now in lilac robes, gives her folded plum robe and a letter to the old man and the old woman, who hold out their hands. Behind her a moon lady with silver hair waits, holding a robe of white feathers.", NIGHT,
    [stars(SKYFUL), moon(560, 130, 96), torn("M-20 430 Q300 396 820 436 V640 H-20Z", "#2A5A68"), grove([20, 70], 26, NIGHTWOOD, NIGHTWOOD_D), leaves(80, 90, 1.5, NIGHTWOOD), puff(700, 580, 1.0, "#DAD9F0"), torn("M-20 540 Q300 516 820 552 V640 H-20Z", "#357570"),
     lady(690, 566, 1.3, "smile", ((-36, -124), (36, -124)), -6, front=path("M-52 -128 Q0 -112 52 -128 L64 -36 Q0 -16 -64 -36Z", "#FFFFFF") + stroke(" ".join(f"M{a - 7} {b} q7 11 14 0" for b in (-108, -92, -76, -60, -44) for a in range(-40, 41, 16)), "#B9C2DE", 3), **MOONFOLK),
     glow(480, 400, 210, op=.14), lady(480, 584, 1.6, "smile", ((-74, -104), (-30, -92)), -8, LILAC),
     folk(126, 588, 1.3, "pa", "sad", ((-16, -102), (40, -104)), 8, front=letter(12, -108, 1.1, -4), tear=True), folk(270, 590, 1.32, "ma", "smile", ((16, -98), (56, -92)), 8, tear=True),
     folded_robe(336, 440, 1.0), ell(368, 432, 13, 13, SKIN), ell(292, 460, 12, 12, SKIN)])

svg(20, "Up and up",
    "The moon fills almost the whole sky. High in front of it, small and bright, the chariot carries the princess away in her white feather robe, and she waves. Far below on the dark hill, the old man, the old woman and five knights wave back.", DEEP,
    [stars(SKYFUL), moon(420, 236, 212), chariot(430, 270, .5, lady(0, -44, .98, "happy", ((-40, -100), (62, -190)), 0, FEATHER)), torn("M-20 466 Q200 402 420 452 Q640 408 820 462 V640 H-20Z", "#2A4670"),
     grove([20, 58, 748, 788], 20, NIGHTWOOD, NIGHTWOOD_D), leaves(60, 200, 1.4, NIGHTWOOD), leaves(740, 170, 1.4, NIGHTWOOD, True), torn("M-20 548 Q360 500 820 552 V640 H-20Z", "#1F4A58"),
     folk(326, 580, .74, "pa", "smile", ((-46, -90), (54, -208)), 4), folk(420, 580, .72, "ma", "smile", ((-54, -206), (44, -90)), 0),
     *[folk(a, 586, .56, k, "smile", r, v, nose=c) for a, k, r, v, c in ((132, "blue", ((-44, -88), (58, -206)), 5, ""), (228, "green", ((-58, -206), (44, -88)), 5, ""), (516, "orange", ((-44, -88), (58, -206)), -5, ""), (604, "yellow", ((-44, -88), (10, -156)), -5, "#E0564A"), (690, "pink", ((-58, -206), (44, -88)), -5, ""))]])

svg(21, "There you are",
    "On the veranda the old man and the old woman sit close together with the plum robe spread over their knees and the letter in his hand. They smile and she waves. The full moon shines above them, and its pale light falls on them both.", NIGHT,
    [stars(SKYFUL), moon(560, 138, 104), path("M470 190 L650 190 L720 600 H140Z", "#FFF3C4", flat=True).replace("/>", ' opacity=".16"/>'), torn("M-20 372 Q220 320 460 366 Q660 330 820 372 V640 H-20Z", "#33507E"), torn("M-20 430 Q300 402 820 436 V640 H-20Z", "#2A5F6A"),
     rect(-10, 500, 820, 130, "#94736A"), stroke("M0 556 H800", "#6A4E50", 4), rect(-10, 490, 820, 14, WOOD_D), grove([30, 770], 26, NIGHTWOOD, NIGHTWOOD_D, 494), leaves(44, 110, 1.6, NIGHTWOOD), leaves(756, 250, 1.4, NIGHTWOOD, True),
     folk(318, 570, 1.5, "pa", "happy", ((-44, -92), (24, -104)), 6, sit=True, front=letter(-46, -106, .9, -8)), folk(486, 570, 1.46, "ma", "happy", ((-34, -96), (56, -200)), 6, sit=True),
     "".join(path(f"M{214 - i * 4} {566 + i * 7} Q240 {506 + i * 3} 330 {512 + i * 2} Q400 {522 + i * 2} 480 {512 + i * 2} Q566 {506 + i * 3} {592 + i * 4} {566 + i * 7} Q400 {584 + i * 7} {214 - i * 4} {566 + i * 7}Z", PLUM[i]) for i in (3, 2, 1, 0)),
     group(668, 572, 1, ell(0, -4, 40, 9, WOOD_D) + path("M-22 -34 H22 Q20 -6 0 -6 Q-20 -6 -22 -34Z", STALK) + stroke("M-6 -44 q-7 -9 0 -18 M7 -44 q-7 -9 0 -18", "#fff", 3.4, .7))])
