#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "Who Bumped Goso?".

Usage: python3 goso_gen.py <output-dir>

The cast is fixed: Goso the teacher = cream robe, green waistcoat, white cap, grey beard. Pupils:
Juma = white robe and turquoise cap, Asha = coral patterned cloth over her hair, little Tatu = yellow
dress and two hair puffs. Paa the gazelle is small and tan; the ox is cream, the cat ginger, the rat grey.
"""
import sys
from functools import partial

from paper import CHEEK, INK, cloud, craft, ell, group, path, rect, stroke, sun, torn, tufts, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "goso")
CORAL, CORAL_D, TURQ, TURQ_D = "#EC7560", "#C4523F", "#35ADAD", "#1D7F88"
YELLOW, YELLOW_D, CLOVE, CLOVE_D = "#F6C244", "#D0962A", "#3F8259", "#2C6046"
CREAM, CREAM_D, WHITE, WHITE_D = "#F5E6C4", "#D8C296", "#FFFDF5", "#D9DDDC"
SAND, SAND_D, MUD, MUD_D = "#F4DDAE", "#E3BF84", "#C08A5C", "#93633D"
BARK, BARK_D, GOURD, GOURD_D = "#A98974", "#7E6252", "#A9B04A", "#7C8433"
TAN, TAN_D, HAIR = "#CF9154", "#9A6233", "#2E2220"
ROPE, ROPE_D = "#DDB673", "#A67C3C"
MORNING = [(0, "#79CBE0"), (1, "#FDF1D2")]
NOON = [(0, "#4FB9DB"), (1, "#D8F2EA")]
GOLD = [(0, "#F9B95C"), (1, "#FDE8B8")]
SUNSET = [(0, "#E8705F"), (.6, "#F9B26B"), (1, "#FCE0A6")]
NIGHT = [(0, "#17234F"), (1, "#4C5F98")]
DOWN, UP, OUT = ((-42, -50), (42, -50)), ((-52, -156), (52, -156)), ((-62, -92), (62, -92))
POINT_R, POINT_L = ((-40, -52), (78, -112)), ((-78, -112), (40, -52))
CHIN = ((-40, -52), (16, -106))
WHO = {  # robe, robe dark, skin, headgear, headgear colour
    "goso": (CREAM, CREAM_D, "#8A5A3C", "kofia", WHITE),
    "juma": (WHITE, WHITE_D, "#96613F", "kofia", TURQ),
    "juma-bareheaded": (WHITE, WHITE_D, "#96613F", "none", TURQ),
    "asha": (CORAL, CORAL_D, "#7E5035", "kanga", CORAL),
    "tatu": (YELLOW, YELLOW_D, "#A56E48", "puffs", TURQ),
}


# ---------------------------------------------------------------- faces and people
def face(mood: str = "smile", look: float = 0, down: float = 0, cheeks: bool = True) -> str:
    """A face about 60 wide, for people and for talking things. look: left (-1) to right (+1)."""
    out = ell(-23, 11, 7, 5, CHEEK, .5) + ell(23, 11, 7, 5, CHEEK, .5) if cheeks else ""
    if mood in ("happy", "asleep"):
        q = -8 if mood == "happy" else 7
        out += stroke(f"M-20 -3 q7 {q} 14 0 M6 -3 q7 {q} 14 0", INK, 3.4)
    else:
        r = 9.5 if mood in ("oh", "scared") else 8
        out += "".join(ell(a, -4, r, r, "#fff") + ell(a + look * 3.4, -4 + down * 3.4, 4.8, 4.8, INK) + ell(a + look * 3.4 + 1.6, -6 + down * 3.4, 1.6, 1.6, "#fff") for a in (-13, 13))
    brow = {"cross": "M-23 -19 L-6 -13 M23 -19 L6 -13", "sad": "M-22 -13 L-8 -19 M22 -13 L8 -19", "scared": "M-22 -15 L-8 -21 M22 -15 L8 -21"}
    out += stroke(brow.get(mood, "M-20 -17 q7 -5 13 0 M7 -17 q7 -5 13 0"), INK, 2.8)
    if mood in ("happy", "talk"):
        return out + path("M-11 11 Q0 14 11 11 Q9 25 0 25 Q-9 25 -11 11Z", "#7A2630", flat=True) + ell(0, 21, 5, 2.6, "#E87A86")
    if mood in ("oh", "scared"):
        return out + ell(0, 18, 5.5, 7, "#7A2630")
    if mood in ("sad", "cross"):
        return out + stroke("M-8 19 q8 -7 16 0", "#5E1F22", 3.2)
    return out + stroke("M-9 13 q9 9 18 0", "#5E1F22", 3.2)


def kofia(col: str, trim: str) -> str:
    """The round embroidered cap, placed to sit on a head centred on (0, 0)."""
    return path("M-31 -12 L-27 -43 Q0 -51 27 -43 L31 -12 Q0 -23 -31 -12Z", col) + stroke("M-28 -22 l7 -9 l7 7 l7 -9 l7 8 l7 -8 l7 9 l7 -7 l7 9", trim, 3)


def head(who: str, mood: str, look: float, down: float, bump: bool) -> str:
    """A person's head centred on (0, 0). bump: a big round bump, with the cap knocked sideways."""
    _, _, skin, gear, col = WHO[who]
    out = ell(-34, 3, 6, 8, skin) + ell(34, 3, 6, 8, skin)
    if gear == "puffs":
        out += "".join(ell(a * 33, -27, 17, 17, HAIR) + ell(a * 25, -21, 6, 6, col) for a in (-1, 1))
    if bump:
        out += ell(15, -37, 19, 21, "#B4655A") + ell(20, -45, 6, 5, "#fff", .45)
    out += ell(0, 0, 35, 34, skin)
    if who == "goso":
        out += path("M-34 6 Q-32 46 0 50 Q32 46 34 6 Q22 10 14 8 Q0 2 -14 8 Q-22 10 -34 6Z", "#C9C6C2")
        out += f'<g transform="translate({look * 5:g} 0)">{ell(0, 17, 13, 9, skin)}</g>'
    if gear == "kofia":
        out += f'<g transform="translate(-14 -6) rotate(-24)">{kofia(col, YELLOW_D)}</g>' if bump else kofia(col, YELLOW_D if who == "goso" else WHITE)
    elif gear == "kanga":
        out += path("M-35 26 Q-48 -44 0 -46 Q48 -44 35 26 Q38 -22 0 -25 Q-38 -22 -35 26Z", col) + "".join(ell(a, b, 3.4, 3.4, YELLOW) for a, b in ((-34, -14), (-24, -31), (0, -37), (24, -31), (34, -14)))
    else:
        out += path("M-34 -4 Q-36 -37 0 -38 Q36 -37 34 -4 Q26 -22 0 -23 Q-26 -22 -34 -4Z", HAIR)
    return out + f'<g transform="translate({look * 7:g} {down * 4:g})">{face(mood, look, down)}</g>'


def figure(who: str, x: float, y: float, s: float = 1, mood: str = "smile", look: float = 0, arms: tuple = DOWN, pose: str = "stand",
           front: str = "", over: str = "", down: float = 0, bump: bool = False, rot: float = 0) -> str:
    """A person about 200 units tall. pose: stand or sit (cross-legged). arms: two hand positions,
    in the standing frame. front: something held, under the hands; over: something on the head."""
    robe, dark, skin, _, _ = WHO[who]
    drop = 46 if pose == "sit" else 0
    if pose == "sit":
        low = ell(-34, -15, 32, 16, dark) + ell(34, -15, 32, 16, dark) + ell(0, -14, 44, 14, robe) + ell(-16, -5, 13, 6, skin) + ell(16, -5, 13, 6, skin)
    else:
        low = stroke("M-14 -26 V-8 M14 -26 V-8", skin, 13) + ell(-17, -4, 14, 7, "#6B4630") + ell(17, -4, 14, 7, "#6B4630")
    hem = -56 if pose == "sit" else -16
    out = path(f"M-25 -120 Q-34 -70 -46 {hem} Q0 {hem + 10} 46 {hem} Q34 -70 25 -120 Q0 -128 -25 -120Z", robe)
    if who == "goso":
        out += path("M-25 -120 L-9 -122 L-7 -58 L-37 -60Z", CLOVE) + path("M25 -120 L9 -122 L7 -58 L37 -60Z", CLOVE)
    elif who.startswith("juma"):
        out += stroke("M0 -118 V-84 M-8 -118 q8 9 16 0", YELLOW_D, 3)
    else:
        dots = ((-16, -92), (6, -100), (18, -80), (-6, -76), (-24, -62), (12, -58), (30, -58), (-8, -48))
        out += "".join(ell(a, b, 4.4, 4.4, YELLOW if who == "asha" else CORAL) for a, b in dots)
        out += stroke(f"M-41 {hem - 9} Q0 {hem + 1} 41 {hem - 9}", TURQ, 7)
    limbs, hands = "", ""
    for sgn, (hx, hy) in zip((-1, 1), arms):
        d = f"M{sgn * 23} -108 Q{(sgn * 23 + hx) / 2 + sgn * 9:g} {(-108 + hy) / 2 + 9:g} {hx} {hy}"
        limbs += stroke(d, dark, 19) + stroke(d, robe, 15)
        hands += ell(hx, hy, 9.5, 9.5, skin)
    top = f'<g transform="translate(0 {drop})">{out}</g>' + low
    top += f'<g transform="translate(0 {drop})">{path("M-9 -128 H9 V-112 H-9Z", skin, flat=True)}<g transform="translate(0 -156)">{head(who, mood, look, down, bump)}{over}</g>{limbs}{front}{hands}</g>'
    return group(x, y, s, top, rot=rot)


def bust(who: str, x: float, y: float, s: float, mood: str, look: float, down: float = 0) -> str:
    """Head and shoulders, for peeping over a wall, a table or an edge. (x, y) is the middle of the head."""
    return group(x, y, s, path("M-44 84 Q-40 36 0 34 Q40 36 44 84Z", WHO[who][0]) + head(who, mood, look, down, False))


# ---------------------------------------------------------------- animals
def gazelle(x: float, y: float, s: float = 1, mood: str = "smile", flip: bool = False, pose: str = "stand", nod: float = 0, held: str = "") -> str:
    """Paa, a small gazelle in profile, facing right. pose: stand or lie. nod tips the head down."""
    out = path("M-62 -86 Q-84 -100 -86 -72 Q-74 -66 -60 -72Z", WHITE)
    if pose == "stand":
        out += stroke("M-40 -56 L-46 -8 M34 -56 L30 -8", TAN_D, 11) + stroke("M-50 -60 L-60 -8 M46 -58 L50 -8", TAN, 12) + stroke("M-60 -8 v4 M-46 -8 v4 M30 -8 v4 M50 -8 v4", INK, 13)
    lift = 0 if pose == "stand" else 46
    body = path("M-66 -78 Q-60 -106 -10 -100 Q20 -100 44 -112 Q66 -90 54 -62 Q40 -46 -20 -48 Q-64 -46 -66 -78Z", TAN) + path("M-52 -58 Q0 -66 52 -66 Q42 -46 -20 -47 Q-44 -46 -52 -58Z", WHITE) + stroke("M-50 -65 Q0 -72 46 -72", TAN_D, 6)
    if pose == "lie":
        body += stroke("M36 -52 Q64 -40 84 -50 M-44 -50 Q-20 -40 0 -50", TAN, 12)
    body += path("M22 -98 Q44 -124 44 -154 L74 -142 Q72 -104 56 -76Z", TAN)
    h = stroke("M-6 -20 Q-6 -46 -18 -58 M6 -20 Q10 -46 2 -62", "#54433D", 7)
    h += path("M-14 -12 Q-54 -44 -52 -14 Q-40 0 -14 2Z", TAN_D) + path("M-18 -9 Q-44 -30 -44 -14 Q-36 -4 -18 -2Z", "#F2C3A8", flat=True)
    h += path("M-24 -4 Q-20 -28 6 -26 Q30 -20 54 0 Q60 14 46 18 Q14 26 -8 20 Q-26 14 -24 -4Z", TAN) + path("M12 12 Q34 12 56 8 Q56 18 44 19 Q20 24 4 21Z", WHITE, flat=True) + ell(53, 3, 7, 5.5, INK)
    if mood in ("happy", "asleep"):
        h += stroke(f"M4 -6 q8 {-9 if mood == 'happy' else 8} 16 0", INK, 4)
    else:
        h += ell(12, -7, 10, 10, "#fff") + ell(14, -6, 6.6, 6.6, INK) + ell(16, -9, 2.2, 2.2, "#fff")
        h += stroke("M2 -23 L22 -21" if mood != "sad" else "M0 -18 L20 -25", TAN_D, 3.5)
    h += ell(26, 8, 7, 5, CHEEK, .45) + stroke("M36 13 q8 3 14 -1" if mood != "sad" else "M34 16 q7 -6 14 -2", INK, 3)
    return group(x, y, s, f'<g transform="translate(0 {lift})">{body}<g transform="translate(60 -152) rotate({nod:g})">{h}{held}</g></g>' if pose == "lie" else out + body + f'<g transform="translate(60 -152) rotate({nod:g})">{h}{held}</g>', flip)


def ox(x: float, y: float, s: float = 1, mood: str = "smile", flip: bool = False, drink: bool = False) -> str:
    """The ox in profile, facing right, with the hump of an East African ox. drink: head down."""
    coat, dark = "#EAD3AE", "#B98F63"
    out = stroke("M-118 -140 Q-150 -110 -138 -56", dark, 9) + ell(-138, -48, 9, 15, "#6B4A35")
    out += stroke("M-78 -70 V-12 M66 -70 V-12", dark, 25) + stroke("M-100 -76 V-12 M88 -76 V-12", coat, 27) + stroke("M-100 -8 v2 M-78 -8 v2 M66 -8 v2 M88 -8 v2", "#5A4232", 26)
    out += path("M-122 -120 Q-124 -168 -70 -166 L30 -168 Q48 -212 82 -196 Q100 -180 104 -160 Q126 -110 100 -74 Q0 -48 -100 -70 Q-122 -82 -122 -120Z", coat) + ell(-60, -122, 28, 20, dark, .4) + ell(16, -108, 22, 15, dark, .4)
    hx, hy, r = (164, -66, 34) if drink else (146, -178, 6)
    out += path(f"M76 -168 Q112 -190 {hx - 16} {hy - 22} L{hx + 2} {hy + 26} Q{hx - 26} -70 92 -78Z", coat)
    h = stroke("M-8 -26 Q-34 -48 -22 -78 M14 -28 Q34 -48 26 -78", "#F7EEDC", 12) + path("M-20 -14 Q-60 -26 -56 -2 Q-42 10 -18 4Z", dark)
    h += path("M-26 -10 Q-22 -36 8 -34 Q36 -28 62 2 Q70 26 48 32 Q8 36 -14 22 Q-28 10 -26 -10Z", coat) + path("M38 -8 Q74 4 68 24 Q60 38 38 32 Q26 12 38 -8Z", "#E3A38E") + ell(58, 8, 4, 5, "#7A4A40")
    h += (stroke("M4 -10 q8 -9 16 0", INK, 4) if mood == "happy" else ell(12, -11, 9.5, 9.5, "#fff") + ell(15, -9, 5.6, 5.6, INK)) + stroke("M42 24 q12 4 20 -3", INK, 3)
    return group(x, y, s, out + f'<g transform="translate({hx} {hy}) rotate({r})">{h}</g>', flip)


def cat(x: float, y: float, s: float = 1, mood: str = "smile", look: float = 0) -> str:
    """The ginger cat, sitting up and facing us."""
    g, d = "#EE9A45", "#C46E22"
    out = stroke("M36 -14 Q88 -10 80 -56 Q74 -78 90 -86", g, 15) + path("M-28 -92 Q-54 -30 -44 -6 Q0 6 44 -6 Q54 -30 28 -92Z", g) + ell(0, -46, 20, 30, "#FFF1DA") + stroke("M-14 -44 V-8 M14 -44 V-8", g, 17) + ell(-15, -5, 14, 7, "#FFF1DA") + ell(15, -5, 14, 7, "#FFF1DA")
    h = "".join(path(f"M{a * 38} -8 L{a * 37} -56 L{a * 7} -32Z", g) + path(f"M{a * 32} -20 L{a * 32} -43 L{a * 17} -31Z", "#F6BFA6", flat=True) for a in (-1, 1))
    h += ell(0, 0, 41, 35, g) + stroke("M0 -34 V-22 M-11 -32 L-8 -22 M11 -32 L8 -22", d, 5) + ell(0, 14, 20, 13, "#FFF1DA") + face(mood, look, cheeks=False)
    h += path("M-5 5 H5 L0 11Z", "#C4523F", flat=True) + stroke("M-26 9 L-54 3 M-26 14 L-54 17 M26 9 L54 3 M26 14 L54 17", "#fff", 2.6)
    return group(x, y, s, out + f'<g transform="translate(0 -112)">{h}</g>')


def rat(x: float, y: float, s: float = 1, mood: str = "smile", look: float = 0, crumb: bool = False) -> str:
    """The little grey rat, sitting up, two front teeth showing. crumb: holding a bit of mud wall."""
    g, d = "#9A9DAE", "#74778A"
    out = stroke("M28 -10 Q76 -2 70 -36 Q66 -54 86 -58", "#E3A7A0", 7) + path("M-22 -72 Q-46 -30 -34 -6 Q0 6 34 -6 Q46 -30 22 -72Z", g) + ell(0, -30, 20, 24, "#E9E7EC") + ell(-18, -3, 14, 6, "#E3A7A0") + ell(18, -3, 14, 6, "#E3A7A0")
    h = "".join(ell(a * 29, -27, 20, 20, d) + ell(a * 29, -26, 12, 12, "#EFB9B2") for a in (-1, 1)) + ell(0, 0, 32, 29, g) + face(mood, look)
    h += ell(0, 7, 6, 4.4, "#D9685F") + '<rect x="-5" y="20" width="10" height="9" rx="2" fill="#fff" stroke="#74778A" stroke-width="1.4"/>'
    out += f'<g transform="translate(0 -90)">{h}</g>' + stroke("M-24 -58 L-9 -46 M24 -58 L9 -46", d, 9)
    return group(x, y, s, out + (ell(0, -46, 13, 10, MUD_D) if crumb else "") + ell(-10, -45, 5, 5, "#E3A7A0") + ell(10, -45, 5, 5, "#E3A7A0"))


def fly(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    """The fly, facing us. Small s for a far one, big s for a close-up."""
    out = "".join(path(f"M{a * 8} -12 Q{a * 50} -74 {a * 82} -38 Q{a * 74} -2 {a * 10} 4Z", "#D8F1F4") + stroke(f"M{a * 14} -8 Q{a * 44} -34 {a * 70} -34", "#8FC3CC", 2.6) for a in (-1, 1))
    out += stroke("M-20 14 L-42 28 L-46 42 M20 14 L42 28 L46 42 M-12 30 L-24 50 M12 30 L24 50", INK, 4.4) + ell(0, 16, 26, 30, "#3B5566") + stroke("M-22 18 Q0 28 22 18 M-18 32 Q0 41 18 32", "#6E93A6", 4)
    out += ell(0, -20, 26, 22, "#4B6B7E") + "".join(ell(a * 17, -26, 15, 17, "#E2574C") + ell(a * 13, -26, 6, 7, INK) + ell(a * 13 + 2, -29, 2.2, 2.2, "#fff") for a in (-1, 1)) + stroke("M-8 -9 q8 8 16 0 M-8 -42 q-4 -14 -14 -16 M8 -42 q4 -14 14 -16", INK, 3.4)
    return group(x, y, s, out, rot=rot)


# ---------------------------------------------------------------- places and props
def calabash(x: float, y: float, s: float = 1, stalk: float = 0, rot: float = 0) -> str:
    out = stroke(f"M0 -30 V{-30 - stalk}", BARK_D, 5) if stalk else stroke("M0 -30 v-10", BARK_D, 6)
    return group(x, y, s, out + path("M0 -34 Q32 -28 30 6 Q24 36 0 36 Q-24 36 -30 6 Q-32 -28 0 -34Z", GOURD) + path("M-12 -22 Q-26 0 -14 22 Q-34 6 -12 -22Z", "#D9DC8A", flat=True) + stroke("M12 -22 Q22 2 10 26", GOURD_D, 3), rot=rot)


def leaves(pts: list, night: bool = False) -> str:
    """Clumps of foliage; each point is (x, y, radius)."""
    cols = ("#28514F", "#31625A", "#3B7365") if night else (CLOVE_D, CLOVE, "#5FA065")
    return "".join(ell(x, y, r * 1.25, r, cols[i % 3]) + stroke(f"M{x - r * .5:g} {y - r * .2:g} q{r * .25:g} {-r * .3:g} {r * .5:g} 0 M{x:g} {y + r * .3:g} q{r * .25:g} {-r * .3:g} {r * .5:g} 0", cols[(i + 1) % 3], 4) for i, (x, y, r) in enumerate(pts))


def tree(x: float, y: float, s: float = 1, night: bool = False, fruit: bool = True) -> str:
    """The big calabash tree, drawn as a baobab: a barrel of a trunk and a leafy top."""
    a, b = ("#5F5A74", "#454260") if night else (BARK, BARK_D)
    out = stroke("M-50 -250 Q-110 -310 -170 -320 M50 -250 Q110 -310 170 -326 M0 -260 V-350", b, 34)
    out += path("M-92 4 Q-66 -20 -72 -110 Q-78 -200 -56 -272 L58 -272 Q80 -200 74 -110 Q68 -20 96 4 Q40 -6 0 6 Q-40 -6 -92 4Z", a) + stroke("M-36 -240 Q-50 -130 -38 -40 M4 -230 Q-4 -140 8 -50 M40 -240 Q50 -150 40 -60", b, 6)
    out += leaves([(-190, -330, 62), (190, -336, 62), (-96, -372, 74), (98, -376, 74), (0, -404, 80), (-30, -336, 52), (60, -330, 46)], night)
    if fruit:
        out += calabash(-176, -226, .8, 40) + calabash(158, -214, .8, 60) + calabash(-104, -254, .7, 50)
    return group(x, y, s, out)


def dhow(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, stroke("M0 -10 L10 -150", "#6E4729", 7) + path("M-60 -34 Q-30 -120 44 -176 Q70 -90 60 -30Z", WHITE) + path("M-6 -86 Q26 -120 44 -176 Q70 -90 60 -30Z", "#E9DFC8", flat=True) + path("M-90 -22 Q0 -8 100 -36 Q84 16 40 18 H-44 Q-76 14 -90 -22Z", "#8A5636") + stroke("M-80 -10 Q0 4 90 -20", CORAL, 5))


def palm(x: float, y: float, s: float = 1, bend: float = 30) -> str:
    out = stroke(f"M0 0 Q{bend * .2:g} -110 {bend} -210", "#8D6A4A", 18)
    for dx, dy, q in ((-96, 20, -50), (-76, -44, -60), (0, -78, -50), (82, -40, -60), (100, 24, -50)):
        out += path(f"M{bend} -210 Q{bend + dx * .5:g} {-210 + q + dy * .3:g} {bend + dx} {-210 + dy} Q{bend + dx * .5:g} {-210 + q * .3 + dy * .4:g} {bend} -200Z", CLOVE if dx < 0 else "#5FA065")
    return group(x, y, s, out + ell(bend - 8, -196, 10, 10, "#6B4630") + ell(bend + 10, -194, 10, 10, "#6B4630"))


def shore(far: str = "#5CC5C2", near: str = TURQ, sand: str = SAND, top: float = 330) -> list:
    """Two torn sheets of sea and one of sand; top is the height of the horizon."""
    return [torn(f"M-20 {top} Q200 {top - 8} 420 {top + 3} T820 {top - 3} V640 H-20Z", far), torn(f"M-20 {top + 42} Q160 {top + 28} 330 {top + 42} T820 {top + 34} V640 H-20Z", near),
            torn(f"M-20 {top + 96} Q220 {top + 66} 440 {top + 92} Q640 {top + 112} 820 {top + 78} V640 H-20Z", sand)]


def house(x: float, y: float, w: float, h: float, col: str = "#FBF3E2") -> str:
    """A white town house with a flat roof, a carved wooden door and small arched windows."""
    out = rect(0, -h, w, h, col) + "".join(rect(i, -h - 14, 20, 20, col) for i in range(0, int(w) - 19, 36))
    out += path(f"M{w / 2 - 34} 0 V-92 Q{w / 2} -130 {w / 2 + 34} -92 V0Z", "#7B4A2C") + stroke(f"M{w / 2} -4 V-108 M{w / 2 - 34} -84 H{w / 2 + 34}", "#C08A4E", 5)
    out += "".join(ell(w / 2 + a, b, 3.6, 3.6, YELLOW) for a in (-18, 18) for b in (-22, -44, -66))
    out += "".join(path(f"M{a - 16} {-h + 74} v-26 q16 -20 32 0 v26Z", TURQ_D) for a in (w * .2, w * .8))
    return group(x, y, 1, out)


def mat(x: float, y: float, rx: float, col: str = CORAL) -> str:
    return group(x, y, 1, ell(0, 0, rx, rx * .17, col) + ell(0, 0, rx * .84, rx * .13, YELLOW) + ell(0, 0, rx * .72, rx * .1, col))


def book(x: float, y: float, s: float = 1) -> str:
    return f'<g transform="translate({x} {y}) scale({s})">' + path("M-40 -24 H40 V22 H-40Z", TURQ_D) + path("M0 -20 Q-20 -30 -36 -20 V16 Q-20 8 0 18 Q20 8 36 16 V-20 Q20 -30 0 -20Z", WHITE) + stroke("M0 -18 V16 M-28 -12 h18 M-28 -4 h18 M10 -12 h18 M10 -4 h18", "#B7A98C", 2.4) + "</g>"


def slate(x: float, y: float) -> str:
    return f'<g transform="translate({x} {y})">' + rect(-24, -18, 48, 36, "#8A5636") + rect(-19, -13, 38, 26, "#39434C") + stroke("M-10 4 l6 -10 l6 10 M8 -6 v10", "#fff", 2.6) + "</g>"


def word(x: float, y: float, text: str, size: int = 44, col: str = "#8E2F28", rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


def breeze(x: float, y: float, s: float = 1, flip: bool = False) -> str:
    d = "M0 0 Q70 -26 140 -4 T280 -10 q30 -8 26 -30 q-14 -18 -26 0 M10 30 Q90 14 170 32 T300 24 M0 60 Q70 56 130 72 T260 66 q28 6 22 28 q-14 14 -24 0"
    return group(x, y, s, stroke(d, "#FFFFFF", 9, .9), flip, shadow=False)


def mudwall(x: float, y: float, w: float, h: float) -> str:
    """A long, lumpy brown mud wall with straw flecks and a few stones."""
    out = path(f"M0 0 V{-h + 14} Q{w * .12:g} {-h - 12} {w * .3:g} {-h + 4} T{w * .62:g} {-h} T{w:g} {-h + 10} V0Z", MUD)
    out += stroke(" ".join(f"M{(i * 97) % int(w - 60) + 24} {-(i * 53) % int(h - 50) - h + 34} l18 {(i % 3) * 5 - 5}" for i in range(16)), "#E0B27C", 4)
    return group(x, y, 1, out + "".join(ell(a * w, -b * h, 17, 10, MUD_D, .55) for a, b in ((.08, .2), (.3, .12), (.7, .16), (.93, .3), (.9, .72), (.07, .66))))


def ropeman(x: float, y: float, s: float = 1) -> str:
    """The rope, coiled up like a cake, with a face on its top end."""
    out = ""
    for i, (rx, col) in enumerate(((118, ROPE), (106, ROPE), (92, ROPE))):
        yy = -20 - i * 32
        out += ell(0, yy, rx, 27, col) + stroke(" ".join(f"M{a} {yy + 2} l12 18" for a in range(-int(rx) + 24, int(rx) - 26, 20)), ROPE_D, 4)
    d = "M40 -98 Q84 -130 52 -166 Q34 -186 4 -196"
    out += stroke(d, ROPE_D, 40) + stroke(d, ROPE, 34) + stroke("M62 -118 l18 8 M58 -140 l18 -6 M44 -160 l8 -16", ROPE_D, 4)
    return group(x, y, s, out + stroke("M-30 -226 l-14 -18 M-10 -234 l-4 -22 M12 -234 l6 -20", ROPE_D, 6) + ell(-4, -200, 42, 38, ROPE) + f'<g transform="translate(-6 -198)">{face("talk", -.6)}</g>')


def flames(x: float, y: float, s: float = 1) -> str:
    out = path("M-110 0 Q-140 -90 -88 -150 Q-84 -104 -60 -100 Q-70 -190 6 -260 Q0 -190 44 -160 Q66 -176 60 -214 Q130 -130 108 0Z", "#E8552F")
    out += path("M-84 0 Q-104 -70 -66 -110 Q-54 -78 -34 -80 Q-36 -150 10 -196 Q10 -140 50 -112 Q94 -70 82 0Z", "#F6953A") + path("M-58 0 Q-70 -60 -30 -84 Q0 -130 26 -84 Q66 -60 56 0Z", "#FFD55F")
    return group(x, y, s, out + f'<g transform="translate(0 -44) scale(1.15)">{face("talk", 0)}</g>')


def windy(x: float, y: float, s: float = 1) -> str:
    """Kusi, the south wind: a big cloud face, blowing to the left."""
    out = "".join(ell(a, b, r, r * .92, c) for a, b, r, c in ((96, 20, 66, "#CFE6EE"), (60, -58, 70, "#DDF0F4"), (70, 74, 58, "#CFE6EE"), (-14, -72, 56, "#EAF7F8"), (0, 0, 92, "#F2FBFB")))
    out += ell(-68, 28, 34, 30, "#F2FBFB") + ell(-62, 28, 17, 14, CHEEK, .4) + ell(-102, 26, 10, 12, "#4F7F96")
    eyes = "".join(ell(a, -22, 14, 14, "#fff") + ell(a - 5, -19, 7.6, 7.6, INK) + ell(a - 3, -22, 2.4, 2.4, "#fff") for a in (-46, 4)) + stroke("M-66 -44 q14 -12 28 -4 M-8 -48 q14 -8 28 4", "#4F7F96", 6)
    return group(x, y, s, out + eyes + stroke("M40 30 q30 -30 50 0 q4 26 -20 24 M70 -70 q30 -10 36 16", "#A9CDDA", 7))


def trio(spots: list, **kw: object) -> str:
    """Juma, Asha and Tatu in one go: each spot is (x, y, scale, mood, look, arms)."""
    return "".join(figure(w, x, y, s, m, lk, a, **kw) for w, (x, y, s, m, lk, a) in zip(("juma", "asha", "tatu"), spots))


def stars(pts: list) -> str:
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in pts)


CLOTH = path("M-22 -52 Q14 -72 46 -46 L42 -24 Q12 -42 -18 -30Z", "#BFE6EA")


# ---------------------------------------------------------------- pages
svg(1, "Who Bumped Goso?",
    "Goso the teacher sits under a big tree hung with round green fruit, a huge bump on his head and his white cap knocked sideways. Three children stand beside him, and a cream ox and a ginger cat look on. A little white tail pokes out of the leaves.", MORNING,
    [cloud(120, 70, .8)] + shore(top=300) + [dhow(98, 336, .6), tree(410, 470, 1.18), path("M548 74 Q524 52 520 82 Q530 98 552 94Z", WHITE, True), ox(690, 536, .8, flip=True), mat(400, 566, 150), figure("goso", 400, 568, 1.35, "oh", 0, ((-40, -60), (48, -150)), "sit", bump=True, down=-.6),
     trio([(82, 560, 1.12, "oh", 1, POINT_R), (186, 584, 1.12, "talk", 1, CHIN), (268, 592, .86, "oh", 1, DOWN)]), cat(574, 588, .85, "smile", -1)])

svg(2, "School under the tree",
    "By a turquoise sea with a white-sailed boat, Goso sits under a huge tree and holds up an open book. Three children sit on mats in front of him: a boy in a turquoise cap, a girl in coral cloth and a small girl in yellow.", MORNING,
    [sun(700, 80, 40), cloud(520, 90, .8)] + shore() + [dhow(560, 376, .85), palm(770, 440, 1.05, -30), tree(170, 486, 1.05), mat(210, 556, 100, TURQ), figure("goso", 210, 556, 1.4, "talk", 1, ((-40, -58), (54, -92)), "sit", front=book(48, -104, .9)),
     mat(420, 550, 74), mat(562, 572, 74), mat(702, 556, 70), trio([(420, 550, 1.1, "smile", -1, ((-20, -66), (20, -66))), (562, 572, 1.1, "happy", -1, UP), (702, 556, .92, "talk", -1, ((-54, -148), (40, -56)))], pose="sit")])

svg(3, "Rustle, rustle",
    "At sunset Goso sits alone against the trunk, reading his book. Above him, a white tail, a tan bottom and two little hooves stick out of the leaves, and one round green fruit hangs right over his cap.", SUNSET,
    [sun(120, 300, 50)] + shore("#E99A6E", "#C97A6C", "#EBC48C", 350) + [path("M420 620 Q470 520 456 320 L450 120 H740 L730 320 Q726 520 780 620Z", BARK, True), stroke("M520 200 Q500 380 520 540 M600 230 Q610 380 596 520 M672 200 Q690 380 676 540", BARK_D, 8), stroke("M470 190 Q300 170 120 150", BARK_D, 40),
     group(262, 146, 1.0, stroke("M-30 -20 L-34 18 M8 -20 L10 18", TAN, 14) + stroke("M-34 16 v5 M10 16 v5", INK, 15) + ell(-10, -46, 58, 44, TAN) + path("M-60 -56 Q-100 -92 -104 -48 Q-86 -30 -58 -36Z", WHITE)),
     leaves([(380, 74, 78), (520, 60, 80), (680, 74, 84), (92, 32, 56), (240, 22, 48), (780, 30, 70)]), calabash(330, 282, 1.05, 92, 6),
     figure("goso", 334, 580, 1.55, "smile", 0, ((-34, -62), (34, -62)), "sit", front=book(0, -64, 1.0), down=1), word(150, 236, "rustle", 34, rot=-8)])

svg(4, "Bonk!",
    "Very close: the round green fruit has just bounced off Goso's head. A big bump is growing, his white cap is knocked sideways, his mouth is a round O and yellow stars fly about.", SUNSET,
    [torn("M-20 420 Q200 390 420 416 Q640 436 820 400 V640 H-20Z", "#EBC48C"), figure("goso", 380, 760, 2.9, "oh", .3, ((-62, -128), (66, -138)), bump=True, down=-1),
     calabash(560, 130, 1.5, 0, 38), stroke("M486 236 Q506 200 520 182 M520 250 Q548 220 560 204", "#FFF1CE", 8), word(180, 140, "BONK!", 92, rot=-9),
     *[group(a, b, k, path("M0 -26 L7 -8 L26 -7 L11 5 L16 24 L0 13 L-16 24 L-11 5 L-26 -7 L-7 -8Z", YELLOW)) for a, b, k in ((226, 226, 1.0), (640, 270, 1.2), (152, 330, .8), (690, 420, .8))]])

svg(5, "Shh, he is napping",
    "In the morning Goso lies fast asleep on a striped mat under the tree. Tatu, in yellow, holds a blue cloth on the big bump on his head. Juma, in his turquoise cap, holds the round fruit, and Asha, in coral cloth, puts a finger to her lips.", MORNING,
    [cloud(700, 80, .8)] + shore(top=280) + [path("M560 640 Q640 520 620 300 L600 -20 H820 V640Z", BARK, True), stroke("M680 40 Q660 260 690 480 M750 60 Q760 260 748 470", BARK_D, 8), leaves([(560, 26, 64), (690, 10, 70), (420, 0, 50)]), calabash(482, 128, .8, 90)]
    + [figure("juma", 340, 440, 1.2, "oh", 1, ((-26, -78), (28, -78)), front=calabash(0, -78, .85), down=.4), figure("asha", 484, 444, 1.2, "smile", -1, ((-42, -50), (6, -134))),
       group(0, 0, 1, path("M110 450 H640 L690 584 H60Z", CORAL) + stroke("M102 474 H650 M70 558 H680", YELLOW, 9)), ell(262, 520, 50, 66, WHITE), figure("goso", 490, 516, 1.32, "asleep", 0, ((-34, -58), (34, -58)), bump=True, rot=-90),
       group(216, 488, 1, path("M-26 -26 Q14 -24 30 4 Q10 6 4 34 Q-24 30 -26 -26Z", "#BFE6EA")), figure("tatu", 118, 566, 1.15, "sad", 1, ((-38, -52), (76, -76)), down=.6), word(216, 392, "zzz", 38, TURQ_D, -8)])

svg(6, "Kusi, the south wind",
    "On the beach the south wind, a huge white cloud with a face and puffed cheeks, blows at the three children. They lean back, Juma's turquoise cap sails away over his head, and a palm tree bends right over.", NOON,
    shore("#4DBBC0", TURQ_D, top=350) + [stroke("M360 398 q20 -16 40 0 q20 -16 40 0 M560 410 q20 -16 40 0 q20 -16 40 0", "#fff", 6), palm(170, 470, 1.15, -96), group(290, 150, 1.35, kofia(TURQ, WHITE), rot=-38), windy(620, 176, 1.45), breeze(462, 196, 1.05, True),
     figure("juma-bareheaded", 262, 566, 1.2, "oh", 0, UP, down=-1, rot=-7), figure("asha", 416, 584, 1.2, "talk", 1, CHIN, down=-.6, rot=-7), figure("tatu", 560, 588, .95, "oh", 1, OUT, down=-.6, rot=-7)])

svg(7, "Kiambaza, the mud wall",
    "A long brown mud wall with two eyes and a proud mouth stands stiff in the sun. The wind, a cloud face, peers over the top from behind. The three children stand very straight in front, looking up at the wall.", NOON,
    [sun(84, 84, 36), windy(640, 130, .92)] + [torn("M-20 330 Q200 300 420 326 T820 316 V640 H-20Z", "#A9C873"), mudwall(20, 480, 760, 286), group(420, 312, 2.5, face("talk", -.5, .7), shadow=False), torn("M-20 484 Q220 462 440 480 Q640 494 820 470 V640 H-20Z", SAND),
     trio([(130, 566, 1.1, "talk", 1, DOWN), (262, 584, 1.1, "smile", 1, DOWN), (670, 580, .95, "smile", -1, DOWN)], down=-1), tufts([(40, 594), (420, 590), (770, 584)], CLOVE, 4)])

svg(8, "Panya, the rat",
    "Very close to the ground, a grey rat with big pink ears sits in a round hole in the mud wall, holding a crumb of mud. The three children lean over the top of the wall and look down at him.", NOON,
    [cloud(100, 60, .6), bust("juma", 180, 134, 1.45, "oh", .8, 1), bust("asha", 400, 118, 1.45, "talk", 0, 1), bust("tatu", 610, 140, 1.3, "happy", -.8, 1), mudwall(-20, 640, 840, 440), path("M250 548 Q226 340 330 296 Q420 256 500 310 Q588 366 556 548Z", "#5B3A28"),
     torn("M-20 540 Q220 522 440 538 T820 530 V640 H-20Z", SAND_D), rat(400, 572, 2.0, "talk", 0, True), *[ell(a, b, 11, 7, MUD_D) for a, b in ((560, 566), (598, 580), (216, 574), (640, 562), (176, 590))], word(660, 420, "nibble", 38, rot=8), word(136, 400, "nibble", 38, rot=-8)])

svg(9, "Paka, the cat",
    "In a street of white houses with carved wooden doors, a big ginger cat sits on a high step and looks down at the children. The grey rat half hides behind little Tatu's yellow skirt.", MORNING,
    [house(-30, 440, 250, 330), house(236, 440, 270, 392, "#F9E2C8"), house(520, 440, 310, 340), torn("M-20 440 Q220 428 440 438 T820 432 V640 H-20Z", "#E9CFA2"), rect(470, 398, 290, 60, WHITE_D, 5, True), rect(440, 448, 350, 70, WHITE, 5, True), cat(616, 402, 1.75, "talk", -1), stroke("M250 110 Q360 170 516 118", ROPE_D, 4),
     path("M300 138 h60 v66 h-60Z", TURQ) + path("M388 142 h56 v58 h-56Z", CORAL), rat(80, 580, .8, "scared", 1), trio([(370, 574, 1.15, "talk", 1, POINT_R), (246, 560, 1.15, "smile", 1, CHIN), (142, 588, .92, "oh", 1, ((-46, -70), (44, -56)))], down=-.7)])

svg(10, "Kamba, the rope",
    "On the harbour sand a thick yellow rope is coiled up like a cake, with a smiling face at the top. Its other end is tied to a wooden boat. Asha hugs herself tight, while Juma and Tatu look on.", NOON,
    [cloud(300, 70, .9)] + shore(top=280) + [dhow(150, 420, 1.7), stroke("M262 392 Q330 470 440 526", ROPE_D, 13), stroke("M262 392 Q330 470 440 526", ROPE, 8), ropeman(560, 556, 1.15),
     figure("asha", 332, 560, 1.2, "talk", 1, ((18, -84), (-18, -76))), figure("juma", 206, 578, 1.15, "oh", 1, DOWN), figure("tatu", 738, 592, .92, "happy", -1, ((-40, -120), (40, -52)))])

svg(11, "Tatu asks a coconut",
    "Seen from close up, little Tatu lies on her tummy on the sand, nose to nose with a brown coconut. The coconut has three dark spots and says nothing. Behind her, Juma and Asha laugh.", NOON,
    [torn("M-20 120 Q200 100 420 118 T820 108 V640 H-20Z", TURQ), torn("M-20 204 Q220 180 440 206 T820 190 V640 H-20Z", SAND), figure("juma", 110, 390, 1.0, "happy", 1, ((14, -112), (42, -50))), figure("asha", 224, 380, 1.0, "happy", 1, ((-40, -52), (12, -110))),
     group(250, 500, 1.0, stroke("M-100 -30 Q-150 -40 -150 -110 M-70 -30 Q-110 -50 -104 -124", WHO["tatu"][2], 24) + path("M-130 -20 Q-110 -86 20 -92 Q90 -90 110 -30 Q100 6 0 8 Q-120 8 -130 -20Z", YELLOW) + "".join(ell(a, b, 8, 8, CORAL) for a, b in ((-80, -36), (-40, -64), (-20, -24), (30, -60), (54, -20))) + stroke("M-122 -20 Q-112 -56 -92 -66", TURQ, 11)
           + stroke("M60 -40 Q110 0 180 4", YELLOW_D, 30) + stroke("M60 -40 Q110 0 180 4", YELLOW, 25) + ell(192, 4, 16, 14, WHO["tatu"][2])), group(394, 396, 2.3, head("tatu", "talk", 1, .4, False)),
     ell(610, 500, 92, 18, "#D9B277", .7), group(610, 420, 1, ell(0, 0, 84, 82, "#7B4E31") + stroke("M-60 -40 Q-20 -70 30 -66 M-70 10 Q-64 50 -30 66 M20 72 Q60 56 70 10 M40 -56 l16 14", "#A5764C", 5) + ell(-40, -18, 9, 11, INK) + ell(-4, -20, 9, 11, INK) + ell(-24, 16, 9, 11, INK)), word(640, 290, "...", 80)])

svg(12, "Kisu, the knife",
    "Indoors, a little knife with a wooden handle and a smiling face stands up in half a melon on a kitchen table. The three children peep over the edge of the table and keep their hands behind it.", GOLD,
    ['<rect width="800" height="600" fill="#F2D2A4"/>', rect(80, 60, 130, 150, "#7CCBD8", 60, True), stroke("M145 64 V206 M84 140 H206", "#7B4A2C", 7), rect(540, 128, 230, 16, "#7B4A2C", 4, True), path("M566 126 V84 Q590 66 614 84 V126Z", CORAL, True), path("M640 126 Q624 84 664 78 Q704 84 688 126Z", TURQ, True), path("M712 126 V96 H752 V126Z", YELLOW, True),
     bust("juma", 150, 340, 1.5, "talk", .9), bust("asha", 306, 310, 1.5, "oh", .8), bust("tatu", 680, 346, 1.4, "smile", -.9),
     rect(-20, 436, 840, 190, "#A86C42", 4, True), stroke("M0 500 H800 M0 560 H800", "#835030", 5), ell(500, 482, 190, 34, "#D9A56B"), path("M388 470 Q396 372 500 372 Q604 372 612 470 Q500 504 388 470Z", CLOVE, True), path("M404 456 Q414 386 500 386 Q586 386 596 456 Q500 484 404 456Z", CORAL, flat=True), "".join(ell(a, b, 4, 6, INK) for a, b in ((440, 436), (468, 456), (540, 456), (564, 436))),
     group(500, 408, 1.0, path("M-26 -96 H26 L22 -14 Q0 8 -22 -14Z", "#DCE5EA") + stroke("M14 -90 L12 -18", "#fff", 5) + path("M-44 -104 H44 V-90 H-44Z", YELLOW_D) + path("M-40 -106 Q-46 -190 -30 -216 Q0 -232 30 -216 Q46 -190 40 -106Z", "#B7763F") + f'<g transform="translate(-3 -160)">{face("talk", -.7)}</g>')])

svg(13, "Moto, the fire",
    "In a dark kitchen a bright orange fire with a cheerful face dances between three round stones. The children stand well back in the glow and wiggle their fingers.", [(0, "#2B2038"), (1, "#5C3440")],
    [ell(440, 380, 380, 300, "#F6953A", .16), ell(440, 400, 270, 220, "#FFD55F", .16), torn("M-20 482 Q220 466 440 480 T820 472 V640 H-20Z", "#7A4B42"), stroke("M340 526 L540 500 M340 500 L540 530", "#5B3A28", 24), flames(440, 512, 1.3),
     ell(318, 528, 42, 30, "#8E8791"), ell(562, 528, 42, 30, "#8E8791"), ell(440, 554, 46, 28, "#A39BA6"), figure("juma", 82, 560, 1.15, "talk", 1, ((-34, -120), (44, -122))), figure("asha", 208, 592, 1.1, "happy", 1, ((-46, -106), (52, -126))), figure("tatu", 696, 584, 1.05, "oh", -1, ((-54, -118), (54, -140))),
     *[ell(a, b, 5, 5, "#FFD55F") for a, b in ((380, 130), (520, 100), (470, 60), (330, 210), (590, 190))]])

svg(14, "Maji, the water",
    "Looking straight down into a round stone well, there is a face smiling up from the blue water. Three children's heads lean over the rim, and one drop goes plip.", NOON,
    ['<rect width="800" height="600" fill="#E9CFA2"/>', tufts([(60, 80), (740, 110), (50, 540), (760, 520)], CLOVE, 5), ell(400, 330, 296, 262, "#CFC6B8"), stroke(" ".join(f"M{400 + 240 * a:.0f} {330 + 212 * b:.0f} L{400 + 290 * a:.0f} {330 + 256 * b:.0f}" for a, b in ((1, 0), (.87, .5), (.5, .87), (0, 1), (-.5, .87), (-.87, .5), (-1, 0), (-.87, -.5), (.87, -.5))), "#A2978A", 6),
     ell(400, 330, 236, 208, TURQ_D), ell(400, 346, 212, 182, TURQ), ell(400, 362, 150, 122, "#5FCBCB"), stroke("M262 452 q26 -18 52 0 q26 18 52 0 M470 474 q22 -16 44 0 q22 16 44 0", "#D8F6F2", 6), group(400, 372, 2.5, face("talk", 0, -.8), shadow=False),
     ell(104, 176, 72, 58, WHITE), ell(400, 34, 84, 50, CORAL), ell(694, 176, 70, 56, YELLOW), group(150, 214, 1.55, head("juma", "talk", .9, .7, False), rot=-24), group(400, 92, 1.55, head("asha", "oh", 0, 1, False)), group(648, 214, 1.45, head("tatu", "happy", -.9, .7, False), rot=24), path("M560 366 q-16 24 0 34 q16 -10 0 -34Z", "#D8F6F2"), word(620, 452, "plip", 36, TURQ_D, 8)])

svg(15, "Ng'ombe, the ox",
    "In golden light a big cream ox with a hump and long horns drinks from a stone trough. A small fly buzzes by his nose. The three children stand behind him, and the ginger cat and the grey rat sit in front.", GOLD,
    [sun(110, 96, 44), torn("M-20 330 Q200 290 420 320 T820 306 V640 H-20Z", "#C9B95C"), palm(740, 380, .9, 20), torn("M-20 410 Q220 386 440 408 T820 396 V640 H-20Z", "#B4C46A"), ox(440, 548, 1.42, drink=True),
     path("M560 500 H790 L772 584 H580Z", "#B9AFA2", True), ell(675, 502, 112, 17, TURQ), stroke("M620 502 q14 -8 28 0", "#fff", 4), fly(744, 404, .5, 12), word(560, 238, "slurp!", 48, rot=-6),
     trio([(74, 556, 1.05, "talk", 1, CHIN), (180, 572, 1.05, "smile", 1, DOWN), (262, 592, .82, "oh", 1, UP)], down=-.4), cat(400, 592, .62, "smile", 1), rat(474, 594, .55, "smile", 1)])

svg(16, "Inzi, the fly",
    "Very close: a big fly with shiny red eyes and pale wings sits on Tatu's finger. Tatu stares at him with a round open mouth. The ox and Juma are looking too, close beside her.", GOLD,
    [torn("M-20 380 Q200 350 420 376 T820 360 V640 H-20Z", "#B4C46A"), ox(-40, 640, 1.9), figure("juma", 716, 620, 1.55, "oh", -1, DOWN), figure("tatu", 556, 706, 2.3, "oh", -1, ((-94, -118), (40, -60)), down=.2), fly(338, 372, 1.35, -6), word(410, 96, "bzzz!", 54, rot=-6)])

svg(17, "Paa, the gazelle",
    "At sunset everyone comes back to the big tree: three children, the cream ox with the rat on his back, the ginger cat and the fly. They all look at a small tan gazelle standing alone by the trunk with wide eyes.", SUNSET,
    [sun(500, 250, 46)] + shore("#E99A6E", "#C97A6C", "#EBC48C", 320) + [tree(736, 510, 1.05), ox(134, 500, .92), rat(92, 350, .6, "oh", 1), fly(290, 210, .42), gazelle(644, 572, 1.12, "oh", True), cat(64, 592, .8, "smile", 1),
     trio([(418, 560, 1.02, "talk", 1, POINT_R), (310, 590, 1.02, "talk", 1, CHIN), (200, 592, .88, "oh", 1, UP)])])

svg(18, "Not one word",
    "Very close, in the blue evening: Paa the gazelle hangs his head, with one leaf still caught on his horn. Little Tatu sits beside him and rests a hand on his chest.", [(0, "#3E4F86"), (.6, "#B3789A"), (1, "#F2B48E")],
    [stars([(90, 80), (220, 50), (360, 110), (700, 70)]), torn("M-20 420 Q200 392 420 416 T820 400 V640 H-20Z", "#7C8F78"), gazelle(270, 596, 2.3, "sad", nod=22, held=group(-14, -52, .7, path("M0 0 Q24 -30 52 -14 Q34 12 0 0Z", "#5FA065"), shadow=False)), figure("tatu", 610, 594, 1.7, "sad", -1, ((-122, -136), (36, -58)), "sit", down=.3)])

svg(19, "Goso wakes up",
    "By lantern light Goso sits up on his mat, a blue cloth over his bump, and laughs with both arms in the air. The gazelle bows his head to him, and the three children laugh too. The ox looks in from the side.", [(0, "#27366B"), (1, "#8D6A93")],
    [stars([(60, 60), (180, 110), (520, 50), (330, 60)]), torn("M-20 400 Q200 372 420 396 T820 380 V640 H-20Z", "#566F6B"), ell(400, 430, 330, 220, "#FFD55F", .16), leaves([(690, 20, 80), (560, 0, 60), (790, 80, 70)], True), ox(20, 520, 1.15),
     figure("juma", 596, 466, 1.0, "happy", -1, ((-16, -108), (40, -52))), figure("asha", 676, 490, 1.0, "happy", -1, DOWN), figure("tatu", 748, 530, .88, "happy", -1, UP), mat(430, 572, 140), figure("goso", 430, 574, 1.6, "happy", -.6, ((-66, -150), (66, -150)), "sit", over=CLOTH, bump=True), gazelle(180, 588, 1.15, "sad", nod=24),
     group(620, 580, 1, stroke("M-18 -60 Q0 -92 18 -60", INK, 5) + rect(-24, -62, 48, 60, YELLOW, 8) + path("M0 -50 Q18 -26 0 -14 Q-18 -26 0 -50Z", "#E8552F", flat=True) + rect(-28, -8, 56, 10, "#7B4A2C"))])

svg(20, "A little to the left",
    "On a bright morning the mats have moved into the sun, away from the tree with its hanging fruit. Goso sits laughing with his book. Paa lies beside the three children, and a bowl of round green fruit stands in the middle.", MORNING,
    [sun(90, 80, 40), cloud(330, 80, .9)] + shore() + [dhow(400, 374, .75), tree(706, 470, .98), calabash(730, 520, .8, 0, 70), mat(116, 548, 96, TURQ), figure("goso", 116, 548, 1.3, "happy", 1, ((-38, -58), (52, -86)), "sit", front=book(48, -96, .9)),
     mat(296, 484, 66), mat(414, 492, 66), mat(518, 500, 60), trio([(296, 484, .95, "happy", -1, ((-44, -140), (40, -56))), (414, 492, .95, "smile", -1, ((-20, -66), (20, -66))), (518, 500, .8, "happy", -1, UP)], pose="sit"), gazelle(640, 590, .95, "happy", True, "lie"),
     group(370, 590, 1.25, calabash(-24, -34, .6, 0, -14) + calabash(22, -34, .6, 0, 16) + calabash(0, -48, .6) + path("M-58 -32 H58 Q48 0 0 0 Q-48 0 -58 -32Z", "#A86C42"))])

svg(21, "bonk",
    "A quiet blue night with a big moon over the sea. Paa the gazelle lies asleep on a red mat, a good way from the big dark tree. Under the tree, one round fruit has just landed on the ground, with nobody there.", NIGHT,
    [stars([(60, 60), (150, 130), (240, 50), (420, 90), (470, 40), (90, 220), (380, 190)]), ell(270, 170, 72, 72, "#FFF3C4", .25), ell(270, 170, 52, 52, "#FFF3C4")] + shore("#3A5C98", "#2B4A80", "#7F86A6", 340) + [dhow(80, 390, .6), tree(640, 510, 1.1, True),
     mat(200, 556, 150, "#A65A66"), gazelle(190, 570, 1.25, "asleep", False, "lie", 24), calabash(560, 556, .85, 0, 64), stroke("M526 520 q-10 -12 -4 -24 M596 520 q10 -10 6 -24", "#DDE4F5", 5), word(496, 486, "bonk", 30, "#3A4A7C", -6)])
