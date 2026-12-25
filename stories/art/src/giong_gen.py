#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "Thánh Gióng".

Usage: python3 giong_gen.py <output-dir>

The cast is fixed: Gióng = red wrap, gold sash and red headband at every size (grey iron coat on pages 16 to 19);
Mother = plum wrap, grey bun; Father = blue wrap, grey beard; the messenger = ochre wrap, one feather, a bronze gong;
the king = long teal wrap and a fan of feathers; the raiders = dusty mauve with matching plain grey helmets.
The people and the woven basket are adapted from banhchung_gen.py, so the two Hùng-era books share a world.
"""
import sys
from functools import partial
from typing import NamedTuple

from paper import INK, burst, cloud, craft, ell, group, hair_back, hair_front, human_face, path, rect, stroke, sun, torn, tufts, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "giong")
SKIN, SKIN_D, HAIR, GREY = "#E9B68C", "#C98F63", "#2E2422", "#D5D0CC"
LEAF, LEAF_D, LEAF_L = "#5C9A45", "#33693A", "#A5C95A"
GOLD, GOLD_D, OCHRE, RED = "#F2C14A", "#C08A22", "#D9952F", "#C8402E"
IRON, IRON_D, IRON_L = "#71889B", "#465A6C", "#A9BCCA"
WOOD, WOOD_D, WOOD_L, RICE = "#A46B3F", "#69412A", "#D9AE74", "#FFFBEF"
FLAME = "#EE6A2C"
DAY = [(0, "#A9D3C4"), (1, "#FBF0CC")]
MORN = [(0, "#F6CF93"), (1, "#FDF3D3")]
DUSK = [(0, "#C9604A"), (1, "#F9D08A")]
NIGHT = [(0, "#1B2A4C"), (1, "#4B6D80")]
GREENS, OLIVES, DARKS = ("#7FB08A", "#94BD62", "#B5CC66"), ("#A98F58", "#B9A44E", "#CDB95E"), ("#2F5558", "#33624F", "#41744F")
DOWN, HOLD, UP = ((-44, -84), (44, -84)), ((-26, -92), (26, -92)), ((-60, -206), (60, -206))


class Look(NamedTuple):
    """What somebody always wears."""
    robe: str
    dark: str
    sash: str
    hat: str = ""
    hair: str = HAIR
    style: str = "bun"
    beard: str = ""
    long: bool = False
    plates: bool = False


GIONG = Look(RED, "#93291F", GOLD, "band")
KNIGHT = Look(IRON_L, IRON_D, RED, "band", plates=True)
MA = Look("#8C4A68", "#64314A", "#F0D9A8", hair=GREY)
PA = Look("#4D7391", "#34536C", "#F0D9A8", hair=GREY, beard=GREY)
ENVOY = Look(OCHRE, "#A66A1C", "#7A3B22", "feather")
KING = Look("#2F7F7C", "#1F5958", GOLD, "crown", style="short", beard=HAIR, long=True)
RAIDER = Look("#9A8AA0", "#6F6077", "#4F4459", "helm", style="short")
BARE = RAIDER._replace(hat="")
FOLK = [Look("#6C8C3C", "#4C6628", "#F0C9A0", "feather"), Look("#E08A7A", "#B35F52", "#FFF0D0"), Look("#4A6FA5", "#304E7C", GOLD, "feather"),
        Look("#E2A03C", "#AF7420", "#7A3B22"), Look("#4C9488", "#306A61", "#FFF0D0", "feather")]


# ---------------------------------------------------------------- people
def feather(x: float, y: float, rot: float, col: str, s: float = 1) -> str:
    return group(x, y, s, path("M0 0 Q-13 -30 0 -60 Q13 -30 0 0Z", col) + stroke("M0 0 V-46", INK, 1.6, .35), shadow=False, rot=rot)


def helmet(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    """A raider's plain round helmet; origin is the middle of its rim."""
    return group(x, y, s, path("M-37 0 Q-38 -46 0 -48 Q38 -46 37 0Z", "#8E949C") + stroke("M-41 0 H41", "#5E646D", 10) + ell(0, -48, 6, 6, "#5E646D"), shadow=False, rot=rot)


def headgear(kind: str, sash: str) -> str:
    if kind == "crown":
        cols = ("#FFFFFF", GOLD, LEAF)
        fan = "".join(feather(a * .42, -26, a, cols[i % 3], 1.05) for i, a in enumerate(range(-66, 67, 22)))
        return fan + stroke("M-32 -14 Q0 -30 32 -14", "#7A231B", 13)
    if kind == "feather":
        return feather(18, -22, 20, "#FFF6E0", .8) + stroke("M-32 -13 Q0 -28 32 -13", sash, 7)
    if kind == "band":
        return stroke("M-32 -13 Q0 -28 32 -13", RED, 8)
    return helmet(0, -12) if kind == "helm" else ""


def quiet_face() -> str:
    """Little Gióng before he talks: wide awake, with a small straight mouth."""
    out = "".join(ell(a, 10, 7, 5, "#F0705F", .4) + ell(a * .6, -2, 5, 5, INK) + ell(a * .6 + 1.5, -3.8, 1.6, 1.6, "#fff") for a in (-20, 20))
    return out + stroke("M-18 -13 q6 -4 12 0 M6 -13 q6 -4 12 0", HAIR, 2.6) + stroke("M-5 17 H5", "#8E3B33", 2.8)


def head(who: Look, mood: str = "smile", look: tuple = (0, 0)) -> str:
    """A head centred on (0, 0). look: where the face turns, each from -1 to 1 (right and down are +)."""
    out = hair_back(who.style, who.hair) + ell(-32, 2, 6, 8, SKIN) + ell(32, 2, 6, 8, SKIN) + ell(0, 0, 32, 32, SKIN) + hair_front(who.style, who.hair)
    face = quiet_face() if mood == "quiet" else human_face(mood, HAIR if who.hair == HAIR else "#8F8783")
    if who.beard:
        face = path("M-25 12 Q-22 38 0 50 Q22 38 25 12 Q14 24 0 11 Q-14 24 -25 12Z", who.beard) + face
    return out + f'<g transform="translate({look[0] * 8:g} {look[1] * 5:g})">{face}</g>' + headgear(who.hat, who.sash)


def figure(x: float, y: float, s: float, who: Look, mood: str = "smile", arms: tuple = DOWN, look: tuple = (0, 0),
           front: str = "", pose: str = "stand", rot: float = 0, hd: float = 1.16) -> str:
    """A person about 235 units tall. pose: stand, step (one foot out), run, ride (one leg over a horse) or sit (everything above the lap
    44 lower). arms and front use standing coordinates in every pose. hd: head size (bigger for a small child)."""
    legs, over, top = "", "", ""
    if pose == "sit":
        for d in ("M34 -34 Q78 -34 66 -15 Q30 -6 -22 -10", "M-34 -34 Q-78 -34 -66 -15 Q-30 -6 22 -10"):
            legs += stroke(d, SKIN_D, 21) + stroke(d, SKIN, 17)
        legs += "".join(ell(a, -5, 15, 8, SKIN_D) + ell(a, -6, 13, 6.5, SKIN) for a in (-32, 32))
    elif pose == "run":
        legs = stroke("M-14 -72 Q-30 -40 -62 -34 M14 -72 Q40 -50 46 -10", SKIN, 19) + ell(-70, -36, 9, 13, SKIN) + ell(54, -6, 16, 8, SKIN)
    elif pose == "step":
        legs = stroke("M-15 -72 V-12 M15 -72 Q44 -56 52 -14", SKIN, 19) + ell(-19, -5, 16, 8, SKIN) + ell(58, -5, 16, 8, SKIN)
    elif pose == "ride":
        over = stroke("M8 -66 Q40 -44 26 2", SKIN_D, 27) + stroke("M8 -66 Q40 -44 26 2", SKIN, 23) + ell(36, 10, 21, 10, SKIN)
    elif who.long:
        legs = ell(-17, -4, 16, 8, SKIN) + ell(17, -4, 16, 8, SKIN)
    else:
        legs = stroke("M-15 -72 V-12 M15 -72 V-12", SKIN, 19) + ell(-19, -5, 16, 8, SKIN) + ell(19, -5, 16, 8, SKIN)
    hem, hx = (-10, 50) if who.long else (-62, 42)
    top += rect(-9, -168, 18, 24, SKIN_D)
    top += path(f"M-28 -150 Q-38 -108 {-hx} {hem} Q0 {hem + 10} {hx} {hem} Q38 -108 28 -150 Q0 -158 -28 -150Z", who.robe)
    if who.plates:
        top += stroke("M-30 -134 q7 12 15 0 q7 12 15 0 q7 12 15 0 q7 12 15 0 M-34 -118 q8 12 17 0 q8 12 17 0 q8 12 17 0 q8 12 17 0 M-37 -86 q9 12 18 0 q9 12 19 0 q9 12 19 0 q9 12 18 0", IRON_D, 3)
    else:
        top += path("M-15 -153 L6 -126 L17 -153Z", SKIN) + stroke("M-18 -152 L26 -108", who.dark, 6)
    top += stroke(f"M{-hx + 3} {hem - 7} Q0 {hem + 3} {hx - 3} {hem - 7}", who.sash, 7) + stroke("M-34 -104 Q0 -96 34 -104", who.sash, 12) + stroke("M16 -98 L22 -72", who.sash, 9)
    for sgn, (ax, ay) in zip((-1, 1), arms):
        d = f"M{sgn * 27} -140 Q{(sgn * 27 + ax) / 2 + sgn * 13:g} {(-140 + ay) / 2 + 12:g} {ax} {ay}"
        top += stroke(d, who.dark if who.long else SKIN_D, 18) + stroke(d, who.robe if who.long else SKIN, 14.5)
        top += "" if who.long else ell(sgn * 27, -141, 14, 13, who.robe)
    top += f'<g transform="translate(0 {-150 - 33 * hd:g}) scale({hd:g})">{head(who, mood, look)}</g>'
    top += front + "".join(ell(a, b, 10, 10, SKIN) for a, b in arms)
    return group(x, y, s, legs + (f'<g transform="translate(0 44)">{top}</g>' if pose == "sit" else top) + over, rot=rot)


def lying(x: float, y: float, s: float, mood: str, look: tuple) -> str:
    """Little Gióng on his tummy, head on the left, turned to us; origin is the ground under his chest."""
    out = stroke("M96 -20 L150 -14 M92 -34 L140 -40", SKIN_D, 20) + ell(156, -18, 10, 14, SKIN) + ell(147, -44, 10, 14, SKIN)
    out += path("M-10 -4 Q-14 -58 40 -62 Q104 -64 112 -30 Q114 -4 90 -2Z", RED) + stroke("M66 -60 Q78 -32 68 -4", GOLD, 11)
    out += stroke("M-6 -20 Q-20 -4 -54 -8 M20 -16 Q10 0 -14 -6", SKIN, 17)
    return group(x, y, s, out + f'<g transform="translate(-22 -62) scale(1.45)">{head(GIONG, mood, look)}</g>')


# ---------------------------------------------------------------- the iron horse
def flame(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    """A tongue of fire pointing right."""
    out = path("M0 0 Q40 -52 96 -40 Q84 -28 98 -22 Q150 -40 204 -14 Q172 -6 178 6 Q200 14 214 30 Q150 40 96 30 Q90 40 76 42 Q30 34 0 0Z", FLAME)
    return group(x, y, s, out + path("M10 0 Q50 -28 86 -20 Q80 -10 92 -6 Q130 -10 150 4 Q120 20 80 14 Q40 18 10 0Z", GOLD, flat=True), shadow=False, rot=rot)


def horse(x: float, y: float, s: float = 1, pose: str = "stand", alive: bool = True, rider: str = "", rot: float = 0, flip: bool = False) -> str:
    """The iron horse in riveted plates, facing right, about 300 long. pose: stand or gallop. rider: drawn on its back."""
    far, near, hoof = {
        "stand": ("M-52 -100 V-14 M74 -100 V-14", "M-78 -104 V-14 M48 -104 V-14", ((-52, 0), (74, 0), (-78, 0), (48, 0))),
        "gallop": ("M-60 -104 Q-96 -70 -140 -66 M70 -108 Q120 -96 146 -62", "M-70 -100 Q-90 -56 -122 -28 M52 -100 Q104 -70 112 -30", ((-150, -56), (154, -48), (-130, -14), (116, -14))),
    }[pose]
    tail = "M-92 -150 Q-150 -170 -174 -120" if pose == "gallop" else "M-92 -150 Q-132 -140 -126 -70"
    out = stroke(tail, IRON_D, 24) + stroke(tail, IRON, 9) + stroke(far, IRON_D, 26) + "".join(rect(a - 17, b - 14, 34, 16, "#2F3D4B", 4) for a, b in hoof[:2])
    out += path("M34 -160 Q56 -236 98 -262 L150 -214 Q112 -172 98 -104Z", IRON) + ell(0, -128, 104, 50, IRON)
    out += "".join(path(f"M{a} {b} l-34 -8 l20 32Z", IRON_D) for a, b in ((92, -266), (74, -244), (58, -218), (46, -190)))
    out += stroke(near, IRON, 27) + "".join(rect(a - 18, b - 14, 36, 17, "#2F3D4B", 4) for a, b in hoof[2:])
    out += path("M96 -262 L98 -304 L118 -272Z M116 -266 L130 -304 L138 -264Z", IRON_D)
    out += path("M84 -254 Q100 -284 138 -272 L200 -232 Q214 -214 198 -200 Q178 -190 150 -204 L112 -208 Q80 -226 84 -254Z", IRON_L)
    out += stroke("M160 -254 Q150 -228 160 -204", IRON_D, 4) + ell(196, -219, 5, 4, INK)
    out += (ell(130, -246, 11, 11, GOLD) + ell(132, -245, 5.5, 6, INK) + ell(134, -248, 2, 2, "#fff") + stroke("M164 -210 Q180 -194 199 -206", INK, 4)) if alive else stroke("M121 -244 q10 7 20 0 M172 -204 H198", INK, 4)
    out += stroke("M-66 -164 Q-84 -128 -64 -92 M56 -170 Q74 -128 56 -86", IRON_D, 4) + "".join(ell(a, b, 3.6, 3.6, IRON_L) for a, b in ((-80, -148), (-84, -128), (-80, -108), (76, -148), (80, -128), (76, -108), (84, -204), (96, -186), (108, -196)))
    out += path("M-44 -178 Q0 -164 42 -178 L50 -118 Q0 -104 -50 -118Z", RED) + stroke("M-47 -124 Q0 -110 47 -124", GOLD, 6)
    return group(x, y, s, out + rider, flip, rot=rot)


def rider(who: Look, mood: str, arms: tuple, front: str = "", look: tuple = (.8, 0)) -> str:
    """Gióng on the horse's back, for horse(rider=...)."""
    return figure(0, -112, 1.05, who, mood, arms, look, front, "ride")


def iron_coat(x: float, y: float, s: float = 1) -> str:
    """The iron coat by itself; origin is the middle of its hem."""
    out = path("M-28 -88 L-58 -74 L-50 -48 L-36 -54 Q-34 -28 -42 0 Q0 10 42 0 Q34 -28 36 -54 L50 -48 L58 -74 L28 -88 Q0 -70 -28 -88Z", IRON_L)
    out += stroke("M-34 -60 q8 12 17 0 q8 12 17 0 q8 12 17 0 q8 12 17 0 M-35 -24 q9 12 18 0 q9 12 17 0 q9 12 17 0 q9 12 18 0", IRON_D, 3) + stroke("M-35 -40 Q0 -32 35 -40 M-39 -6 Q0 4 39 -6", RED, 8)
    return group(x, y, s, out)


def whip(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    """The iron whip: a long jointed rod, handle at the origin, pointing up."""
    return group(x, y, s, stroke("M0 26 V-12", RED, 13) + stroke("M0 -16 V-150", IRON_D, 11) + stroke("M-7 -40 H7 M-7 -68 H7 M-7 -96 H7 M-7 -124 H7", IRON_L, 6), rot=rot)


# ---------------------------------------------------------------- things
def grains(pts: list) -> str:
    return stroke(" ".join(f"M{a} {b} l6 {-4 if a % 4 else 3}" for a, b in pts), "#D9CFB2", 3)


def pot(x: float, y: float, s: float = 1, full: bool = True) -> str:
    """A round clay pot, 110 wide, heaped with rice or empty."""
    out = path("M-46 -74 Q-30 -116 0 -118 Q30 -116 46 -74Z", RICE) + grains([(-24, -88), (-6, -102), (12, -90), (22, -84)]) if full else ""
    out += path("M-46 -76 H46 Q74 -28 34 0 H-34 Q-74 -28 -46 -76Z", "#A9593A") + stroke("M-50 -76 H50", "#7F3E27", 11)
    return group(x, y, s, out + stroke("M-54 -40 l12 11 l12 -11 l12 11 l12 -11 l12 11 l12 -11 l12 11 l12 -11 l12 11", "#D58C5C", 4))


def basket(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    """A woven basket heaped with white rice."""
    out = path("M-60 -50 Q-40 -96 0 -98 Q40 -96 60 -50Z", RICE) + grains([(-30, -66), (-8, -82), (14, -70), (34, -62), (-12, -62)])
    out += path("M-66 -54 H66 L50 0 H-50Z", WOOD_L) + stroke("M-60 -36 H60 M-56 -18 H56 M-36 -50 L-30 -4 M-12 -50 L-10 -4 M12 -50 L10 -4 M36 -50 L30 -4", WOOD, 3) + stroke("M-66 -54 H66", WOOD, 9)
    return group(x, y, s, out, rot=rot)


def bowl(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    """A small bowl of rice, 64 wide; origin is its foot."""
    return group(x, y, s, path("M-26 -24 Q-14 -46 0 -46 Q14 -46 26 -24Z", RICE) + path("M-32 -26 H32 Q28 0 0 0 Q-28 0 -32 -26Z", "#3F78A8"), rot=rot)


def hen(x: float, y: float, s: float = 1, flip: bool = False, rot: float = 0) -> str:
    """A brown hen facing right."""
    out = stroke("M-6 -22 V-2 h10 M10 -22 V-2 h10", OCHRE, 5) + path("M-46 -78 Q-20 -52 14 -58 Q44 -50 34 -28 Q20 -12 -8 -14 Q-42 -18 -46 -78Z", "#A8603A")
    out += path("M-22 -46 Q0 -54 14 -38 Q-2 -22 -22 -46Z", "#7E4227") + stroke("M20 -44 L30 -74", "#B96D44", 20)
    out += path("M21 -90 l3 -13 l6 7 l5 -9 l4 9 l7 -4 l-3 12Z", RED) + ell(32, -78, 16, 16, "#B96D44") + path("M46 -82 L60 -76 L46 -70Z", GOLD) + ell(44, -64, 4, 6, RED) + ell(36, -81, 3.4, 3.4, INK)
    return group(x, y, s, out, flip, rot=rot)


def washing(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    """A bamboo pole with three pieces of washing on it, 200 long; origin is the middle of the pole."""
    out = path("M-86 0 H-40 V62 H-86Z", "#E08A7A") + path("M-24 0 H24 V48 H-24Z", "#F6E6BE") + path("M40 0 H86 V66 H40Z", "#4C9488")
    return group(x, y, s, out + stroke("M-100 0 H100", LEAF_D, 8), rot=rot)


def gong(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, stroke("M-16 -34 L0 -58 L16 -34", WOOD_D, 4) + ell(0, 0, 40, 40, "#B9852F") + ell(0, 0, 28, 28, "#D9A94C") + ell(0, 0, 11, 11, "#B9852F"))


# ---------------------------------------------------------------- places
def house(x: float, y: float, s: float = 1, lit: bool = False) -> str:
    """A little woven-bamboo house on short stilts under a big rounded thatch."""
    out = stroke("M-90 -46 V0 M-32 -46 V0 M32 -46 V0 M90 -46 V0", WOOD_D, 13) + rect(-104, -136, 208, 92, "#CFA45E")
    out += stroke(" ".join(f"M{a} -132 l18 18 l-18 18 l18 18 l-18 18" for a in range(-98, 90, 22)), "#A97C3B", 2.6, .7)
    out += rect(-24, -118, 48, 72, "#FFD36B" if lit else "#4A2E20") + rect(-114, -50, 228, 12, WOOD_D) + stroke("M-13 -40 L-18 0 M13 -40 L18 0 M-15 -26 H15 M-17 -11 H17", WOOD_L, 6)
    out += path("M-142 -112 Q-104 -214 -40 -236 Q0 -246 40 -236 Q104 -214 142 -112 L112 -122 L84 -108 L56 -122 L28 -108 L0 -122 L-28 -108 L-56 -122 L-84 -108 L-112 -122Z", "#B98B45")
    out += path("M0 -243 Q26 -242 40 -236 Q104 -214 142 -112 L112 -122 L84 -108 L56 -122 L28 -108 L0 -122Z", "#A0742F", flat=True)
    return group(x, y, s, out + stroke("M-52 -232 Q0 -250 52 -232", WOOD_D, 11) + stroke("M-40 -214 L-76 -140 M-14 -220 L-26 -140 M14 -220 L26 -140 M40 -214 L76 -140", "#7F5A24", 3, .6))


def bamboo(x: float, y: float, h: float, gold: bool = False, rot: float = 0) -> str:
    """One cane, h tall, with leaves near the top."""
    cane, joint, a1, a2 = (GOLD, GOLD_D, "#E2A92F", "#D08F24") if gold else ("#7DAE4C", LEAF_D, LEAF, LEAF_D)
    out = "".join(path(f"M0 {-b:g} Q{a * 34} {-b - 30:g} {a * 76} {-b + 6:g} Q{a * 34} {-b + 4:g} 0 {-b:g}Z", a1 if a > 0 else a2) for a, b in ((1, h * .58), (-1, h * .66), (1, h * .78), (-1, h * .86), (1, h - 6), (-1, h - 2)))
    return group(x, y, 1, out + stroke(f"M0 0 Q5 {-h / 2:g} 0 {-h:g}", cane, 14) + stroke(" ".join(f"M-7 {-b} H9" for b in range(36, int(h), 44)), joint, 3), rot=rot)


def clump(x: float, y: float, s: float = 1, gold: bool = False, roots: bool = False, rot: float = 0) -> str:
    """Five canes growing together, about 330 tall."""
    out = "".join(bamboo(a, 0, h, gold, r) for a, h, r in ((-34, 260, -12), (34, 270, 12), (-18, 310, -5), (18, 300, 6), (0, 330, 0)))
    if roots:
        out += ell(0, 4, 48, 22, "#7A5230") + stroke("M-32 14 q-8 14 -20 16 M-12 22 q-2 14 -10 20 M12 22 q4 14 12 18 M32 14 q8 12 20 14", "#5B3B22", 6)
    return group(x, y, s, out, rot=rot)


def hills(cols: tuple, y: float = 380) -> list:
    """Three torn banks of rice field, far to near."""
    a, b, c = cols
    return [torn(f"M-20 {y} Q140 {y - 70} 330 {y - 8} Q560 {y - 80} 820 {y - 16} V640 H-20Z", a), torn(f"M-20 {y + 60} Q240 {y + 26} 440 {y + 52} Q640 {y + 76} 820 {y + 40} V640 H-20Z", b),
            torn(f"M-20 {y + 128} Q220 {y + 104} 420 {y + 126} Q640 {y + 146} 820 {y + 112} V640 H-20Z", c)]


def peak(x: float, y: float, w: float, h: float, col: str) -> str:
    """A folded paper mountain, one side in shade."""
    return path(f"M{x - w} {y} Q{x - w * .4:g} {y - h * .5:g} {x} {y - h} Q{x + w * .4:g} {y - h * .5:g} {x + w} {y}Z", col, True) + path(f"M{x} {y - h} Q{x + w * .4:g} {y - h * .5:g} {x + w} {y} H{x + w * .2:g} Q{x + w * .16:g} {y - h * .5:g} {x} {y - h}Z", "#1B3B4A26", flat=True)


def hut(wall: str = "#D9B36C") -> list:
    """Inside the little house: a woven wall and a mat floor."""
    weave = " ".join(f"M{a} {b} h26 M{a + 26} {b + 18} h26" for b in range(20, 440, 36) for a in range(-10, 800, 52))
    return [rect(-10, -10, 820, 480, wall), stroke(weave, "#B98B45", 5, .45), stroke("M40 -10 V450 M760 -10 V450", LEAF_D, 26), stroke("M40 -10 V450 M760 -10 V450", "#8FB65A", 14),
            torn("M-20 446 H820 V640 H-20Z", "#C98F55"), stroke("M0 500 H800 M0 548 H800", "#A9713C", 3)]


def window(x: float) -> str:
    """A window with the morning sun in it."""
    return rect(x - 80, 70, 160, 130, "#FCE9B4") + sun(x, 136, 30) + stroke(f"M{x - 80} 70 H{x + 80} V200 H{x - 80}Z M{x} 70 V200", LEAF_D, 9)


def stars(pts: list) -> str:
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in pts)


def moon(x: float, y: float, r: float) -> str:
    return ell(x, y, r + 16, r + 16, "#FFF3C4", .2) + ell(x, y, r, r, "#FFF3C4")


def pond(x: float, y: float, s: float = 1, col: str = "#5FA9B8") -> str:
    """A pool in the shape of a hoofprint."""
    return group(x, y, s, path("M-60 8 Q-70 -26 0 -28 Q70 -26 60 8 Q46 24 22 14 Q0 4 -22 14 Q-46 24 -60 8Z", col) + stroke("M-30 -8 q10 -6 20 0 t20 0", "#E4F4F2", 3.4, .8), shadow=False)


def wind(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, stroke("M0 0 Q70 -26 140 -4 T280 -10 q30 -8 26 -30 q-14 -18 -26 0 M10 34 Q90 18 170 36 T300 28 M0 68 Q70 64 130 80 T260 74", "#FFFFFF", 9, .85), shadow=False)


def word(x: float, y: float, text: str, size: int = 44, rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="#8E2820" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


# ---------------------------------------------------------------- pages
CANES = group(92, -150, 1, clump(0, 10, .6), shadow=False, rot=24)
svg(1, "Thánh Gióng",
    "Gióng, a smiling young giant in an iron coat and red headband, gallops on a grey iron horse that breathes orange fire. He holds up a clump of green bamboo, and a big sun glows behind him.", MORN,
    [sun(330, 220, 170)] + hills(GREENS, 430) + [clump(40, 590, 1.0), house(716, 520, .6),
     horse(330, 580, 1.35, "gallop", rider=rider(KNIGHT, "happy", ((-34, -96), (94, -156)), CANES, (.5, 0))), flame(612, 288, .82, 8)])

svg(2, "Two bowls of rice",
    "An old woman in plum and an old man in blue with a grey beard sit on a mat outside their little bamboo house. Each of them holds a bowl of rice, and a brown hen stands near them.", DAY,
    [sun(690, 90, 40), cloud(470, 90, .8)] + hills(GREENS) + [house(186, 500, 1.3), clump(770, 480, .9), path("M330 548 H720 L770 598 H280Z", "#E3C27C", True), stroke("M320 562 H732 M304 580 H750", "#B98B45", 3),
     figure(430, 584, 1.12, MA, "sad", HOLD, (.9, 0), bowl(0, -88, .9), "sit"), figure(616, 584, 1.12, PA, "smile", HOLD, (-.9, 0), bowl(0, -88, .9), "sit"), hen(248, 584, .85)])

svg(3, "The footprint",
    "In a green field the old woman puts one bare foot into a footprint that is many times longer than she could ever make. She looks down at it with her mouth open in surprise.", MORN,
    [sun(110, 84, 40), cloud(560, 70, .8)] + hills(("#93BE8E", "#A7C768", "#A7C768"), 230) + [clump(740, 330, .7),
     path("M110 470 Q90 390 210 392 Q330 396 420 380 Q560 356 590 440 Q606 530 500 544 Q380 540 300 548 Q130 560 110 470Z", "#6E4A2B"), path("M130 474 Q116 408 214 408 Q330 412 424 396 Q548 378 572 446 Q582 520 496 530 Q380 526 298 534 Q146 542 130 474Z", "#8C6239", flat=True),
     "".join(ell(a, b, r + 8, r, "#6E4A2B") + ell(a, b + 3, r, r - 8, "#8C6239") for a, b, r in ((640, 384, 40), (690, 446, 27), (694, 498, 24), (676, 544, 22), (632, 578, 20))),
     figure(134, 504, 1.35, MA, "oh", ((-60, -112), (70, -120)), (.9, .9), pose="step"), tufts([(330, 580), (50, 560), (420, 580), (760, 420), (330, 350)], LEAF_D)])

svg(4, "A baby at last",
    "Inside the house, the old woman and the old man lean over a round basket. In it lies a baby with a red headband and wide, bright eyes.", MORN,
    hut() + [window(400),
     figure(176, 640, 1.75, MA, "happy", ((-40, -90), (62, -84)), (.9, .7), rot=5), figure(624, 640, 1.75, PA, "happy", ((-62, -84), (40, -90)), (-.9, .7), rot=-5),
     group(400, 590, 1, path("M-150 -92 H150 Q140 0 0 0 Q-140 0 -150 -92Z", WOOD_L) + stroke("M-140 -62 H140 M-124 -34 H124 M-90 -88 L-70 -10 M-30 -88 L-24 -4 M30 -88 L24 -4 M90 -88 L70 -10", WOOD, 4)
           + path("M-128 -92 Q-60 -160 0 -150 Q110 -160 130 -92Z", "#F6E6BE") + f'<g transform="translate(0 -142) scale(1.7)">{head(GIONG, "quiet", (0, -.6))}</g>' + path("M-128 -92 Q-64 -116 0 -88 Q64 -116 128 -92 Q100 -50 0 -48 Q-100 -50 -128 -92Z", RED) + stroke("M-152 -92 Q0 -62 152 -92", WOOD, 13))])

svg(5, "Not a word, not a laugh",
    "Little Gióng, in red, lies on a mat and watches quietly, not smiling. His father sits in front of him with a bowl upside down on his head and both hands by his ears, and a girl in pink holds up a hen.", DAY,
    [cloud(140, 90, .9)] + hills(GREENS, 340) + [house(700, 420, .8), path("M60 520 H440 L480 590 H20Z", "#E3C27C", True), stroke("M48 542 H452 M34 566 H466", "#B98B45", 3), lying(170, 572, 1.35, "quiet", (1, -.5)),
     figure(500, 590, 1.35, PA, "oh", ((-62, -186), (62, -186)), (-.9, .2), group(0, -224, 1.25, path("M-32 0 H32 Q28 -26 0 -28 Q-28 -26 -32 0Z", "#3F78A8"), shadow=False), "sit"),
     figure(690, 588, .82, FOLK[1], "happy", ((-34, -112), (20, -108)), (-.9, 0), hen(-6, -84, .95, True), hd=1.4)])

svg(6, "Tramp, tramp, tramp",
    "Under a red evening sky, five raiders in matching grey helmets march along a hill. They carry clay pots, a hen and a pole of washing. Far below them stands a small village.", DUSK,
    [sun(640, 120, 50), torn("M-20 330 Q200 270 420 310 Q620 340 820 280 V640 H-20Z", "#A05A4E"), torn("M-20 432 Q240 404 480 420 Q640 432 820 412 V640 H-20Z", "#8A6A4A"),
     *[figure(x, 440 - i % 2 * 8, .92, RAIDER, "grump", a, (-.8, 0), f, "run", -3) for i, (x, a, f) in enumerate((
         (96, HOLD, pot(0, -76, .62, False)), (250, ((-40, -110), (44, -84)), hen(-32, -92, .8, True)), (404, ((-40, -140), (40, -140)), ""), (556, ((-40, -140), (40, -140)), ""), (706, HOLD, pot(0, -76, .62)))) ],
     washing(480, 308, 1.12), torn("M-20 520 Q200 490 420 512 Q640 530 820 500 V640 H-20Z", "#6B7340"), house(140, 590, .36), house(270, 598, .32), house(560, 596, .36), clump(660, 600, .3), clump(60, 600, .28)])

svg(7, "Bong!",
    "The messenger, in ochre with a feather in his headband, strikes a round bronze gong. Three farmers look down at the ground, and somebody peeps out from behind a big clay pot.", DAY,
    [cloud(610, 80, .9)] + hills(OLIVES, 320) + [house(90, 420, .7), house(330, 390, .55), clump(770, 420, .8),
     figure(220, 580, 1.4, ENVOY, "talk", ((-58, -116), (62, -128)), (.9, 0), gong(-66, -62, 1.0) + stroke("M62 -128 L-10 -74", WOOD, 8) + ell(-14, -72, 11, 11, "#F6E6BE")), word(120, 250, "BONG!", 48, -10),
     figure(396, 510, .85, FOLK[0], "sad", HOLD, (.2, 1)), figure(492, 526, .85, FOLK[3], "sad", ((-44, -84), (30, -92)), (-.2, 1)), figure(588, 510, .85, FOLK[2], "sad", DOWN, (0, 1)),
     figure(708, 640, .95, FOLK[4], "oh", HOLD, (-.9, -.2)), pot(708, 604, 1.45, False)])

svg(8, "The very first words",
    "Little Gióng lies on his mat with his mouth open, talking. Behind him his mother stands with both hands on her cheeks, amazed. Through the doorway we see the messenger outside.", DAY,
    hut("#E0BC78") + [rect(556, 120, 160, 336, "#BFDCC6"), torn("M556 350 Q640 330 716 350 V456 H556Z", "#A7C768"), figure(636, 440, .9, ENVOY, "oh", ((-40, -84), (40, -100)), (-.9, 0), gong(-40, -50, .6)), stroke("M556 456 V120 H716 V456", WOOD_D, 16),
     figure(456, 548, 1.6, MA, "oh", ((-40, -172), (40, -172)), (-.6, .9)), path("M30 530 H560 L610 610 H-20Z", "#E9CE92", True), stroke("M14 556 H576 M-2 582 H592", "#B98B45", 3), lying(150, 592, 1.55, "talk", (.4, -.5))])

svg(9, "An iron horse, please",
    "Little Gióng sits up on his mat and points at a big thought bubble. In the bubble are an iron horse, an iron whip and an iron coat. The messenger sits in front of him with his mouth open.", MORN,
    hut() + [ell(330, 330, 13, 11, "#FFFDF6"), ell(356, 290, 20, 17, "#FFFDF6"), group(430, 150, 1, ell(-130, 10, 110, 84, "#FFFDF6") + ell(130, 10, 130, 90, "#FFFDF6") + ell(0, -20, 150, 104, "#FFFDF6") + ell(10, 40, 160, 74, "#FFFDF6")),
     horse(360, 226, .56, alive=False), whip(500, 212, .92, 8), iron_coat(596, 196, 1.1),
     path("M70 540 H400 L440 604 H30Z", "#E9CE92", True), figure(230, 592, 1.15, GIONG, "talk", ((-44, -84), (88, -196)), (.9, -.1), pose="sit", hd=1.6), figure(590, 600, 1.4, ENVOY, "oh", ((-50, -96), (56, -116)), (-.9, .2), pose="sit")])

svg(10, "Clang, clang, clang",
    "At night two blacksmiths swing hammers beside a glowing fire and a big, still iron horse. The king, in a teal robe and a fan of feathers, points at the horse.", NIGHT,
    [stars([(60, 60), (180, 40), (320, 90), (470, 40), (640, 80), (750, 50)]), torn("M-20 400 Q200 360 420 390 Q640 420 820 380 V640 H-20Z", "#3A4A58"), ell(300, 540, 170, 130, "#FF8A3A", .22), torn("M-20 500 Q300 480 820 500 V640 H-20Z", "#6B5244"),
     horse(318, 520, 1.12, alive=False), figure(690, 580, 1.25, KING, "talk", ((-74, -156), (44, -84)), (-.9, 0)),
     figure(104, 588, 1.05, FOLK[3], "happy", ((-30, -110), (72, -172)), (.9, 0), stroke("M72 -172 L104 -232", WOOD, 9) + group(106, -236, 1, rect(-28, -15, 56, 30, "#2F3D4B", 5), rot=28)),
     figure(522, 598, .95, FOLK[2], "talk", ((-72, -150), (30, -110)), (-.9, 0), stroke("M-72 -150 L-104 -200", WOOD, 9) + group(-106, -204, 1, rect(-28, -15, 56, 30, "#2F3D4B", 5), rot=-28)),
     group(300, 596, 1, stroke("M-60 -6 L58 -16 M-58 -16 L60 -6", WOOD_D, 14) + flame(-34, -10, .5, -84) + flame(6, -10, .62, -92) + flame(44, -10, .5, -98), shadow=False), burst(216, 342, 40, GOLD, 6), word(200, 190, "CLANG!", 54, -6)])

svg(11, "More rice, please",
    "Gióng, now as big as a grown-up, sits on the floor with a bowl and a spoon while threads fly from his bursting shirt. Three empty pots lie beside him, his father brings another full one, and his mother holds a needle and thread.", DAY,
    hut() + [window(626), figure(120, 570, 1.12, MA, "oh", ((-20, -100), (66, -150)), (.9, 0), stroke("M66 -150 l20 -30", "#8A97A3", 4) + stroke("M-20 -100 Q10 -60 40 -96 T66 -150", RED, 3)),
     figure(370, 596, 1.72, GIONG, "talk", ((-38, -86), (56, -150)), (.4, 0), bowl(-36, -90, .95) + stroke("M56 -150 L30 -152", WOOD, 7) + ell(24, -152, 11, 8, RICE) + stroke("M-34 -122 l-24 -12 M-37 -108 l-28 0 M36 -122 l26 -6 M38 -96 l28 8", GOLD, 4), "sit", hd=1.36),
     word(214, 230, "PING!", 46, -12), stroke("M250 262 q-14 8 -6 22 M520 300 q16 6 8 24 M200 300 q-12 4 -12 18", RED, 4), figure(660, 540, 1.2, PA, "smile", ((-40, -70), (40, -70)), (-.9, 0), pot(0, -46, .82)),
     pot(560, 596, .72, False), pot(650, 600, .72, False), pot(740, 596, .72, False)])

svg(12, "The whole village comes",
    "Gióng, bigger than any grown-up, sits by the lane with a pot of rice in his lap. Five neighbours walk towards him, each with a basket of rice on their head.", DUSK,
    [sun(520, 130, 54)] + hills(OLIVES, 340) + [house(700, 400, .6), house(540, 392, .5), clump(40, 470, 1.0), path("M-20 540 Q300 500 820 520 V596 Q300 590 -20 630Z", "#EBCB8C"),
     figure(176, 586, 1.72, GIONG, "happy", ((-46, -84), (46, -84)), (.8, .1), pot(0, -66, .8), "sit", hd=1.3),
     *[figure(388 + i * 90, 560 + i % 2 * 22, .74, FOLK[(i + 1) % 5], ("happy", "talk", "smile")[i % 3], ((-44, -238), (44, -238)), (-.9, 0), basket(0, -232, .78)) for i in range(5)]])

svg(13, "Bigger than the house",
    "Gióng is now a giant. He sits between two houses that come no higher than his chin, in a red shirt patched from blankets. A neighbour high on a ladder holds a shovel of rice to his open mouth, and two more bring baskets.", MORN,
    [cloud(90, 90, .9), cloud(690, 80, .8)] + hills(GREENS, 380) + [house(104, 500, .84), house(730, 470, .66),
     figure(380, 596, 2.35, GIONG, "oh", ((-46, -76), (46, -76)), (.9, .1), rect(-32, -132, 22, 22, "#4C9488", 2) + rect(6, -92, 24, 22, "#E2A03C", 2) + rect(-28, -92, 20, 20, "#8C4A68", 2) + stroke("M-32 -132 h22 v22 h-22Z M6 -92 h24 v22 h-24Z M-28 -92 h20 v20 h-20Z", "#FFF0D0", 2), "sit", hd=1.2),
     group(0, 0, 1, stroke("M650 596 L566 330 M694 590 L604 320", WOOD_D, 11) + stroke(" ".join(f"M{650 - i * 13} {570 - i * 42} L{690 - i * 14} {564 - i * 42}" for i in range(6)), WOOD, 9)),
     figure(612, 444, .72, FOLK[4], "happy", ((-66, -150), (-40, -108)), (-.9, 0), stroke("M20 -96 L-150 -178", WOOD, 9) + group(-168, -186, 1, path("M-34 -10 Q0 18 34 -4 L28 14 Q0 28 -30 10Z", WOOD_D) + path("M-34 -8 Q-10 -40 34 -4 Q0 16 -34 -8Z", RICE), shadow=False)),
     figure(100, 594, .66, FOLK[1], "happy", HOLD, (.9, -.9), basket(0, -96, .8)), figure(742, 596, .66, FOLK[2], "talk", HOLD, (-.9, -.9), basket(0, -96, .8))])

svg(14, "Heave, ho",
    "The messenger and three villagers pull a rope to drag a great iron horse along on wooden rollers. The iron coat hangs over its back. Far away on a mountain, a row of tiny raiders is coming.", DUSK,
    [cloud(140, 80, .8, "#FFE9C8"), peak(560, 380, 300, 250, "#9A6656"), *[figure(470 + i * 38, 262 - (1.9 - abs(i - 2.2)) * 32, .2, RAIDER, "grump", DOWN) for i in range(6)]] + hills(OLIVES, 390) + [
     "".join(ell(a, 574, 17, 17, WOOD) + ell(a, 574, 8, 8, WOOD_L) for a in (90, 150, 210, 270, 330)), rect(56, 540, 312, 18, WOOD_D, 6, True), horse(200, 542, 1.15, alive=False), iron_coat(196, 412, 1.15), whip(110, 536, .9, 88),
     stroke("M322 430 Q350 474 400 480", "#E9CE92", 8),
     *[figure(x, 588, .92, w, m, ((-44, -118), (16, -118)), (k, 0), stroke("M-58 -118 H64", "#E9CE92", 9)) for x, w, m, k in ((446, FOLK[0], "grump", .8), (540, FOLK[1], "talk", .8), (634, FOLK[3], "grump", .8), (728, ENVOY, "talk", -.8))]])

svg(15, "The big stretch",
    "Gióng stands up and stretches both arms high above the clouds. He towers over the little houses and the bamboo. Tiny villagers around his feet cheer, and his mother and father look up at him.", DAY,
    [sun(120, 110, 42)] + hills(GREENS, 460) + [house(130, 540, .5), house(690, 530, .5), clump(250, 540, .42), clump(770, 560, .45), cloud(610, 250, 1.1), figure(400, 584, 2.02, GIONG, "happy", ((-66, -262), (66, -262)), (0, -.3)), cloud(226, 300, 1.25), cloud(540, 380, .8),
     *[figure(x, 592, .33, w, m, a, (k, -1)) for x, w, m, a, k in ((180, FOLK[0], "happy", UP, .8), (230, FOLK[1], "oh", UP, .8), (282, MA, "oh", ((-34, -168), (34, -168)), .8), (516, PA, "happy", UP, -.8), (566, FOLK[2], "talk", UP, -.8), (616, FOLK[4], "happy", UP, -.8))]])

svg(16, "Gallopy, gallopy, gallop",
    "In his iron coat, Gióng rides the iron horse at full gallop, with the iron whip in his hand. The horse breathes a long orange flame. Behind them the bamboo has turned gold, and blue pools fill the hoofprints.", DUSK,
    [sun(140, 130, 50)] + hills(OLIVES, 400) + [clump(60, 500, 1.0, True), clump(196, 486, .8, True), pond(66, 566, .95), pond(200, 584, .8), pond(300, 556, .6),
     horse(390, 556, 1.24, "gallop", rider=rider(KNIGHT, "talk", ((-60, -196), (44, -88)), whip(-60, -196, .72, -34)), rot=-3), flame(640, 276, .74, 6), stroke("M130 400 H206 M96 440 H190 M150 360 H220", "#FFF6E2", 7, .8)])

svg(17, "Snap!",
    "Gióng, in his iron coat, stares at the broken stump of whip in his hand while the other half spins away. Three raiders in grey helmets grin up at him. A clump of bamboo grows close beside him.", DAY,
    hills(GREENS, 360) + [clump(728, 560, 1.35), figure(430, 742, 2.6, KNIGHT, "oh", ((-46, -84), (68, -196)), (.9, -.2), group(68, -196, .62, stroke("M0 36 V-12", RED, 13) + stroke("M0 -16 V-52", IRON_D, 11) + stroke("M-9 -52 l6 -10 l5 8 l7 -9", IRON_D, 5), shadow=False)),
     group(176, 200, 1.1, stroke("M0 -50 V50", IRON_D, 13) + stroke("M-8 -26 H8 M-8 2 H8 M-8 30 H8", IRON_L, 7), rot=58), stroke("M104 160 q-16 26 0 50 M240 250 q26 -8 28 -36", "#fff", 6, .9), word(190, 108, "SNAP!", 56, -8),
     *[figure(x, y, .72, RAIDER, m, a, (.9, -.8)) for x, y, m, a in ((50, 580, "happy", HOLD), (134, 596, "talk", ((-44, -84), (56, -170))), (218, 588, "happy", HOLD))]])

svg(18, "Swish!",
    "Gióng, in his iron coat, swings a whole clump of bamboo, roots and all. The wind of it sends four raiders tumbling head over heels, and their grey helmets fly off.", MORN,
    hills(GREENS, 400) + [ell(300, 566, 60, 17, "#6E4A2B"), wind(440, 380, 1.0),
     figure(140, 590, 1.9, KNIGHT, "talk", ((58, -108), (92, -132)), (.9, 0), group(74, -122, .66, clump(0, 14, 1.0, roots=True), shadow=False, rot=66)), word(338, 74, "SWISH!", 54, -5),
     figure(486, 548, .56, BARE, "oh", UP, rot=-70), figure(554, 430, .56, BARE, "oh", UP, rot=165), figure(640, 588, .56, BARE, "oh", UP, rot=50), figure(650, 420, .56, BARE, "oh", UP, rot=100),
     helmet(650, 90, .6, -30), helmet(748, 200, .6, 40), helmet(752, 330, .6, 120), helmet(300, 470, .6, 170)])

svg(19, "Home they ran",
    "Five raiders without helmets run away across the field, dropping pots and washing. Two brown hens chase them. On the hill behind, Gióng watches from his iron horse.", DUSK,
    [peak(150, 380, 190, 230, "#A9705C")] + hills(OLIVES, 380) + [horse(650, 392, .62, flip=True, rider=rider(KNIGHT, "smile", ((-40, -90), (44, -88)), "")),
     washing(700, 462, .6, 5), *[figure(x, y, .8, BARE, m, a, (-.9, 0), pose="run", rot=-8) for x, y, m, a in ((84, 540, "oh", UP), (184, 566, "sad", UP), (286, 536, "oh", ((-60, -190), (60, -120))), (390, 566, "oh", UP), (490, 538, "sad", ((-60, -120), (60, -190))))],
     hen(626, 560, 1.0, True, 6), hen(738, 584, 1.0, True, -4), pot(560, 592, .5, False), helmet(300, 566, .6, 170), helmet(66, 584, .6, 10)])

svg(20, "Up into the sky",
    "Gióng, in his red wrap again, rises through white clouds on the iron horse. His iron coat lies on top of a green mountain. Far below, his mother and father stand beside their house and wave.", MORN,
    [sun(706, 96, 48), peak(180, 640, 260, 330, "#6FA37C"), iron_coat(180, 344, .95), torn("M-20 560 Q300 530 480 548 Q660 520 820 540 V640 H-20Z", "#A7C768"),
     cloud(640, 400, 1.2, "#FFFFFF"), horse(420, 392, .94, "gallop", rider=rider(GIONG, "happy", ((-60, -180), (44, -88)), "", (.3, .6)), rot=-12), cloud(420, 432, 1.2, "#FFFFFF"), cloud(170, 130, .9, "#FFFFFF"),
     house(730, 578, .5), figure(556, 592, .5, MA, "happy", ((-58, -206), (44, -84)), (-.6, -1)), figure(634, 592, .5, PA, "happy", ((-58, -206), (44, -84)), (-.6, -1))])

svg(21, "The moon in every pond",
    "On a moonlit night a mother and a small boy sit on the grass beside a chain of ponds shaped like hoofprints. Golden bamboo leans over them. High in front of the moon, a tiny rider on a horse crosses the sky.", NIGHT,
    [stars([(60, 70), (170, 130), (270, 50), (350, 160), (690, 60), (750, 170), (660, 220)]), moon(500, 150, 92), horse(490, 200, .3, "gallop", rider=rider(GIONG, "happy", DOWN), rot=-8)] + hills(DARKS, 380) + [
     clump(70, 560, 1.15, True), clump(764, 500, .9, True), *[pond(x, y, s, "#7FB9C9") + ell(x + 10 * s, y - 6 * s, 15 * s, 8 * s, "#FFF3C4") for x, y, s in ((700, 576, 1.3), (560, 516, .95), (660, 462, .7), (560, 424, .5))],
     figure(270, 588, 1.3, FOLK[4]._replace(hat=""), "smile", ((-44, -84), (74, -104)), (.7, .3), pose="sit"), figure(400, 592, .86, FOLK[3]._replace(style="short"), "happy", HOLD, (-.4, 0), pose="sit", hd=1.4)])
