#!/usr/bin/env python3
"""Generates the 13 flip-book SVGs for "The Twelve Months".

Usage: python3 months_gen.py <output-dir>

The cast is fixed: Marushka = red coat, yellow headscarf, green mittens; Holena = plum coat and plum hat;
Mother = green dress, grey bun. The Months: winter in blue with white beards, spring in greens and pinks
with flower crowns, summer in golds with straw hats, autumn in oranges with brown beards and leaf crowns.
Pages 4, 6, 8 and 10 share clearing(), so the same place can be compared in four seasons.
"""
import sys
from functools import partial

from paper import INK, cloud, craft, ell, group, hair_front, human_face, path, person, rect, stroke, sun, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "months")
SKIN, SNOW, WOOD, WOOD_D = "#F0C19C", "#F4F8FD", "#A8754A", "#6E4729"
RED, PLUM, PLUM_D, VIOLET = "#D2384A", "#8A4A8C", "#66326B", "#7450C4"
NIGHT = [(0, "#16234F"), (1, "#5872AE")]
JAN, MAR, JUN, SEP = 0, 2, 5, 8
RING = [8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7]  # seats from left to right: autumn, winter, spring, summer
ROBES = [("#3F74B8", "#2B5590"), ("#7FB2DE", "#5A8DBB"), ("#6DB56A", "#4C9150"), ("#EE9DBB", "#CC7598"), ("#A5CF5B", "#7FAA3C"), ("#F5C22E", "#CF9A14"),
         ("#F08C3C", "#C96A20"), ("#E8D25A", "#BFA530"), ("#C4522D", "#96391C"), ("#D98A2B", "#AC6717"), ("#8C5638", "#673B24"), ("#5B65B5", "#414A92")]
CROWN = ["", "", VIOLET, "#FFFFFF", "#F0709A", "", "", "", "#E2A12C", "#D4492F", "#C9B03A", ""]


# ---------------------------------------------------------------- the Twelve Months
def season(m: int) -> str:
    return "winter" if m in (11, 0, 1) else "spring" if m < 5 else "summer" if m < 8 else "autumn"


def month_hat(m: int) -> str:
    """What a Month wears on his head; drawn around a head centred on (0, 0)."""
    kind = season(m)
    if kind == "winter":
        return path("M-31 -16 Q-30 -62 0 -62 Q30 -62 31 -16Z", ROBES[m][1]) + stroke("M-31 -17 Q0 -29 31 -17", "#fff", 13) + ell(0, -64, 9, 9, "#fff")
    if kind == "summer":
        return path("M-24 -20 Q-24 -52 0 -52 Q24 -52 24 -20Z", "#F3D27A") + stroke("M-23 -25 Q0 -33 23 -25", "#D4453A", 6) + path("M-52 -14 Q0 -40 52 -14 Q0 -24 -52 -14Z", "#E5BC55")
    pts = [(-30, -14), (-22, -26), (-8, -33), (8, -33), (22, -26), (30, -14)]
    if kind == "spring":
        return stroke("M-31 -12 Q0 -56 31 -12", "#4F8F45", 6) + "".join(ell(a, b, 8, 8, CROWN[m]) + ell(a, b, 3, 3, "#FFD75E") for a, b in pts)
    return "".join(path(f"M{a - 8} {b + 5} Q{a - 7} {b - 13} {a + 5} {b - 15} Q{a + 11} {b} {a - 8} {b + 5}Z", CROWN[m] if i % 2 else "#8E3F22") for i, (a, b) in enumerate(pts))


def looks(m: int) -> tuple[str, str]:
    """Hair colour and beard colour ("" for none)."""
    return {"winter": ("#FFFFFF", "#FFFFFF"), "spring": ("#B9793A", ""), "summer": ("#5E3B26", ""), "autumn": ("#7A4B2C", "#8A5733")}[season(m)]


def stone(x: float, y: float, s: float) -> str:
    return group(x, y, s, path("M-50 0 Q-60 -58 -36 -66 Q0 -74 36 -66 Q60 -58 50 0Z", "#8B93A5") + stroke("M-36 -58 Q0 -66 30 -58", "#B8BFCD", 5))


def seated(m: int, x: float, y: float, s: float, mood: str = "smile", staff: bool = False) -> str:
    """A Month sitting on his stone, facing us, about 200 units tall."""
    robe, dark = ROBES[m]
    hair, beard = looks(m)
    out = ell(-16, -4, 14, 8, "#5A4232") + ell(16, -4, 14, 8, "#5A4232")
    out += path("M-26 -114 Q-46 -72 -46 -54 Q-38 -40 -36 -8 Q0 0 36 -8 Q38 -40 46 -54 Q46 -72 26 -114 Q0 -124 -26 -114Z", robe) + stroke("M0 -44 V-8 M-34 -46 Q0 -34 34 -46", dark, 4)
    hands = [(-20, -58), (48, -84) if staff else (20, -58)]
    if staff:
        out += rod(48, -4, 190)
    for sgn, (hx, hy) in zip((-1, 1), hands):
        d = f"M{sgn * 25} -104 Q{sgn * 48} -76 {hx} {hy}"
        out += stroke(d, dark, 18) + stroke(d, robe, 13) + ell(hx, hy, 9, 9, SKIN)
    head = ell(0, 0, 32, 32, SKIN) + hair_front("short", hair) + human_face(mood, hair if not beard else beard)
    if beard:
        head += path("M-28 10 Q-28 48 0 62 Q28 48 28 10 Q16 28 0 27 Q-16 28 -28 10Z", beard) + stroke("M-12 13 q6 -4 12 0 q6 -4 12 0", beard, 5)
    return stone(x, y, s) + group(x, y, s, out + f'<g transform="translate(0 -146)">{head}{month_hat(m)}</g>')


def standing(m: int, x: float, y: float, s: float, mood: str, arms: tuple, front: str = "") -> str:
    hair, beard = looks(m)
    return person(x, y, s, robe=ROBES[m][0], robe_d=ROBES[m][1], hair=hair, beard=beard, mood=mood, arms=arms, front=front, hat=month_hat(m))


def rod(x: float, y: float, h: float) -> str:
    """The Months' staff, standing up from (x, y)."""
    return stroke(f"M{x} {y} V{y - h}", WOOD_D, 9) + stroke(f"M{x - 1.5} {y - 6} V{y - h}", "#C08A55", 3) + ell(x, y - h - 10, 14, 14, "#FFD65C") + ell(x - 4, y - h - 14, 4, 4, "#fff", .8)


def arc(missing: int = -1, staff: int = -1, mood: str = "smile") -> str:
    """The twelve seats in a curve behind the fire. missing: the Month who has stood up (his stone stays)."""
    out = ""
    for i, m in enumerate(RING):
        x, y = 417 + (i - 5.5) * 39, 372 + 20 * ((i - 5.5) / 5.5) ** 2
        out += stone(x, y, .42) if m == missing else seated(m, x, y, .42, mood, m == staff)
    return out


# ---------------------------------------------------------------- the family
def marushka(x: float, y: float, s: float, mood: str = "smile", arms: tuple = ((-40, -92), (40, -92)), front: str = "") -> str:
    coat = stroke("M-46 -14 Q0 -4 46 -14", "#fff", 12) + stroke("M0 -140 V-20", "#fff", 7)
    top = stroke("M-22 40 Q0 50 22 40", "#fff", 13) + "".join(ell(a, b + 188, 11, 11, "#3E8C66") for a, b in arms)
    return person(x, y, s, robe=RED, robe_d="#A52638", hair="#F2B632", style="scarf", mood=mood, arms=arms, front=coat + front, hat=top).replace("#D9D5D0", "#8A5430")


def plum_hat(snowy: bool = False) -> str:
    out = path("M-30 -16 Q-36 -66 0 -68 Q36 -66 30 -16Z", PLUM) + stroke("M-32 -17 Q0 -30 32 -17", "#F3E3EE", 13) + stroke("M20 -44 Q44 -60 40 -86", "#F0B93A", 8)
    return out + (path("M-34 -44 Q-30 -82 0 -80 Q32 -82 34 -44 Q22 -52 12 -44 Q0 -54 -12 -44 Q-22 -54 -34 -44Z", "#fff") if snowy else "")


def holena(x: float, y: float, s: float, mood: str = "grump", arms: tuple = ((-40, -92), (40, -92)), front: str = "", smear: str = "") -> str:
    trim = stroke("M-46 -14 Q0 -4 46 -14", "#F3E3EE", 12)
    return person(x, y, s, robe=PLUM, robe_d=PLUM_D, hair="#4A2E22", style="braids", mood=mood, arms=arms, front=trim + front, hat=stroke("M-22 40 Q0 50 22 40", "#F3E3EE", 13) + smear + plum_hat())


def mother(x: float, y: float, s: float, mood: str = "grump", arms: tuple = ((-40, -92), (40, -92)), front: str = "", smear: str = "") -> str:
    return person(x, y, s, robe="#4E8C7A", robe_d="#366B5C", hair="#A9A5A8", style="bun", mood=mood, arms=arms, apron="#F6E7C8", front=front, hat=smear)


# ---------------------------------------------------------------- things
def fire(x: float, y: float, s: float = 1) -> str:
    out = ell(0, -40, 130, 104, "#FFC65C", .16) + ell(0, -36, 92, 78, "#FFC65C", .22)
    out += stroke("M-52 -6 L48 -20 M-48 -20 L52 -6", WOOD_D, 16)
    out += path("M-54 -10 Q-70 -58 -36 -78 Q-34 -56 -22 -58 Q-28 -112 8 -140 Q6 -98 28 -84 Q36 -92 34 -106 Q70 -62 54 -10 Q0 6 -54 -10Z", "#EE6A2C")
    out += path("M-36 -10 Q-46 -42 -22 -56 Q-14 -40 -8 -48 Q-10 -78 10 -98 Q12 -64 28 -52 Q44 -32 34 -10 Q0 0 -36 -10Z", "#FFB53A") + path("M-18 -10 Q-22 -34 2 -56 Q24 -30 18 -10 Q0 -4 -18 -10Z", "#FFEFA3")
    return group(x, y, s, out + "".join(ell(a, b, 17, 14, "#7E8698") for a, b in ((-70, -2), (-38, 8), (0, 12), (38, 8), (70, -2))), shadow=False)


def violet(x: float, y: float, s: float = 1) -> str:
    petals = "".join(ell(a, b, 6, 6, VIOLET) for a, b in ((-6, -20), (6, -20), (-6, -11), (6, -11), (0, -8)))
    return group(x, y, s, stroke("M0 0 V-14", "#3F7F3B", 3) + path("M0 0 Q-16 -2 -14 -12 Q-2 -10 0 0Z", "#4F9A48") + petals + ell(0, -15, 3, 3, "#FFD75E"), shadow=False)


def posy(x: float, y: float, s: float = 1) -> str:
    """A bunch of violets, held at (x, y)."""
    stems = stroke("M0 14 L-16 -14 M0 14 L0 -18 M0 14 L16 -14", "#3F7F3B", 5)
    return group(x, y, s, stems + "".join(violet(a, b, 1.25) for a, b in ((-22, -4), (22, -4), (-11, -16), (11, -16), (0, 0))), shadow=False)


def berry(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M-10 -8 Q0 -16 10 -8 Q12 4 0 12 Q-12 4 -10 -8Z", "#E2303C") + path("M-9 -9 L0 -5 L9 -9 L0 -17Z", "#3F8F3F") + "".join(ell(a, b, 1.3, 1.3, "#FFE08A") for a, b in ((-4, -1), (4, -1), (0, 5))), shadow=False)


def berry_plant(x: float, y: float) -> str:
    return "".join(ell(x + a, y + b, 15, 9, c) for a, b, c in ((-14, 0, "#2F7A3B"), (14, 0, "#2F7A3B"), (0, -8, "#46934A"))) + berry(x - 14, y + 7, .95) + berry(x + 13, y + 6, .95) + ell(x + 1, y - 12, 5, 5, "#fff") + ell(x + 1, y - 12, 2, 2, "#FFD75E")


def apple(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M0 -12 Q-20 -20 -20 0 Q-16 20 0 17 Q16 20 20 0 Q20 -20 0 -12Z", "#D92F35") + stroke("M0 -12 Q0 -20 4 -24", WOOD_D, 4) + path("M4 -18 Q16 -30 22 -20 Q14 -12 4 -18Z", "#5C9E43") + ell(-9, -3, 3.5, 6, "#fff", .5), shadow=False)


def basket(x: float, y: float, s: float = 1, full: str = "") -> str:
    out = stroke("M-30 -34 Q0 -92 30 -34", WOOD_D, 6) + full + path("M-38 -36 H38 L28 0 H-28Z", "#C9924F") + stroke("M-34 -24 H34 M-31 -12 H31", WOOD_D, 3)
    return group(x, y, s, out, shadow=False)


def flakes(seed: int, count: int = 34) -> str:
    return "".join(ell((i * 197 + seed * 71) % 800, (i * 131 + seed * 53) % 560, r, r, "#fff", .85) for i, r in ((i, 2.5 + i % 3 * 1.3) for i in range(count)))


def pine(x: float, y: float, s: float = 1) -> str:
    out = stroke("M0 0 V-24", WOOD_D, 16)
    for w, top, base in ((58, -110, -20), (46, -148, -66), (32, -184, -110)):
        out += path(f"M0 {top} L{w} {base} Q0 {base + 12} {-w} {base}Z", "#2F6B63") + path(f"M0 {top} L{w * .56:g} {top + (base - top) * .56:g} Q{w * .25:g} {top + (base - top) * .4:g} 0 {top + (base - top) * .6:g} Q{-w * .25:g} {top + (base - top) * .4:g} {-w * .56:g} {top + (base - top) * .56:g}Z", "#fff")
    return group(x, y, s, out)


def cottage(x: float, y: float, s: float = 1, inside: str = "") -> str:
    """A log cottage with snow on its roof; the doorway is centred on (-50, 0)."""
    out = rect(-120, -140, 240, 140, "#9A6238") + stroke(" ".join(f"M-118 {b} H118" for b in (-112, -84, -56, -28)), "#74441F", 4)
    out += rect(62, -258, 34, 80, "#8D7F86") + path("M-156 -128 L-78 -236 H78 L156 -128Z", "#7D4A33") + path("M-160 -132 L-84 -248 Q0 -262 84 -248 L160 -132 Q136 -116 116 -138 Q92 -120 66 -142 Q34 -122 6 -142 Q-26 -122 -56 -142 Q-84 -120 -110 -138 Q-136 -116 -160 -132Z", SNOW)
    out += rect(-84, -108, 68, 108, "#4B2B1C") + stroke("M-84 0 V-108 H-16 V0", "#EBD3A6", 7)
    return group(x, y, s, out + rect(24, -104, 70, 58, "#FFD970") + inside + stroke("M24 -104 H94 V-46 H24Z", "#EBD3A6", 7))


# ---------------------------------------------------------------- places
def peaks(caps: float, rock: str = "#7F93BC") -> str:
    """Two mountains, always the same shape. caps: how far down the snow comes (0 to 1)."""
    out = ""
    for px, top, w, base in ((270, 70, 230, 340), (590, 40, 260, 340)):
        h = (base - top) * caps
        a = w * caps
        out += path(f"M{px} {top} L{px + w} {base} H{px - w}Z", rock, True) + path(f"M{px} {top} L{px + w} {base} H{px + 30}Z", "#1B1B33", flat=True).replace("/>", ' opacity=".1"/>')
        out += path(f"M{px} {top} L{px + a:g} {top + h:g} L{px + a * .5:g} {top + h * .8:g} L{px + a * .1:g} {top + h * 1.12:g} L{px - a * .45:g} {top + h * .8:g} L{px - a:g} {top + h:g}Z", "#fff")
    return out


def old_tree(kind: str) -> str:
    """The apple tree on the left of the clearing, in one of its four seasons."""
    out = stroke("M66 420 Q74 330 66 220 M68 300 Q110 290 140 316 M68 270 Q30 240 14 200 M68 250 Q100 220 126 180 M66 240 V150", "#6B4A38", 17)
    if kind == "winter":
        return out + stroke("M74 291 Q110 281 138 306 M12 192 Q28 230 58 256 M80 230 Q104 208 122 172 M66 146 v22", "#fff", 8)
    col, light = {"spring": ("#F6B9CE", "#FFE3EC"), "summer": ("#3F8F4A", "#63B05A"), "autumn": ("#E08A2C", "#F2B640")}[kind]
    out += "".join(ell(a, b, r, r * .88, col if i % 2 else light) for i, (a, b, r) in enumerate(((8, 190, 50), (124, 184, 48), (66, 132, 58), (60, 210, 44), (148, 314, 25))))
    dots = ((10, 180), (44, 130), (92, 116), (128, 170), (70, 190), (30, 214), (112, 212))
    if kind == "spring":
        out += "".join(ell(a, b, 7, 7, "#fff") + ell(a, b, 2.6, 2.6, "#F0709A") for a, b in dots)
    if kind == "autumn":
        out += "".join(apple(a, b, .72) for a, b in dots)
    return out


def clearing(kind: str) -> list:
    """The place where the Months sit: the same two peaks, tree and ground, dressed for a season."""
    caps, rock, far, near = {"winter": (.72, "#7F93BC", "#C3D7EC", SNOW), "spring": (.4, "#8FA6C4", "#8CC79A", "#B4DA7E"), "summer": (.16, "#7C9CB5", "#3F8A57", "#6DB653"), "autumn": (.26, "#A08FA6", "#B66A35", "#DDAA49")}[kind]
    return [peaks(caps, rock), torn("M-20 306 Q200 262 420 296 Q640 322 820 280 V640 H-20Z", far), torn("M-20 350 Q200 324 430 342 Q640 356 820 334 V640 H-20Z", near), old_tree(kind)]


SKIES = {"winter": [(0, "#5F83BE"), (1, "#D5E4F2")], "spring": [(0, "#9ADBEA"), (1, "#FDF1D3")], "summer": [(0, "#3FA9E2"), (1, "#D3F0EE")], "autumn": [(0, "#F0A95C"), (1, "#FCE6BC")]}


def room(wall: str, glass: str) -> list:
    """Inside the cottage: wooden wall, floor, and a snowy window in the middle."""
    out = [f'<rect width="800" height="470" fill="{wall}"/>', stroke("M0 90 H800 M0 180 H800 M0 270 H800 M0 360 H800", WOOD_D, 4, .3), '<rect y="452" width="800" height="148" fill="#9C6B45"/>', stroke("M0 500 H800 M0 552 H800", "#7C5233", 4)]
    return out + [rect(310, 80, 180, 150, glass), path("M314 226 V200 Q360 170 400 196 Q450 172 486 194 V226Z", "#fff"), stroke("M310 80 H490 V230 H310Z M400 80 V230", WOOD_D, 11), stroke("M298 236 H502", "#E9D2A4", 14)]


def smears() -> str:
    """Strawberry juice around a mouth."""
    return "".join(ell(a, b, r, r, "#E2303C", .85) for a, b, r in ((-13, 19, 3), (13, 20, 3.4), (-6, 27, 2.6), (7, 27, 3)))


def word(x: float, y: float, text: str, size: int = 44, rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="#3A3F86" stroke="#fff" stroke-width="8" paint-order="stroke">{text}</text>')


def stars() -> str:
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in ((60, 60), (150, 110), (240, 40), (350, 80), (470, 36), (560, 100), (660, 50), (750, 110)))


# ---------------------------------------------------------------- pages
RING_SEATS = [(72, 578, .7), (70, 428, .64), (150, 340, .58), (232, 296, .54), (308, 276, .52), (374, 268, .52), (440, 268, .52), (506, 276, .52), (576, 296, .54), (654, 340, .58), (734, 428, .64), (730, 578, .7)]
svg(1, "The Twelve Months",
    "On a snowy mountain at night, twelve Months sit in a ring on twelve stones. Marushka, in a red coat and a yellow headscarf, stands by the big fire in the middle and holds out her hands.", NIGHT,
    [stars(), torn("M-20 200 Q160 120 330 176 Q540 110 820 190 V640 H-20Z", "#8FA9D3"), torn("M-20 250 Q220 200 430 226 Q640 206 820 250 V640 H-20Z", "#DCE8F6"), ell(420, 500, 250, 84, "#FFD489", .4)]
    + [seated(m, *p, "happy" if i % 3 == 1 else "smile", m == JAN) for i, (m, p) in sorted(enumerate(zip(RING, RING_SEATS)), key=lambda t: t[1][1][1])]
    + [fire(474, 548, 1.35), marushka(300, 580, 1.12, "happy", ((26, -96), (72, -104))), flakes(3, 30)])

svg(2, "I want violets. NOW.",
    "Inside a wooden cottage with snow at the window, Holena, in a plum coat and hat, points and frowns. Mother, in a green dress, frowns beside her. Marushka, in a red coat and a yellow headscarf, holds a broom.", SKIES["winter"],
    room("#D9A468", "#A9CBE8") + [mother(170, 566, 1.4, "grump"), holena(390, 584, 1.5, "grump", ((-40, -90), (82, -128))),
     marushka(676, 584, 1.2, "oh", ((-46, -100), (40, -92)), front=stroke("M-46 -20 V-176", WOOD, 8) + path("M-62 -30 H-30 L-22 0 H-70Z", "#E3BC5A"))])

svg(3, "Up the mountain",
    "Marushka, in her red coat, climbs a steep snowy mountain with a basket, leaving footprints behind her. High above, at the very top, a small fire glows orange.", [(0, "#33508F"), (1, "#BCD2EA")],
    [torn("M-20 430 Q200 330 420 250 Q560 190 660 110 Q740 90 820 130 V640 H-20Z", "#A9C3E2"), ell(690, 92, 74, 60, "#FFC65C", .3), fire(690, 112, .42), torn("M-20 560 Q240 540 460 430 Q640 350 820 330 V640 H-20Z", SNOW),
     pine(110, 440, 1.0), pine(230, 390, .75), pine(760, 350, .8), pine(560, 320, .5), "".join(ell(a, b, 11, 6, "#9DB7D6") for a, b in ((30, 584), (74, 566), (120, 576), (166, 556), (212, 560), (256, 540), (302, 540))),
     marushka(390, 540, 1.25, "smile", ((-44, -92), (54, -88)), front=basket(54, -52, .9)), flakes(5, 44)])

svg(4, "Twelve Months round a fire",
    "In a snowy clearing under two white peaks, twelve Months sit in a curve on twelve stones: three in orange and brown, three in blue with white beards, three with flower crowns and three in straw hats. Marushka warms her hands at the fire. The old tree is bare.", SKIES["winter"],
    clearing("winter") + [arc(staff=JAN), fire(440, 540, .85), marushka(306, 590, .86, "happy", ((26, -96), (76, -104))), flakes(8, 30)])

svg(5, "January passes the staff",
    "Close up, old January, with a long white beard and a blue robe, passes a tall wooden staff to young March, who wears a green robe and a crown of violets. They both hold it.", [(0, "#3A5BA0"), (1, "#C9DCF0")],
    [ell(660, 90, 46, 46, "#FFF3C4"), torn("M-20 330 Q200 250 420 300 Q640 250 820 320 V640 H-20Z", "#A9C3E2"), pine(60, 380, 1.1), pine(750, 370, 1.0), torn("M-20 480 Q240 440 460 470 Q640 490 820 460 V640 H-20Z", SNOW),
     rod(406, 590, 400), standing(JAN, 210, 590, 1.85, "happy", ((-46, -84), (106, -138))), standing(MAR, 594, 590, 1.7, "happy", ((-110, -104), (46, -88))), flakes(2, 26)])

svg(6, "March brings spring",
    "The same clearing in spring. March, in green, waves the staff. The snow is gone, the old tree is pink with blossom, and purple violets cover the grass. Marushka holds a bunch of violets.", SKIES["spring"],
    [cloud(420, 60, .7)] + clearing("spring") + [arc(MAR), fire(440, 540, .85), "".join(violet(a, b, 1.35) for a, b in ((30, 480), (36, 530), (30, 580), (300, 480), (330, 530), (290, 580), (360, 590), (440, 590), (520, 580), (570, 530), (540, 480), (610, 590), (590, 460), (610, 510), (230, 540), (250, 440))),
     marushka(128, 588, 1.05, "happy", ((-40, -92), (46, -112)), front=posy(46, -124, 1.1)), standing(MAR, 706, 588, 1.12, "happy", ((-46, -88), (62, -140)), front=rod(62, -90, 176))])

svg(7, "Violets in the snow",
    "Outside the snowy cottage, Holena sniffs the bunch of violets with her eyes shut. Mother looks out of the window. Marushka stands in the snow with her empty hands open.", [(0, "#7FA6D8"), (1, "#EAF1F8")],
    [torn("M-20 330 Q200 270 420 320 Q640 270 820 320 V640 H-20Z", "#B7CEE8"), pine(70, 420, 1.2), pine(180, 390, .8), torn("M-20 440 Q220 410 430 430 Q640 446 820 420 V640 H-20Z", SNOW),
     cottage(580, 500, 1.7, inside=ell(59, -74, 22, 22, SKIN) + f'<g transform="translate(59 -72) scale(.66)">{hair_front("short", "#A9A5A8")}{human_face("smile", "#A9A5A8")}</g>'),
     holena(440, 584, 1.3, "happy", ((-18, -116), (18, -116)), smear=posy(0, 66)), marushka(210, 584, 1.2, "smile", ((-56, -100), (56, -100))), flakes(6, 30)])

svg(8, "June brings summer",
    "The same clearing in summer. June, in a yellow robe and a straw hat, waves the staff. The old tree is thick with green leaves and red strawberries grow in the grass. Marushka holds a basket full of strawberries.", SKIES["summer"],
    [sun(420, 66, 34)] + clearing("summer") + [arc(JUN), fire(440, 540, .85), "".join(berry_plant(a, b) for a, b in ((36, 480), (240, 520), (300, 480), (320, 570), (420, 588), (540, 576), (570, 490), (600, 540), (614, 440), (270, 430))),
     marushka(128, 588, 1.05, "happy", ((-24, -96), (24, -96)), front=basket(0, -62, 1.05, "".join(berry(a, b, 1.05) for a, b in ((-24, -40), (-8, -44), (9, -44), (25, -40), (0, -54))))),
     standing(JUN, 706, 588, 1.12, "happy", ((-46, -88), (62, -140)), front=rod(62, -90, 176))])

svg(9, "Gobble, gobble, gobble",
    "At the cottage table, Holena and Mother eat a big bowl of strawberries, with red juice round their mouths. Marushka stands beside the table with an empty basket.", SKIES["winter"],
    room("#C98F78", "#7FA4D6") + [holena(180, 560, 1.4, "happy", ((-30, -108), (34, -126)), front=berry(34, -138, 1.4), smear=smears()), mother(430, 560, 1.4, "happy", ((-34, -126), (30, -108)), front=berry(-34, -138, 1.4), smear=smears()),
     rect(40, 474, 530, 30, WOOD, 8, True), rect(74, 504, 26, 96, WOOD_D), rect(510, 504, 26, 96, WOOD_D), "".join(berry(a, b, 1.4) for a, b in ((270, 420), (296, 412), (322, 412), (346, 422), (284, 400), (310, 394), (334, 402))),
     path("M244 424 H372 Q366 474 330 476 H286 Q250 474 244 424Z", "#3E76B5"), berry(120, 466, 1.1), berry(420, 464, 1.1), marushka(676, 588, 1.25, "smile", ((-24, -96), (24, -96)), front=basket(0, -62, 1.05))])

svg(10, "September brings autumn",
    "The same clearing in autumn. September, in a rust-red robe with a brown beard, waves the staff. The old tree is orange and hung with red apples, and leaves blow about. Marushka holds up two red apples, one in each hand.", SKIES["autumn"],
    clearing("autumn") + [arc(SEP), fire(440, 540, .85), "".join(path(f"M{a} {b} q4 -18 22 -16 q2 16 -22 16Z", c) for a, b, c in ((230, 110, "#D4492F"), (330, 60, "#B66A35"), (470, 130, "#D4492F"), (640, 90, "#B66A35"), (730, 180, "#D4492F"), (280, 480, "#D4492F"), (320, 570, "#A8442A"), (560, 500, "#A8442A"), (590, 580, "#D4492F"), (420, 590, "#A8442A"), (30, 570, "#A8442A"), (240, 540, "#D4492F"), (510, 590, "#B66A35"))),
     marushka(128, 588, 1.05, "happy", ((-58, -128), (58, -128)), front=apple(-58, -148, 1.15) + apple(58, -148, 1.15)), standing(SEP, 706, 588, 1.12, "happy", ((-46, -88), (62, -140)), front=rod(62, -90, 176))])

svg(11, "Holena forgets a word",
    "Under a dark sky, Holena holds out her hands to the fire and frowns. Across the fire, white-bearded January frowns back and holds up his staff. Two more winter Months watch from their stones.", [(0, "#2A3566"), (1, "#8E9CC4")],
    [cloud(160, 70, 1.3, "#6C78A6"), cloud(420, 50, 1.5, "#5D6997"), cloud(680, 80, 1.2, "#6C78A6"), torn("M-20 320 Q200 270 420 300 Q640 270 820 320 V640 H-20Z", "#93A9D0"), torn("M-20 420 Q220 390 430 410 Q640 424 820 400 V640 H-20Z", "#DFE9F6"),
     seated(11, 336, 420, .95, "oh"), seated(1, 466, 420, .95, "oh"), fire(400, 572, 1.15), holena(170, 588, 1.6, "grump", ((30, -100), (80, -108))), standing(JAN, 640, 588, 1.65, "grump", ((-46, -88), (66, -138)), front=rod(66, -30, 230)), flakes(9, 26)])

BALL = ell(0, 0, 118, 114, "#fff") + stroke("M-70 -52 Q-96 0 -62 54 M58 66 Q92 34 88 -20", "#C6D8EC", 7) + stroke("M-100 26 L-142 48 M100 -36 L140 -62", PLUM, 24) + ell(-150, 52, 15, 15, SKIN) + ell(148, -68, 15, 15, SKIN) + stroke("M-34 104 L-46 142 M40 100 L58 136", "#5A4232", 25)
svg(12, "Whoosh! Roly-poly!",
    "Holena, stuck in a giant snowball with only her head, hands and boots poking out, rolls down the snowy mountain with wide eyes. Snow is piled on her plum hat. At the bottom Marushka waits by the cottage with her arms open.", [(0, "#6E8EC4"), (1, "#E3EDF7")],
    [torn("M-20 120 Q180 170 360 320 Q520 430 820 440 V640 H-20Z", "#B7CEE8"), pine(60, 200, .8), torn("M-20 330 Q160 380 330 480 Q520 560 820 540 V640 H-20Z", SNOW), cottage(672, 540, 1.02), marushka(500, 576, .95, "oh", ((-66, -128), (66, -128))),
     group(236, 306, 1.0, BALL + f'<g transform="translate(0 -56) scale(1.35)">{ell(0, 0, 32, 32, SKIN)}{hair_front("short", "#4A2E22")}{human_face("oh", "#4A2E22")}{plum_hat(True)}</g>', rot=14), stroke("M150 150 Q180 120 206 116 M390 150 Q420 180 426 220", "#fff", 8), word(560, 130, "Whoosh!", 64, 8), flakes(4, 56)])

SLICE = path("M-15 -6 Q0 18 15 -6Z", "#FFF3CF") + stroke("M-15 -6 Q0 18 15 -6", "#D92F35", 5)
svg(13, "Three pieces of apple",
    "At night, by a warm hearth, Holena, Marushka and Mother sit side by side under one big blue blanket, each smiling and holding a piece of apple. Through the window a tiny fire glows on top of the snowy mountain.", NIGHT,
    ['<rect width="800" height="470" fill="#B97A55"/>', stroke("M0 90 H800 M0 180 H800 M0 270 H800 M0 360 H800", WOOD_D, 4, .3), '<rect y="452" width="800" height="148" fill="#8A5B3C"/>', stroke("M0 500 H800 M0 552 H800", "#6B4429", 4),
     rect(300, 50, 230, 170, "#22336B"), "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in ((330, 80), (370, 110), (500, 76), (478, 120))), path("M306 214 L416 104 L524 214Z", "#C3D7EC"), ell(416, 98, 20, 18, "#FFC65C", .4), fire(416, 108, .16), stroke("M300 50 H530 V220 H300Z", WOOD_D, 11), stroke("M286 226 H544", "#E9D2A4", 14),
     rect(24, 150, 200, 340, "#D8CFC8", 10, True), rect(8, 136, 232, 26, WOOD_D, 6, True), path("M54 490 V320 Q124 236 194 320 V490Z", "#3A2620"), fire(124, 480, .85),
     rect(262, 474, 510, 28, WOOD, 8, True), rect(290, 500, 24, 80, WOOD_D), rect(720, 500, 24, 80, WOOD_D),
     *[fn(x, 588, 1.35, "happy", ((-32, -100), (32, -100)), front=group(0, -100, 2.0, SLICE, shadow=False)) for fn, x in ((holena, 340), (marushka, 512), (mother, 684))],
     path("M256 508 Q340 484 426 500 Q512 484 598 500 Q684 484 768 508 L780 580 Q512 604 244 580Z", "#4C78B8", True), stroke("M252 534 Q512 512 774 534 M247 562 Q512 580 779 562", "#F3D27A", 7)])
