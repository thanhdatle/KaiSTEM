#!/usr/bin/env python3
"""Generates the 20 flip-book SVGs for "Why the Sea Is Salt".

Usage: python3 seasalt_gen.py <output-dir>

The cast is fixed (LOOKS): Nils = blue jumper, red cap; Kari = green dress, yellow braids; Gunnar = plum coat,
black hat, brown beard; Marit = mustard dress, red headscarf; the old man = moss green, very long white beard;
the captain = navy coat, ginger beard; two sailors in striped shirts. The mill always has a red painted base,
two grey stones, and an upright handle with a red knob; its spout is on the right (flip: left).
"""
import sys
from functools import partial

from paper import INK, cloud, craft, ell, group, path, person, rect, stroke, sun, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "seasalt")
SNOW, CREAM, GOLD = "#F4F8FD", "#FFF4DF", "#F2C14A"
WOOD, WOOD_D, BARN, BARN_D = "#A8754A", "#6E4729", "#B23A2E", "#86261F"
OATS, OATS_D, SEA, SEA_D = "#F3DDA6", "#D9B974", "#2B6A9C", "#1C4A78"
DAWN = [(0, "#8FA8D8"), (.6, "#F6C9C4"), (1, "#FBE6D2")]
NIGHT = [(0, "#101C45"), (1, "#40609E")]
DAY = [(0, "#6DBBE4"), (1, "#E9F5EC")]
DUSK = [(0, "#5A5C9E"), (.55, "#EE9A6B"), (1, "#FBDDA0")]
DOWN, UP = ((-46, -88), (46, -88)), ((-60, -196), (60, -196))
LEGS = stroke("M-14 -80 V-14 M14 -80 V-14", "LEG", 22)  # person()'s straight legs, swapped out by figure(run=True)


# ---------------------------------------------------------------- people
def hat_black() -> str:
    return path("M-26 -20 L-22 -64 H22 L26 -20Z", "#2D2A38") + path("M-48 -18 Q0 -34 48 -18 Q0 -8 -48 -18Z", "#2D2A38") + stroke("M-25 -28 Q0 -34 25 -28", GOLD, 6)


def hat_sea() -> str:
    return path("M-34 -20 Q-42 -56 0 -56 Q42 -56 34 -20 Q0 -32 -34 -20Z", "#1D2F55") + stroke("M-33 -22 Q0 -34 33 -22", GOLD, 6) + ell(0, -42, 6, 6, GOLD)


def hat_straw() -> str:
    return path("M-24 -20 Q-24 -52 0 -52 Q24 -52 24 -20Z", "#F3D27A") + path("M-50 -14 Q0 -40 50 -14 Q0 -22 -50 -14Z", "#E0B54C")


def buttons(col: str) -> str:
    return "".join(ell(0, b, 4, 4, col) for b in (-128, -110, -92))


JUMPER = stroke("M-30 -120 l8 -8 l8 8 l8 -8 l8 8 l8 -8 l8 8 l8 -8 l4 6", "#FFFFFF", 4) + stroke("M-32 -108 H32", "#FFFFFF", 3) + rect(12, -100, 17, 15, "#E2A33C", 2)
STRIPES = stroke("M-32 -130 H32 M-34 -114 H34 M-36 -98 H36", "#3A6EA8", 6)
BODICE = path("M-27 -148 H27 L31 -106 H-31Z", BARN) + stroke("M-10 -142 L10 -130 M10 -142 L-10 -130 M-10 -128 L10 -116 M10 -128 L-10 -116", GOLD, 3)
LONG_BEARD = path("M-25 12 Q-32 74 0 112 Q32 74 25 12 Q14 30 0 28 Q-14 30 -25 12Z", "#FFFFFF") + stroke("M-9 44 Q-10 70 -3 88 M9 44 Q10 70 3 88", "#D5DCE6", 3) + stroke("M-13 14 q6 -5 13 0 q7 -5 13 0", "#E6EBF2", 6) + ell(0, 23, 5, 3, "#8E3B33")
LOOKS = {  # person() settings, things worn on the body, things worn on the head
    "nils": (dict(robe="#3F78B5", robe_d="#2C5788", hair="#D2402F", style="cap", legs="#6B5A4A"), JUMPER, ell(0, -44, 9, 9, "#fff")),
    "kari": (dict(robe="#3E8C6A", robe_d="#2B674D", hair="#E3B04B", style="braids", apron=CREAM), BODICE, ""),
    "gunnar": (dict(robe="#7A3B66", robe_d="#58284A", hair="#5A3A28", beard="#6E4630", legs="#3B3A4A", shoes="#2D2A38"), buttons(GOLD) + stroke("M-38 -78 Q0 -70 38 -78", "#E9D9C0", 11), hat_black()),
    "marit": (dict(robe="#E0A330", robe_d="#B57D1A", hair="#C23B32", style="scarf", apron="#FFF4DF"), "", ""),
    "old": (dict(robe="#64804F", robe_d="#48603A", hair="#FFFFFF", beard="#FFFFFF"), stroke("M-39 -84 Q0 -76 39 -84", WOOD_D, 8), LONG_BEARD),
    "captain": (dict(robe="#27406E", robe_d="#1A2C50", hair="#D9722B", beard="#D9722B", legs="#D8C9A8", shoes="#2D2A38"), buttons(GOLD), hat_sea()),
    "sailor1": (dict(robe="#F7F2E6", robe_d="#D9D2C0", hair="#D2402F", style="cap", legs="#35507F"), STRIPES, ""),
    "sailor2": (dict(robe="#F7F2E6", robe_d="#D9D2C0", hair="#2F8C85", style="cap", legs="#5B4A3C"), STRIPES, ""),
    "mower1": (dict(robe="#C9553B", robe_d="#9A3C28", hair="#8A5A34", legs="#4E5B77"), "", hat_straw()),
    "mower2": (dict(robe="#5E9BB5", robe_d="#40788F", hair="#4A2E22", style="braids", apron=CREAM), "", hat_straw()),
}


def figure(name: str, x: float, y: float, s: float, mood: str = "smile", arms: tuple = DOWN, front: str = "", run: bool = False, rot: float = 0, flip: bool = False) -> str:
    """One of LOOKS, about 230 units tall. run: striding to the right (flip: left)."""
    look, worn, hat = LOOKS[name]
    out = person(0, 0, 1, **look, mood=mood, arms=arms, front=worn + front, hat=hat)
    if run:
        leg, shoe = look["legs"], look.get("shoes", "#5A4232")
        stride = stroke("M-12 -80 L-22 -48 L-58 -36 M14 -80 L42 -50 L46 -14", leg, 20) + ell(-64, -40, 8, 14, shoe) + ell(55, -9, 15, 8, shoe)
        out = out.replace(LEGS.replace("LEG", leg), stride).replace(ell(-15, -4, 14, 7, shoe) + ell(15, -4, 14, 7, shoe), "")
    return group(x, y, s, out, flip, shadow=False, rot=rot)


def folk(i: int, x: float, y: float, s: float, mood: str = "happy", arms: tuple = UP, front: str = "") -> str:
    """One of the little people of the hill, in a tall pointed hat."""
    robe, dark, hat = [("#D9803A", "#AE5E22", "#3E8C6A"), ("#5C9E8C", "#3F7567", "#D9503F"), ("#C9503F", "#98362A", "#E8B53C"), ("#8468A8", "#5F4882", "#5FA8C8"), ("#D8AE3C", "#A98222", "#8A4A78")][i % 5]
    cone = path("M-35 -14 Q0 -30 35 -14 L8 -92 Q0 -104 -6 -90Z", hat) + stroke("M-34 -15 Q0 -31 34 -15", CREAM, 7) + ell(1, -98, 8, 8, GOLD)
    return person(x, y, s, robe=robe, robe_d=dark, hair=("#8A5A34", "#E9E4DC", "#C9762F")[i % 3], beard="#E9E4DC" if i % 3 == 1 else "", mood=mood, arms=arms, front=front, hat=cone)


# ---------------------------------------------------------------- things
def rose(x: float, y: float, s: float = 1, col: str = "#FFF4DF") -> str:
    """A painted flower between two curling leaves, for cupboards, plates and the mill."""
    curls = stroke("M-10 0 Q-26 -14 -38 -2 Q-42 8 -33 9 M10 0 Q26 -14 38 -2 Q42 8 33 9", GOLD, 4)
    return group(x, y, s, curls + "".join(ell(a, b, 6, 6, col) for a, b in ((-7, -4), (7, -4), (-5, 6), (5, 6), (0, -8))) + ell(0, 0, 4.5, 4.5, "#E8893A"), shadow=False)


def mill(x: float, y: float, s: float = 1, flip: bool = False, turn: bool = True, rot: float = 0) -> str:
    """The hand-mill, about 160 wide and 125 tall, standing at (x, y). Its spout ends near (82, -36)."""
    out = path("M48 -52 L84 -42 L82 -30 L48 -30Z", WOOD) + path("M-60 0 L-52 -34 H52 L60 0Z", BARN) + stroke("M-56 -5 H56", GOLD, 4) + rose(0, -18, .92)
    out += rect(-54, -54, 108, 22, "#7E8698", 9) + rect(-46, -78, 92, 25, "#A9B0C0", 10) + ell(0, -78, 46, 11, "#CBD0DB") + ell(-6, -78, 10, 4, "#4C5162")
    out += stroke("M30 -78 V-114", WOOD_D, 10) + ell(30, -118, 10, 10, "#E0503C")
    if turn:
        out += stroke("M-60 -78 Q-62 -104 -26 -106 M-34 -114 L-24 -106 L-33 -97 M66 -70 Q74 -94 52 -106", "#FFFFFF", 5, .9)
    return group(x, y, s, out, flip, rot=rot)


def ham(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    out = stroke("M30 -8 L58 -20", "#FFF6E4", 12) + ell(61, -27, 8, 8, "#FFF6E4") + ell(65, -16, 8, 8, "#FFF6E4")
    out += path("M-40 4 Q-42 -30 -4 -30 Q28 -28 42 -12 Q40 2 24 12 Q-2 32 -26 24 Q-40 18 -40 4Z", "#C65A48") + path("M-32 4 Q-32 -20 -12 -20 Q2 -16 0 2 Q-4 20 -20 18 Q-32 14 -32 4Z", "#F2A79A", flat=True) + ell(-15, 0, 5, 5, "#FFF6E4")
    return group(x, y, s, out, rot=rot)


def herring(x: float, y: float, s: float = 1, rot: float = 0, flip: bool = False) -> str:
    out = path("M-26 0 L-46 -14 L-42 0 L-46 14Z", "#4F7FA6") + path("M-32 0 Q-6 -20 34 0 Q-6 20 -32 0Z", "#9CC3DA") + path("M-32 0 Q-6 -20 34 0 Q-4 -6 -32 0Z", "#4F7FA6", flat=True)
    return group(x, y, s, out + ell(22, -1, 3.6, 3.6, "#fff") + ell(23, -1, 2, 2, INK) + stroke("M12 -5 Q8 1 12 6", "#3E6A8C", 2), flip, shadow=False, rot=rot)


def pot(x: float, y: float, s: float = 1, rot: float = 0, full: str = "") -> str:
    out = stroke("M-40 -52 Q0 -104 40 -52", "#3A3A48", 6) + ell(0, -52, 46, 13, full or "#1E1E28") + path("M-46 -52 Q0 -30 46 -52 Q56 -18 32 0 H-32 Q-56 -18 -46 -52Z", "#4B4C5C") + stroke("M-32 -30 Q-34 -16 -24 -8", "#7A7C90", 5)
    return group(x, y, s, out, shadow=False, rot=rot)


def bowl(x: float, y: float, s: float = 1, fish: bool = False) -> str:
    out = ell(0, -24, 36, 11, OATS) + ell(0, -28, 8, 4, "#FFD54F") + (herring(0, -34, .8, -8) if fish else "")
    return group(x, y, s, out + path("M-38 -24 Q0 -8 38 -24 Q32 4 0 4 Q-32 4 -38 -24Z", "#2F6FA8") + stroke("M-30 -8 Q0 4 30 -8", GOLD, 4), shadow=False)


def spoon(x: float, y: float, rot: float = 0) -> str:
    return group(x, y, 1, stroke("M0 16 V-24", WOOD_D, 7) + ell(0, -34, 10, 14, WOOD), shadow=False, rot=rot)


def purse(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M-12 -34 Q-40 -10 -28 14 Q0 26 28 14 Q40 -10 12 -34 L20 -48 H-20Z", "#8A5C38") + stroke("M-14 -33 H14", GOLD, 6) + ell(0, -6, 9, 9, "#DDE3EE") + ell(0, -6, 5, 5, "#AEB8CA"), shadow=False)


def candle(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, ell(0, -64, 34, 34, "#FFE08A", .35) + rect(-6, -46, 12, 46, "#FFFBEF") + path("M0 -74 Q12 -58 0 -48 Q-12 -58 0 -74Z", "#FF9A3C") + ell(0, -3, 17, 6, GOLD), shadow=False)


def sausage(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    return group(x, y, s, stroke("M-24 -4 Q0 14 24 -4", "#A93A2A", 18) + stroke("M-18 -5 Q0 7 18 -5", "#DB7359", 4), shadow=False, rot=rot)


def bun(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M-24 0 Q-26 -26 0 -26 Q26 -26 24 0Z", "#D69045") + stroke("M-9 -17 l5 7 M4 -19 l5 7", "#F6D69A", 4), shadow=False)


def cheese(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M-44 0 V-32 Q0 -48 44 -32 V0 Q0 10 -44 0Z", "#F0B93A") + ell(0, -33, 44, 11, "#FFD975") + ell(-20, -12, 7, 5, "#D2962A") + ell(16, -8, 9, 6, "#D2962A"), shadow=False)


def hayrack(x: float, y: float, s: float = 1) -> str:
    """Hay hung over a fence to dry."""
    out = stroke("M-70 0 V-84 M0 0 V-88 M70 0 V-84", WOOD_D, 8)
    return group(x, y, s, out + "".join(path(f"M-82 {b} Q-40 {b - 16} 0 {b - 8} Q40 {b - 16} 82 {b} L78 {b + 30} L50 {b + 22} L24 {b + 32} L-4 {b + 22} L-34 {b + 32} L-58 {b + 22} L-80 {b + 30}Z", c) for b, c in ((-46, "#C9AE48"), (-76, "#E2C95F"))))


def rake(h: float) -> str:
    """A hay rake standing on the ground beside whoever holds it at x = 58."""
    return stroke(f"M58 0 V{-h}", WOOD, 7) + stroke(f"M30 {-h} H86 M34 {-h} v-14 M46 {-h} v-14 M58 {-h} v-14 M70 {-h} v-14 M82 {-h} v-14", WOOD_D, 6)


def word(x: float, y: float, text: str, size: int = 50, rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="#8A2A22" stroke="#FFF9EA" stroke-width="9" paint-order="stroke">{text}</text>')


# ---------------------------------------------------------------- places
def flakes(seed: int, count: int = 34) -> str:
    return "".join(ell((i * 197 + seed * 71) % 800, (i * 131 + seed * 53) % 560, 2.5 + i % 3 * 1.3, 2.5 + i % 3 * 1.3, "#fff", .85) for i in range(count))


def stars() -> str:
    return "".join(ell(a, b, 2.8, 2.8, "#FFF7D6") for a, b in ((60, 60), (150, 110), (250, 40), (350, 90), (470, 36), (560, 100), (660, 50), (750, 130)))


def peak(px: float, top: float, w: float, base: float, cap: float, rock: str) -> str:
    """A folded mountain: one face in shade, with a jagged cap of snow."""
    a, h = w * cap, (base - top) * cap
    out = path(f"M{px} {top} L{px + w} {base} H{px - w}Z", rock, True) + f'<path d="M{px} {top} L{px + w} {base} H{px + w * .15:g}Z" fill="#0E1838" opacity=".16"/>'
    return out + path(f"M{px} {top} L{px + a:g} {top + h:g} L{px + a * .5:g} {top + h * .8:g} L{px + a * .1:g} {top + h * 1.15:g} L{px - a * .45:g} {top + h * .8:g} L{px - a:g} {top + h:g}Z", "#fff")


def fjord(rock: str, cap: float, water: str = SEA, level: float = 330) -> list:
    """Steep mountains on both sides, coming straight down into the sea."""
    return [peak(400, level - 190, 190, level + 20, cap, rock), peak(150, level - 280, 230, level + 20, cap, rock), peak(660, level - 260, 240, level + 20, cap, rock),
            torn(f"M-20 {level} Q200 {level - 10} 420 {level} Q640 {level + 8} 820 {level - 4} V640 H-20Z", water), stroke(f"M330 {level + 32} h70 M440 {level + 52} h54 M250 {level + 60} h44", "#BFE0EE", 4, .7)]


def pine(x: float, y: float, s: float = 1, snow: bool = True, col: str = "#2B6358") -> str:
    out = stroke("M0 0 V-24", WOOD_D, 16)
    for w, top, base in ((58, -110, -20), (46, -148, -66), (32, -184, -110)):
        out += path(f"M0 {top} L{w} {base} Q0 {base + 12} {-w} {base}Z", col)
        if snow:
            k = top + (base - top) * .56
            out += path(f"M0 {top} L{w * .56:g} {k:g} L{w * .2:g} {k - 9:g} L0 {k + 5:g} L{-w * .2:g} {k - 9:g} L{-w * .56:g} {k:g}Z", "#fff")
    return group(x, y, s, out)


def pane(x: float, y: float, w: float, h: float, glass: str, frame: str = CREAM) -> str:
    return rect(x, y, w, h, glass) + stroke(f"M{x} {y} H{x + w} V{y + h} H{x}Z M{x + w / 2} {y} V{y + h} M{x} {y + h / 2} H{x + w}", frame, 6)


def cabin(x: float, y: float, s: float = 1, snow: bool = True, glass: str = "#FFD970") -> str:
    """Nils and Kari's little log house, with grass (or snow) on its roof."""
    out = rect(-100, -110, 200, 110, "#9A6238") + stroke("M-98 -84 H98 M-98 -56 H98 M-98 -28 H98", "#74441F", 4) + rect(48, -206, 28, 60, "#8D7F86")
    out += path("M-128 -100 L-66 -184 H66 L128 -100Z", "#5D8F4A") + (path("M-132 -102 L-70 -194 Q0 -206 70 -194 L132 -102 Q112 -88 92 -108 Q66 -90 40 -110 Q8 -92 -20 -110 Q-50 -90 -78 -108 Q-108 -88 -132 -102Z", SNOW) if snow
                                                                      else stroke("M-104 -116 l6 -16 M-60 -140 l6 -16 M-20 -120 l5 -16 M24 -150 l6 -16 M62 -118 l5 -16 M-34 -168 l5 -14", "#86B964", 5))
    return group(x, y, s, out + rect(-74, -84, 52, 84, "#5C3823") + ell(-32, -40, 4, 4, GOLD) + pane(14, -80, 58, 46, glass))


def red_house(x: float, y: float, s: float = 1, snow: bool = False, lit: bool = False, door: str = "#3C5F86", smoke: bool = True) -> str:
    """Gunnar's big red house: white corners, a carved dragon head at each end of the roof. The door is centred."""
    out = rect(66, -296, 34, 76, "#8D7F86") + (ell(86, -318, 14, 11, "#fff", .8) + ell(102, -342, 19, 14, "#fff", .65) if smoke else "")
    out += rect(-150, -160, 300, 160, BARN) + stroke(" ".join(f"M{a} -156 V-4" for a in range(-126, 130, 21)), BARN_D, 3) + stroke("M-145 -154 V-6 M145 -154 V-6", CREAM, 10)
    out += path("M-182 -150 L-116 -262 H116 L182 -150Z", SNOW if snow else "#46536E") + stroke("M-160 -176 H160 M-140 -208 H140 M-124 -236 H124", "#D4E0EF" if snow else "#323D55", 4)
    for k in (-1, 1):
        out += stroke(f"M{k * 112} -258 Q{k * 138} -272 {k * 136} -300 Q{k * 140} -314 {k * 158} -306", WOOD_D, 11) + ell(k * 141, -304, 2.4, 2.4, CREAM)
    glass = "#FFD970" if lit else "#BFE0EC"
    out += pane(-122, -118, 62, 56, glass) + pane(60, -118, 62, 56, glass) + rect(-36, -112, 72, 112, door) + stroke("M-36 0 V-112 H36 V0", CREAM, 8)
    return group(x, y, s, out)


def hill_door(x: float, y: float, s: float, light: str = "#FFD468") -> str:
    """The way into the hill: an open arch between carved posts."""
    out = ell(0, -88, 122, 122, "#E9A45C", .5) + path("M-62 0 V-110 Q0 -190 62 -110 V0Z", light)
    out += stroke("M-66 0 V-112 Q0 -198 66 -112 V0", WOOD_D, 20) + stroke("M-66 -10 V-108 Q0 -190 66 -108 V-10", "#C08A55", 4)
    return group(x, y, s, out + "".join(ell(a, b, 4.5, 4.5, GOLD) for a, b in ((-66, -40), (-66, -80), (66, -40), (66, -80), (0, -151), (-40, -136), (40, -136))), shadow=False)


def room(wall: str, line: str, floor: str = "#9C6B45") -> list:
    return [f'<rect width="800" height="470" fill="{wall}"/>', stroke("M0 80 H800 M0 160 H800 M0 240 H800 M0 320 H800 M0 400 H800", line, 5, .45), f'<rect y="452" width="800" height="148" fill="{floor}"/>', stroke("M0 500 H800 M0 552 H800", "#7C5233", 4)]


def cupboard(x: float, y: float, s: float = 1) -> str:
    """A painted cupboard, blue with flowers."""
    out = rect(-70, -250, 140, 250, "#2F6FA8", 6) + path("M-80 -246 Q-40 -290 0 -290 Q40 -290 80 -246Z", BARN) + rose(0, -262, 1)
    return group(x, y, s, out + "".join(rect(-56, b, 112, 98, "#3F86BE", 6) + rose(0, b + 32, 1.2) + rose(0, b + 68, 1.2, "#F2A79A") for b in (-232, -116)))


def table(x0: float, x1: float, y: float, col: str = WOOD) -> str:
    return rect(x0 + 26, y + 20, 26, 600 - y, WOOD_D) + rect(x1 - 52, y + 20, 26, 600 - y, WOOD_D) + rect(x0, y, x1 - x0, 28, col, 8, True)


def porridge(d: str) -> str:
    return torn(d, OATS)


def lumps(pts: list) -> str:
    return "".join(stroke(f"M{a - 16} {b} q16 -12 32 0", OATS_D, 5) for a, b in pts)


def ship(x: float, y: float, s: float = 1, cargo: str = "", rot: float = 0, sail: bool = True) -> str:
    """The captain's ship, side on, about 380 wide; (x, y) is the middle of its keel. cargo: drawn behind the rail."""
    out = stroke("M0 -60 V-330", WOOD_D, 13)
    if sail:
        out += path("M-108 -312 H108 Q92 -210 112 -122 Q0 -98 -112 -122 Q-92 -210 -108 -312Z", CREAM) + "".join(path(f"M{a} -311 H{a + 34} Q{a + 28} -210 {a + 35} -113 Q{a + 18} -109 {a} -111 Q{a - 4} -210 {a} -311Z", "#C9473A", flat=True) for a in (-76, -17, 42)) + stroke("M-120 -312 H120", WOOD_D, 11)
    out += path("M4 -330 L52 -346 L4 -358Z", "#2F6FA8") + cargo
    out += path("M-196 -104 Q-150 -72 0 -70 Q150 -72 196 -104 Q178 -8 96 0 H-96 Q-178 -8 -196 -104Z", "#8E5A35") + stroke("M-180 -66 Q0 -34 180 -66 M-162 -36 Q0 -10 162 -36", WOOD_D, 4)
    out += stroke("M-192 -100 Q-150 -72 0 -70 Q150 -72 192 -100", GOLD, 8) + stroke("M194 -100 Q214 -128 204 -150 Q196 -166 180 -154", WOOD_D, 13) + stroke("M-194 -100 Q-212 -124 -204 -142", WOOD_D, 13)
    return group(x, y, s, out, rot=rot)


def sea(y: float, col: str, wave: str = "#BFE0EE") -> str:
    marks = " ".join(f"M{a} {y + 30 + (a * 7) % 90:g} q12 -10 24 0 t24 0" for a in range(30, 780, 110))
    return torn(f"M-20 {y} Q120 {y - 14} 260 {y} T540 {y} T820 {y} V640 H-20Z", col) + stroke(marks, wave, 4, .7)


def grass(y: float, near: str = "#86B752", far: str = "#5F9A56") -> list:
    return [torn(f"M-20 {y - 50} Q200 {y - 90} 420 {y - 56} Q640 {y - 30} 820 {y - 70} V640 H-20Z", far), torn(f"M-20 {y} Q220 {y - 26} 430 {y - 6} Q640 {y + 10} 820 {y - 14} V640 H-20Z", near)]


def wall(y: float) -> str:
    """A long low garden wall of round stones."""
    cols = ("#8D93A3", "#A7ACB9", "#7B8295", "#9BA1AF")
    return "".join(rect(-30 + i * 82 - (r % 2) * 40, y + r * 44, 78, 42, cols[(i + r * 2) % 4], 16) for r in range(3) for i in range(11))


# ---------------------------------------------------------------- pages
SALT = "#FFFFFF"
svg(1, "Why the Sea Is Salt",
    "On a rock beside a deep blue fjord, Nils, in a red cap and a blue jumper, turns the handle of a little stone mill with a red painted base. White salt pours out of it into the sea. A ship with a striped sail floats under the snowy mountains.", DAY,
    [sun(400, 76, 36), cloud(560, 70, .8)] + fjord("#6C87B4", .4, level=300) + [ship(214, 410, .68), sea(400, SEA_D), torn("M330 640 Q340 500 440 486 Q640 460 820 480 V640Z", "#6E7F6A"),
     path("M330 384 Q262 372 236 440 Q222 500 214 540 L270 548 Q276 470 296 440 Q312 416 336 408Z", SALT, True), "".join(ell(a, b, r, r, SALT) for a, b, r in ((190, 520, 8), (300, 520, 7), (204, 470, 5), (292, 560, 9), (180, 556, 6), (232, 572, 10))),
     mill(470, 500, 1.9, flip=True), figure("nils", 640, 584, 1.55, "happy", ((-146, -190), (46, -88)))])

svg(2, "Two brothers",
    "A pink winter morning in the snow. On the hill stands a big red house with lit windows and a smoking chimney. Below it, by a little log cabin, Kari tips up an empty black pot and Nils, in a red cap, looks sad.", DAWN,
    fjord("#8C93BE", .7, "#4E7FB0", 300) + [torn("M-20 480 Q240 470 420 400 Q560 330 820 326 V640 H-20Z", "#D5E1F2"), pine(470, 420, .7), red_house(640, 372, .78, snow=True, lit=True), torn("M-20 500 Q220 470 440 490 Q640 506 820 470 V640 H-20Z", SNOW),
     pine(764, 540, 1.1), cabin(136, 520, 1.2, glass="#7F96B8"), figure("kari", 350, 586, 1.25, "sad", ((-42, -104), (42, -104)), front=pot(0, -146, .9, 180)), figure("nils", 540, 586, 1.25, "sad", ((-14, -100), (14, -100))), flakes(3, 36)])

svg(3, "Catch!",
    "At the open door of the red house, Gunnar, in a plum coat and a tall black hat, frowns and throws a ham. Down in the snow, Nils reaches up with both hands to catch it.", DAWN,
    [torn("M-20 300 Q140 250 420 300 V640 H-20Z", "#B9CBE6"), pine(70, 420, 1.1), pine(170, 400, .7), rect(380, -20, 460, 580, BARN), stroke(" ".join(f"M{a} -10 V552" for a in range(410, 810, 30)), BARN_D, 4), stroke("M386 -10 V556", CREAM, 18),
     rect(520, 130, 220, 420, "#FFD37A"), stroke("M520 552 V130 H740 V552", CREAM, 18), rose(630, 98, 2), torn("M-20 520 Q200 496 400 530 V640 H-20Z", SNOW), rect(400, 536, 420, 90, "#9AA3B5", 8, True),
     figure("gunnar", 630, 546, 1.55, "grump", ((-92, -160), (46, -88))), figure("nils", 190, 590, 1.35, "oh", ((-34, -262), (60, -254))), ham(352, 200, 1.3, -24), stroke("M446 190 q20 8 32 24 M442 162 q26 2 44 16", "#fff", 6), flakes(6, 26)])

svg(4, "One yellow light",
    "Night in a snowy forest. Nils, small among the tall dark trees, walks along with the ham under his arm and footprints behind him. An owl sits on a branch. Far off, a yellow door glows in the side of a hill.", NIGHT,
    [stars(), ell(190, 110, 42, 42, "#FFF3C4"), torn("M-20 330 Q200 290 400 320 Q560 180 820 210 V640 H-20Z", "#5F7DB8"), hill_door(612, 366, .42), pine(505, 356, .6, col="#25476B"), pine(770, 370, .8, col="#25476B"), pine(420, 370, .8, col="#25476B"),
     torn("M-20 450 Q240 410 460 420 Q640 400 820 380 V640 H-20Z", "#A9C0E4"), pine(60, 480, 1.7, col="#1D3C5C"), "".join(ell(a, b, 9, 5, "#7F9BCB") for a, b in ((20, 544), (56, 532), (94, 540), (132, 526), (170, 534), (208, 520))), figure("nils", 290, 536, .85, "smile", ((-46, -88), (52, -104)), front=ham(40, -96, .95)),
     torn("M-20 570 Q300 530 820 560 V640 H-20Z", SNOW), stroke("M730 620 Q716 380 742 -20", "#33283A", 58), stroke("M724 250 Q650 236 590 262", "#33283A", 17), stroke("M700 236 Q650 226 604 246", "#fff", 7),
     group(646, 232, 1, ell(0, -32, 25, 34, "#8A6A50") + ell(0, -24, 15, 21, "#D9BD96") + path("M-22 -54 L-20 -76 L-4 -62Z M22 -54 L20 -76 L4 -62Z", "#8A6A50") + ell(-9, -48, 9, 9, "#FFF3C4") + ell(9, -48, 9, 9, "#FFF3C4") + ell(-9, -48, 4, 4, INK) + ell(9, -48, 4, 4, INK) + path("M-4 -42 H4 L0 -33Z", "#F0A23C")), flakes(9, 30)])

svg(5, "The old man with the long beard",
    "Outside the glowing door in the hill, an old man in green with a very long white beard holds an axe and points to the door. Split logs lie beside his chopping block. Nils hugs his ham and listens.", NIGHT,
    [stars(), torn("M-20 330 Q160 250 330 200 Q560 40 820 90 V640 H-20Z", "#5673AE"), hill_door(652, 470, 1.5), torn("M-20 470 Q240 440 460 462 Q640 476 820 450 V640 H-20Z", "#DCE7F6"), pine(60, 440, 1.2),
     figure("old", 440, 566, 1.45, "talk", ((-58, -112), (86, -140)), front=stroke("M-62 -20 V-200", WOOD, 9) + path("M-60 -204 L-100 -214 Q-108 -190 -98 -168 L-60 -180Z", "#B9C2D2")), figure("nils", 180, 584, 1.4, "smile", ((-24, -96), (32, -98)), front=ham(0, -100, 1.15)),
     rect(546, 520, 104, 66, "#8A5C38", 10, True), ell(598, 522, 52, 15, "#D9A86C"), ell(598, 522, 30, 8, "#B9854C"), path("M572 516 L566 456 Q580 446 594 456 L590 516Z", "#C08A55"), path("M690 586 L700 548 H770 L778 586Z", WOOD), path("M676 600 L690 572 H750 L744 600Z", "#C08A55"), flakes(4, 24)])

svg(6, "Ten gold coins!",
    "In a warm hall under the hill, Nils holds his ham up high. Seven little people in tall pointed hats crowd round him with their arms up, and two of them hold gold coins. The little mill stands on the floor by the open door.", [(0, "#4A2A22"), (1, "#8A4B2C")],
    [rect(-20, -20, 840, 500, "#7A4128"), path("M-20 -20 H820 V60 Q600 130 400 70 Q200 130 -20 60Z", "#4A2A22"), stroke("M150 60 Q160 120 140 160 M330 80 Q320 130 340 158 M560 90 Q570 130 556 170", "#5E3826", 9), ell(400, 300, 330, 210, "#FFC65C", .22),
     "".join(rect(a, 60, 44, 420, WOOD_D, 6, True) + rect(a - 14, 60, 72, 30, "#8F5F38", 6) + "".join(rose(a + 22, b, .5) for b in (130, 220, 310, 400)) for a in (70, 250)), "".join(candle(a, 210, 1) + rect(a - 28, 210, 56, 9, WOOD_D) for a in (190, 520)),
     f'<rect y="462" width="800" height="138" fill="#A8683C"/>', stroke("M0 506 H800 M0 556 H800", "#824C2A", 4), rect(626, 130, 130, 350, "#1B2C5A"), "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in ((650, 170), (700, 210), (736, 160))), path("M632 476 V430 Q690 410 750 434 V476Z", SNOW), stroke("M626 480 V130 H756 V480", WOOD_D, 16),
     path("M626 130 L566 160 V506 L626 480Z", "#2F6FA8", True), stroke("M578 200 L614 184 M578 440 L614 424", GOLD, 6), mill(700, 552, 1.05, turn=False),
     folk(1, 250, 500, .72, "oh"), folk(4, 470, 498, .72, "oh"), figure("nils", 366, 580, 1.42, "smile", ((-36, -262), (38, -262)), front=ham(-4, -282, 1.3)),
     folk(0, 80, 560, .82), folk(2, 190, 590, .86, "talk", ((-46, -88), (62, -176)), front=ell(64, -194, 15, 15, GOLD)), folk(3, 510, 588, .84, "talk", ((-62, -176), (46, -88)), front=ell(-64, -194, 15, 15, GOLD)), folk(1, 300, 602, .62), folk(2, 420, 604, .62)])

svg(7, "The secret words",
    "Close up in the snow, the little mill stands on the chopping block. The old man, with his long white beard, holds up one hand to show how to stop it. Nils holds up his hand too.", NIGHT,
    [stars(), torn("M-20 300 Q300 200 820 240 V640 H-20Z", "#5673AE"), pine(400, 330, 1.0, col="#25476B"), pine(300, 340, .7, col="#25476B"), pine(500, 345, .7, col="#25476B"), torn("M-20 440 Q240 410 460 430 Q640 446 820 420 V640 H-20Z", "#DCE7F6"),
     figure("nils", 176, 640, 2.0, "oh", ((-44, -88), (62, -196))), figure("old", 628, 640, 2.0, "talk", ((-66, -196), (44, -88))), rect(316, 500, 170, 130, "#8A5C38", 12, True), ell(401, 502, 85, 22, "#D9A86C"), mill(396, 504, 1.45, turn=False), flakes(7, 26)])

svg(8, "Candles, buns and a very big cheese",
    "At night in the log cabin, Nils turns the handle of the mill on the table. Sausages fly out of it. There are candles, buns and a huge yellow cheese on a white cloth, and Kari throws up her hands in surprise.", NIGHT,
    room("#C48E5C", "#8A5630", "#8E5C3A") + [pane(330, 70, 150, 120, "#22336B", WOOD_D), ell(442, 100, 12, 12, "#FFF3C4"), pot(90, 200, .8), stroke("M40 118 H140 M90 118 V130", WOOD_D, 7), figure("nils", 180, 580, 1.55, "happy", ((-46, -100), (54, -166))), figure("kari", 640, 580, 1.55, "oh", UP),
     table(60, 760, 470), path("M110 464 H710 V520 L680 508 L650 524 L620 508 L590 524 L560 508 L530 524 L500 508 L470 524 L440 508 L410 524 L380 508 L350 524 L320 508 L290 524 L260 508 L230 524 L200 508 L170 524 L140 508 L110 520Z", "#FFFDF6", True), stroke("M116 488 H704", BARN, 5),
     mill(226, 470, 1.25), sausage(362, 392, 1.1, -30), sausage(416, 340, 1.1, -14), sausage(482, 336, 1.1, 24), "".join(candle(a, 470, 1.2) for a in (508, 712)), cheese(424, 468, 1.35), bun(566, 470), bun(612, 470), bun(589, 450)])

svg(9, "Everybody had seconds",
    "A crowded party in the cabin. Kari, Nils and two guests smile behind a long table of candles, buns, cheese and sausages. Beside it stands Gunnar in his black hat, pointing up at the little mill on a shelf.", NIGHT,
    room("#D09C64", "#94602F", "#8E5C3A") + [stroke("M0 20 Q100 74 200 24 Q300 74 400 24 Q500 74 600 24 Q700 74 800 20", "#3E7A4C", 9), "".join(ell(a, b, 8, 8, "#D9402F") for a, b in ((60, 44), (130, 48), (260, 46), (340, 46), (460, 46), (540, 46), (680, 48))),
     rect(590, 186, 196, 16, WOOD_D, 5, True), mill(684, 186, .95, turn=False), figure("mower2", 78, 560, 1.12, "happy", ((-34, -112), (34, -112)), front=bun(0, -112, 1)), figure("nils", 200, 560, 1.22, "happy", ((-46, -100), (40, -126))), figure("kari", 324, 560, 1.2, "happy", ((-34, -112), (34, -112)), front=bun(0, -112, 1)), figure("mower1", 446, 560, 1.18, "happy", ((-40, -110), (40, -110))),
     table(20, 510, 456), stroke("M34 470 H496", CREAM, 9), cheese(78, 454, .95), candle(150, 454, 1), bun(196, 456), bun(236, 456), candle(284, 454, 1), sausage(362, 446), sausage(366, 432), candle(410, 454, 1), bun(456, 456), figure("gunnar", 610, 588, 1.5, "oh", ((-46, -88), (62, -204)))])

svg(10, "Sold for a bag of silver",
    "Summer beside the fjord, with hay drying on racks. Gunnar, in his plum coat, strides away with the mill in his arms and a big grin. Behind him, by the log cabin, Nils holds a purse and stretches out his hand to call him back.", DAY,
    [sun(690, 80, 38), cloud(420, 60, .8)] + fjord("#7E97B8", .22, level=290) + grass(420) + [cabin(120, 420, .9, snow=False), hayrack(360, 420, .8), hayrack(720, 410, .7),
     figure("nils", 226, 540, 1.1, "talk", ((-46, -92), (72, -146)), front=purse(-46, -76, 1)), figure("gunnar", 560, 590, 1.6, "happy", ((-6, -84), (76, -84)), front=mill(34, -76, .8, turn=False), run=True, rot=5)])

svg(11, "Gunnar cooks dinner",
    "In Gunnar's fine blue kitchen, with a painted cupboard behind him, Gunnar wears a white apron over his plum coat and holds up a wooden spoon. The mill on the table pours porridge into a bowl with a silver herring on top.", DAY,
    room("#9CC4CC", "#6A9AA6") + [cupboard(116, 456, 1.2), pane(480, 90, 190, 150, "#BFE6F2"), path("M484 236 V200 Q560 176 666 204 V236Z", "#86B752"), stroke("M468 246 H682", CREAM, 14),
     figure("gunnar", 316, 580, 1.6, "happy", ((-58, -178), (46, -118)), front=path("M-26 -136 H26 L38 -66 Q0 -56 -38 -66Z", "#FFFDF6") + spoon(-58, -190)), table(220, 770, 470), mill(470, 470, 1.35), path("M574 408 Q630 402 632 446 H604 Q602 430 574 430Z", OATS, flat=True), bowl(642, 470, 1.3, True)])

svg(12, "Gloop, gloop, gloop",
    "The kitchen is filling up. The mill, close up on the table, pours out a thick river of porridge full of silver herrings. A pot full of porridge floats by. Gunnar stands up to his knees in porridge with his arms in the air.", DAY,
    room("#9CC4CC", "#6A9AA6") + [cupboard(694, 470, 1.25), pane(330, 40, 160, 130, "#BFE6F2"), porridge("M-20 440 Q160 410 330 440 Q560 420 820 444 V640 H-20Z"), figure("gunnar", 560, 590, 1.62, "oh", UP),
     table(-40, 330, 440), porridge("M210 330 Q330 312 380 400 Q400 470 440 520 L250 530 Q250 420 214 372Z"), mill(124, 442, 1.9), group(690, 526, 1, pot(0, 0, 1.4, 12, OATS)), porridge("M-20 540 Q100 500 270 516 Q420 486 560 510 Q700 490 820 516 V640 H-20Z"),
     lumps([(80, 566), (300, 556), (420, 580), (240, 590), (600, 580), (760, 580)]),
     herring(300, 390, 1.2, 60), herring(356, 470, 1.2, 40), herring(170, 556, 1.2, -14), herring(452, 546, 1.2, 12), herring(600, 552, 1.1, -10, True), word(230, 170, "Gloop!", 56, -8)])

svg(13, "Out of the door",
    "Porridge bursts out of the door of the red house. Gunnar, with wide eyes, runs away across the grass with the mill in his arms, still pouring porridge behind him, and herrings fly through the air.", DAY,
    [cloud(620, 90, 1.0), peak(650, 60, 230, 400, .25, "#7E97B8")] + grass(420) + [red_house(270, 440, 1.45, door=OATS, smoke=False), path("M96 356 Q136 350 182 356 Q188 400 172 420 Q160 400 148 436 Q130 450 124 408 Q104 420 96 356Z", OATS), path("M360 356 Q400 350 444 356 Q450 420 432 440 Q420 402 408 418 Q390 440 384 400 Q368 410 360 356Z", OATS),
     porridge("M214 300 Q270 280 326 300 Q360 420 520 470 Q640 520 660 640 H-20 V500 Q170 440 214 300Z"), lumps([(120, 540), (250, 470), (330, 540), (220, 580), (440, 520), (400, 590)]), herring(250, 390, 1.1, 70), herring(360, 480, 1.2, 30), herring(150, 580, 1.2, -10), herring(70, 500, 1.1, 14), herring(478, 280, 1.2, -40), herring(400, 96, 1.1, 20), herring(120, 190, 1.1, -30, True),
     path("M534 432 Q478 428 474 500 Q470 560 430 620 H560 Q512 540 534 456Z", OATS, flat=True), figure("gunnar", 640, 582, 1.35, "oh", ((-76, -84), (6, -84)), front=mill(-34, -76, .8, flip=True), run=True, rot=8), word(612, 170, "WHOOOSH!", 54, 6)])

svg(14, "Dinner comes to meet them",
    "Seen from high up in the hayfield, a wide river of porridge and herrings winds down from the red house and round the hay racks. Gunnar runs in front of it with the mill. Marit, in a mustard dress and a red headscarf, and two hay-makers, one with a rake, stare at it.", DAY,
    [sun(110, 70, 34)] + fjord("#7E97B8", .2, level=170) + [torn("M-20 250 Q200 200 420 220 Q640 200 820 240 V640 H-20Z", "#5F9A56"), torn("M-20 330 Q240 290 460 310 Q640 320 820 300 V640 H-20Z", "#86B752"), red_house(640, 292, .56),
     porridge("M620 262 H660 Q690 330 560 350 Q400 372 420 420 Q440 470 330 520 Q200 560 120 540 Q90 500 170 480 Q290 460 270 410 Q250 340 430 318 Q610 310 620 262Z"), lumps([(600, 330), (450, 340), (340, 370), (350, 440), (250, 510)]), herring(520, 338, .8, -14), herring(390, 356, .8, -20), herring(318, 420, .8, 70), herring(320, 490, .9, -30, True), herring(190, 520, .9, 0, True),
     hayrack(150, 390, .8), hayrack(500, 430, .75), hayrack(740, 370, .6), figure("gunnar", 96, 566, .82, "oh", ((-76, -84), (6, -84)), front=mill(-34, -76, .8, flip=True), run=True, rot=-6, flip=True), torn("M330 640 Q440 560 600 560 Q740 556 820 540 V640Z", "#A5CB62"),
     figure("mower1", 480, 592, .92, "oh", ((-46, -88), (58, -108)), front=rake(210)), figure("marit", 624, 592, 1.0, "oh", ((-30, -120), (30, -120))), figure("mower2", 738, 588, .9, "oh", ((-46, -88), (46, -88)))])

svg(15, "Now be still!",
    "In front of the log cabin, Nils stands calmly with one hand up. Gunnar holds out the mill to him, with a herring on top of his black hat. Behind Gunnar a great wave of porridge has stopped just in time.", DAY,
    [cloud(300, 70, .9), peak(400, 60, 220, 400, .25, "#7E97B8")] + grass(440) + [cabin(120, 470, 1.25, snow=False), porridge("M540 640 Q470 560 520 470 Q540 400 600 330 Q560 240 640 190 Q740 150 820 170 V640Z"), stroke("M566 520 Q560 430 640 360 M650 560 Q640 470 730 420 M610 290 Q640 230 720 226", OATS_D, 7), herring(690, 300, 1.2, -30), herring(770, 380, 1.1, 40), herring(720, 500, 1.2, 10, True), herring(780, 230, 1.0, 0),
     figure("nils", 236, 588, 1.5, "talk", ((-46, -88), (58, -200))), figure("gunnar", 500, 590, 1.55, "oh", ((-82, -110), (-14, -104)), front=mill(-48, -108, .85, flip=True, turn=False)), herring(500, 180, 1.3, 6)])

svg(16, "Spoons for everybody",
    "At sunset, Marit, Gunnar, Nils and Kari stand side by side behind a stone wall, eating bowls of porridge with wooden spoons and smiling. The fields behind them are covered in porridge as far as the red house.", DUSK,
    [sun(170, 150, 40), peak(420, 90, 200, 340, .25, "#8E7FA8"), peak(180, 170, 170, 340, .25, "#8E7FA8"), torn("M-20 320 Q200 280 420 300 Q640 270 820 300 V640 H-20Z", "#7E9A54"), red_house(690, 326, .6, lit=True), porridge("M-20 390 Q180 340 420 360 Q560 350 660 322 H716 Q730 370 820 380 V640 H-20Z"), hayrack(80, 400, .6), herring(330, 396, .8, -20), herring(496, 382, .7, 14),
     *[figure(n, x, 620, 1.35, "happy", ((-24, -112), (50, -150)), front=spoon(50, -160, 12)) for n, x in (("marit", 110), ("gunnar", 306), ("nils", 506), ("kari", 696))], wall(500), *[bowl(x - 34, 500, 1.15) for x in (110, 306, 506, 696)]])

svg(17, "Wait!",
    "The ginger-bearded captain, in a navy coat, runs along a wooden jetty towards his striped-sailed ship with the mill tied on his back. Far behind him on the shore, Nils waves both arms and shouts.", [(0, "#58B0D8"), (1, "#FBEFD0")],
    [cloud(520, 60, .9)] + fjord("#7089B0", .3, level=310) + [torn("M560 330 Q700 300 820 306 V480 Q700 470 560 440Z", "#86B752"), cabin(756, 350, .6, snow=False), figure("nils", 692, 420, .7, "oh", UP), ship(170, 480, 1.05), sea(462, SEA_D), rect(300, 520, 540, 26, "#B98A58", 5, True), stroke("M340 550 V620 M480 550 V620 M620 550 V620 M760 550 V620", WOOD_D, 20), stroke("M380 522 V544 M460 522 V544 M540 522 V544 M620 522 V544 M700 522 V544", WOOD_D, 3),
     mill(526, 370, 1.0, turn=False, rot=12), figure("captain", 460, 522, 1.3, "happy", ((-28, -112), (54, -112)), front=stroke("M-26 -146 L10 -82 M26 -146 L-10 -82", "#C9AE7C", 7), run=True, rot=-6, flip=True)])

svg(18, "White as snow",
    "On the deck of the ship, out at sea, the mill stands on a barrel and pours white salt into a heap. The captain laughs with his arms out, and two sailors in striped shirts cheer.", DAY,
    [cloud(120, 80, 1.0), cloud(690, 60, .9), peak(90, 210, 130, 340, .3, "#8CA6C6"), peak(230, 240, 110, 340, .3, "#8CA6C6"), sea(330, SEA), path("M300 -20 H640 Q610 100 648 230 Q470 262 292 230 Q330 100 300 -20Z", CREAM, True), "".join(path(f"M{a} -20 H{a + 50} Q{a + 40} 100 {a + 52} 244 L{a} 246 Q{a - 6} 100 {a} -20Z", "#C9473A", flat=True) for a in (345, 445, 545)), rect(462, -20, 22, 500, WOOD_D),
     stroke("M-10 420 H810", GOLD, 14), stroke(" ".join(f"M{a} 424 V500" for a in range(30, 800, 74)), WOOD_D, 11), rect(-20, 488, 840, 140, "#B07C4C"), stroke("M0 524 H800 M0 562 H800", "#8A5C38", 4),
     figure("captain", 150, 576, 1.5, "happy", ((-78, -140), (78, -140))), rect(292, 440, 112, 130, "#8A5C38", 16, True), stroke("M296 470 H400 M296 540 H400", "#4B4C5C", 8), mill(348, 442, 1.2), path("M446 396 Q486 392 492 450 L520 460 Q520 384 454 382Z", SALT), path("M408 586 Q450 540 480 470 Q500 440 520 470 Q548 548 600 586Z", SALT, True), "".join(ell(a, b, 5, 5, SALT) for a, b in ((430, 430), (540, 430), (556, 470), (420, 500))),
     figure("sailor1", 612, 574, 1.25, "happy", UP), figure("sailor2", 730, 588, 1.2, "happy", ((-40, -92), (46, -196)))])

HEAP = path("M-176 -84 Q-120 -130 -80 -190 Q-84 -256 -56 -260 Q10 -240 84 -176 Q124 -120 176 -84Z", SALT)
svg(19, "Into the little boat",
    "At sunset the ship sinks low in the sea under a mountain of white salt, with the mill still grinding on top. The captain and two sailors, all safe, row away in a little boat.", DUSK,
    [sun(660, 190, 44), peak(740, 200, 130, 360, .25, "#8E7FA8"), peak(600, 240, 110, 360, .25, "#8E7FA8"), sea(350, "#3C5E98", "#F6C08A"), ship(230, 520, 1.1, cargo=HEAP + mill(-60, -254, .72), rot=-7, sail=False), path("M60 420 Q48 440 52 480 L76 480 Q74 440 80 424Z M388 400 Q410 420 408 470 L380 470 Q380 430 370 408Z", SALT), "".join(ell(a, b, 5, 5, SALT) for a, b in ((290, 210), (310, 236), (330, 262), (150, 260), (128, 300))),
     sea(462, "#294A84", "#F6C08A"), *[figure(n, x, y, .92, m, a) for n, x, y, m, a in (("sailor1", 500, 590, "smile", ((-20, -104), (34, -100))), ("captain", 596, 592, "oh", ((-46, -100), (46, -100))), ("sailor2", 692, 590, "smile", ((-34, -100), (20, -104))))],
     stroke("M524 498 L420 580 M668 498 L780 580", "#C08A55", 9), path("M430 516 Q600 546 768 516 Q748 588 690 590 H506 Q450 588 430 516Z", "#C2503C", True), stroke("M432 518 Q600 548 766 518", CREAM, 8), torn("M-20 580 Q200 566 420 580 T820 576 V640 H-20Z", "#1F3B70")])

svg(20, "Still grinding",
    "Deep down on the sandy sea bed, the little mill stands beside the sunken ship and turns by itself. White salt swirls up from it through the dark blue water, and five herrings swim by.", [(0, "#2E86B4"), (1, "#0E2A58")],
    [path("M120 -20 H220 L90 640 H-60Z M400 -20 H470 L520 640 H360Z M640 -20 H720 L860 640 H700Z", "#FFFFFF", flat=True).replace("/>", ' opacity=".08"/>'), torn("M-20 420 Q160 360 340 410 Q560 440 820 370 V640 H-20Z", "#17407A"), group(610, 520, 1.0, ship(0, 0, .95, sail=False), rot=14, shadow=False),
     torn("M-20 510 Q220 480 440 500 Q640 516 820 480 V640 H-20Z", "#C9B27C"), stroke("M60 540 Q30 460 66 400 Q96 340 60 270 M110 550 Q140 480 108 430 Q84 380 112 330", "#2F8C6A", 15), stroke("M744 550 Q774 470 740 410 Q716 360 748 300", "#2F8C6A", 15),
     path("M386 480 Q440 470 440 400 Q440 330 390 300 Q340 270 380 200 Q400 170 440 160 Q400 210 420 246 Q490 300 484 390 Q480 480 400 506Z", SALT).replace('fill="#FFFFFF"', 'fill="#FFFFFF" opacity=".85"'), "".join(ell(a, b, r, r, SALT, .9) for a, b, r in ((470, 150, 6), (500, 200, 4), (366, 150, 5), (450, 110, 5), (520, 300, 5), (340, 330, 4), (410, 90, 4), (510, 250, 6), (480, 70, 4))),
     mill(278, 552, 1.5), herring(170, 150, 1.3, -6), herring(270, 220, 1.1, 4), herring(210, 300, 1.0, -8), herring(600, 180, 1.3, 6, True), herring(690, 260, 1.1, -4, True), ell(160, 574, 14, 9, "#F2A79A"), stroke("M470 566 l0 -14 M470 566 l13 -4 M470 566 l8 11 M470 566 l-8 11 M470 566 l-13 -4", "#E8893A", 9)])
