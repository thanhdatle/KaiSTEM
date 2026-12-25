#!/usr/bin/env python3
"""Generates the 20 flip-book SVGs for "Momotaro, the Peach Boy".

Usage: python3 momotaro_gen.py <output-dir>

The cast is fixed: Momotaro = coral kimono, indigo trousers, white headband; Grandma = indigo kimono, cream
apron, grey bun; Grandpa = mustard kimono, white topknot; a white dog in a red neckerchief, a grey-brown monkey
with a pink face, a green pheasant; blue, green and yellow oni, and the big red Oni King.
Kimono close left side over right (a "y" to the viewer), so people are never mirrored: turn them with `look`.
The oni take one sandal of every pair, so Momotaro has one bare foot from page 8 to page 19.
"""
import sys
from functools import partial

from paper import CHEEK, INK, beast_face, burst, cloud, craft, ell, group, hair_front, human_face, path, rect, stroke, sun, torn, tufts, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "momotaro")
Arms = tuple[tuple[float, float], tuple[float, float]]
INDIGO, INDIGO_D, INDIGO_L = "#34508A", "#243A69", "#8FA9D6"
PEACH, PEACH_D, PEACH_L, FLESH = "#F7A698", "#E5776F", "#FBC9B4", "#FFE7B8"
CREAM, TEAL, TEAL_D, TEAL_L = "#FBF1DC", "#4FA6A6", "#2F7F86", "#8CCBC4"
LEAF, LEAF_D, PINE = "#7DB07A", "#4F8A5F", "#2F6B5C"
WOOD, WOOD_D, STRAW, STRAW_D = "#B9855A", "#74503A", "#E3C173", "#B08A3E"
SKIN, RED, GOLD, MILLET = "#F3C9A0", "#D4483F", "#F3BE48", "#F7DE8E"
MORNING = [(0, "#9CD3DC"), (1, "#FDF0DA")]
DAY = [(0, "#7FC3DA"), (1, "#EAF4E4")]
PINKSKY = [(0, "#F19C8D"), (1, "#FDE6C0")]
NIGHT = [(0, "#1D2C57"), (1, "#5B6CA3")]
STORMY = [(0, "#7D8FBF"), (1, "#F6D9CC")]
DOWN, UP, CLAP = ((-46, -86), (46, -86)), ((-52, -214), (52, -214)), ((-9, -118), (9, -118))


# ---------------------------------------------------------------- people
def limb(x0: float, y0: float, hand: tuple, bend: float, skin: str, sleeve: str) -> str:
    """An arm from shoulder to hand, with a wide kimono sleeve over the top two thirds."""
    hx, hy = hand
    ex, ey = (x0 + hx) / 2 + bend, (y0 + hy) / 2 + 10
    qx, qy = x0 + (ex - x0) * .66, y0 + (ey - y0) * .66
    mx, my = (.1156 * x0 + .4488 * ex + .4356 * hx), (.1156 * y0 + .4488 * ey + .4356 * hy)
    return stroke(f"M{x0} {y0} Q{ex:g} {ey:g} {hx} {hy}", skin, 11) + stroke(f"M{x0} {y0} Q{qx:g} {qy:g} {mx:g} {my:g}", sleeve, 25)


WHO = {  # robe, robe shade, collar, sash, trousers ("" = long kimono), hair
    "momo": ("#EE7F6B", "#CF5F52", "#FFF8EA", INDIGO, INDIGO, "#2B2530"),
    "baby": ("#EE7F6B", "#CF5F52", "#FFF8EA", "#FFF8EA", "", "#2B2530"),
    "ma": (INDIGO, INDIGO_D, "#FFF8EA", PEACH_D, "", "#C9C7CF"),
    "pa": ("#D9A441", "#B58230", "#FFF8EA", "#6E4B3A", "#6F7F8F", "#F1EFEA"),
}


def folk(x: float, y: float, s: float, who: str, mood: str = "smile", arms: Arms = DOWN, look: float = 0, front: str = "",
         sit: bool = False, shoes: tuple = (1, 1), rot: float = 0, lift: float = 0) -> str:
    """A person about 230 units tall, facing us; look turns the face (-8 to 8). sit: kneeling, everything
    above the lap 66 lower. shoes: which feet wear sandals. lift: how far the left foot is raised."""
    robe, robe_d, collar, sash, legs, hair = WHO[who]
    base, up = "", ""
    if sit:
        base = path("M-58 0 Q-66 -40 -26 -58 H26 Q66 -40 58 0Z", legs or robe_d) + stroke("M0 -34 V-4", INK, 2.4, .35)
    else:
        for i, fx in enumerate((-15, 15)):
            dy = -lift if i == 0 else 0
            base += ell(fx, -6 + dy, 13, 7, SKIN)
            if shoes[i]:
                base += path(f"M{fx - 17} {-3 + dy} h34 v5 h-34Z", STRAW_D) + stroke(f"M{fx - 6} {-3 + dy} L{fx} {-11 + dy} L{fx + 6} {-3 + dy}", STRAW_D, 3)
            if legs:
                base += stroke(f"M{fx * .9:g} -80 L{fx * (1.7 if dy else .9):g} {-46 + dy * .5:g} L{fx} {-18 + dy}", legs, 21)
    hem, wide = (-112, 34) if sit else (-66, 38) if legs else (-14, 44)
    up += path(f"M-27 -152 Q-36 -110 {-wide} {hem} Q0 {hem + 8} {wide} {hem} Q36 -110 27 -152 Q0 -162 -27 -152Z", robe)
    if who == "ma" and not sit:
        up += "".join(ell(a, b, 2.4, 2.4, INDIGO_L) for a, b in ((-34, -60), (-36, -30), (34, -60), (36, -30), (-30, -88), (31, -90)))
        up += path("M-22 -104 H22 L28 -24 Q0 -18 -28 -24Z", CREAM)
    up += stroke("M-15 -153 L0 -128", collar, 7) + stroke("M15 -153 L-13 -108", collar, 7)
    up += path("M-34 -112 Q0 -104 34 -112 L35 -97 Q0 -89 -35 -97Z", sash, flat=True)
    up += f'<rect x="-8" y="-166" width="16" height="16" fill="{SKIN}"/>'
    up += "".join(limb(sg * 24, -142, h, sg * 12, SKIN, robe_d) for sg, h in zip((-1, 1), arms))
    up += front + "".join(ell(hx, hy, 9.5, 9.5, SKIN) for hx, hy in arms)
    up += f'<g transform="translate(0 -188)">{folk_head(who, mood, look, hair)}</g>'
    return group(x, y, s, base + (f'<g transform="translate(0 66)">{up}</g>' if sit else up), rot=rot)


def folk_head(who: str, mood: str, look: float, hair: str) -> str:
    """A head centred on (0, 0): Grandma's bun, Grandpa's bald top, Momotaro's topknot, the baby's tuft."""
    back = {"ma": ell(-look, -42, 15, 13, hair) + stroke(f"M{-look - 9} -32 h18", PEACH_D, 4),
            "pa": ell(0, -40, 7, 11, hair) + ell(-29, 0, 9, 14, hair) + ell(29, 0, 9, 14, hair),
            "momo": path("M-5 -34 Q-22 -62 -10 -70 Q-2 -62 2 -72 Q10 -64 18 -66 Q20 -48 5 -34Z", hair) + stroke("M-7 -38 h14", RED, 6),
            "baby": path("M-6 -30 Q-10 -48 2 -52 Q12 -44 6 -30Z", hair)}[who]
    out = back + ell(-32, 2, 6, 8, SKIN) + ell(32, 2, 6, 8, SKIN) + ell(0, 0, 32, 32, SKIN)
    if who in ("momo", "baby"):
        out += hair_front("short", hair)
    elif who == "ma":
        out += path("M-33 -2 Q-36 -38 0 -38 Q36 -38 33 -2 Q24 -22 0 -26 Q-24 -22 -33 -2Z", hair)
    if who == "momo":
        out += path("M-34 -20 Q0 -32 34 -20 L34 -9 Q0 -21 -34 -9Z", "#FFFDF6") + ell(look * .8, -20, 5.5, 5.5, PEACH_D)
        out += path("M33 -16 L52 -26 L50 -14 L58 -6 L34 -10Z", "#FFFDF6")
    brow = {"pa": "#FFFFFF", "ma": "#8E8890"}.get(who, hair)
    out += f'<g transform="translate({look} 3)">{human_face(mood, brow)}</g>'
    if who == "pa":
        out += path(f"M{look - 9} 29 Q{look} 25 {look + 9} 29 Q{look + 5} 46 {look} 50 Q{look - 5} 46 {look - 9} 29Z", hair)
    return out


# ---------------------------------------------------------------- the three friends
FUR_W, FUR_WD, APE, APE_D, APE_F = "#FFF9EC", "#E3D3B8", "#A08D7C", "#7F6D5F", "#F2A79B"


def dog_head(mood: str, look: float) -> str:
    if mood == "sleep":
        face = stroke("M-26 -4 q7 6 14 0 M12 -4 q7 6 14 0", INK, 3.4) + path("M-9 6 H9 Q7 15 0 17 Q-7 15 -9 6Z", INK) + stroke("M-8 23 q8 5 16 0", INK, 2.6)
    else:
        face = beast_face(mood, look * .6)
    ears = "".join(path(f"M{a * 44} -10 L{a * 42} -62 L{a * 8} -36Z", FUR_W) + path(f"M{a * 37} -26 L{a * 37} -50 L{a * 18} -36Z", "#F2B8A8", flat=True) for a in (-1, 1))
    return ears + ell(0, 0, 47, 40, FUR_W) + ell(look, 20, 25, 17, "#F6E2C2") + f'<g transform="translate({look} 0)">{face}</g>'


def dog(x: float, y: float, s: float, pose: str = "stand", mood: str = "happy", look: float = 0, flip: bool = False) -> str:
    """The white dog with a curled tail. pose: stand, run, sit or sleep; faces right unless flip."""
    if pose == "sit":
        out = stroke("M34 -22 Q76 -30 66 -62 Q54 -80 42 -62", FUR_WD, 18) + path("M-32 -112 Q-58 -40 -50 -8 Q0 4 50 -8 Q58 -40 32 -112Z", FUR_W)
        out += stroke("M-17 -66 V-12 M17 -66 V-12", FUR_WD, 21) + stroke("M-17 -66 V-12 M17 -66 V-12", FUR_W, 18) + ell(-18, -7, 16, 9, FUR_W) + ell(18, -7, 16, 9, FUR_W)
        hx, hy = 0, -136
    elif pose == "sleep":
        out = ell(0, -34, 78, 34, FUR_W) + stroke("M-66 -22 Q-60 0 -10 -6", FUR_WD, 18)
        hx, hy = 52, -36
    else:
        legs = "M-52 -46 V-8 M-26 -44 V-8 M32 -44 V-8 M56 -48 V-8" if pose == "stand" else "M-46 -48 L-84 -14 M-32 -44 L-52 -6 M36 -46 L62 -8 M48 -52 L94 -26"
        out = stroke("M-58 -76 Q-98 -92 -88 -120 Q-70 -134 -62 -114", FUR_WD, 18) + stroke(legs, FUR_WD, 21) + stroke(legs, FUR_W, 17)
        out += ell(0, -68, 70, 34, FUR_W)
        hx, hy = 58, -112
    if pose != "sleep":
        out += path(f"M{hx - 34} {hy + 28} Q{hx} {hy + 48} {hx + 34} {hy + 28} L{hx + 28} {hy + 44} L{hx + 4} {hy + 72} L{hx - 26} {hy + 46}Z", RED)
    return group(x, y, s, out + f'<g transform="translate({hx} {hy})">{dog_head(mood, look)}</g>', flip)


def eyes(gap: float, y: float, r: float, look: float, lift: float = 0) -> str:
    """Round white eyes with pupils looking left (-) or right (+), and up (lift < 0) or down."""
    return "".join(ell(a, y, r, r, "#fff") + ell(a + look, y + lift, r * .56, r * .56, INK) + ell(a + look + r * .2, y + lift - r * .22, r * .18, r * .18, "#fff") for a in (-gap, gap))


def monkey(x: float, y: float, s: float, mood: str = "happy", arms: Arms = ((-44, -52), (44, -52)), look: float = 0, sit: bool = False, rot: float = 0) -> str:
    """A Japanese monkey: pink face, thick grey-brown fur, only a stump of a tail."""
    out = ell(38, -30, 13, 9, APE_D)
    if sit:
        out += ell(-34, -16, 26, 17, APE_D) + ell(34, -16, 26, 17, APE_D) + ell(-46, -7, 17, 8, APE_F) + ell(46, -7, 17, 8, APE_F)
    else:
        out += stroke("M-18 -36 L-24 -10 M18 -36 L24 -10", APE_D, 21) + ell(-28, -6, 17, 8, APE_F) + ell(28, -6, 17, 8, APE_F)
    out += path("M-26 -112 Q-52 -60 -40 -22 Q0 -6 40 -22 Q52 -60 26 -112Z", APE) + ell(0, -56, 24, 32, "#D9CBB8")
    for sg, (hx, hy) in zip((-1, 1), arms):
        out += stroke(f"M{sg * 24} -96 Q{(sg * 24 + hx) / 2 + sg * 14:g} {(-96 + hy) / 2 + 8:g} {hx} {hy}", APE_D, 18) + ell(hx, hy, 10, 10, APE_F)
    h = "".join(ell(a * 42, 2, 12, 13, APE) + ell(a * 42, 2, 7, 8, APE_F) for a in (-1, 1)) + ell(0, 0, 43, 41, APE)
    h += path("M-13 -36 L-8 -54 L0 -42 L8 -54 L13 -36Z", APE)
    f = path("M0 -14 Q-10 -28 -26 -20 Q-38 -4 -26 14 Q-18 34 0 34 Q18 34 26 14 Q38 -4 26 -20 Q10 -28 0 -14Z", APE_F)
    f += ell(-22, 12, 6, 5, CHEEK, .5) + ell(22, 12, 6, 5, CHEEK, .5) + ell(-4, 9, 2, 3, "#8E4A48") + ell(4, 9, 2, 3, "#8E4A48")
    if mood == "sleep":
        f += stroke("M-19 -6 q6 6 12 0 M7 -6 q6 6 12 0", INK, 3.2) + stroke("M-6 21 q6 4 12 0", INK, 2.6)
    elif mood == "happy":
        f += stroke("M-19 -3 q6 -9 12 0 M7 -3 q6 -9 12 0", INK, 3.4) + path("M-12 17 Q0 20 12 17 Q8 30 0 30 Q-8 30 -12 17Z", "#7A2630")
    else:
        mouth = {"oh": ell(0, 23, 5.5, 7, "#7A2630"), "cross": stroke("M-8 25 q8 -6 16 0", INK, 2.8)}
        f += eyes(13, -5, 8.5, look * .5) + mouth.get(mood, stroke("M-8 21 q8 6 16 0", INK, 2.8))
    if mood == "cross":
        f += stroke("M-24 -20 L-8 -14 M24 -20 L8 -14", INK, 3.6)
    return group(x, y, s, out + f'<g transform="translate(0 -138)">{h}<g transform="translate({look} 0)">{f}</g></g>', rot=rot)


def pheasant(x: float, y: float, s: float, fly: bool = False, call: bool = False, flip: bool = False, asleep: bool = False, rot: float = 0) -> str:
    """A green pheasant in profile, facing right: red face, blue neck, long striped tail."""
    tail = path("M-30 -66 L-176 -70 L-186 -60 L-34 -40Z", "#C9A36A") + stroke("M-60 -66 l-4 20 M-84 -68 l-4 18 M-108 -69 l-3 15 M-132 -70 l-3 12 M-154 -70 l-2 10", "#6B4A32", 5)
    if fly:
        out = tail + path("M-12 -66 Q-60 -120 -50 -178 Q-34 -168 -26 -178 Q-14 -164 -2 -172 Q26 -120 24 -70Z", "#2E6F66")
    else:
        out = f'<g transform="rotate(-14 -30 -54)">{tail}</g>' + stroke("M-6 -20 V-3 h10 M12 -20 V-3 h10", "#B98A4A", 5)
    out += path("M-46 -56 Q-30 -88 14 -84 Q44 -74 40 -44 Q20 -14 -14 -20 Q-40 -30 -46 -56Z", "#3F9A74") + path("M14 -84 Q26 -112 46 -108 Q58 -84 42 -52 Q26 -58 14 -84Z", INDIGO)
    if fly:
        out += path("M-14 -62 Q-34 -128 4 -186 Q14 -172 26 -176 Q30 -160 42 -158 Q44 -96 22 -58Z", "#6FBF95") + stroke("M2 -80 Q-4 -124 12 -160 M14 -76 Q16 -112 28 -146", "#2E6F66", 4)
    else:
        out += path("M-40 -56 Q-18 -78 18 -62 Q8 -34 -20 -34 Q-38 -40 -40 -56Z", "#6FBF95") + stroke("M-26 -52 q14 8 28 -2 M-18 -44 q10 4 18 -2", "#2E6F66", 3.4)
    out += stroke("M34 -128 L18 -140", INDIGO_D, 7) + ell(50, -118, 21, 19, "#2F7F72") + ell(56, -117, 13, 12, RED)
    out += path("M66 -130 L88 -122 L68 -118Z M66 -114 L82 -106 L64 -106Z" if call else "M67 -126 L88 -115 L66 -110Z", GOLD)
    out += stroke("M51 -118 q5 4 10 0", INK, 3) if asleep else ell(56, -119, 5.4, 5.4, "#fff") + ell(57.5, -119, 3, 3, INK)
    return group(x, y, s, out, flip, rot=rot)


# ---------------------------------------------------------------- the oni
ONI = {"red": ("#DB5548", "#B23E36", "#3A2A34"), "blue": ("#5C8FD0", "#416FAE", "#E58A3C"), "green": ("#7DB866", "#5B9648", "#8A3F2C"), "yellow": ("#F0C04C", "#CC9830", "#4E5B9A")}


def oni(x: float, y: float, s: float, kind: str, mood: str = "happy", arms: Arms = ((-74, -70), (74, -70)), look: float = 0, lift: float = 0, sit: bool = False, front: str = "", rot: float = 0) -> str:
    """A big round ogre about 235 units tall: curly hair, horns, tiger-stripe trousers.
    mood: happy (laughing), oh, smile or dizzy. lift: pupils up (-) or down (+)."""
    col, dark, _ = ONI[kind]
    if sit:
        out = stroke("M-34 -24 L-66 -10 M34 -24 L66 -10", GOLD, 34) + ell(-84, -12, 15, 17, col) + ell(84, -12, 15, 17, col)
    else:
        out = stroke("M-28 -44 V-12 M28 -44 V-12", col, 30) + ell(-33, -8, 24, 11, dark) + ell(33, -8, 24, 11, dark)
    out += path("M-46 -140 Q-78 -78 -56 -34 Q0 -18 56 -34 Q78 -78 46 -140Z", col) + ell(0, -84, 38, 30, "#FFFFFF", .16)
    out += path("M-64 -66 Q0 -46 64 -66 Q66 -38 54 -22 L6 -22 L0 -32 L-6 -22 L-54 -22 Q-66 -38 -64 -66Z", GOLD)
    out += stroke("M-52 -56 l8 14 M-32 -52 l4 14 M-10 -48 l2 10 M14 -48 l-2 12 M34 -52 l-4 14 M53 -56 l-9 14 M-44 -34 l6 8 M40 -34 l-6 8", "#5A3A2A", 5) + ell(0, -73, 3.4, 4.4, dark)
    for sg, (hx, hy) in zip((-1, 1), arms):
        out += stroke(f"M{sg * 44} -126 Q{(sg * 44 + hx) / 2 + sg * 18:g} {(-126 + hy) / 2 + 10:g} {hx} {hy}", dark, 25)
    out += front + "".join(ell(hx, hy, 15, 14, col) for hx, hy in arms)
    return group(x, y, s, out + f'<g transform="translate(0 -168)">{oni_head(kind, mood, look, lift)}</g>', rot=rot)


def oni_head(kind: str, mood: str, look: float, lift: float) -> str:
    col, dark, hair = ONI[kind]
    horns = [0] if kind == "blue" else [-26, 26]
    out = "".join(path(f"M{a - 12} -40 Q{a - 6 + a * .2:g} -64 {a + a * .4:g} -80 Q{a + 10} -60 {a + 12} -40Z", "#FFF3CF") + stroke(f"M{a - 7 + a * .1:g} -56 h{14}", "#D9B76A", 4) for a in horns)
    out += "".join(ell(a, b, 17, 16, hair) for a, b in ((-48, -8), (-44, -30), (-24, -42), (0, -46), (24, -42), (44, -30), (48, -8)))
    out += path("M-50 0 L-66 -10 L-58 18 L-46 16Z M50 0 L66 -10 L58 18 L46 16Z", col) + ell(0, 0, 50, 43, col)
    f = ell(-32, 14, 9, 7, CHEEK, .55) + ell(32, 14, 9, 7, CHEEK, .55) + ell(0, 8, 12, 9, dark)
    f += stroke("M-34 -28 L-12 -34 M34 -28 L12 -34" if mood == "oh" else "M-34 -26 q12 -9 22 -1 M12 -27 q10 -8 22 1", hair, 7)
    if mood == "happy":
        f += stroke("M-28 -6 q9 -10 18 0 M10 -6 q9 -10 18 0", INK, 4)
        f += path("M-24 19 Q0 25 24 19 Q20 40 0 40 Q-20 40 -24 19Z", "#7A2630") + path("M-19 32 l4 -11 l5 12Z M10 33 l5 -12 l4 11Z", "#fff")
    elif mood == "dizzy":
        f += stroke("M-28 -15 L-13 -7 L-28 1 M28 -15 L13 -7 L28 1", INK, 4) + ell(0, 29, 8, 9, "#7A2630")
    else:
        f += eyes(19, -7, 11.5, look * .5, lift)
        f += ell(0, 29, 8, 9, "#7A2630") if mood == "oh" else stroke("M-16 23 q16 11 32 0", INK, 3.4) + path("M-13 25 l3 -10 l5 12Z M5 27 l5 -12 l3 10Z", "#fff")
    return out + f'<g transform="translate({look} 0)">{f}</g>'


# ---------------------------------------------------------------- props
PEACH_CUT = "M0 -112 Q14 -90 54 -80 Q114 -52 106 14 Q92 86 0 92 Q-92 86 -106 14 Q-114 -52 -54 -80 Q-14 -90 0 -112Z"


def peach(x: float, y: float, s: float, rot: float = 0, leaves: bool = True) -> str:
    out = path("M-20 84 Q-80 60 -128 92 Q-80 122 -14 92Z", LEAF_D) + path("M20 84 Q76 54 126 80 Q86 120 14 92Z", LEAF) if leaves else ""
    out += path(PEACH_CUT, PEACH)
    out += path("M2 -102 Q16 -84 52 -76 Q106 -48 100 14 Q88 80 6 88 Q64 10 2 -102Z", "#F18F84", flat=True) + ell(-56, -20, 22, 34, "#FFE3D2", .55)
    return group(x, y, s, out + stroke("M0 -106 Q64 10 4 88", PEACH_D, 5), rot=rot)


def peach_half(x: float, y: float, s: float, flip: bool = False) -> str:
    out = path("M0 -112 Q-14 -90 -54 -80 Q-114 -52 -106 14 Q-92 86 0 92Z", PEACH) + path("M0 -112 Q40 -66 38 0 Q34 74 0 92 Q-34 74 -38 0 Q-40 -66 0 -112Z", FLESH) + ell(0, 2, 17, 32, "#E98B72")
    return group(x, y, s, out, flip, rot=20 if flip else -20)


def dumplings(pts: list, r: float = 11) -> str:
    return "".join(ell(a, b, r, r, "#D9B65C") + ell(a - .6, b - 1.4, r - 1.2, r - 1.6, MILLET) + ell(a - r * .3, b - r * .4, r * .3, r * .22, "#fff", .8) for a, b in pts)


def sandal(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    return group(x, y, s, ell(0, 0, 27, 14, STRAW_D) + ell(0, -2, 25, 12, STRAW) + stroke("M12 -2 L-4 -10 M12 -2 L-4 6", RED, 4), shadow=False, rot=rot)


def pot(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, stroke("M-34 -50 Q0 -92 34 -50", "#33303A", 6) + path("M-42 -52 H42 Q48 -4 20 0 H-20 Q-48 -4 -42 -52Z", "#55515E") + ell(0, -52, 42, 9, "#33303A"))


def drum(x: float, y: float, s: float = 1) -> str:
    """A taiko drum on its side, skin towards us."""
    studs = "".join(ell(a, b, 3, 3, GOLD) for a, b in ((-45, 0), (45, 0), (0, -45), (0, 45), (-32, -32), (32, -32), (-32, 32), (32, 32)))
    return group(x, y, s, ell(0, 0, 50, 50, "#9C4A32") + ell(0, 0, 41, 41, CREAM) + studs + ell(0, 0, 12, 12, PEACH_D))


def bundle(x: float, y: float) -> str:
    """A long bundle of cut grass lying sideways, with ragged ends."""
    rows = [(-28, 150, 168, LEAF_D), (-14, 176, 154, "#6FA35C"), (0, 160, 184, LEAF_D), (14, 182, 160, "#8CBF6E"), (28, 150, 172, "#6FA35C")]
    return group(x, y, 1, "".join(stroke(f"M{-a} {dy * 1.3:g} Q-80 {dy} 0 {dy} Q80 {dy} {b} {dy * 1.3:g}", c, 17) for dy, a, b, c in rows)
                 + stroke("M-120 -22 L-186 -44 M120 -20 L190 -42 M-120 20 L-188 48 M120 22 L186 46 M-60 -6 H40 M-30 20 H70", "#A7D08A", 5))


def bag(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M-22 -22 Q-34 16 -18 20 H18 Q34 16 22 -22 Q0 -14 -22 -22Z", INDIGO) + path("M-22 -22 L-28 -38 L-10 -30 L0 -40 L10 -30 L28 -38 L22 -22Z", INDIGO_L) + stroke("M-20 -22 H20", GOLD, 5), shadow=False)


def boat(x: float, y: float, s: float, sail: bool = True, rot: float = 0) -> tuple[str, str]:
    """A small wooden boat as (behind the crew, in front of the crew); origin at the middle of the keel."""
    back = path("M-180 -66 Q0 -40 196 -86 L176 -40 H-160Z", WOOD_D)
    if sail:
        back += stroke("M-10 -40 V-330", WOOD_D, 12) + path("M-120 -316 H104 Q88 -230 104 -136 H-120 Q-136 -230 -120 -316Z", CREAM)
        back += stroke("M-128 -318 H112", WOOD_D, 10) + group(-10, -246, .4, path(PEACH_CUT, PEACH) + stroke("M0 -106 Q64 10 4 88", PEACH_D, 8), shadow=False)
    hull = path("M-206 -76 Q-160 -46 0 -46 Q160 -46 226 -104 Q206 -16 150 0 H-140 Q-190 -16 -206 -76Z", WOOD) + stroke("M-186 -44 Q0 -22 196 -50 M-164 -20 Q0 -8 176 -22", WOOD_D, 4)
    return group(x, y, s, back, rot=rot), group(x, y, s, hull, rot=rot)


# ---------------------------------------------------------------- places
def pine(x: float, y: float, s: float = 1) -> str:
    out = stroke("M0 0 Q-22 -70 6 -120 Q30 -160 10 -214 M2 -114 Q-40 -130 -66 -134 M12 -160 Q50 -170 70 -174", WOOD_D, 15)
    pads = ((-72, -146, 52, 22), (74, -186, 52, 22), (8, -222, 62, 28), (-8, -96, 40, 17))
    return group(x, y, s, out + "".join(ell(a, b, rx, ry, PINE) + ell(a - 6, b - 6, rx * .7, ry * .5, "#5C9A7C", .6) for a, b, rx, ry in pads))


def mountain(x: float, y: float, s: float = 1) -> str:
    out = path("M-230 0 Q-90 -90 -36 -190 H36 Q90 -90 230 0Z", "#7F9CC4") + path("M0 -190 H36 Q90 -90 230 0 H40Z", "#6C88B4", flat=True)
    return group(x, y, s, out + path("M-36 -190 H36 Q50 -160 66 -138 L36 -150 L14 -126 L-10 -150 L-36 -128 L-64 -140 Q-46 -166 -36 -190Z", "#fff"))


def grass(far: str = "#A9CFA8", near: str = LEAF, y: float = 420) -> list:
    return [torn(f"M-20 {y - 50} Q160 {y - 110} 360 {y - 58} Q560 {y - 116} 820 {y - 60} V640 H-20Z", far), torn(f"M-20 {y} Q220 {y - 34} 430 {y - 4} Q640 {y + 22} 820 {y - 14} V640 H-20Z", near)]


def road(y: float = 500) -> str:
    return path(f"M-10 {y + 14} Q220 {y - 14} 420 {y + 10} Q620 {y + 30} 810 {y} V{y + 92} Q620 {y + 120} 420 {y + 104} Q220 {y + 80} -10 {y + 100}Z", "#EFD9AE")


def ripples(pts: list, w: float = 4) -> str:
    return stroke(" ".join(f"M{a} {b} q14 -12 28 0 t28 0 t28 0" for a, b in pts), "#FFFFFF", w, .7)


def scales(y0: float, rows: int) -> str:
    """The Japanese overlapping-wave pattern, printed on the water."""
    d = "".join(f"M{x - r} {y0 + j * 26} a{r} {r} 0 0 1 {2 * r} 0 " for j in range(rows) for x in range(-20 + (j % 2) * 40, 841, 80) for r in (38, 26, 14))
    return stroke(d, "#FFFFFF", 2.6, .36)


def stars(pts: list) -> str:
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in pts)


def house(x: float, y: float, s: float = 1, lit: bool = False) -> str:
    """A thatched farmhouse with paper sliding doors and a wooden veranda."""
    pane = "#FFDD8A" if lit else CREAM
    out = rect(-130, -130, 260, 112, "#C79A6E") + rect(-84, -118, 168, 98, pane) + stroke("M-84 -118 H84 V-22 H-84Z M0 -118 V-22", WOOD_D, 6) + stroke("M-42 -118 V-22 M42 -118 V-22 M-84 -86 H84 M-84 -54 H84", WOOD_D, 2.6)
    out += rect(-150, -22, 300, 13, WOOD_D) + stroke("M-130 -8 V0 M0 -8 V0 M130 -8 V0", WOOD_D, 9)
    out += path("M-176 -112 Q-104 -160 -76 -236 H76 Q104 -160 176 -112 Q0 -126 -176 -112Z", STRAW) + stroke("M-130 -128 L-68 -220 M-80 -132 L-42 -224 M-28 -134 L-14 -226 M28 -134 L14 -226 M80 -132 L42 -224 M130 -128 L68 -220", STRAW_D, 3.4)
    return group(x, y, s, out + path("M-88 -230 H88 L78 -254 H-78Z", WOOD_D))


def room(pane: str = CREAM) -> list:
    """Inside the farmhouse: earth-coloured wall, sliding paper doors, wooden floor."""
    out = [rect(-10, -10, 820, 460, "#E2BE93"), rect(-10, 0, 820, 34, WOOD_D), rect(250, 76, 330, 360, pane), stroke("M250 76 H580 V436 H250Z M415 76 V436", WOOD_D, 10)]
    out.append(stroke("M305 76 V436 M360 76 V436 M470 76 V436 M525 76 V436 M250 166 H580 M250 256 H580 M250 346 H580", WOOD_D, 3.4))
    return out + [rect(-10, 430, 820, 190, "#C28E61", shadow=True), stroke("M0 486 H800 M0 546 H800", "#9A6B46", 4)]


def eave(x: float, y: float, w: float, h: float) -> str:
    """A tiled castle roof with turned-up corners; (x, y) is the middle of its lower edge."""
    out = path(f"M{x - w} {y - 12} Q{x - w * .7:g} {y - 8} {x - w * .56:g} {y - h} H{x + w * .56:g} Q{x + w * .7:g} {y - 8} {x + w} {y - 12} Q{x + w * .8:g} {y + 8} {x} {y + 6} Q{x - w * .8:g} {y + 8} {x - w} {y - 12}Z", "#3B4A72")
    return out + stroke(" ".join(f"M{x + k * w * .1:g} {y - h + 6} L{x + k * w * .145:g} {y - 3}" for k in range(-5, 6)), "#66789F", 3)


def tower(x: float, y: float, s: float) -> str:
    out = rect(-96, -110, 192, 110, "#EFE6DA") + eave(0, -104, 134, 46) + rect(-66, -214, 132, 68, "#EFE6DA") + eave(0, -208, 100, 50)
    return group(x, y, s, out + rect(-48, -78, 26, 38, INDIGO_D) + rect(22, -78, 26, 38, INDIGO_D) + rect(-13, -196, 26, 32, INDIGO_D))


def wall(x: int, y: int, w: int, h: int) -> str:
    """A castle wall of big fitted stones; (x, y) is its top left corner."""
    out = rect(x, y, w, h, "#7C86A6")
    for j, yy in enumerate(range(y, y + h - 10, 44)):
        joints = " ".join(f"M{xx + (k % 3) * 8} {yy + 4} v{min(38, y + h - yy - 6)}" for k, xx in enumerate(range(x + 40 + (j % 2) * 34, x + w - 20, 74)))
        out += stroke(joints + (f" M{x + 4} {yy} H{x + w - 4}" if j else ""), "#5A6488", 4)
    return out + rect(x - 8, y - 14, w + 16, 20, "#3B4A72")


def gate(x: float, y: float, s: float) -> str:
    out = rect(-84, -160, 168, 160, "#5B3A2C") + rect(-74, -148, 72, 148, "#8E5A3C") + rect(2, -148, 72, 148, "#8E5A3C") + stroke("M-74 -112 H-4 M4 -112 H74 M-74 -44 H-4 M4 -44 H74", "#33384E", 13)
    out += "".join(ell(a, b, 4, 4, GOLD) for a in (-60, -38, -16, 16, 38, 60) for b in (-112, -44)) + ell(-14, -78, 8, 8, GOLD) + ell(14, -78, 8, 8, GOLD)
    return group(x, y, s, out + eave(0, -154, 118, 42))


def word(x: float, y: float, text: str, size: int = 44, col: str = INDIGO_D, rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF9EC" stroke-width="7" paint-order="stroke">{text}</text>')


def note(x: float, y: float, s: float) -> str:
    return group(x, y, s, stroke("M8 0 V-46 q4 14 20 18", INDIGO, 6) + ell(0, 0, 11, 8, INDIGO), rot=8)


def halo(x: float, y: float, col: str) -> str:
    """Soft rings of light around a point."""
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" opacity=".28"/>' for r in (470, 370, 280))


# ---------------------------------------------------------------- pages
svg(1, "Momotaro, the Peach Boy",
    "A boy in a coral kimono and a white headband stands in front of an enormous pink peach, holding up a round dumpling. A white dog and a grey-brown monkey stand beside him, and a green pheasant flies above.", PINKSKY,
    [halo(400, 330, "#FFF3D6"), *grass("#8CCBC4", TEAL, 440), scales(470, 6), torn("M-20 540 Q200 510 420 530 Q640 550 820 520 V640 H-20Z", LEAF), peach(400, 330, 2.0),
     folk(400, 580, 1.42, "momo", "happy", ((-46, -86), (50, -210))), dumplings([(471, 262)], 19), dog(156, 580, 1.1, "sit", "happy", 7), monkey(648, 580, 1.2, "happy", ((-44, -52), (54, -130)), -6), pheasant(150, 230, .95, True, True)])

svg(2, "Something in the river",
    "An old woman in an indigo kimono kneels by a teal river, washing a cloth. A huge pink peach comes floating down the water. Far off on a green hill, an old man cuts the grass.", MORNING,
    [sun(110, 84, 38), mountain(560, 300, 1.1), cloud(320, 90, .8), *grass("#B9D8A8", "#8FBF80", 330),
     folk(150, 330, .52, "pa", "smile", ((-46, -86), (56, -96)), 6, front=stroke("M58 -130 L52 -40", WOOD_D, 6) + stroke("M52 -40 Q76 -24 98 -36", "#8791A5", 8)), tufts([(214, 332), (240, 336), (264, 332), (90, 336)], LEAF_D, 4),
     torn("M-20 396 Q200 372 420 400 Q640 424 820 392 V640 H-20Z", TEAL), scales(436, 7), peach(230, 440, .82, -10, False), path("M118 494 Q230 470 350 494 Q350 540 236 540 Q124 536 118 494Z", TEAL, flat=True), ripples([(110, 498), (220, 510), (300, 492)]),
     torn("M430 640 Q470 540 620 520 Q720 508 820 512 V640Z", LEAF), folk(600, 580, 1.25, "ma", "smile", ((-62, -92), (-30, -86)), -7, sit=True, front=path("M-76 -96 Q-46 -108 -20 -92 L-34 -58 L-52 -66 L-70 -54Z", PEACH_L)),
     group(742, 584, 1.1, path("M-38 -40 Q-20 -66 0 -46 Q20 -70 38 -40Z", CREAM) + path("M-44 -40 H44 L34 0 H-34Z", STRAW_D) + stroke("M-40 -26 H40 M-37 -12 H37", STRAW, 5)), tufts([(500, 590), (680, 594)], LEAF_D)])

svg(3, "Come along, peach",
    "A close view: the old woman stands on the river bank, clapping her hands and singing with a smile, and the enormous pink peach floats up close to her.", DAY,
    [cloud(140, 90, .9), torn("M-20 250 Q200 210 420 240 Q640 260 820 226 V640 H-20Z", "#A9CFA8"), torn("M-20 320 Q200 296 420 318 Q640 336 820 310 V640 H-20Z", TEAL), scales(360, 10), peach(230, 380, 1.55, 8, False),
     path("M20 494 Q230 450 440 494 Q440 600 230 600 Q20 600 20 494Z", TEAL, flat=True), ripples([(30, 500), (140, 520), (270, 512), (350, 496), (190, 560)], 6), torn("M470 640 Q500 540 640 524 Q740 516 820 520 V640Z", LEAF),
     folk(622, 584, 1.9, "ma", "happy", CLAP, -7), "".join(note(*n) for n in ((470, 150, 1.1), (410, 90, .8), (350, 176, .9))), tufts([(520, 590), (740, 580)], LEAF_D)])

svg(4, "The peach wobbles",
    "Evening in a farmhouse with paper doors. The huge peach rocks on a low table. The old man in a mustard kimono and the old woman in indigo kneel on each side of it, eyes wide and mouths open.", PINKSKY,
    [*room("#FBC9A0"), folk(140, 570, 1.5, "pa", "oh", ((-52, -146), (52, -140)), 7, sit=True), folk(660, 570, 1.5, "ma", "oh", ((-52, -140), (52, -146)), -7, sit=True), stroke("M296 520 V566 M504 520 V566", WOOD_D, 16), rect(270, 500, 260, 20, WOOD_D, shadow=True), peach(400, 398, 1.12, 9),
     stroke("M262 330 q-18 26 -12 54 M240 342 q-14 20 -10 40 M540 330 q18 26 12 54 M562 342 q14 20 10 40", "#fff", 6), word(400, 236, "Wait!", 58, rot=-5)])

svg(5, "Out of the peach",
    "The peach has split in two, golden inside. Between the halves stands a laughing little boy with his arms in the air, and light shines out all round him. The old man and the old woman throw up their hands with joy.", PINKSKY,
    [rect(-10, -10, 820, 620, "#F2B78A"), halo(400, 380, FLESH), rect(-10, 500, 820, 120, "#C28E61", shadow=True), stroke("M0 550 H800", "#9A6B46", 4),
     peach_half(290, 420, 1.35), peach_half(510, 420, 1.35, True), folk(400, 560, 1.2, "baby", "happy", UP), folk(104, 584, 1.3, "pa", "happy", UP, 7), folk(696, 584, 1.3, "ma", "happy", UP, -7), word(400, 150, "POP!", 76, PEACH_D)])

svg(6, "Stronger and stronger",
    "Momotaro, now a big boy, holds a great bundle of grass over his head, with the old man sitting on top of it and laughing. A red beetle walks along the ground.", DAY,
    [sun(680, 90, 42), cloud(180, 100, .9), mountain(620, 380, .9), *grass(), house(120, 476, .95), folk(430, 232, .92, "pa", "happy", ((-58, -170), (58, -170)), sit=True), bundle(430, 252),
     stroke("M350 216 V288 M510 216 V288", STRAW, 13),
     folk(430, 580, 1.4, "momo", "happy", ((-54, -214), (54, -214))), group(640, 566, 1.3, stroke("M-14 -4 l-5 8 M0 -2 v9 M14 -4 l5 8", INK, 3) + ell(24, -8, 8, 8, INK) + ell(0, -9, 23, 15, RED) + stroke("M0 -22 V4 M29 -14 l8 -8", INK, 3) + ell(-10, -10, 3, 3, INK) + ell(10, -10, 3, 3, INK)), tufts([(90, 560), (260, 584), (740, 570)], LEAF_D)])

svg(7, "Tiptoe, tiptoe, crash",
    "Under a big round moon, three oni with horns and tiger-stripe trousers creep over a hill above two houses with lit windows. The blue one carries a pot, the green one a drum, and the yellow one a string of straw sandals.", NIGHT,
    [stars([(60, 60), (160, 130), (250, 50), (640, 60), (740, 120), (700, 210), (40, 200)]), ell(420, 170, 116, 116, "#FFF3C4"), torn("M-20 400 Q200 330 420 340 Q640 340 820 400 V640 H-20Z", "#3E5E86"),
     oni(150, 414, 1.02, "blue", "smile", ((-60, -76), (74, -122)), 7, front=pot(74, -38, .9)), oni(400, 386, 1.02, "green", "oh", ((-46, -96), (46, -96)), 7, front=drum(0, -88, .84)),
     oni(650, 410, 1.02, "yellow", "smile", ((-60, -76), (76, -150)), 7, front=stroke("M76 -150 V-60", WOOD_D, 5) + sandal(78, -124, .9, 10) + sandal(74, -98, .9, -10) + sandal(78, -72, .9, 8)),
     torn("M-20 480 Q200 440 420 466 Q640 490 820 450 V640 H-20Z", "#2C4A6E"), house(230, 600, .72, True), house(580, 604, .72, True)])

svg(8, "Hop, hop, hop",
    "Morning outside the farmhouse. The old man hops on one foot, wearing one straw sandal and holding out his arms, his other foot bare. Momotaro, who has only one sandal too, watches him with a hand on his chest.", MORNING,
    [cloud(620, 80, .8), *grass("#B9D8A8", LEAF, 430), house(180, 480, 1.2), road(490), pine(764, 440, .9), folk(360, 556, 1.35, "pa", "oh", ((-74, -128), (74, -138)), 5, shoes=(0, 1), rot=-6, lift=34), stroke("M350 580 q18 12 36 0 M356 594 q14 8 26 0", WOOD_D, 5), folk(600, 582, 1.45, "momo", "talk", ((-10, -122), (46, -86)), -7, shoes=(1, 0))])

svg(9, "Roll, roll, dumpling",
    "In the kitchen the old woman and Momotaro each roll one dumpling between their hands. Three more round yellow dumplings sit on a low table between them, with a bowl of millet and a blue bag on the floor in front.", MORNING,
    [*room(), rect(20, 120, 180, 14, WOOD_D), pot(70, 120, .8), group(150, 120, 1, path("M-26 -44 H26 L20 0 H-20Z", TEAL)), folk(160, 560, 1.62, "ma", "smile", ((-14, -122), (14, -112)), 7, sit=True, front=dumplings([(0, -117)], 11)), folk(640, 560, 1.62, "momo", "happy", ((-14, -112), (14, -122)), -7, sit=True, front=dumplings([(0, -117)], 11)),
     stroke("M306 480 V514 M494 480 V514", WOOD_D, 14), rect(284, 464, 232, 18, "#8E3F3A", shadow=True), dumplings([(346, 447), (400, 447), (454, 447)], 19), group(330, 588, 1.15, path("M-40 -34 H40 Q34 0 14 2 H-14 Q-34 0 -40 -34Z", TEAL_D) + ell(0, -34, 40, 10, MILLET)), bag(470, 562, 1.25)])

svg(10, "Wan wan!",
    "On a country road the white dog in a red neckerchief bounds out of the long grass, mouth open. Momotaro smiles and holds out a yellow dumpling to him. A blue bag hangs from his other hand.", DAY,
    [sun(90, 80, 38), mountain(330, 360, 1.0), cloud(620, 90, .9), *grass(), road(480), pine(70, 450, 1.05), path("M560 500 L580 340 L598 440 L620 316 L640 430 L668 322 L684 436 L716 306 L730 430 L764 330 L780 440 L820 340 V500Z", LEAF_D, True), dog(600, 548, 1.35, "run", "talk", 6, True),
     folk(250, 584, 1.5, "momo", "happy", ((-48, -80), (74, -112)), 7, shoes=(1, 0), front=bag(-50, -46, .9)), dumplings([(371, 404)], 15), tufts([(520, 590), (700, 594), (140, 590)], LEAF_D), word(620, 220, "Wan wan!", 50, rot=6)])

svg(11, "All elbows, all slobber",
    "The monkey hangs by one arm from a branch, holding a dumpling, and scowls down at the white dog, who scowls too. Momotaro stands beside them with his hands held up.", DAY,
    [cloud(120, 90, .8), *grass("#9CC7A0", "#76A873", 430), road(500), path("M730 640 Q700 400 740 200 Q700 120 560 118 Q420 112 320 134 Q420 84 560 86 Q700 60 760 -20 H840 V640Z", WOOD_D, True), *[ell(a, b, rx, ry, c) for a, b, rx, ry, c in ((330, 100, 80, 38, LEAF_D), (470, 60, 100, 46, PINE), (650, 30, 120, 50, LEAF_D), (780, 90, 90, 60, PINE))],
     monkey(560, 356, 1.25, "cross", ((-50, -46), (30, -194)), -7), dumplings([(498, 294)], 15), dog(440, 584, 1.2, "stand", "sly", 0), folk(170, 584, 1.45, "momo", "oh", ((-52, -132), (60, -130)), 6, shoes=(1, 0)), stroke("M420 330 l-16 14 l18 4 l-14 16 M640 440 l16 12 l-18 6 l14 14", RED, 6)])

svg(12, "Round and round",
    "The green pheasant flies after the dog, and the dog runs with its mouth open. The monkey rolls on its back, laughing. Momotaro kneels in the middle, holding out a dumpling.", PINKSKY,
    [mountain(140, 360, .8), sun(670, 130, 46), *grass("#C9C98E", "#9DB673", 420), road(494), dog(640, 480, 1.05, "run", "oh"), pheasant(350, 300, 1.05, True, True, rot=10), folk(420, 590, 1.4, "momo", "talk", ((-60, -96), (46, -86)), -5, sit=True, front=dumplings([(-62, -110)], 12)), monkey(210, 520, 1.1, "happy", ((-60, -120), (60, -120)), sit=True, rot=-78),
     "".join(path(f"M{a} {b} q14 -16 30 -10 q-6 16 -30 10Z", "#6FBF95") for a, b in ((230, 190), (490, 220), (560, 260)))])

svg(13, "The boat won't budge",
    "On a beach, the dog pushes at one end of a wooden boat and the monkey pushes at the other end. The pheasant stands on the boat with its beak open. Momotaro watches from behind and scratches his head.", DAY,
    [cloud(160, 80, .9), cloud(560, 60, .7), torn("M-20 250 Q200 240 420 250 Q640 258 820 246 V640 H-20Z", TEAL), scales(290, 5), torn("M-20 410 Q220 380 430 402 Q640 420 820 390 V640 H-20Z", "#F1DBAB"), ell(400, 568, 210, 12, "#D9BC82"),
     folk(330, 520, 1.15, "momo", "smile", ((-46, -86), (36, -206)), 4, shoes=(1, 0)), *boat(400, 570, 1.0, False), pheasant(500, 506, .9, False, True, True), dog(108, 580, 1.12, "stand", "squint", 6), monkey(686, 580, 1.2, "cross", ((-66, -84), (-54, -58)), -8), stroke("M56 420 l-16 -12 M84 398 l-6 -18 M740 384 l14 -14 M758 408 l18 -6", "#fff", 6)])

crew_back, crew_front = boat(400, 530, 1.35, True, -2)
svg(14, "Four bits, four friends",
    "At sunset the little boat sails over dark teal waves with its cream sail full. Momotaro, the dog, the monkey and the pheasant sit together in it, and each has a small piece of dumpling.", PINKSKY,
    [ell(660, 290, 90, 90, "#FFE08A"), cloud(120, 110, .9, "#FFE9DC"), cloud(690, 80, .7, "#FFE9DC"), torn("M-20 330 Q200 318 420 332 Q640 342 820 326 V640 H-20Z", TEAL_L), crew_back, dog(238, 510, .92, "sit", "happy", 6), folk(370, 560, 1.12, "momo", "happy", ((-34, -112), (34, -112)), shoes=(1, 0)), monkey(506, 510, .98, "happy", ((-20, -78), (20, -78)), -6), pheasant(664, 446, .8, flip=True),
     dumplings([(332, 428), (506, 426)], 10), crew_front, dumplings([(238, 446), (591, 360)], 10), torn("M-20 500 Q100 474 220 500 Q340 526 460 498 Q580 472 700 500 Q780 516 820 496 V640 H-20Z", TEAL_D), scales(546, 3)])

svg(15, "Oni Island",
    "Behind a high stone wall with a big shut gate, three oni, blue, green and yellow, laugh out loud. The pheasant calls from the castle roof. Outside the wall stand Momotaro, the dog and the monkey, looking small.", STORMY,
    [cloud(130, 90, .9, "#F4EDF2"), torn("M-20 330 Q60 300 200 330 Q500 260 820 300 V640 H-20Z", "#56618A"), tower(520, 380, .95), pheasant(530, 146, .6, False, True, True), oni(310, 376, .9, "blue", "happy", ((-70, -70), (70, -168))), oni(520, 382, .9, "green", "happy", ((-44, -76), (44, -76))), oni(720, 376, .9, "yellow", "happy", ((-70, -168), (70, -70))),
     wall(230, 300, 600, 250), gate(540, 552, 1.28), torn("M-20 540 Q220 520 430 544 Q640 560 820 536 V640 H-20Z", "#8792B4"), folk(170, 578, .9, "momo", "oh", ((-46, -86), (54, -150)), 6, shoes=(1, 0)), dog(66, 580, .62, "sit", "oh", 6), monkey(280, 584, .66, "oh", look=6), word(126, 226, "HO HO HO!", 36, RED, -6)])

svg(16, "The little back door",
    "Round the back of the castle, the dog sniffs at a tiny wooden door at the foot of the wall. The monkey sits on top of the wall above it. Momotaro tiptoes behind the dog with a finger to his lips. Far off on the roof stands the pheasant.", STORMY,
    [torn("M-20 240 Q200 200 420 230 Q640 250 820 210 V640 H-20Z", "#7480AA"), tower(120, 300, .8), pheasant(130, 104, .5, False, True), wall(-20, 270, 860, 260), torn("M-20 520 Q220 500 430 520 Q640 536 820 512 V640 H-20Z", "#8FA38E"),
     group(640, 534, 1, rect(-52, -112, 104, 112, "#4A3227") + rect(-42, -102, 84, 102, "#9C6A45") + stroke("M-14 -102 V0 M14 -102 V0", WOOD_D, 4) + ell(30, -50, 6, 6, GOLD)), monkey(640, 290, 1.1, "smile", ((-56, -20), (52, -20)), -5, sit=True), dog(460, 578, 1.15, "stand", "smile", 8),
     folk(250, 584, 1.4, "momo", "smile", ((-60, -96), (24, -148)), 7, shoes=(1, 0)), stroke("M280 372 L266 348", SKIN, 12) + ell(284, 377, 13, 13, SKIN), stroke("M592 440 q-10 8 0 16 M578 432 q-16 14 0 30", "#fff", 5), tufts([(60, 584), (320, 590), (730, 584)], "#5E7A66"), word(420, 330, "Shhh!", 40, rot=-5)])

svg(17, "Bump, bump, bump",
    "In the castle yard three oni lie in a heap, the blue one on top, the green one in the middle and the yellow one underneath, with their eyes squeezed shut. The dog, the monkey, the pheasant and Momotaro shout and cheer around them.", DAY,
    [torn("M-20 210 Q200 190 420 206 Q640 220 820 196 V640 H-20Z", "#A9B3D2"), wall(-20, 170, 860, 200), torn("M-20 380 Q220 360 430 376 Q640 390 820 370 V640 H-20Z", "#EBD5AC"),
     oni(290, 528, .92, "yellow", "dizzy", ((-66, -90), (66, -90)), rot=88), oni(520, 418, .92, "green", "dizzy", ((-66, -90), (66, -90)), rot=-88), oni(300, 308, .92, "blue", "dizzy", ((-66, -90), (66, -90)), rot=86), burst(400, 150, 36, "#fff", 7),
     dog(104, 586, .95, "stand", "talk", 5), folk(612, 588, 1.05, "momo", "happy", UP, -6, shoes=(1, 0)), monkey(726, 590, 1.0, "happy", ((-52, -150), (52, -150)), -6), pheasant(150, 250, .95, True, True)])

svg(18, "The last dumpling",
    "The enormous red Oni King, nearly as tall as the picture, looks down at Momotaro with round eyes, one hand on his tummy. Momotaro stands small in front of him and holds the last yellow dumpling up high.", STORMY,
    [wall(-20, 190, 860, 330), torn("M-20 500 Q220 480 430 500 Q640 516 820 492 V640 H-20Z", "#EBD5AC"), oni(560, 594, 2.12, "red", "oh", ((-30, -80), (82, -66)), -8, 5), folk(190, 584, 1.12, "momo", "happy", ((-46, -86), (74, -196)), 7, shoes=(1, 0)), dumplings([(274, 344)], 19), burst(274, 344, 30, "#FFF7D6", 5),
     stroke("M400 392 q-18 16 0 32 M384 380 q-28 28 0 56", "#fff", 6)])

pile = "".join(sandal(a, b, 1.1, r) for a, b, r in ((-110, -70, 8), (-50, -66, -12), (10, -64, 10), (70, -68, -8), (120, -80, 12), (-84, -92, -14), (-22, -90, 6), (38, -92, -10), (90, -100, 8), (-50, -114, 10), (10, -116, -8), (60, -118, 12), (-14, -138, -6), (32, -140, 10)))
heap_back, heap_front = boat(590, 376, .95, False)
svg(19, "Everything goes back",
    "On the beach the big red Oni King holds a drum over his head, the blue oni carries a pot, and the green oni hands a straw sandal to Momotaro. Behind them a boat is piled high with sandals, and the yellow oni waves from it.", MORNING,
    [sun(110, 80, 38), cloud(560, 80, .8), torn("M-20 230 Q200 216 420 230 Q640 242 820 226 V640 H-20Z", TEAL), scales(270, 6), torn("M-20 420 Q220 390 430 410 Q640 428 820 400 V640 H-20Z", "#F1DBAB"),
     heap_back, oni(712, 352, .72, "yellow", "happy", ((-60, -90), (70, -200))), group(560, 376, .95, pile), heap_front,
     oni(290, 590, 1.4, "red", "happy", ((-46, -262), (46, -262)), 5, front=drum(0, -298, 1.0)), oni(90, 584, .88, "blue", "smile", ((-58, -76), (40, -84)), 6, front=pot(20, -58, 1.1)),
     oni(500, 588, .92, "green", "smile", ((-62, -70), (92, -110)), 7, front=sandal(112, -112, 1.0, -8)), folk(690, 588, 1.05, "momo", "happy", ((-66, -108), (46, -86)), -7, shoes=(1, 0))])

svg(20, "One for you",
    "Night outside the farmhouse, under a big moon. The old woman and the red Oni King sit side by side and roll dumplings. The old man stands by in both his sandals. The dog, the monkey and Momotaro have fallen asleep, and so has the pheasant, up on the roof.", NIGHT,
    [stars([(40, 60), (330, 50), (420, 130), (500, 60), (760, 60), (780, 210), (370, 210)]), ell(640, 130, 62, 62, "#FFF3C4"), torn("M-20 330 Q200 290 420 320 Q640 350 820 300 V640 H-20Z", "#3E5E86"), house(190, 436, 1.12, True), torn("M-20 430 Q220 410 430 426 Q640 440 820 416 V640 H-20Z", "#35596A"),
     folk(74, 584, 1.08, "pa", "smile", ((-40, -86), (40, -86)), 6), dog(206, 590, .92, "sleep", "sleep"), monkey(172, 548, .72, "sleep", ((-20, -30), (30, -24)), 4, sit=True), folk(384, 586, 1.2, "ma", "smile", ((-13, -122), (13, -112)), 7, sit=True, front=dumplings([(0, -117)], 11)),
     oni(560, 588, 1.3, "red", "smile", ((-20, -96), (20, -84)), -7, 3, sit=True, front=dumplings([(0, -92)], 13)), folk(740, 588, 1.1, "momo", "asleep", ((-16, -86), (16, -86)), -6, sit=True, rot=-5), pheasant(200, 158, .66, asleep=True)])
