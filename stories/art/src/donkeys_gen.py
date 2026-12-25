#!/usr/bin/env python3
"""Generates the 13 flip-book SVGs for "How Many Donkeys?".

Usage: python3 donkeys_gen.py <output-dir>

The cast is fixed: Goha (blue galabeya, white turban on a coral cap), a girl in a yellow dress, and
HERD, exactly ten donkeys. Donkey FLOWER is the one he always rides. page() refuses to write a
picture unless every one of the ten has been drawn exactly once.
"""
import math
import sys

from paper import CHEEK, INK, LIP, cloud, craft, ell, group, path, person, rect, stroke, sun, torn, tufts, write_svg

craft()
# coat, dark, muzzle, blanket, stripe, size
HERD = [
    ("#9AA0A8", "#6C727C", "#ECE8E0", "#D4483B", "#F6D27A", 1.0),
    ("#A9794F", "#75502F", "#F0DCC0", "#F2B632", "#C4562F", 1.0),
    ("#B9BCC0", "#83878F", "#F7F3EA", "#2E8B6B", "#F4E3B0", 1.0),
    ("#7D828C", "#535863", "#DAD6CF", "#EE8A3C", "#FFF0CF", 1.0),
    ("#E9DFCD", "#B9A88C", "#FFFFFF", "#7B5AA6", "#F3C9DD", 1.0),
    ("#A39A94", "#746B66", "#EFE6DC", "#3F78B8", "#F7E1A0", .66),
    ("#7E563A", "#553722", "#E6CDAE", "#FBF3E0", "#D4483B", 1.0),
    ("#A7ADB6", "#757B86", "#F1EDE6", "#E58BA0", "#8E3558", 1.0),
    ("#8C8177", "#61574F", "#E8DDCF", "#A8C545", "#4C6B22", 1.0),
    ("#98A3B3", "#667285", "#F5F1EA", "#1FA6A2", "#FFD25E", 1.0),
]
FLOWER = 9
assert len(HERD) == 10
DRAWN: list = []

BLUE, BLUE_D, SKIN = "#3C74C4", "#2A559A", "#C98D60"
SAND, SAND_D, MUD, MUD_D = "#EBCB8E", "#D3A862", "#C99561", "#94633A"
PALM, PALM_D, FIELD, FAR = "#3F8F4F", "#2B6B3D", "#8DBB4E", "#5FA268"
WATER, CORAL = "#3DB3B5", "#EF7F64"
MORNING = [(0, "#86D3D6"), (1, "#FFF1CC")]
NOON = [(0, "#56BFCB"), (1, "#E2F3DC")]
GOLD = [(0, "#F7C873"), (1, "#FFF0C6")]
SUNSET = [(0, "#D9566B"), (.55, "#F79A66"), (1, "#FFD98A")]
LATE = [(0, "#EE8468"), (1, "#FFE3A6")]
NIGHT = [(0, "#1B2B5C"), (1, "#5B6BA6")]


def page(n: int, title: str, desc: str, stops: list, body: list) -> None:
    """Write one picture, but only if the whole herd is in it, each donkey once."""
    assert sorted(DRAWN) == list(range(10)), f"page {n}: herd is {sorted(DRAWN)}"
    DRAWN.clear()
    write_svg(sys.argv[1], "donkeys", n, title, desc, stops, body)


# ---------------------------------------------------------------- donkeys
def flower(x: float, y: float, r: float = 8) -> str:
    petals = "".join(ell(x + r * math.cos(a * 1.257), y + r * math.sin(a * 1.257), r * .72, r * .72, "#F0476B") for a in range(5))
    return petals + ell(x, y, r * .6, r * .6, "#FFD25E")


def donkey_head(i: int, stare: float = 0, look: float = 5, shut: bool = False, shade: str = "") -> str:
    """A face with big ears. stare 0..1: from a sleepy sideways glance to eyes wide open, straight at us."""
    coat, dark, light = (shade, shade, shade) if shade else HERD[i][:3]
    out = ""
    for a in (-1, 1):
        out += path(f"M{a * 5} -20 Q{a * 6} -62 {a * 27} -86 Q{a * 42} -52 {a * 25} -14Z", coat)
        out += path(f"M{a * 13} -26 Q{a * 14} -56 {a * 26} -72 Q{a * 33} -48 {a * 22} -22Z", shade or "#E9B7A6", flat=True)
    out += ell(0, 0, 29, 31, coat) + path("M-10 -30 Q-2 -48 4 -32 Q12 -42 11 -24 Q0 -14 -10 -30Z", dark, flat=True)
    out += ell(0, 27, 25, 19, light) + ell(-9, 23, 3, 4, dark) + ell(9, 23, 3, 4, dark)
    if not shade:
        out += stroke("M-9 36 H9", INK, 2.8)
    if shut:
        out += stroke("M-20 -3 q7 6 14 0 M6 -3 q7 6 14 0", INK, 3)
    else:
        r, lid = 8.5 + 2.5 * stare, -4 - 7 * stare
        for a in (-13, 13):
            out += ell(a, -3, r, r, "#fff") + ell(a + look * (1 - stare), -2, 4.6, 4.6, INK) + ell(a + look * (1 - stare) + 1.4, -3.6, 1.4, 1.4, "#fff")
            if stare < 1:
                out += path(f"M{a - r - 1:g} {lid:g} Q{a:g} {-8 - 2 * r:g} {a + r + 1:g} {lid:g}Z", coat, flat=True) + stroke(f"M{a - r:g} {lid:g} H{a + r:g}", dark, 2.8)
    return out + (flower(-22, -24, 9) if i == FLOWER else "")


def blanket(i: int) -> str:
    cloth, stripe = HERD[i][3:5]
    return (path("M-38 -112 Q0 -122 32 -112 L36 -62 Q0 -54 -42 -62Z", cloth) + stroke("M-40 -74 Q0 -66 35 -74", stripe, 5)
            + stroke("M-36 -58 v7 M-20 -56 v7 M-3 -55 v7 M14 -56 v7 M30 -58 v7", stripe, 3.4))


def donkey(i: int, x: float, y: float, s: float, flip: bool = False, stare: float = 0, look: float = 5, rider: str = "", shade: str = "") -> str:
    """Donkey number i standing side-on (facing right; flip: left), its face turned to us. About 220 tall."""
    DRAWN.append(i)
    coat, dark = (shade, shade) if shade else HERD[i][:2]
    out = stroke("M-64 -94 Q-88 -78 -83 -50", coat, 7) + ell(-83, -44, 6, 11, dark)
    out += stroke("M-34 -60 V-8 M46 -60 V-8", dark, 15) + stroke("M-52 -60 V-7 M28 -60 V-7", coat, 16)
    out += stroke("M-57 -3 h10 M23 -3 h10", dark, 7) + stroke("M46 -94 L74 -130", coat, 36) + ell(-6, -82, 66, 35, coat)
    out += blanket(i) + rider + f'<g transform="translate(80 -136)">{donkey_head(i, stare, look, shade=shade)}</g>'
    return group(x, y, s * HERD[i][5], out, flip)


def herd(spots: list, riding: bool = False, shade: str = "", stare: float = .15) -> list:
    """The donkeys on foot: ten spots, or nine when Goha is riding FLOWER. A spot is (x, y, size, flip)."""
    ids = [i for i in range(10) if not (riding and i == FLOWER)]
    assert len(spots) == len(ids), f"{len(spots)} spots for {len(ids)} donkeys"
    placed = sorted(zip(ids, spots), key=lambda p: p[1][1])
    return [donkey(i, x, y, s, bool(f), stare, shade=shade) for i, (x, y, s, f) in placed]


def donkey_down(i: int, x: float, y: float, s: float, flip: bool = False) -> str:
    """Donkey number i lying down, fast asleep."""
    DRAWN.append(i)
    coat, dark = HERD[i][:2]
    out = stroke("M-64 -26 Q-92 -20 -88 -4", coat, 7) + stroke("M-44 -8 H-10 M20 -7 H62", dark, 15) + ell(-4, -36, 68, 34, coat)
    out += f'<g transform="translate(0 46)">{blanket(i)}</g>' + stroke("M42 -44 L66 -56", coat, 34)
    out += f'<g transform="translate(76 -56) rotate(10)">{donkey_head(i, shut=True)}</g>'
    return group(x, y, s * (.75 if HERD[i][5] < 1 else 1), out, flip)


def donkey_top(i: int, x: float, y: float, s: float, rot: float) -> str:
    """Donkey number i from straight above, nose pointing up the page before rot."""
    DRAWN.append(i)
    coat, dark, light, cloth, stripe, size = HERD[i]
    out = stroke("M0 66 Q10 84 2 98", coat, 7) + ell(2, 102, 6, 9, dark) + stroke("M0 -40 V-76", coat, 30) + ell(0, 12, 36, 60, coat)
    out += rect(-40, -16, 80, 56, cloth, 5) + stroke("M-38 -6 H38 M-38 30 H38", stripe, 5)
    out += path("M-14 -76 Q-54 -70 -60 -46 Q-34 -42 -10 -62Z M14 -76 Q54 -70 60 -46 Q34 -42 10 -62Z", coat)
    out += path("M-20 -70 Q-44 -64 -50 -52 Q-32 -50 -16 -62Z M20 -70 Q44 -64 50 -52 Q32 -50 16 -62Z", "#E9B7A6", flat=True)
    out += ell(0, -92, 22, 32, coat) + ell(0, -114, 17, 14, light) + ell(-6, -120, 2.4, 3, dark) + ell(6, -120, 2.4, 3, dark) + stroke("M0 -66 V-34", dark, 7)
    out += "".join(ell(a, -92, 5.6, 5.6, "#fff") + ell(a, -92, 3, 3, INK) for a in (-13, 13)) + (flower(-20, -70, 9) if i == FLOWER else "")
    return group(x, y, s * size, out, rot=rot)


# ---------------------------------------------------------------- people
def goha_head(mood: str = "smile") -> str:
    """Round face, short beard, white turban on a coral cap. mood: smile, happy, oh, hmm, asleep."""
    beard = "#4A3B35"
    out = ell(-35, 4, 6, 8, SKIN) + ell(35, 4, 6, 8, SKIN) + ell(0, 0, 36, 34, SKIN) + ell(-22, 9, 8, 6, CHEEK, .5) + ell(22, 9, 8, 6, CHEEK, .5)
    out += path("M-36 4 Q-36 47 0 49 Q36 47 36 4 Q30 26 14 27 Q0 33 -14 27 Q-30 26 -36 4Z", beard)
    if mood in ("happy", "asleep"):
        k = -9 if mood == "happy" else 6
        out += stroke(f"M-20 -4 q7 {k} 14 0 M6 -4 q7 {k} 14 0", INK, 3.4)
    else:
        r = 8.5 if mood == "oh" else 7
        out += "".join(ell(a, -4, r, r, "#fff") + ell(a + (3 if mood == "hmm" else 0), -4, 4, 4, INK) for a in (-13, 13))
    out += stroke("M-22 -17 q8 -6 14 0 M8 -19 q8 -6 14 2" if mood in ("oh", "hmm") else "M-21 -15 q8 -5 14 0 M7 -15 q8 -5 14 0", beard, 3.6)
    out += ell(0, 6, 7, 6, "#B87A4E")
    if mood == "happy":
        out += path("M-12 18 Q0 21 12 18 Q9 31 0 31 Q-9 31 -12 18Z", LIP, flat=True)
    elif mood == "oh":
        out += ell(0, 24, 6, 7, LIP)
    else:
        out += stroke("M-7 24 h13" if mood == "hmm" else "M-8 21 q8 7 16 0", LIP, 3)
    out += stroke("M-14 16 q7 -6 14 -1 q7 -5 14 1", beard, 6)
    cap = path("M-24 -34 Q-20 -60 0 -60 Q20 -60 24 -34Z", CORAL)
    return out + cap + path("M-40 -18 Q-46 -42 -20 -43 Q0 -50 20 -43 Q46 -42 40 -18 Q0 -30 -40 -18Z", "#FFF9EA") + stroke("M-36 -24 Q-6 -46 26 -41 M-14 -26 Q14 -30 37 -36", "#D9CBB0", 3)


def goha(x: float, y: float, s: float, mood: str = "smile", arms: tuple = ((-50, -84), (50, -84)), ride: bool = False, over: bool = False) -> str:
    """Goha facing us, about 250 tall: standing, or astride (ride: the seat is at y -84). over: arms in front of the face."""
    reach = ""
    if ride:
        out = ell(6, -22, 17, 9, "#B5552F") + path("M-28 -150 Q-42 -110 -36 -78 Q-34 -44 -16 -30 H24 Q38 -52 36 -84 Q38 -116 28 -150 Q0 -160 -28 -150Z", BLUE)
        out += stroke("M-14 -84 Q-10 -56 -2 -36", BLUE_D, 4)
    else:
        out = ell(-17, -4, 17, 8, "#B5552F") + ell(17, -4, 17, 8, "#B5552F")
        out += path("M-28 -150 Q-44 -80 -52 -12 Q0 -4 52 -12 Q44 -80 28 -150 Q0 -160 -28 -150Z", BLUE) + stroke("M-20 -70 L-26 -16 M18 -60 L24 -16", BLUE_D, 4)
    out += path("M-11 -154 L0 -112 L11 -154Z", "#FFF9EA", flat=True)
    for sgn, (hx, hy) in zip((-1, 1), arms):
        d = f"M{sgn * 25} -138 Q{(sgn * 25 + hx) / 2 + sgn * 12:g} {(-138 + hy) / 2 + 10:g} {hx} {hy}"
        reach += stroke(d, BLUE_D, 23) + stroke(d, BLUE, 18) + ell(hx, hy, 10, 10, SKIN)
    face = f'<g transform="translate(0 -190)">{goha_head(mood)}</g>'
    return group(x, y, s, out + (face + reach if over else reach + face), shadow=not ride)


def riding(x: float, y: float, s: float, mood: str, stare: float, arms: tuple = ((-44, -92), (74, -168))) -> str:
    """Goha on the donkey with the flower."""
    return donkey(FLOWER, x, y, s, False, stare, rider=goha(-14, -28, 1, mood, arms, ride=True))


def girl(x: float, y: float, s: float, mood: str, arms: tuple) -> str:
    return person(x, y, s, robe="#F6C445", robe_d="#D79C22", hair="#33241E", style="braids", skin="#C58A5E", mood=mood, arms=arms, shoes="#B5552F")


# ---------------------------------------------------------------- the Nile countryside
def palm(x: float, y: float, s: float = 1, lean: float = 0, col: str = PALM, dark: str = PALM_D, trunk: str = "#9A6B40") -> str:
    """A date palm about 270 tall; each frond is folded, one half darker."""
    out = stroke(f"M0 0 Q{lean * .2:g} -110 {lean} -210", trunk, 17) + stroke(" ".join(f"M{lean * (k / 9) ** 2 - 7:g} {-22 * k} l14 -5" for k in range(1, 9)), "#6F4A2A", 3)
    fronds = "".join(f'<g transform="translate({lean} -212) rotate({a})">' + path("M0 0 Q50 -44 122 -6 Q58 -14 0 0Z", col) + path("M0 0 Q58 -14 122 -6 Q56 8 0 0Z", dark) + "</g>" for a in (28, 152, -4, 184, -36, 216, -72, 252))
    return group(x, y, s, out + fronds + "".join(ell(lean + a, -196 + b, 6, 8, "#B5482F") for a, b in ((-12, 0), (0, 6), (12, 0), (-5, 14), (7, 16))))


def house(x: float, y: float, s: float = 1, col: str = MUD, door: str = "#2C8C93") -> str:
    out = rect(-70, -104, 140, 104, col) + rect(-76, -114, 152, 14, MUD_D) + path("M-20 0 V-52 Q0 -76 20 -52 V0Z", door)
    return group(x, y, s, out + rect(-56, -78, 22, 24, "#5B3B25") + rect(34, -78, 22, 24, "#5B3B25"))


def pigeon_tower(x: float, y: float, s: float = 1) -> str:
    out = path("M-46 0 L-26 -170 Q0 -214 26 -170 L46 0Z", "#E3BE8A") + path("M8 0 L6 -194 Q20 -188 26 -170 L46 0Z", "#CBA06A", flat=True)
    holes = "".join(ell(a, b, 5, 6, "#5B3B25") for b in (-160, -134, -108, -82) for a in (-14, 2, 17))
    bird = ell(0, 0, 11, 7, "#fff") + ell(10, -7, 5, 5, "#fff") + path("M-8 0 L-22 -4 L-18 6Z", "#fff")
    return group(x, y, s, out + holes + stroke("M-38 -56 H-52 M38 -56 H52 M-32 -120 H-44 M32 -120 H44", MUD_D, 5) + f'<g transform="translate(-2 -207)">{bird}</g>')


def land(far: float, near: float, col: str = FIELD, back: str = FAR) -> list:
    return [torn(f"M-20 {far} Q160 {far - 34} 340 {far + 4} Q560 {far - 40} 820 {far - 6} V640 H-20Z", back),
            torn(f"M-20 {near} Q240 {near - 26} 430 {near + 4} Q640 {near + 22} 820 {near - 12} V640 H-20Z", col)]


def crops(y0: int, y1: int, col: str = "#5E9438") -> str:
    return tufts([(x + (y // 38 % 2) * 30, y) for y in range(y0, y1, 38) for x in range(20, 800, 62)], col, 3)


def stars(pts: list) -> str:
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in pts)


def word(x: float, y: float, text: str, size: int = 44, col: str = "#A8372F", rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


# ---------------------------------------------------------------- pages
SCRATCH = ((-58, -98), (44, -206))
POINT = ((-44, -92), (88, -226))
UP = ((-66, -232), (66, -232))


def cover_heads() -> str:
    DRAWN.extend(range(9))
    return "".join(group(48 + 88 * i, 494 + 6 * (HERD[i][5] < 1), .84 * (.8 if HERD[i][5] < 1 else 1), donkey_head(i, .3, 5 if i < 5 else -5)) for i in range(9))


page(1, "How Many Donkeys?",
     "Goha, in a long blue robe and a white turban, rides a donkey with a pink flower by its ear and scratches his head. In front, nine more donkeys look over a mud-brick wall.", MORNING,
     [sun(216, 84, 42), cloud(610, 80, .9)] + land(330, 392) + [pigeon_tower(690, 372, 1.1), palm(80, 400, 1.0, 20), riding(400, 430, 1.3, "hmm", 1, SCRATCH),
      cover_heads(), rect(-20, 527, 840, 99, MUD, 3, True), stroke("M0 566 H800 M60 531 V562 M180 531 V562 M300 531 V562 M420 531 V562 M540 531 V562 M660 531 V562 M120 570 V600 M240 570 V600 M360 570 V600 M480 570 V600 M600 570 V600 M720 570 V600", MUD_D, 3)])

page(2, "Ten donkeys",
     "In the morning, Goha stands beside his ten donkeys near a mud-brick village with a pigeon tower. The donkeys stand in two rows of five, and each has its own blanket. One wears a pink flower.", MORNING,
     [sun(400, 96, 44), cloud(210, 80, .7)] + land(270, 320, SAND, FAR) + [house(320, 286, .85), house(446, 280, .7, "#DDB07A", CORAL), pigeon_tower(560, 290, .9), palm(720, 300, .85, 16), palm(60, 320, 1.0, 14),
      *herd([(234 + 118 * k, 420, .54, 0) for k in range(5)] + [(234 + 118 * k, 574, .57, 0) for k in range(5)]), goha(92, 580, 1.2, "happy", ((-50, -84), (66, -150)))])

page(3, "Yalla!",
     "Goha rides along happily on the donkey with the pink flower. Above him, nine donkeys walk in a long line along the top of a green bank.", NOON,
     [cloud(140, 60, .7), cloud(600, 50, .8), torn("M-20 232 Q200 222 400 230 Q600 238 820 226 V640 H-20Z", PALM), crops(286, 400, "#2F7440"), *herd([(44 + 86 * k, 236 + (k % 2) * 5, .42, 0) for k in range(9)], True),
      torn("M-20 430 Q200 410 420 426 Q640 440 820 420 V640 H-20Z", WATER), stroke("M60 470 h60 M640 466 h70 M150 500 h40 M560 496 h40", "#C9F0EA", 4), torn("M-20 530 Q240 512 440 526 Q640 536 820 520 V640 H-20Z", SAND),
      riding(390, 588, 1.22, "happy", .1), word(660, 400, "Clip, clop!", 44, rot=-6)])

page(4, "Nine?",
     "Goha sits on the donkey with the flower and points as he counts. Nine donkeys stand in front of him, three by three by three. His mouth is a round O.", NOON,
     [sun(80, 80, 40), cloud(430, 70, .8)] + land(250, 296, FIELD) + [crops(340, 380), palm(300, 290, .8, -16), torn("M-20 480 Q240 420 430 372 Q640 330 820 330 V640 H-20Z", SAND),
      *herd([(440 + 116 * k + 14 * r, 344 + 118 * r, .52 + .04 * r, 0) for r in range(3) for k in range(3)], True), riding(160, 582, 1.2, "oh", .35, POINT)])

page(5, "Where is my donkey?",
     "Goha has climbed down and peers past a palm tree with one hand above his eyes. All ten donkeys, five on each side, watch him. The one with the flower is close behind him.", NOON,
     [cloud(180, 60, .7), cloud(640, 70, .8)] + land(230, 280, SAND) + [house(80, 250, .6), house(700, 244, .6, "#DDB07A", CORAL), palm(414, 500, 1.75, -26),
      *herd([(80, 350, .46, 0), (210, 330, .44, 0), (68, 462, .52, 0), (194, 450, .5, 0), (720, 350, .46, 1), (596, 330, .44, 1), (730, 462, .52, 1), (590, 452, .5, 1), (690, 586, .6, 1), (150, 588, .64, 0)]),
      goha(322, 584, 1.2, "hmm", ((-54, -84), (26, -207)), over=True), tufts([(440, 510), (400, 512), (540, 580)], "#7E9A3C")])

page(6, "Ten!",
     "Under three tall date palms, Goha throws both arms in the air for joy. All ten donkeys are there in the shade beside him.", GOLD,
     [cloud(720, 60, .7, "#FFF9E8")] + land(300, 350, FIELD) + [palm(90, 390, 1.35, 20), palm(330, 370, 1.4, -10), palm(540, 390, 1.3, 26), ell(270, 510, 330, 122, "#6C9F3F"),
      *herd([(80, 408, .5, 0), (205, 396, .5, 0), (330, 398, .5, 1), (455, 410, .5, 1), (60, 500, .54, 0), (190, 490, .54, 0), (318, 494, .54, 0), (482, 502, .54, 1), (110, 592, .56, 0), (372, 594, .56, 0)]),
      goha(660, 580, 1.4, "happy", UP)])

page(7, "Nine again!",
     "Goha rides the donkey with the flower at the bottom of a winding path. Nine donkeys climb the hill ahead of him, smaller and smaller up to the top. His donkey looks out at us.", GOLD,
     [sun(120, 90, 42), torn("M-20 420 Q180 380 330 220 Q560 90 820 190 V640 H-20Z", FAR), torn("M-20 470 Q300 430 500 480 Q700 500 820 470 V640 H-20Z", FIELD),
      stroke("M-20 584 Q420 606 640 520 Q800 440 640 402 Q520 384 420 372 Q340 330 470 286 Q560 262 660 250", SAND_D, 50), stroke("M-20 580 Q420 602 640 516 Q800 436 640 398 Q520 380 420 368 Q340 326 470 282 Q560 258 660 246", SAND, 42),
      palm(290, 420, .8, -14), palm(766, 330, .7, 14),
      *herd([(384, 588, .62, 0), (528, 566, .58, 0), (662, 520, .54, 0), (640, 406, .44, 1), (530, 388, .42, 1), (424, 372, .5, 1), (470, 286, .32, 0), (556, 266, .3, 0), (636, 252, .28, 0)], True), riding(140, 590, 1.12, "oh", .65, POINT)])

RING = [(400 + 270 * math.cos(a), 300 + 196 * math.sin(a), math.degrees(a) - 90) for a in (math.radians(36 * k - 90) for k in range(10))]
TOP_ARMS = "M-34 0 Q-60 -20 -58 -54 M34 0 Q60 -20 58 -54"
page(8, "Ten again!",
     "We look straight down, like a bird. Goha stands in the middle, a white turban and two blue arms, and ten donkeys stand around him in a ring with their noses toward him.", [(0, SAND), (1, SAND)],
     [torn("M-20 -40 H820 V30 Q600 60 400 26 Q180 0 -20 60Z", FIELD, FIELD), torn("M-20 590 Q200 560 400 584 Q640 600 820 556 V660 H-20Z", FIELD), ell(400, 300, 122, 88, "#F6DFAE")]
     + [donkey_top(i, x, y, .72, r) for i, (x, y, r) in enumerate(RING)]
     + [group(400, 312, 1.0, stroke(TOP_ARMS, BLUE_D, 23) + stroke(TOP_ARMS, BLUE, 18) + ell(-58, -58, 10, 10, SKIN) + ell(58, -58, 10, 10, SKIN) + ell(0, 0, 46, 26, BLUE) + ell(0, -4, 31, 31, "#FFF9EA") + ell(0, -4, 14, 14, CORAL) + stroke("M-24 -12 Q-10 -30 12 -26 M24 2 Q14 22 -10 20", "#D9CBB0", 3))])

page(9, "The secret",
     "Very close, the donkey with the flower stares straight at us with wide eyes. On its back, Goha scratches his turban. Behind them, nine small donkeys stand along the top of a hill.", NOON,
     [cloud(90, 60, .6), torn("M-20 250 Q400 60 820 250 V640 H-20Z", FAR), *herd([(48 + 87 * k, 178 + ((k - 4) * 22) ** 2 / 95, .4, 0) for k in range(9)], True), torn("M-20 440 Q200 400 420 430 Q640 450 820 410 V640 H-20Z", FIELD), crops(470, 600),
      riding(390, 690, 1.78, "hmm", 1, SCRATCH)])

page(10, "Goha walks",
     "At sunset Goha walks along a ridge on his own two feet. Ten dark donkeys follow him in one long line in front of a huge sun.", SUNSET,
     [ell(400, 300, 168, 168, "#FFE08A", .55), ell(400, 300, 132, 132, "#FFC94F"), torn("M-20 372 Q200 356 420 366 Q640 372 820 356 V640 H-20Z", "#7A3B5E"),
      *herd([(42 + 67 * k, 370 + (k % 2) * 4, .37, 0) for k in range(10)], shade="#43264A", stare=.4), goha(744, 372, .6, "hmm", ((-46, -90), (54, -110))),
      torn("M-20 470 Q240 452 440 466 Q640 476 820 456 V640 H-20Z", "#E27A6C"), stroke("M330 500 h140 M350 526 h100 M310 552 h180 M370 578 h60", "#FFD98A", 7), palm(96, 720, .9, 18, "#4B2C50", "#3A2142", "#3A2142")])

page(11, "Why are you walking?",
     "On a village road, a girl in a yellow dress holds out her hands and asks Goha a question. Goha stands on his tired feet beside her. His ten donkeys wait behind him.", SUNSET,
     land(220, 262, SAND, "#C98A5A") + [house(690, 330, 1.35, "#DDA36C"), palm(520, 270, .8, 12), palm(60, 250, .7, -10),
      *herd([(66 + 116 * k, 344, .5, 0) for k in range(4)] + [(76 + 128 * k, 462, .54, 0) for k in range(3)] + [(82 + 138 * k, 586, .58, 0) for k in range(3)]),
      goha(540, 586, 1.2, "hmm", ((-52, -84), (48, -92))), girl(700, 588, .92, "talk", ((-58, -118), (58, -118)))])

page(12, "And one under you!",
     "Goha sits on the donkey with the flower and laughs. The girl in the yellow dress laughs too and points at the donkey under him. Seven donkeys stand in a row behind them and two stand at the left.", LATE,
     land(160, 196, SAND, "#C98A5A") + [pigeon_tower(690, 166, .6), palm(80, 170, .5, 10), *herd([(54 + 112 * k, 268, .48, 0) for k in range(7)] + [(82, 424, .54, 0), (92, 586, .6, 0)], True, stare=.5),
      riding(350, 588, 1.12, "happy", 1, ((-58, -120), (56, -122))), girl(626, 588, .94, "happy", ((-104, -112), (54, -76))), word(620, 372, "Hee-haw!", 40, rot=-5)])

page(13, "Goodnight, ten donkeys",
     "Under the moon and stars, ten donkeys lie asleep in two rows in front of Goha's house. Goha sleeps on a mat in front of them, under a coral blanket, with his turban on.", NIGHT,
     [stars([(60, 60), (150, 110), (250, 50), (350, 100), (470, 46), (560, 110), (760, 60), (40, 170)]), ell(728, 84, 42, 42, "#FFF3C4"), torn("M-20 262 Q200 240 420 256 Q640 264 820 244 V640 H-20Z", "#4C6E78"), torn("M-20 310 Q240 296 440 306 Q640 314 820 296 V640 H-20Z", "#9A8468"),
      house(250, 302, 1.2, "#A97C62", "#FFD070"), palm(90, 310, .95, 16, "#2F6B5E", "#235247", "#5E4A45"), palm(560, 306, .95, -12, "#2F6B5E", "#235247", "#5E4A45"),
      *[donkey_down(i, 76 + 152 * i, 366, .68) for i in range(5)], *[donkey_down(i, 80 + 152 * (i - 5), 464, .7) for i in range(5, 10)],
      rect(190, 566, 440, 22, "#D9B36A", 8, True), group(268, 548, 1, rect(-52, -4, 90, 26, "#FFF4DF", 12) + f'<g transform="translate(0 -14) rotate(-14) scale(.92)">{goha_head("asleep")}</g>'),
      path("M296 572 Q292 526 350 524 Q470 516 560 542 Q604 552 604 572Z", CORAL, True), stroke("M306 552 Q440 536 596 560", "#FFD98A", 5)])
