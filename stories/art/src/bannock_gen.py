#!/usr/bin/env python3
"""Generates the 13 flip-book SVGs for "The Wee Bannock".

Usage: python3 bannock_gen.py <output-dir>

The cast is fixed (see CAST): the old wife in heather purple with a moss plaid shawl, the old man in a
blue bonnet, three tailors, the weaver and Tibby, the butter-maker, the miller and the blacksmith.
The bannock is always the same oat-gold round with a face, tiny arms and tiny legs.
"""
import sys
from functools import partial

from paper import CHEEK, INK, LIP, beast, burst, cloud, craft, ell, group, path, person, rect, stroke, sun, torn, tufts, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "bannock")
HEATHER, HEATHER_D, MOSS, MOSS_D = "#A67BB5", "#7A5C99", "#8C9A4F", "#5F7040"
PEAT, PEAT_D, LOCH, LOCH_D = "#7A583F", "#4B3528", "#7FA3B5", "#4C7389"
OAT, OAT_D, OAT_L, FORGE = "#EBC374", "#B27B34", "#F8E2AE", "#F0812F"
WOOD, WOOD_D, CREAM = "#A9784C", "#6B482F", "#FFF6E2"
MORNING = [(0, "#A9CBD8"), (1, "#F8EBCB")]
SUNSET = [(0, "#8C6BA6"), (.45, "#EE9A6B"), (1, "#FBDC9A")]
DUSK = [(0, "#2C335F"), (1, "#8579AD")]


# ---------------------------------------------------------------- the bannock
def bannock(x: float, y: float, s: float, mood: str = "happy", rot: float = 0) -> str:
    """The hero, running right. mood: happy, oh, tired. (x, y) is the ground under it; about 110 tall."""
    out = stroke("M-14 -26 L-28 -8 l-10 -4 M14 -26 L26 -4 h12", PEAT_D, 8) + stroke("M-40 -58 Q-58 -58 -62 -76 M40 -58 Q58 -54 64 -72", PEAT_D, 7)
    out += ell(0, -62, 47, 47, OAT_D) + ell(0, -63, 41, 41, OAT)
    out += "".join(ell(a, b, 3.6, 2.2, c) for a, b, c in [(-26, -88, OAT_L), (-8, -97, OAT_D), (12, -94, OAT_L), (30, -80, OAT_D), (-34, -66, OAT_D), (35, -58, OAT_L), (-22, -36, OAT_L), (4, -28, OAT_D), (24, -36, OAT_L)])
    out += ell(-26, -54, 7, 5, CHEEK, .5) + ell(28, -54, 7, 5, CHEEK, .5)
    if mood == "tired":
        out += stroke("M-20 -70 q7 6 14 0 M8 -70 q7 6 14 0", INK, 3.6) + ell(1, -49, 6, 7, LIP)
    else:
        r = 11 if mood == "oh" else 9
        out += "".join(ell(a, -71, r, r, "#fff") + ell(a + 2.5, -71, 5.4, 5.4, INK) + ell(a + 4.4, -73, 1.8, 1.8, "#fff") for a in (-13, 15))
        out += ell(1, -47, 6, 7, LIP) if mood == "oh" else path("M-13 -54 Q1 -50 15 -54 Q12 -38 1 -38 Q-10 -38 -13 -54Z", LIP)
    return group(x, y, s, f'<g transform="rotate({rot} 0 -62)">{out}</g>')


def plain(x: float, y: float, s: float) -> str:
    """An ordinary bannock with no face, standing on its edge."""
    return group(x, y, s, ell(0, -46, 47, 47, OAT_D) + ell(0, -47, 41, 41, OAT) + "".join(ell(a, b, 3.6, 2.2, OAT_D) for a, b in [(-20, -66), (14, -70), (0, -46), (-24, -36), (24, -38), (2, -22)]))


def half(x: float, y: float, s: float, rot: float = 0) -> str:
    """Half a plain bannock, snapped edge up."""
    out = path("M-46 0 L-30 -7 L-14 2 L4 -6 L20 3 L46 0 A46 46 0 0 1 -46 0Z", OAT_D) + path("M-38 4 L-14 7 L4 0 L20 8 L38 4 A38 36 0 0 1 -38 4Z", OAT, flat=True)
    return group(x, y, s, out + ell(-14, 20, 3.6, 2.2, OAT_D) + ell(12, 24, 3.6, 2.2, OAT_D), rot=rot)


def whoosh(x: float, y: float, s: float = 1, col: str = "#FFFDF2") -> str:
    """Rolling lines trailing behind (to the left of) the bannock."""
    return group(x, y, s, stroke("M0 -90 q-34 -16 -70 0 M-10 -60 h-80 M0 -28 q-30 12 -62 4", col, 7, .9), shadow=False)


# ---------------------------------------------------------------- people
def tartan(x: float, y: float, w: float, h: float, base: str, a: str, b: str) -> str:
    """A piece of checked cloth."""
    out = rect(x, y, w, h, base)
    for i in range(int(w // 34) + 1):
        out += stroke(f"M{min(x + 10 + i * 34, x + w - 5):g} {y + 3} V{y + h - 3}", a, 8, .55)
    for i in range(int(h // 34) + 1):
        out += stroke(f"M{x + 3} {min(y + 12 + i * 34, y + h - 5):g} H{x + w - 3}", b, 5, .7)
    return out


def shawl(col: str, line: str) -> str:
    return path("M-31 -151 Q0 -132 31 -151 L43 -112 Q20 -94 0 -84 Q-20 -94 -43 -112Z", col) + stroke("M-37 -132 Q0 -106 37 -132 M-40 -120 Q0 -94 40 -120 M-18 -143 L-22 -98 M0 -138 V-88 M18 -143 L22 -98", line, 3, .8)


def bonnet(col: str) -> str:
    return path("M-44 -24 Q-46 -48 0 -50 Q46 -48 44 -24 Q0 -36 -44 -24Z", col) + stroke("M-31 -20 Q0 -32 31 -20", PEAT_D, 7) + ell(0, -51, 8, 8, "#C8473B")


TAPE = stroke("M-18 -150 Q-26 -124 -20 -96 M18 -150 Q26 -124 20 -96", "#F3D35B", 6)
CAST = {
    "wife": dict(robe=HEATHER_D, robe_d="#5D447A", hair="#F7F0E0", style="scarf", apron="#EBDDB8", wear=shawl(MOSS, "#F1E3A8")),
    "man": dict(robe=PEAT, robe_d="#5E4230", hair="#D8D3CB", beard="#EFEBE2", legs="#5C6B73", hat=bonnet("#3F6485")),
    "red": dict(robe="#4C7389", robe_d="#365868", hair="#A9512B", legs=PEAT_D, wear=TAPE),
    "dark": dict(robe="#C9853F", robe_d="#A4682B", hair="#3A2A24", legs="#5C6B73", wear=TAPE),
    "fair": dict(robe=MOSS, robe_d=MOSS_D, hair="#E0B458", legs=PEAT, wear=TAPE),
    "weaver": dict(robe="#D9B766", robe_d="#B5934A", hair="#6A4A35", legs=LOCH_D, beard="#6A4A35"),
    "tibby": dict(robe="#4F857C", robe_d="#38655D", hair="#B5562E", style="bun", apron=CREAM),
    "dairy": dict(robe="#BA5F74", robe_d="#96465A", hair="#D3E3EA", style="scarf", apron=CREAM),
    "miller": dict(robe="#EFE6D2", robe_d="#CDBF9F", hair="#FBF7EC", style="cap", legs="#A08F78"),
    "smith": dict(robe="#A5442F", robe_d="#7E3122", hair="#2F2523", beard="#2F2523", legs="#3F3A40", apron="#6B482F"),
}


def folk(who: str, x: float, y: float, s: float, mood: str = "smile", arms: tuple = ((-46, -88), (46, -88)), front: str = "", rot: float = 0) -> str:
    """One of the cast. front: things held or worn, drawn under the hands. rot: lean, in degrees."""
    look = dict(CAST[who])
    wear = look.pop("wear", "")
    return f'<g transform="rotate({rot} {x} {y})">{person(x, y, s, mood=mood, arms=arms, front=wear + front, **look)}</g>'


# ---------------------------------------------------------------- tools
def shears(x: float, y: float, s: float, rot: float = 0) -> str:
    """Big open tailor's shears, points to the right, held at (0, 0)."""
    blades = path("M-6 -4 L74 -26 L70 -14 L4 8Z", "#C9D2D8") + path("M-6 4 L74 26 L70 14 L4 -8Z", "#AEBAC2")
    return group(x, y, s, stroke("M0 0 L-22 -14 M0 0 L-22 14", INK, 7) + f'<ellipse cx="-34" cy="-19" rx="14" ry="10" fill="none" stroke="{INK}" stroke-width="7"/><ellipse cx="-34" cy="19" rx="14" ry="10" fill="none" stroke="{INK}" stroke-width="7"/>' + blades + ell(2, 0, 4, 4, INK), rot=rot)


def distaff(x: float, y: float) -> str:
    """A stick with a bundle of wool on top, held at (x, y)."""
    return stroke(f"M{x} {y + 44} V{y - 80}", WOOD_D, 7) + ell(x, y - 66, 17, 30, "#F6EDDA") + stroke(f"M{x - 14} {y - 72} q14 8 28 0 M{x - 14} {y - 54} q14 8 28 0", "#C9A0B4", 4)


def spindle(x: float, y: float) -> str:
    return stroke(f"M{x} {y - 26} V{y + 34}", WOOD_D, 6) + ell(x, y + 2, 11, 15, "#F6EDDA") + stroke(f"M{x - 13} {y + 22} h26", WOOD_D, 7)


def yarn(x: float, y: float, s: float) -> str:
    return group(x, y, s, ell(0, 0, 30, 30, "#C8473B") + stroke("M-24 -10 Q0 -24 24 -10 M-28 4 Q0 -10 28 4 M-22 18 Q0 4 22 18 M-10 -26 Q8 0 -8 27", "#EE8A74", 3.4))


def sack(x: float, y: float, s: float) -> str:
    return group(x, y, s, path("M-40 0 Q-58 -60 -26 -100 L-34 -122 H34 L26 -100 Q58 -60 40 0Z", "#DCC79B") + stroke("M-26 -100 H26", WOOD_D, 6) + path("M-16 -58 Q0 -78 16 -58 Q14 -36 0 -28 Q-14 -36 -16 -58Z", OAT_D, flat=True))


# ---------------------------------------------------------------- rooms and places
def room(wall: str, line: str, floor: str, boards: bool = False) -> list:
    """An inside: a back wall of stones or boards, a roof beam and a torn-paper earth floor."""
    out = f'<rect width="800" height="600" fill="{wall}"/>'
    if boards:
        out += stroke(" ".join(f"M{a} 40 V480" for a in range(50, 800, 78)), line, 4, .55)
    else:
        for r in range(7):
            out += "".join(f'<rect x="{c * 124 - (62 if r % 2 else 0) + 6}" y="{44 + r * 62}" width="{112 - (c + r) % 3 * 7}" height="52" rx="20" fill="{line}" opacity="{.28 + (c * 2 + r) % 3 * .12:.2f}"/>' for c in range(8))
    return [out, torn("M-20 470 Q200 456 420 468 Q640 478 820 462 V640 H-20Z", floor), rect(-20, -10, 840, 44, WOOD_D, shadow=True)]


def outside(x: float, y: float, w: float, h: float, door: bool = True) -> str:
    """A doorway or window with morning hills in it."""
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#CDE2E4"/>' + path(f"M{x} {y + h * .5:g} Q{x + w * .5:g} {y + h * .3:g} {x + w} {y + h * .52:g} V{y + h} H{x}Z", HEATHER) + path(f"M{x} {y + h * .72:g} Q{x + w * .6:g} {y + h * .56:g} {x + w} {y + h * .7:g} V{y + h} H{x}Z", MOSS)
    frame = f"M{x} {y + h} V{y} H{x + w} V{y + h}" + ("" if door else f"Z M{x + w / 2} {y} V{y + h}")
    return out + stroke(frame, WOOD_D, 14 if door else 10)


def night_window(x: float, y: float) -> str:
    return rect(x, y, 120, 120, "#2F3A6B") + ell(x + 82, y + 38, 15, 15, "#FFF3C4") + "".join(ell(x + a, y + b, 2.6, 2.6, CREAM) for a, b in ((24, 24), (40, 80), (92, 92))) + stroke(f"M{x} {y} h120 v120 h-120Z M{x + 60} {y} v120", WOOD_D, 10)


def fire(x: float, y: float, s: float) -> str:
    out = path("M-64 0 Q-70 -56 -40 -44 Q-34 -104 -4 -70 Q16 -122 34 -58 Q66 -66 64 0Z", FORGE) + path("M-36 0 Q-34 -36 -16 -28 Q0 -72 14 -30 Q36 -38 36 0Z", "#FFD766")
    return group(x, y, s, out + "".join(rect(a, -13, 40, 19, PEAT_D) for a in (-64, -20, 24)), shadow=False)


def hearth(x: float, y: float, s: float) -> str:
    """A wide stone fireplace, ground at (x, y)."""
    out = path("M-150 0 L-138 -270 H138 L150 0Z", "#A79C92") + "".join(ell(a, b, 23, 15, "#8D8279") for a, b in [(-122, -30), (-119, -80), (-117, -130), (122, -30), (119, -80), (117, -130), (-80, -222), (-22, -226), (36, -222), (92, -224)])
    return group(x, y, s, out + rect(-164, -196, 328, 26, WOOD_D) + rect(-92, -168, 184, 168, "#33241F") + fire(0, -6, 1.15))


def cottage(x: float, y: float, s: float) -> str:
    out = rect(-110, -112, 220, 112, "#F2E8D5") + path("M-140 -96 Q-96 -196 -70 -204 H70 Q96 -196 140 -96 L110 -88 L80 -98 L40 -88 L0 -98 L-40 -88 L-80 -98 L-110 -88Z", "#CFA650")
    out += stroke("M-74 -194 L-104 -106 M-36 -196 L-50 -106 M0 -198 V-108 M36 -196 L50 -106 M74 -194 L104 -106", "#A37B2E", 4) + rect(-24, -74, 48, 74, PEAT_D) + rect(48, -72, 36, 32, LOCH) + rect(-84, -72, 36, 32, LOCH)
    return group(x, y, s, out)


def hills(far: str = HEATHER, mid: str = MOSS, near: str = MOSS_D) -> list:
    return [torn("M-20 330 Q120 210 270 300 Q420 190 580 290 Q700 220 820 300 V640 H-20Z", far), torn("M-20 410 Q220 340 440 400 Q640 440 820 370 V640 H-20Z", mid), torn("M-20 530 Q240 490 460 520 Q660 540 820 500 V640 H-20Z", near)]


def heather(pts: list) -> str:
    """Sprigs of heather: leaning stems crowded with tiny bells."""
    out = ""
    for x, y in pts:
        for lean, tall in ((-16, 30), (-6, 40), (6, 42), (16, 31)):
            out += stroke(f"M{x} {y} L{x + lean} {y - tall}", "#4E6236", 3)
            out += "".join(ell(x + lean * k + side, y - tall * k, 3.8, 3.8, c) for k, side, c in ((.5, -3, "#B573BD"), (.64, 3, "#DDA6DD"), (.78, -3, "#C78BCB"), (.9, 3, "#B573BD"), (1.03, 0, "#E8C0E8")))
    return out


def whin(x: float, y: float, s: float) -> str:
    """A big prickly whin (gorse) bush with yellow flowers."""
    blobs = [(-120, -60, 74, 66), (110, -60, 80, 66), (-70, -140, 86, 72), (64, -146, 88, 74), (0, -190, 84, 62)]
    out = stroke("M-180 -80 l-26 -12 M-150 -160 l-24 -20 M-80 -224 l-14 -28 M0 -250 v-28 M80 -226 l16 -26 M150 -164 l26 -18 M186 -80 l26 -10", "#3C5638", 9) + "".join(ell(a, b, c, d, "#46643F") for a, b, c, d in blobs)
    dots = [(-150, -80), (-110, -120), (-124, -36), (-70, -180), (-20, -222), (-34, -160), (30, -186), (84, -190), (116, -130), (150, -70), (120, -30), (60, -226)]
    return group(x, y, s, out + "".join(ell(a, b, 10, 8, "#F3C93B") + ell(a + 5, b + 4, 5, 4, "#FFE58A") for a, b in dots))


def cow_head(x: float, y: float, s: float) -> str:
    """A shaggy red Highland cow looking at us."""
    out = stroke("M-36 -30 Q-90 -30 -98 -72 M36 -30 Q90 -30 98 -72", "#F0E2C4", 15) + ell(-62, -4, 25, 14, "#A9562A") + ell(62, -4, 25, 14, "#A9562A") + ell(0, 10, 46, 58, "#C76E35")
    out += ell(0, 48, 36, 24, "#EDBFA2") + ell(-13, 46, 5, 6, "#8A4F3E") + ell(13, 46, 5, 6, "#8A4F3E") + stroke("M-10 60 q10 7 20 0", LIP, 3) + ell(-23, 8, 6, 7, INK) + ell(23, 8, 6, 7, INK)
    return group(x, y, s, out + path("M-44 -30 Q0 -70 44 -30 L34 6 L22 -8 L12 10 L0 -8 L-12 10 L-22 -8 L-34 6Z", "#DE8A4B"))


def word(x: float, y: float, text: str, size: int = 60, col: str = "#7A2F1C", rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF6E2" stroke-width="8" paint-order="stroke">{text}</text>')


def crumbs(pts: list) -> str:
    return "".join(ell(a, b, 6, 4.5, OAT) + ell(a + 1, b + 1, 2.4, 1.6, OAT_D) for a, b in pts)


def plate(x: float, y: float, col: str) -> str:
    """A plate with a wedge of bannock on it."""
    return group(x, y, 1, ell(0, 0, 58, 15, col) + ell(0, -2, 42, 9, CREAM) + path("M-30 -6 L26 -28 Q38 -16 32 -4 Q0 4 -30 -6Z", OAT_D) + path("M-30 -9 L26 -31 Q36 -21 31 -12 Q0 -2 -30 -9Z", OAT, flat=True))


# ---------------------------------------------------------------- pages
REACH = ((-46, -108), (60, -158))
svg(1, "The Wee Bannock",
    "A round golden oat bannock with a cheerful face, tiny arms and tiny legs runs across a hillside of purple heather. Behind it come an old wife in a purple dress, a miller in white and a blacksmith with a black beard, all reaching out.", MORNING,
    [sun(700, 90, 40), cloud(420, 80, .9), cloud(120, 64, .7)] + hills() + [cottage(448, 356, .5),
     folk("smith", 72, 506, 1.02, "oh", REACH, rot=6), folk("miller", 206, 530, 1.02, "oh", REACH, rot=6), folk("wife", 346, 560, 1.12, "talk", REACH, rot=6),
     whoosh(520, 566, 1.0), bannock(632, 580, 2.05, rot=8), heather([(40, 584), (170, 588), (440, 590), (760, 560), (730, 588)])])

svg(2, "Two bannocks by the fire",
    "In a stone cottage an old wife in a purple dress and a plaid shawl holds a wooden baking paddle. Two round bannocks stand warming in front of the fire, and one of them has a sleeping face. A stream runs past the window.", MORNING,
    room("#D8CBB6", "#B9A88F", "#A98560") + [outside(24, 120, 180, 170, False), path("M28 262 Q84 232 114 246 Q164 252 200 228 V248 Q154 272 114 264 Q74 256 48 286 H28Z", LOCH), stroke("M114 120 V290", WOOD_D, 10), hearth(580, 500, 1.35),
     folk("wife", 270, 574, 1.55, "happy", ((-50, -84), (62, -112)), front=stroke("M62 -70 V-150", WOOD_D, 9) + path("M44 -148 H80 L84 -196 Q62 -210 40 -196Z", WOOD)),
     rect(450, 548, 270, 20, "#5F5A5C", shadow=True), plain(520, 552, 1.15),
     group(646, 552, 1.15, ell(0, -46, 47, 47, OAT_D) + ell(0, -47, 41, 41, OAT) + stroke("M-22 -54 q7 6 14 0 M8 -54 q7 6 14 0 M-7 -34 q7 5 14 0", INK, 3.6) + ell(-26, -40, 7, 5, CHEEK, .5) + ell(26, -40, 7, 5, CHEEK, .5) + "".join(ell(a, b, 3.6, 2.2, OAT_D) for a, b in ((-14, -76), (16, -72), (0, -18))))])

svg(3, "Snap! Up it jumps",
    "The old man in his blue bonnet holds a bannock snapped in two. The other bannock, eyes wide open, has jumped up and is off towards the open door. The old wife throws up her hands.", MORNING,
    room("#D8CBB6", "#B9A88F", "#A98560") + [outside(610, 150, 160, 322), hearth(350, 486, 1.0),
     folk("wife", 372, 548, 1.18, "oh", ((-66, -168), (66, -168))),
     folk("man", 160, 580, 1.55, "happy", ((-40, -106), (40, -106))), half(98, 416, .95, 90), half(222, 416, .95, -90), word(190, 100, "SNAP!", 62, rot=-6), crumbs([(140, 470), (176, 484), (156, 520), (196, 540)]),
     bannock(610, 540, 1.7, "oh", 10), stroke("M560 566 q50 14 100 0", "#6B482F", 6, .4), burst(610, 436, 100, CREAM, 6)])

svg(4, "Over the hill",
    "The wee bannock runs up a green hill, looking pleased. The old wife runs after it past her thatched cottage and the stream, with her wool on a stick in one hand and her spindle in the other.", MORNING,
    [sun(110, 84, 38), cloud(330, 70, .9), torn("M-20 330 Q160 220 330 300 Q560 200 820 210 V640 H-20Z", HEATHER), torn("M-20 440 Q260 430 470 360 Q640 290 820 280 V640 H-20Z", MOSS),
     cottage(136, 446, .95), torn("M-20 520 Q200 480 420 520 Q600 550 820 510 V640 H-20Z", MOSS_D), path("M-10 556 Q160 520 330 554 Q560 596 810 548 V588 Q560 630 330 590 Q160 556 -10 596Z", LOCH), stroke("M60 560 q30 -8 60 0 M260 568 q30 -2 56 10 M500 594 q40 0 70 -6 M680 578 q30 -4 60 -10", CREAM, 4, .8),
     folk("wife", 390, 512, 1.15, "talk", ((-56, -120), (62, -128)), front=distaff(-56, -120) + spindle(62, -128), rot=8), whoosh(566, 368, 1), bannock(650, 372, 1.6, rot=-10), heather([(520, 470), (760, 410), (600, 480), (710, 484), (270, 510)])])

svg(5, "Three tailors",
    "Three tailors with measuring tapes round their necks sit cross-legged on a wooden bench. One has big shears, and the red checked cloth beneath is cut in two. The bannock runs past in front of them.", MORNING,
    room("#C9B79A", "#8F7654", "#8E6B4B", True) + [outside(60, 90, 150, 130, False), rect(300, 150, 440, 14, WOOD_D, shadow=True), *[rect(320 + i * 82, 110, 72, 38, c, 14) for i, c in enumerate((HEATHER_D, LOCH_D, "#C8473B", MOSS, "#E0B458"))],
     *[folk(w, x, 486, 1.25, m, a, front=stroke("M-36 -84 L34 -66 M36 -84 L-34 -66", CAST[w]["legs"], 21) + f) for w, x, m, a, f in (("dark", 130, "talk", ((-54, -104), (50, -104)), ""), ("fair", 300, "oh", ((-60, -150), (60, -150)), ""), ("red", 474, "oh", ((-46, -112), (62, -92)), ""))],
     rect(44, 424, 520, 118, WOOD_D), stroke("M174 440 V532 M304 440 V532 M434 440 V532", PEAT_D, 4), rect(26, 408, 556, 24, WOOD, shadow=True), tartan(334, 404, 96, 116, "#C8473B", "#F3D35B", "#38655D"), tartan(454, 404, 92, 116, "#C8473B", "#F3D35B", "#38655D"),
     shears(550, 368, 1.3, 155), ell(552, 370, 13, 13, "#F0C19C"), bannock(662, 588, 1.75, rot=8)])

svg(6, "All tied up",
    "The weaver stands by his tall loom, wound round and round in red yarn. His wife Tibby, in a green dress, has thrown the ball, which rolls after the bannock as it runs away to the right.", MORNING,
    room("#E8DFC9", "#CDBF9F", "#9A7350") + [stroke("M80 130 H250", WOOD_D, 8), *[stroke(f"M{a} 134 q-16 40 0 74 q16 -34 0 -74", c, 12) for a, c in ((104, HEATHER_D), (146, "#E0B458"), (188, LOCH_D), (228, MOSS))],
     group(0, 0, 1, stroke(" ".join(f"M{a} 120 V340" for a in range(458, 690, 11)), "#FBF3DE", 4) + tartan(450, 320, 244, 120, LOCH_D, HEATHER, "#F3D35B") + stroke("M432 96 V500 M712 96 V500", WOOD_D, 24) + stroke("M416 104 H728 M424 300 H720 M424 450 H720", WOOD, 22)),
     folk("tibby", 130, 572, 1.4, "oh", ((-50, -90), (68, -146))), folk("weaver", 366, 570, 1.4, "oh", ((-46, -92), (46, -92))),
     stroke("M226 368 Q268 330 312 392 Q366 420 420 388 M312 412 Q366 440 422 410 M310 434 Q366 462 424 432 M308 456 Q366 482 426 454 Q470 440 470 520 Q474 566 530 562", "#C8473B", 8),
     yarn(530, 552, 1.0), bannock(668, 584, 1.75, rot=10)])

svg(7, "Whoops, the churn",
    "A farm wife in a pink dress and white apron grabs at a tipping butter churn, and cream splashes on the floor. A shaggy red cow looks in over the half-door as the bannock runs off.", MORNING,
    room("#A9BCC2", "#849CA5", "#8B8178") + [rect(50, 200, 300, 14, WOOD_D, shadow=True), *[group(a, 198, 1, path("M-30 -28 H30 Q26 0 0 0 Q-26 0 -30 -28Z", c) + ell(0, -28, 30, 7, CREAM)) for a, c in ((100, LOCH_D), (184, "#C9853F"))], group(290, 198, 1, ell(0, -20, 40, 20, "#F3CF62") + path("M0 -20 L40 -28 L36 -6Z", "#FFF0B8", flat=True)),
     outside(540, 110, 190, 366), cow_head(634, 258, 1.0), rect(536, 330, 198, 146, WOOD, shadow=True), stroke("M546 340 L724 466 M585 334 V470 M685 334 V470", WOOD_D, 7),
     folk("dairy", 196, 572, 1.5, "oh", ((44, -84), (88, -122))),
     path("M400 566 Q420 520 480 530 Q560 516 590 550 Q600 590 500 590 Q400 596 400 566Z", CREAM),
     group(356, 574, 1.3, stroke("M0 -150 V-216 M-14 -216 H14", WOOD_D, 9) + path("M-40 0 L-28 -150 H28 L40 0Z", WOOD) + stroke("M-18 -144 L-24 -6 M0 -144 V-6 M18 -144 L24 -6", WOOD_D, 3) + stroke("M-30 -128 H30 M-36 -36 H36", "#5F5A5C", 9) + ell(0, -150, 30, 9, CREAM), rot=17),
     path("M424 388 Q470 356 484 410 Q500 440 478 462 Q466 430 440 420Z", CREAM), *[ell(a, b, 8, 11, CREAM) for a, b in ((498, 390), (512, 456), (470, 344), (498, 500))], bannock(668, 588, 1.75, rot=8)])

svg(8, "Achoo!",
    "In the mill, among fat sacks and a big millstone, the miller in white sneezes in a cloud of flour with an empty sack in his hands. The bannock runs out from under the sack.", MORNING,
    room("#B98F63", "#8D643F", "#D3BC92", True) + [group(140, 250, 1, stroke(" ".join(f"M0 0 L{a} {b}" for a, b in ((104, 0), (74, 74), (0, 104), (-74, 74), (-104, 0), (-74, -74), (0, -104), (74, -74))), WOOD_D, 24) + ell(0, 0, 84, 84, WOOD) + ell(0, 0, 54, 54, WOOD_D) + ell(0, 0, 17, 17, "#5F5A5C")),
     group(130, 520, 1, ell(0, 0, 122, 34, "#8D8C90") + rect(-122, -34, 244, 34, "#8D8C90") + ell(0, -34, 122, 34, "#B8B6B8") + ell(0, -34, 24, 8, PEAT_D)), sack(600, 480, 1.35), sack(724, 486, 1.5),
     folk("miller", 330, 574, 1.55, "oh", ((50, -112), (108, -122))), group(456, 400, 1.15, path("M-46 -8 Q0 -24 46 -8 L60 104 Q0 122 -58 104Z", "#DCC79B") + stroke("M-56 98 Q0 114 58 98", WOOD_D, 5)), ell(408, 400, 14, 14, "#F0C19C"), ell(497, 386, 14, 14, "#F0C19C"),
     *[ell(a, b, c, c * .8, "#FFFDF6", .8) for a, b, c in ((420, 262, 34), (466, 236, 40), (520, 272, 36), (478, 292, 38), (540, 226, 22), (440, 560, 34), (500, 570, 40), (546, 556, 24), (400, 576, 24))],
     word(540, 130, "ACHOO!", 72, rot=-5), bannock(668, 588, 1.75, rot=10)])

svg(9, "Clang!",
    "In a dark smithy lit by a glowing orange forge, the blacksmith with a black beard and leather apron brings his hammer down on the anvil. Sparks fly, and the bannock bounces clear.", MORNING,
    room("#4E4650", "#6A5F68", "#5A463C") + [ell(170, 300, 250, 230, FORGE, .16), ell(170, 310, 180, 170, FORGE, .2), path("M20 480 L34 280 L90 200 V30 H250 V200 L306 280 L320 480Z", "#7A6E72"), rect(64, 286, 212, 130, "#2B2023", 20), fire(170, 410, 1.5),
     outside(640, 150, 130, 316), stroke("M420 120 H590", WOOD_D, 9), stroke("M446 124 V160 q-22 24 0 44 q22 -20 0 -44 M560 124 V150", "#B9C0C6", 7), stroke("M536 200 Q532 154 560 154 Q588 154 584 200", "#B9C0C6", 10),
     group(500, 578, 1.35, path("M-40 0 H40 L26 -28 V-52 H50 Q60 -66 82 -76 H-58 V-60 Q-30 -56 -26 -48 V-28Z", "#8A939C")), rect(436, 463, 112, 13, "#FF9A3D"),
     burst(480, 452, 50, "#FFD766", 7), folk("smith", 270, 578, 1.6, "oh", ((-50, -92), (78, -96)), front=stroke("M54 -96 L128 -98", WOOD, 10) + rect(116, -124, 30, 52, "#9AA3AB")),
     *[ell(a, b, 5, 5, "#FFD766") for a, b in ((420, 380), (556, 384), (540, 340), (440, 340), (580, 440))], word(500, 300, "CLANG!", 62), bannock(676, 536, 1.6, "oh", 14)])

svg(10, "Six puffing people",
    "At sunset the wee bannock runs over the top of a high hill. Six tired people stand in a row below: the old wife, a tailor, the weaver, the butter-maker, the miller and the blacksmith.", SUNSET,
    [ell(330, 226, 74, 74, "#FFE9A8", .5), ell(330, 226, 56, 56, "#FFD05A"), cloud(120, 90, .9, "#F9D3C2"), torn("M-20 330 Q160 250 340 310 Q560 330 820 280 V640 H-20Z", "#B07AA8"), torn("M-20 480 Q240 440 420 330 Q560 200 690 210 Q770 216 820 250 V640 H-20Z", HEATHER_D), torn("M-20 520 Q240 500 480 528 Q660 540 820 500 V640 H-20Z", MOSS_D),
     bannock(680, 214, 1.15, rot=8), whoosh(622, 222, .7), heather([(530, 322), (610, 290), (700, 300), (770, 340)]),
     *[folk(w, 74 + i * 130, 578 - (i % 2) * 10, .98, m, a, rot=r) for i, (w, m, a, r) in enumerate((("wife", "oh", ((-24, -100), (24, -100)), 3), ("red", "oh", ((-42, -76), (42, -76)), -4), ("weaver", "oh", ((-22, -104), (44, -80)), 3), ("dairy", "oh", ((-24, -100), (24, -100)), -3), ("miller", "oh", ((-42, -80), (22, -104)), 4), ("smith", "oh", ((-42, -80), (42, -80)), -3)))]])

svg(11, "A hole under the bush",
    "Night is falling and the moon is up. The tired bannock yawns beside a prickly bush with yellow flowers. In the dark hole under the bush, two bright eyes are shining.", DUSK,
    [ell(140, 120, 44, 44, "#FFF3C4"), *[ell(a, b, 3, 3, CREAM) for a, b in ((260, 70), (330, 150), (60, 220), (420, 60), (720, 60), (640, 110))], torn("M-20 390 Q160 290 340 370 Q560 310 820 360 V640 H-20Z", "#5F5388"), torn("M-20 480 Q240 440 460 480 Q660 460 820 450 V640 H-20Z", "#445A50"),
     whin(545, 540, 1.35), path("M420 552 Q416 372 548 368 Q680 372 676 552Z", "#8A6A4E", True), path("M444 552 Q442 398 548 394 Q654 398 652 552Z", "#1E1820"), *[ell(a, 470, 17, 15, "#FFE27A") + ell(a - 4, 470, 5, 11, INK) for a in (516, 582)],
     bannock(230, 566, 1.7, "tired", -6), tufts([(60, 580), (360, 584), (720, 570), (400, 566)], "#7C9A6C", 4)])

svg(12, "Snap!",
    "A big orange fox sits smiling in his earthy den with his eyes shut. Two halves of a plain bannock and some crumbs lie at his feet.", DUSK,
    [f'<rect width="800" height="600" fill="{PEAT_D}"/>', torn("M-20 640 V-20 H150 Q60 200 110 440 Q400 480 690 440 Q740 200 650 -20 H820 V640Z", PEAT), path("M150 440 Q90 170 210 60 Q400 -30 590 60 Q710 170 650 440Z", "#3A2A24"), torn("M-20 500 Q200 460 400 476 Q620 460 820 500 V640 H-20Z", "#9A7350"),
     stroke("M90 0 Q110 60 80 120 M130 0 Q160 40 150 90 M700 0 Q680 70 716 130 M650 0 Q640 40 660 70", "#B58C66", 8), *[ell(a, b, 14, 10, "#A79C92") for a, b in ((40, 260), (760, 300), (60, 420), (744, 180))],
     beast("fox", 400, 548, 2.0, "happy"), crumbs([(362, 326), (440, 330), (384, 352), (330, 560), (470, 566), (400, 580), (300, 584), (520, 584), (350, 400), (440, 420)]), half(236, 536, 1.05, -12), half(580, 540, 1.05, 14), word(400, 84, "SNAP!", 78)])

svg(13, "One more bannock",
    "At night by the fire, the old man and the old wife smile at the table. On the table are three plates, each with a piece of bannock, and the smallest plate in the middle is blue.", DUSK,
    room("#A08A86", "#856F70", "#7A583F") + [ell(400, 380, 330, 260, "#FFC46B", .22), night_window(56, 110), hearth(400, 478, 1.12), rect(600, 180, 150, 12, WOOD_D, shadow=True), *[group(a, 178, 1, path("M-22 -34 H22 L18 0 H-18Z", c)) for a, c in ((636, LOCH_D), (704, "#C9853F"))],
     folk("man", 190, 588, 1.5, "happy", ((-42, -86), (50, -86))), folk("wife", 610, 588, 1.5, "happy", ((-50, -86), (42, -86))),
     rect(50, 490, 700, 30, WOOD, 8, True), rect(90, 520, 28, 90, WOOD_D), rect(682, 520, 28, 90, WOOD_D), plate(190, 488, "#C9853F"), group(400, 488, .8, plate(0, 0, LOCH_D), shadow=False), plate(610, 488, "#C9853F")])
