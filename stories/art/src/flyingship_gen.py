#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "The Flying Ship".

Usage: python3 flyingship_gen.py <output-dir>

The cast is fixed by hat and colour (see CAST): youngest = red shirt, fair hair, no hat; Listener = purple
pointed cap, big ears; Swift-Goer = yellow, white feather; Far-Thrower = blue, white fur hat, red ball;
Eater = orange, very round; Straw-Carrier = pale blue, straw hat; Stick-Carrier = green headscarf.
"""
import sys
from functools import partial

from paper import INK, cloud, craft, ell, group, hair_back, hair_front, human_face, path, rect, stroke, sun, torn, tufts, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "flyingship")
RED, RED_D, BLUE, BLUE_D, GOLD, GOLD_D = "#D8402F", "#A82A20", "#2456B0", "#183C80", "#F2B632", "#C48618"
BIRCH, BIRCH_D, WOOD, WOOD_D, WOOD_L = "#FBF6E9", "#D9CFBA", "#B4713C", "#7A4522", "#D39A5C"
CRUST, CRUST_D, SKIN, LEAF, STRAW = "#DE9A45", "#A9652A", "#F0C19C", "#4E9A57", "#F0CB5E"
DAY = [(0, "#6FB9E4"), (1, "#FDF1D2")]
DAWN = [(0, "#F4A48E"), (1, "#FFEBC2")]
GOLDEN = [(0, "#F6B45A"), (1, "#FFF0CC")]
NIGHT = [(0, "#142352"), (1, "#4C5CA0")]
Pt = tuple[float, float]
Hands = tuple[Pt, Pt]
DOWN: Hands = ((-48, -86), (48, -86))
OUT: Hands = ((-78, -128), (78, -128))
UP: Hands = ((-58, -214), (58, -214))
RAIL: Hands = ((-27, -100), (27, -100))
WAVE: Hands = ((-27, -100), (47, -196))


# ---------------------------------------------------------------- the cast
def fur_hat(col: str) -> str:
    return path("M-34 -14 Q-42 -56 -20 -58 Q0 -66 20 -58 Q42 -56 34 -14 Q0 -26 -34 -14Z", col) + stroke("M-20 -44 l4 8 M-4 -50 l3 8 M14 -46 l4 8 M-10 -32 l3 6 M8 -34 l3 6", BIRCH_D, 3)


def flat_cap(col: str, dark: str) -> str:
    return path("M-35 -12 Q-44 -46 0 -46 Q44 -46 35 -12 Q0 -26 -35 -12Z", col) + stroke("M-35 -13 Q0 -27 35 -13", dark, 7)


CROWN = path("M-32 -16 L-38 -58 L-18 -40 L0 -66 L18 -40 L38 -58 L32 -16 Q0 -28 -32 -16Z", GOLD) + ell(0, -36, 6, 6, RED) + ell(-19, -30, 4, 4, BLUE) + ell(19, -30, 4, 4, BLUE)
PURPLE_CAP = path("M-35 -10 Q-24 -46 14 -88 Q24 -46 35 -10 Q0 -26 -35 -10Z", "#7A4AA6") + stroke("M-34 -12 Q0 -27 34 -12", GOLD, 7)
FEATHER_CAP = flat_cap("#F0B51E", GOLD_D) + path("M16 -34 Q26 -78 60 -80 Q56 -46 24 -28Z", "#fff") + stroke("M20 -32 Q34 -56 54 -74", BIRCH_D, 2.5)
STRAW_HAT = path("M-24 -20 Q-24 -56 0 -56 Q24 -56 24 -20Z", STRAW) + path("M-50 -16 Q0 -36 50 -16 Q0 -4 -50 -16Z", "#E0B03E") + stroke("M-24 -25 Q0 -33 24 -25", "#5E9BC8", 6)
SPRIG = path("M10 -40 Q8 -66 30 -68 Q32 -46 10 -40Z", "#8CC65A") + path("M8 -40 Q-14 -50 -12 -68 Q8 -64 8 -40Z", "#A9D66E")
KOKOSHNIK = path("M-42 -2 Q-62 -52 0 -76 Q62 -52 42 -2Z", GOLD) + path("M-34 -10 Q-46 -46 0 -64 Q46 -46 34 -10Z", "#E9536A", flat=True) + "".join(ell(a, b, 4, 4, "#fff") for a, b in ((-28, -36), (-15, -48), (0, -54), (15, -48), (28, -36)))
MOUSTACHE = path("M0 9 Q-12 4 -27 15 Q-14 21 0 14 Q14 21 27 15 Q12 4 0 9Z", "#3A2A22")
BIG_BROWS = stroke("M-30 -8 Q-18 -20 -5 -10 M30 -8 Q18 -20 5 -10", "#fff", 11)
CAST: dict[str, dict] = {
    "youngest": dict(robe=RED, dark=RED_D, hair="#E8BC5A", legs="#4B5F8C", trim=GOLD),
    "listener": dict(robe="#8F5CBC", dark="#6A3F94", hair="#6B4A34", legs="#5A4B46", hat=PURPLE_CAP, trim=GOLD, ears=True),
    "swift": dict(robe="#F5C22F", dark=GOLD_D, hair="#8A4B2A", legs="#3D7F8C", hat=FEATHER_CAP, trim=RED),
    "far": dict(robe=BLUE, dark=BLUE_D, hair="#5B3724", style="braids", hat=fur_hat("#FFFDF6"), trim="#fff"),
    "eater": dict(robe="#EE8130", dark="#BC5A18", hair="#3A2A22", legs="#6B4630", hat=flat_cap("#EE8130", "#BC5A18") + MOUSTACHE, trim=BIRCH, wide=1.65),
    "straw": dict(robe="#BFE3F2", dark="#83B9D3", hair="#D98F45", legs="#7C8AA0", hat=STRAW_HAT, trim="#fff"),
    "stick": dict(robe="#3E8E52", dark="#286A3A", hair="#3E8E52", style="scarf", hat=SPRIG, trim=GOLD),
    "tsar": dict(robe="#8E1F4A", dark="#651232", hair="#8B8580", beard="#A8A29C", hat=CROWN, trim=GOLD),
    "princess": dict(robe="#1FA398", dark="#14766E", hair="#8A4B2A", style="braids", back=KOKOSHNIK, trim=GOLD),
    "old": dict(robe="#A99C8B", dark="#7F7364", hair="#EDEAE4", beard="#FFFFFF", hat=BIG_BROWS, trim="#6E6255"),
    "clever1": dict(robe="#51707C", dark="#38505A", hair="#4A3426", legs="#33303A", hat=fur_hat("#8C6A4E"), trim=GOLD),
    "clever2": dict(robe="#A85A78", dark="#7E3E58", hair="#4A3426", legs="#33303A", hat=fur_hat("#5C4636"), trim=GOLD),
}


def legs_of(col: str, pose: str) -> str:
    """Trousers and boots for each pose; the hips are at (-14, -80) and (14, -80)."""
    boot = "#5A3A28"
    if pose == "hop":  # one leg on the ground, the other tied up beside the head
        return (stroke("M10 -80 V-14", col, 22) + ell(12, -5, 17, 8, boot) + stroke("M-14 -84 L-76 -104 L-72 -168", col, 20)
                + ell(-72, -180, 10, 17, boot) + stroke("M-72 -176 Q-50 -168 -32 -184 M-80 -170 h17 M-80 -164 h17", BIRCH, 5))
    if pose == "run":
        return stroke("M-10 -84 L-72 -56 L-142 -78", col, 22) + ell(-152, -82, 9, 17, boot) + stroke("M10 -84 L84 -74 L142 -30", col, 22) + ell(154, -22, 18, 9, boot)
    if pose == "sit":  # sitting on the ground at y = -72
        return stroke("M-14 -84 L-66 -78 M14 -84 L66 -78", col, 24) + ell(-80, -84, 9, 17, boot) + ell(80, -84, 9, 17, boot)
    if pose == "stand":
        return stroke("M-14 -80 V-14 M14 -80 V-14", col, 22) + ell(-16, -5, 15, 8, boot) + ell(16, -5, 15, 8, boot)
    return ""


def folk(who: str, x: float, y: float, s: float, mood: str = "smile", arms: Hands = DOWN, pose: str = "stand", front: str = "",
         flip: bool = False, rot: float = 0, extra: str = "") -> str:
    """One of the CAST, about 230 units tall, facing us. pose: stand, hop, run, sit or bust (no legs, for windows
    and the ship). front: things held, drawn under the hands. extra: drawn on the head."""
    c = CAST[who]
    wide, trousers, style, hair = c.get("wide", 1), c.get("legs", ""), c.get("style", "short"), c["hair"]
    hem, hx = (-76, 40 * wide) if trousers or pose == "bust" else (-10, 50)
    out = legs_of(trousers, pose) if trousers else ("" if pose == "bust" else ell(-16, -4, 15, 7, "#5A3A28") + ell(16, -4, 15, 7, "#5A3A28"))
    mid, top = (hem - 150) / 2, 26 + (wide - 1) * 14
    side = 38 + (wide - 1) * 62
    out += path(f"M{-top:g} -150 Q{-side:g} {mid:g} {-hx:g} {hem} Q0 {hem + 10} {hx:g} {hem} Q{side:g} {mid:g} {top:g} -150 Q0 -160 {-top:g} -150Z", c["robe"])
    out += path(f"M{-top:g} -150 Q{-side:g} {mid:g} {-hx:g} {hem} Q{-hx * .7:g} {hem + 6} {-hx * .5:g} {hem + 6} Q{-side * .7:g} {mid:g} {-top * .5:g} -152Z", c["dark"], flat=True)
    out += stroke(f"M{-hx + 5:g} {hem - 7} Q0 {hem + 2} {hx - 5:g} {hem - 7}", c["trim"], 7) + stroke("M0 -152 V-126", c["trim"], 7)
    if wide == 1:
        out += stroke("M-34 -102 Q0 -96 34 -102", c["trim"], 6)
    out += rect(-8, -166, 16, 18, SKIN, 2) + f'<g transform="translate(0 -188)">{c.get("back", "")}{hair_back(style, hair)}</g>'
    for sgn, (ax, ay) in zip((-1, 1), arms):
        ex, ey, sx = (sgn * top + ax) / 2 + sgn * 12, (-140 + ay) / 2 + 10, sgn * (top - 2)
        out += stroke(f"M{sx:g} -140 Q{ex:g} {ey:g} {ax} {ay}", c["dark"], 19) + stroke(f"M{sx:g} -140 Q{ex:g} {ey:g} {ax} {ay}", c["robe"], 15)
    out += front + "".join(ell(ax, ay, 9.5, 9.5, SKIN) for ax, ay in arms)
    ear = (20, 24, 42) if c.get("ears") else (6, 8, 32)
    head = "".join(ell(a * ear[2], 0, ear[0], ear[1], SKIN) + (ell(a * 44, 1, 10, 14, "#DD9C7C") if c.get("ears") else "") for a in (-1, 1))
    head += ell(0, 0, 32, 32, SKIN) + hair_front(style, hair) + human_face(mood, "#6B4A34" if style == "scarf" else hair)
    if "beard" in c:
        drop = 92 if who == "old" else 58
        head += path(f"M-29 8 Q-34 {drop * .7:g} 0 {drop} Q34 {drop * .7:g} 29 8 Q16 14 0 13 Q-16 14 -29 8Z", c["beard"]) + ell(0, 22, 6, 5 if mood in ("oh", "talk", "happy") else 2.5, "#8E3B33")
    return group(x, y, s, out + f'<g transform="translate(0 -188)">{head}{c.get("hat", "")}{extra}</g>', flip, rot=rot)


# ---------------------------------------------------------------- the ship
FRIENDS = ["listener", "swift", "far", "eater", "straw", "stick"]


def crew(n: int, mood: str = "happy", captain: str = "happy", waving: str = "youngest") -> list:
    """The youngest and the first n friends, as (name, mood, hands)."""
    return [(w, captain if w == "youngest" else mood, WAVE if w == waving else RAIL) for w in ["youngest"] + FRIENDS[:n]]


def ship(x: float, y: float, s: float, aboard: list, flip: bool = False, rot: float = 0, step: float = 82, size: float = .86) -> str:
    """The flying ship, bow to the right, keel at (x, y), about 670 wide and 460 tall. aboard: from stern to bow."""
    out = stroke("M0 -110 V-452", WOOD_D, 15) + path("M4 -462 L74 -446 L4 -428Z", RED)
    out += path("M-158 -434 Q0 -416 158 -434 Q190 -350 150 -278 Q0 -254 -150 -278 Q-122 -352 -158 -434Z", BIRCH)
    out += path("M-158 -434 Q-122 -352 -150 -278 Q-122 -270 -92 -267 Q-66 -350 -96 -427Z", "#E9DFC9", flat=True)
    out += ell(12, -350, 40, 40, RED) + ell(12, -350, 25, 25, GOLD) + stroke("M12 -408 v10 M12 -302 v10 M-46 -350 h10 M60 -350 h10 M-29 -391 l7 7 M46 -316 l7 7 M53 -391 l-7 7 M-22 -316 l-7 7", RED, 6)
    out += group(112, -392, 1, rect(-22, -20, 44, 40, BLUE) + stroke("M-14 -26 v12 M0 -26 v12 M14 -26 v12 M-28 -8 h12 M-28 8 h12 M16 -8 h12 M16 8 h12", BIRCH, 3), shadow=False, rot=8)
    out += group(-94, -304, 1, rect(-20, -18, 40, 36, LEAF) + stroke("M-12 -24 v12 M4 -24 v12 M-26 0 h12 M14 0 h12 M-6 12 v12 M10 12 v12", BIRCH, 3), shadow=False, rot=-7)
    out += stroke("M-166 -436 Q0 -418 166 -436", WOOD_D, 10)
    base = -122 + 95 * size
    for i, (who, mood, arms) in enumerate(aboard):
        tiller = ""
        if i == 0:
            arms, tiller = ((-50, -124), arms[1]), stroke("M-64 -92 L-38 -160", WOOD_D, 10) + ell(-37, -163, 8, 8, GOLD)
        out += folk(who, -246 + i * step, base, size, mood, arms, "bust", front=tiller)
    out += path("M-336 -206 Q-306 -130 -206 -122 H206 Q300 -130 338 -214 Q352 -70 236 0 H-206 Q-324 -40 -336 -206Z", WOOD)
    out += stroke("M-316 -96 Q-270 -78 -200 -76 H220 Q290 -80 330 -110 M-296 -58 Q-250 -42 -200 -40 H230 Q270 -46 300 -62", WOOD_D, 4)
    out += stroke("M-326 -174 Q-290 -112 -206 -106 H206 Q290 -112 330 -180", BLUE, 17) + "".join(ell(a, -106, 5, 5, GOLD) for a in range(-200, 210, 40))
    out += stroke("M336 -206 Q366 -272 326 -280 Q296 -276 308 -250 Q320 -240 326 -254", GOLD, 15) + stroke("M-334 -198 Q-350 -230 -330 -240", GOLD, 15)
    out += path("M96 -88 Q-60 -122 -236 -56 Q-196 -48 -186 -24 Q-140 -34 -128 -4 Q-76 -20 -62 12 Q60 -2 96 -88Z", GOLD)
    out += path("M88 -82 Q-40 -106 -170 -58 Q-124 -54 -114 -34 Q-64 -44 -50 -18 Q44 -24 88 -82Z", BIRCH) + stroke("M62 -74 Q-40 -82 -112 -58 M56 -62 Q-10 -58 -56 -36", RED, 5)
    return group(x, y, s, out, flip, rot=rot)


# ---------------------------------------------------------------- places and props
def birch(x: float, y: float, s: float = 1, col: str = LEAF, night: bool = False) -> str:
    bark = "#AEB8D8" if night else BIRCH
    out = path("M-10 0 L-7 -170 H7 L11 0Z", bark) + stroke("M-7 -24 h8 M2 -52 h7 M-6 -84 h7 M1 -112 h6 M-5 -134 h6", INK, 4)
    return group(x, y, s, out + ell(-26, -168, 32, 38, col) + ell(28, -176, 32, 40, col) + ell(0, -212, 36, 42, col) + stroke("M-32 -170 q5 6 10 0 M20 -184 q5 6 10 0 M-6 -220 q5 6 10 0 M-6 -186 q5 6 10 0", "#fff", 3, .35))


def onion(x: float, y: float, s: float, col: str, stripe: str, wall: str = BIRCH, tall: float = 90) -> str:
    """A tower with an onion dome; (x, y) is the middle of its foot."""
    out = rect(-34, -tall, 68, tall, wall) + stroke(f"M0 {-tall + 34} v22", BLUE_D, 13) + rect(-41, -tall - 10, 82, 15, GOLD)
    dome = "M-38 0 Q-72 -48 -24 -84 Q-4 -98 0 -128 Q4 -98 24 -84 Q72 -48 38 0Z"
    out += f'<g transform="translate(0 {-tall - 8})">' + path(dome, col) + stroke("M-18 -2 Q-34 -46 -8 -88 M18 -2 Q34 -46 8 -88", stripe, 7) + stroke("M0 -124 V-140", GOLD, 5) + ell(0, -146, 8, 8, GOLD) + "</g>"
    return group(x, y, s, out)


def palace(x: float, y: float, s: float) -> str:
    out = onion(-120, 0, 1, BLUE, GOLD, tall=130) + onion(120, 0, 1, "#3A9C6A", BIRCH, tall=130) + onion(0, 0, 1.3, GOLD, RED, tall=140)
    out += rect(-180, -96, 360, 96, BIRCH) + stroke("M-176 -90 H176", RED, 11) + path("M-24 0 V-46 Q0 -76 24 -46 V0Z", RED_D)
    return group(x, y, s, out + stroke("M-140 -30 v-22 M-90 -30 v-22 M90 -30 v-22 M140 -30 v-22", BLUE_D, 18))


def window(x: float, sill: float, w: float, h: float, inside: str) -> str:
    """An arched palace window with somebody standing in it."""
    half = w / 2
    arch = f"M{x - half} {sill} V{sill - h + half * .7:g} Q{x} {sill - h - half * .5:g} {x + half} {sill - h + half * .7:g} V{sill}Z"
    return stroke(arch, RED, 26) + path(arch, "#3A2C5C") + inside + rect(x - half - 26, sill - 4, w + 52, 26, GOLD, shadow=True) + stroke(f"M{x - half - 12} {sill + 10} H{x + half + 12}", RED, 5)


def land(far: str = "#7DB88A", near: str = "#9FCB67", lift: float = 0) -> list:
    y = 430 - lift
    return [torn(f"M-20 {y - 40} Q160 {y - 110} 340 {y - 50} Q560 {y - 120} 820 {y - 56} V640 H-20Z", far), torn(f"M-20 {y + 14} Q240 {y - 24} 460 {y + 10} Q660 {y + 34} 820 {y - 2} V640 H-20Z", near)]


def road(y: float = 540) -> str:
    return path(f"M-10 {y} Q220 {y - 34} 420 {y - 10} Q620 {y + 14} 810 {y - 20} V{y + 40} Q620 {y + 66} 420 {y + 40} Q220 {y + 16} -10 {y + 50}Z", "#EBCF9A")


def blooms(pts: list) -> str:
    """Folk-painting flowers: five round petals and two leaves."""
    out = ""
    for x, y, c in pts:
        out += stroke(f"M{x} {y} v-18", "#2F7A43", 4) + path(f"M{x} {y - 2} q-16 -2 -16 -14 q14 0 16 14 q2 -14 16 -14 q0 12 -16 14Z", "#2F7A43")
        out += "".join(ell(x + a, y - 26 + b, 6, 6, c) for a, b in ((0, -8), (8, -2), (5, 7), (-5, 7), (-8, -2))) + ell(x, y - 26, 5, 5, GOLD)
    return out


def stars(pts: list) -> str:
    return "".join(path(f"M{x} {y - 9} L{x + 3} {y - 3} L{x + 9} {y} L{x + 3} {y + 3} L{x} {y + 9} L{x - 3} {y + 3} L{x - 9} {y} L{x - 3} {y - 3}Z", "#FFF1B8") for x, y in pts)


def flakes(pts: list, r: float = 11) -> str:
    k = r * .7
    return stroke(" ".join(f"M{x - r} {y} h{2 * r} M{x} {y - r} v{2 * r} M{x - k:g} {y - k:g} l{2 * k:g} {2 * k:g} M{x + k:g} {y - k:g} l{-2 * k:g} {2 * k:g}" for x, y in pts), "#fff", 3.4)


def word(x: float, y: float, text: str, size: int = 44, rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{RED_D}" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


def roll(x: float, y: float, s: float = 1, col: str = "#F8E3B4", cut: str = CRUST) -> str:
    return group(x, y, s, ell(0, 0, 24, 15, col) + stroke("M-9 -7 l4 9 M2 -8 l4 9", cut, 3.4), shadow=False)


def pie(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M-42 -20 H42 L32 6 H-32Z", BIRCH) + path("M-46 -18 Q-40 -46 0 -48 Q40 -46 46 -18 Q0 -8 -46 -18Z", CRUST) + stroke("M-14 -38 l6 12 M0 -40 v13 M14 -38 l-6 12", CRUST_D, 4))


def bundle(col: str, dark: str, tie: str, w: float = 7) -> str:
    """Sticks or straw tied in the middle, lying flat, centred on (0, 0), about 170 wide."""
    ends = ((-20, -12), (-12, -20), (-4, 2), (4, -6), (12, 18), (20, 10), (26, 24))
    return stroke(" ".join(f"M-84 {a} L84 {b}" for a, b in ends), dark, w + 4) + stroke(" ".join(f"M-82 {a - 1} L82 {b - 1}" for a, b in ends), col, w) + stroke("M0 -20 V26", tie, 11)


def chart(s: float = 1) -> str:
    return group(0, -118, s, path("M-58 -30 L-20 -38 L20 -30 L58 -38 V28 L20 36 L-20 28 L-58 36Z", "#FFF3D0") + stroke("M-46 14 Q-20 -24 4 2 T46 -16", RED, 4) + stroke("M-20 -36 V28 M20 -30 V34", BIRCH_D, 3), shadow=False)


def ball(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, ell(0, 0, 17, 17, RED) + stroke("M-14 -5 Q0 4 14 -5", GOLD, 5), shadow=False)


def trail(d: str) -> str:
    return f'<path d="{d}" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" stroke-dasharray="2 17"/>'


def cottage(x: float, y: float, s: float) -> str:
    out = rect(-110, -120, 220, 120, WOOD) + stroke("M-108 -96 H108 M-108 -72 H108 M-108 -48 H108 M-108 -24 H108", WOOD_D, 4)
    out += path("M-142 -108 L0 -226 L142 -108 L118 -100 L0 -198 L-118 -100Z", RED) + path("M-112 -106 L0 -198 L112 -106Z", WOOD_L) + ell(0, -142, 17, 17, BLUE) + ell(0, -142, 7, 7, GOLD)
    out += rect(28, -92, 56, 50, "#FFE9A8") + stroke("M56 -92 V-42 M28 -67 H84", BIRCH, 5) + rect(12, -92, 14, 50, BLUE) + rect(86, -92, 14, 50, BLUE) + rect(-76, -92, 58, 92, BLUE_D)
    return group(x, y, s, out)


# ---------------------------------------------------------------- pages
svg(1, "The Flying Ship",
    "A big wooden ship with a patched sail and a gold wing flies over the onion domes of a palace. Seven people ride in it: a fair-haired young man in a red shirt waves from the back, and six friends sit in a row in front of him.", DAY,
    [sun(96, 90, 46), cloud(690, 90, 1), cloud(120, 300, .8)] + land(lift=-70) + [birch(50, 600, .8), palace(610, 606, .58), birch(300, 610, .62, "#6FB35A"), birch(764, 612, .75, "#E8B23C"),
     ship(384, 424, .88, crew(6), rot=-4)])

svg(2, "The Tsar wants a ship",
    "In one arched window of a white palace a Tsar with a grey beard and a gold crown shouts, one arm stretched out. In the next window the Princess, in a tall pink and gold headdress, frowns.", DAY,
    [cloud(420, 60, .8), onion(110, 220, 1, BLUE, GOLD, tall=60), onion(690, 220, 1, "#3A9C6A", BIRCH, tall=60), onion(410, 220, 1.1, GOLD, RED, tall=40), rect(-20, 200, 840, 440, BIRCH), rect(-20, 192, 840, 30, RED),
     "".join(ell(a, 207, 7, 7, GOLD) for a in range(20, 800, 40)), window(250, 500, 230, 260, folk("tsar", 250, 616, 1.25, "talk", ((-30, -104), (112, -176)), "bust")),
     window(580, 500, 200, 260, folk("princess", 580, 616, 1.25, "grump", RAIL, "bust")), stroke("M400 330 q18 -8 34 0 M404 362 q16 4 30 14 M400 300 q16 -14 34 -16", RED, 6),
     blooms([(60, 596, RED), (160, 598, BLUE), (410, 596, RED), (700, 598, BLUE), (766, 594, RED)])])

svg(3, "Three brothers",
    "By a wooden cottage, the youngest brother in a red shirt sets off with a small bag on a stick over his shoulder. Ahead of him his two brothers, in fur hats and fine coats, walk away with a basket of rolls and a big map.", GOLDEN,
    [sun(420, 110, 42), cloud(640, 80, .8)] + land("#C8BE62", "#A9C766", 20) + [birch(34, 440, .95), birch(740, 420, .8, "#E8B23C"), road(536), cottage(176, 474, 1.1),
     folk("youngest", 330, 582, 1.15, "happy", ((-48, -86), (44, -132)), front=stroke("M62 -122 L-66 -186", WOOD_D, 7) + ell(-70, -180, 23, 21, "#C9A878")),
     folk("clever1", 566, 556, .92, "smile", ((-48, -86), (52, -86)), front=group(56, -62, 1, stroke("M-28 0 Q0 -48 28 0", WOOD_D, 6) + roll(-12, -4, .7) + roll(12, -5, .7) + path("M-34 0 H34 L26 32 H-26Z", WOOD_L), shadow=False)),
     folk("clever2", 706, 562, .92, "talk", ((-50, -118), (50, -118)), front=chart()), blooms([(440, 474, RED), (90, 590, BLUE), (760, 596, RED)])])

svg(4, "Lunch for two",
    "The youngest brother holds open his bag and stares, because it is full of soft pale rolls. A tiny old man with a long white beard and huge white eyebrows holds up a roll beside him.", DAY,
    land("#7DB88A", "#A9CF6B", 90) + [birch(60, 470, 1.35), birch(726, 450, 1.3), road(560), folk("youngest", 290, 592, 1.75, "oh", ((-40, -106), (40, -106)),
     front=roll(-20, -122, .9) + roll(16, -124, .9) + roll(-2, -136, .9) + path("M-46 -118 Q0 -104 46 -118 Q52 -52 0 -50 Q-52 -52 -46 -118Z", "#C9A878") + stroke("M-42 -112 Q0 -98 42 -112", "#94734A", 5)),
     folk("old", 566, 586, 1.1, "happy", ((-62, -170), (44, -90)), front=roll(-64, -180, 1.05)), blooms([(440, 560, RED), (690, 590, BLUE), (110, 594, RED)])])

svg(5, "Tap, tap, tap, flop",
    "Seen from above, the youngest brother lies flat on his back in the grass with his arms spread wide, fast asleep under the roots of a huge tree. Leaves and flowers lie all round him.", [(0, "#4F9150"), (1, "#8CC065")],
    [torn("M-20 180 Q200 130 420 190 Q620 240 820 170 V640 H-20Z", "#7DB55C"), path("M270 -20 Q290 90 170 150 Q110 170 70 210 Q180 190 250 160 Q290 170 300 224 Q340 160 400 150 Q470 160 510 220 Q520 170 560 156 Q640 190 730 196 Q680 160 630 144 Q520 90 540 -20Z", WOOD_D, True),
     stroke("M330 -10 Q340 70 300 130 M400 -10 V120 M470 -10 Q460 70 510 130", WOOD, 8), tufts([(120, 330), (210, 520), (650, 330), (700, 500), (80, 470), (560, 560)], "#4F8A42", 4),
     folk("youngest", 440, 560, 1.4, "asleep", OUT, rot=-9), "".join(path(f"M{x} {y} q16 -22 34 0 q-18 16 -34 0Z", c) for x, y, c in ((210, 290, "#E8B23C"), (600, 260, "#A9D66E"), (240, 440, "#A9D66E"), (610, 450, "#E8B23C"), (130, 400, "#E07A3A"), (690, 400, "#E07A3A"))),
     blooms([(90, 580, RED), (270, 590, "#fff"), (640, 580, BLUE), (740, 300, RED), (60, 300, "#fff")]), word(520, 262, "Zzz", 44, -8)])

svg(6, "A ship in the wood",
    "In the pink morning a wooden ship with a curly gold bow, a patched sail and a wing stands among white birch trees. The youngest brother sits at the back, holding the tiller, with his mouth open in surprise.", DAWN,
    [ell(650, 130, 50, 50, "#FFF3C4")] + land("#D9A98A", "#A6BE72", 30) + [birch(60, 480, 1.4), birch(190, 450, 1.2, "#6FB35A"), birch(616, 450, 1.25, "#6FB35A"), birch(746, 490, 1.5), ship(404, 566, .98, crew(0, captain="oh", waving="")), blooms([(40, 594, RED), (770, 596, BLUE)]), tufts([(120, 580), (660, 590), (720, 566)], "#5E8A46")])

svg(7, "Whoosh!",
    "The ship leaps up into the sky among the clouds, its bow pointing high, with the youngest brother waving at the back. Far below on the road stand his two tiny brothers with their map.", DAY,
    [sun(700, 90, 44), cloud(150, 110, 1.1), cloud(690, 300, 1)] + land(lift=-110) + [birch(80, 596, .5), birch(700, 604, .5), road(574), stroke("M60 330 Q120 340 150 390 M30 400 Q90 410 120 440 M110 270 Q140 280 160 310", "#fff", 8, .85),
     ship(420, 440, .84, crew(0), rot=-17), folk("clever1", 500, 594, .5, "grump", ((-48, -86), (62, -118))), folk("clever2", 564, 594, .5, "talk", ((-50, -118), (50, -118)), front=chart(1.1))])

svg(8, "The Listener",
    "A man in purple with a pointed cap and very big ears lies along the road, one ear pressed to the ground. The ship hovers above him with only the youngest brother in it, waving.", DAY,
    [cloud(120, 100, .9), cloud(700, 70, .8)] + land() + [birch(56, 440, .9), birch(748, 440, 1), road(560), ship(520, 372, .72, crew(0)), folk("listener", 150, 512, 1.25, "smile", ((-46, -100), (30, -92)), rot=90),
     group(690, 566, .8, path("M-30 0 Q-34 -12 0 -8 L34 -14 Q46 -6 36 2Z", "#C9A36A") + ell(-4, -18, 20, 18, "#D9774A") + stroke("M-4 -18 q8 -6 8 4 q-8 10 -16 -2 q0 -14 14 -12", "#9C4A28", 3) + stroke("M34 -10 l2 -16 M40 -8 l8 -13", "#C9A36A", 4))])

svg(9, "The Swift-Goer",
    "A man in yellow with a white feather in his cap hops on one leg; the other leg is tied up beside his head. The ship has landed by him with two people in it: the youngest brother and the Listener.", GOLDEN,
    [sun(110, 100, 44), cloud(320, 80, .7)] + land("#D2B65E", "#B5C968", 30) + [birch(760, 420, 1), ship(562, 556, .68, crew(1), flip=True), folk("swift", 176, 556, 1.35, "happy", ((-46, -106), (74, -150)), "hop"),
     stroke("M160 584 h50 M172 596 h30", "#7C8F45", 5), stroke("M104 560 q-12 -14 -30 -10 M262 560 q12 -14 30 -10", "#fff", 6), blooms([(330, 596, RED), (40, 596, BLUE)])])

svg(10, "The Far-Thrower",
    "On a high hill a woman in blue with a white fur hat reaches up to catch a red ball. It has come in a long curve from a tiny house on a far mountain. The ship floats beside the hill with three people in it.", [(0, "#5AA7D8"), (1, "#F9E3C4")],
    [torn("M430 420 L560 260 L620 300 L712 158 L820 290 V640 H430Z", "#8FA6CF"), cottage(712, 174, .2), torn("M-20 520 Q300 420 820 500 V640 H-20Z", "#7DB88A"), trail("M690 142 Q500 -30 306 122"),
     torn("M-20 372 Q160 330 300 392 Q370 470 390 640 H-20Z", "#9FCB67"), birch(44, 410, .9), folk("far", 206, 484, 1.35, "happy", ((-48, -86), (62, -232)), front=ball(66, -252, 1.1)), ship(588, 560, .6, crew(2)), blooms([(110, 560, RED), (250, 580, BLUE)])])

svg(11, "The Eater",
    "A very round man in orange with a black moustache carries a huge sack of bread on his back and pats his tummy. The ship comes down beside him with four people in it.", DAY,
    [cloud(560, 70, .9), torn("M-20 400 Q260 350 500 396 Q660 420 820 370 V640 H-20Z", "#E3BE58"),
     torn("M-20 500 Q240 470 460 500 Q640 520 820 480 V640 H-20Z", "#9FCB67"), ship(256, 470, .72, crew(3)),
     group(690, 370, 1.5, roll(-26, -56, 1.1, CRUST, CRUST_D) + roll(4, -64, 1.1, CRUST, CRUST_D) + roll(28, -52, 1.1, CRUST, CRUST_D) + path("M-52 -48 Q0 -34 52 -48 Q74 50 0 56 Q-74 50 -52 -48Z", "#C9A878") + stroke("M-50 -44 Q0 -30 50 -44", "#94734A", 6)),
     folk("eater", 600, 588, 1.6, "smile", ((-20, -104), (52, -146))), stroke("M492 442 q-12 -10 0 -20 M476 452 q-20 -18 0 -38", "#fff", 6), blooms([(60, 590, RED), (420, 594, BLUE)])])

svg(12, "The Straw-Carrier",
    "Under a huge hot sun a man in pale blue with a wide straw hat holds up a bundle of straw, and snowflakes float around it. The ship dips down towards him with five people in it.", [(0, "#FFC65C"), (1, "#FFF3CF")],
    [sun(660, 120, 84), torn("M-20 420 Q200 370 420 410 Q620 440 820 390 V640 H-20Z", "#E2A94A"), torn("M-20 510 Q240 480 460 516 Q640 530 820 496 V640 H-20Z", "#F0CB5E"), path("M60 470 Q80 390 130 390 Q180 390 196 470Z", "#D79A35", True), path("M330 460 Q346 404 384 404 Q422 404 436 460Z", "#D79A35", True),
     ship(262, 414, .74, crew(4), rot=7), folk("straw", 668, 588, 1.35, "happy", ((-46, -206), (46, -206)), front=group(0, -256, .85, bundle("#F7DC7E", "#C79A34", BLUE), shadow=False)),
     flakes([(530, 300), (560, 390), (756, 330), (740, 420), (526, 470), (770, 230), (612, 196)])])

svg(13, "The Stick-Carrier",
    "Deep among birch trees a woman in a green headscarf and green dress smiles and carries an armful of sticks. The ship hangs just above her with six people looking out.", [(0, "#8CCBB4"), (1, "#EAF3C8")],
    [birch(330, 420, 1.1, "#8CC07A"), birch(480, 420, 1.1, "#8CC07A")] + land("#5E9E68", "#7DB55C") + [birch(56, 520, 1.7, "#3F8A52"), birch(170, 470, 1.4), birch(640, 470, 1.4), birch(748, 526, 1.7, "#3F8A52"), path("M330 640 Q340 560 390 500 H420 Q470 560 490 640Z", "#EBCF9A"),
     ship(400, 318, .69, crew(5)), folk("stick", 404, 594, 1.0, "happy", ((-42, -104), (42, -104)), front=group(0, -106, .95, bundle(WOOD_L, WOOD_D, RED), shadow=False)), blooms([(130, 590, RED), (250, 594, "#fff"), (600, 594, BLUE), (690, 590, RED)])])

svg(14, "Down in the courtyard",
    "The ship stands in the palace courtyard with seven happy people in it. From an arched window the Tsar, holding a fork with a dumpling on it, looks down his nose at them.", GOLDEN,
    [cloud(110, 80, .8), onion(600, 220, .95, BLUE, GOLD, tall=70), onion(740, 220, .95, GOLD, RED, tall=70), rect(530, 200, 300, 440, BIRCH), rect(520, 192, 310, 26, RED), torn("M-20 480 Q260 464 540 480 Q700 488 820 476 V640 H-20Z", "#D8C4A0"),
     stroke("M20 530 H200 M330 520 H520 M60 580 H260 M420 588 H640 M620 540 H790", "#B9A279", 5), window(676, 430, 150, 170, folk("tsar", 676, 506, .84, "grump", ((-76, -166), (27, -100)), "bust", front=stroke("M-76 -150 V-196 M-84 -196 v-14 M-76 -196 v-14 M-68 -196 v-14", "#8C8FA0", 5) + ell(-76, -218, 17, 12, "#FFF3DC"))),
     ship(276, 570, .77, crew(6, waving="stick"))])

svg(15, "Zoom!",
    "The Swift-Goer, in yellow, races across the hills in one enormous stride, both legs free, with a blue bottle in his hand and the untied rope flying behind him. The palace is already small in the distance.", DAY,
    [cloud(300, 80, .9), cloud(640, 120, .7), palace(130, 366, .42)] + land(lift=10) + [torn("M-20 560 Q300 520 820 566 V640 H-20Z", "#7DB55C"), stroke("M20 300 H190 M-10 350 H150 M40 400 H210 M10 470 H180 M90 250 H230", "#fff", 9, .85),
     folk("swift", 450, 540, 1.55, "happy", ((-74, -108), (84, -150)), "run", front=stroke("M-150 -92 Q-190 -120 -214 -92 T-268 -96", BIRCH, 6) + group(90, -172, 1, path("M-13 26 V-6 Q-13 -14 -6 -18 V-34 H6 V-18 Q13 -14 13 -6 V26Z", "#4FA3D9") + stroke("M0 -36 v-6", WOOD, 11), shadow=False)), blooms([(60, 596, RED), (740, 598, "#fff")])])

svg(16, "Bonk!",
    "The Swift-Goer sits asleep under a tall windmill with his bottle beside him. A red ball has flown in a long curve and hits the mill above his head. Far away on a hill stand the Listener, a hand at his ear, and the Far-Thrower, her arm stretched out.", DAY,
    [cloud(330, 70, .8)] + land(lift=40) + [birch(40, 390, .6), folk("listener", 104, 400, .5, "oh", ((-48, -86), (62, -196))), folk("far", 186, 398, .5, "happy", ((-48, -86), (84, -186))), trail("M236 300 Q380 110 520 300"),
     group(600, 540, 1.3, path("M-66 0 L-42 -230 H42 L66 0Z", WOOD) + stroke("M-58 -50 H58 M-54 -96 H54 M-48 -142 H48 M-44 -188 H44", WOOD_D, 4) + path("M-54 -226 L0 -286 L54 -226Z", RED)
      + "".join(f'<g transform="translate(0 -226) rotate({a})">' + stroke("M0 0 V-146", WOOD_D, 8) + path("M4 -40 H40 V-140 H4Z", BIRCH) + stroke("M4 -74 H40 M4 -106 H40 M22 -40 V-140", BIRCH_D, 4) + "</g>" for a in (28, 118, 208, 298)) + ell(0, -226, 14, 14, GOLD)),
     folk("swift", 600, 654, 1.15, "asleep", ((-30, -88), (30, -88)), "sit"), group(478, 560, 1.1, path("M-13 26 V-6 Q-13 -14 -6 -18 V-34 H6 V-18 Q13 -14 13 -6 V26Z", "#4FA3D9") + stroke("M0 -36 v-6", WOOD, 11)), ball(530, 318, 1.3), word(420, 382, "BONK!", 54, -7), word(712, 470, "Zzz", 38, 8), blooms([(60, 580, RED), (300, 590, BLUE), (760, 596, RED)])])

svg(17, "Forty ovens of bread",
    "In a red hall the Eater, in orange, sits behind a long table with twelve pies on it and a mountain of loaves behind him, holding up a big loaf. On the left the youngest brother holds his full tummy, and on the right the Tsar stares.", [(0, "#B5322F"), (1, "#D65A3C")],
    ["".join(ell(a + (b // 90 % 2) * 40, b, 9, 9, GOLD, .55) + stroke(f"M{a + (b // 90 % 2) * 40 - 20} {b} q8 -12 12 0 M{a + (b // 90 % 2) * 40 + 8} {b} q4 -12 12 0", GOLD, 3, .55) for b in range(40, 420, 90) for a in range(20, 800, 80)), rect(-20, 470, 840, 170, "#8C5530"),
     "".join(roll(x, y, 1.9, CRUST, CRUST_D) for y, xs in ((190, (400,)), (226, (350, 450)), (262, (304, 400, 496)), (300, (262, 340, 460, 538)), (338, (232, 310, 490, 568)), (376, (206, 280, 520, 594))) for x in xs),
     folk("eater", 400, 590, 1.55, "happy", ((-44, -122), (44, -122)), "bust", front=roll(0, -122, 2, CRUST, CRUST_D)), folk("youngest", 112, 556, 1.3, "sad", ((-20, -112), (22, -108)), "bust"), folk("tsar", 690, 572, 1.3, "oh", ((-44, -100), (52, -160)), "bust"),
     rect(-20, 474, 840, 30, BIRCH, shadow=True), rect(-20, 500, 840, 110, "#F6ECD6"), stroke("M-10 590 H810", BLUE, 12), stroke(" ".join(f"M{a} 572 l12 -14 l12 14" for a in range(4, 800, 34)), RED, 5),
     "".join(pie(66 + i * 134, 478, 1.05) for i in range(6)), "".join(pie(66 + i * 134, 540, 1.05) for i in range(6))])

svg(18, "Snow in the bath-house",
    "Inside a log bath-house hung with icicles, snow falls on a wooden tub of ice. The Straw-Carrier, in his straw hat, tosses straw in the air, the youngest brother hugs himself and shivers, and a little snowman stands between them.", [(0, "#8FB6D6"), (1, "#CFE6F2")],
    [stroke(" ".join(f"M-10 {y} H810" for y in range(30, 470, 44)), "#7E9DBB", 38), torn("M-20 480 Q200 462 420 482 Q640 498 820 474 V640 H-20Z", "#F7FBFF"), path("M-10 -10 H810 V34 L780 90 L752 34 L716 34 L696 72 L674 34 H560 L538 104 L512 34 H430 L410 66 L390 34 H270 L246 98 L220 34 H150 L128 74 L106 34 H-10Z", "#EAF6FF", True),
     group(660, 500, 1.25, rect(-70, -170, 140, 170, "#C9CEDB") + rect(-78, -184, 156, 20, "#EAF6FF") + path("M-34 -30 V-86 Q0 -118 34 -86 V-30Z", "#4A5068") + path("M-78 -166 l10 34 l12 -34 l14 24 l12 -24 H78 l-10 40 l-14 -40Z", "#EAF6FF")),
     group(420, 520, 1.1, ell(0, -30, 36, 32, "#fff") + ell(0, -82, 25, 24, "#fff") + ell(-8, -86, 3, 3, INK) + ell(8, -86, 3, 3, INK) + path("M0 -80 L22 -74 L0 -72Z", "#E9813A") + stroke("M-8 -68 q8 6 16 0", INK, 3) + stroke("M-20 -62 Q0 -52 20 -62", RED, 8) + stroke("M-32 -40 l-24 -18 M32 -40 l24 -18", WOOD_D, 5)),
     folk("youngest", 246, 572, 1.35, "oh", ((18, -122), (-18, -112))), folk("straw", 580, 582, 1.3, "happy", ((-66, -206), (66, -206))), group(96, 590, 1.05, path("M-70 -70 H70 L58 0 H-58Z", WOOD) + stroke("M-66 -46 H66 M-60 -16 H60", GOLD_D, 7) + ell(0, -70, 70, 16, "#D8F0FC") + stroke("M-30 -72 l22 6 l14 -8 l24 8", "#8FC3DE", 4)),
     stroke("M470 270 l24 -12 M506 240 l22 10 M640 236 l24 -10 M680 262 l22 12 M450 310 l22 8 M706 306 l24 -8 M560 226 l24 6", "#F0CB5E", 7), flakes([(60, 180), (170, 240), (330, 200), (420, 150), (350, 320), (100, 360), (740, 200), (420, 330), (600, 140), (770, 400), (180, 130)]), stroke("M168 330 q-10 10 0 20 q10 10 0 20 M326 330 q10 10 0 20 q-10 10 0 20", "#fff", 5)])

svg(19, "Tick, tick, tick",
    "By moonlight the Stick-Carrier, in her green headscarf, drops sticks one by one in the courtyard. Behind her little birch trees are already growing, each taller than the last. The others sleep in the ship beside the dark palace.", NIGHT,
    [palace(170, 430, .85), f'<rect width="800" height="440" fill="#142352" opacity=".45"/>', stars([(60, 60), (180, 130), (330, 50), (470, 110), (560, 40), (760, 70), (720, 190), (330, 210)]), ell(640, 110, 46, 46, "#FFF3C4"), torn("M-20 416 Q260 396 520 420 Q700 430 820 410 V640 H-20Z", "#6D78AE"), ship(182, 500, .52, crew(5, "asleep", "asleep", "")),
     birch(748, 540, 1.25, "#3C7F76", True), birch(664, 562, .8, "#3C7F76", True), birch(604, 578, .46, "#3C7F76", True), birch(336, 560, .26, "#3C7F76", True), folk("stick", 466, 588, 1.4, "smile", ((-44, -116), (68, -116)), front=group(-26, -112, .55, bundle(WOOD_L, WOOD_D, RED), shadow=False)),
     stroke("M548 432 l30 -8 M562 486 l26 14 M540 548 l30 -6 M330 586 l32 -6 M250 566 l30 8", WOOD_L, 9)])

svg(20, "A forest for breakfast",
    "In the morning tall birch trees fill the courtyard, full of birds. The Tsar laughs at his window with a red squirrel on his crown, and below him the Princess and the youngest brother stand face to face among the trees, her hand in his.", DAWN,
    [onion(60, 170, .8, BLUE, GOLD, tall=60), onion(210, 170, .8, GOLD, RED, tall=60), torn("M-20 440 Q260 410 520 436 Q700 446 820 420 V640 H-20Z", "#8CBF68"), birch(400, 450, 1.5, "#6FB35A"), birch(560, 440, 1.6), birch(700, 450, 1.5, "#6FB35A"),
     rect(-20, 150, 300, 420, BIRCH), rect(-20, 142, 312, 24, RED), window(140, 390, 170, 190, folk("tsar", 140, 480, .95, "happy", UP, "bust", extra=group(2, -62, .8, stroke("M16 -4 Q46 -8 36 -46 Q30 -58 22 -48", "#C9562A", 17) + ell(0, -16, 14, 18, "#D9692F") + ell(-2, -40, 13, 12, "#D9692F") + path("M-12 -48 L-12 -62 L-3 -51Z M4 -51 L10 -62 L10 -47Z", "#C9562A") + ell(-6, -42, 2.4, 2.4, INK) + ell(3, -42, 2.4, 2.4, INK) + ell(0, -14, 7, 11, "#FBE3C8"), shadow=False))),
     birch(772, 560, 1.9), "".join(group(x, y, .9, ell(0, 0, 17, 14, c) + path("M-14 -4 L-34 -12 L-28 6Z", c) + path("M14 -4 L26 0 L14 4Z", GOLD) + ell(7, -4, 2.5, 2.5, INK), f, shadow=False) for x, y, c, f in ((330, 214, RED, False), (486, 150, BLUE, True), (640, 160, RED, False), (310, 362, BLUE, True))),
     folk("princess", 430, 588, 1.35, "happy", ((-48, -86), (74, -112))), folk("youngest", 622, 588, 1.35, "smile", ((-66, -112), (48, -86))), blooms([(60, 596, RED), (180, 598, BLUE), (290, 596, RED), (530, 598, "#fff"), (720, 596, RED)])])

svg(21, "Room for everyone",
    "Under a big moon and many stars the ship sails over the new birch forest with nine people in it: the Princess steers, then come the youngest brother, the six friends and the Tsar in his crown. Far below, the tiny old man waves.", NIGHT,
    [ell(112, 118, 84, 84, "#33478C"), ell(112, 118, 62, 62, "#FFF3C4"), stars([(30, 250), (90, 330), (210, 40), (620, 60), (720, 140), (760, 300), (680, 240)]), cloud(110, 420, .8, "#8E9BD0"), cloud(700, 410, .9, "#8E9BD0"),
     torn("M-20 520 Q240 490 460 524 Q640 540 820 500 V640 H-20Z", "#2E4A6E"), *[birch(x, y, s, "#2F6B6A", True) for x, y, s in ((40, 610, .6), (120, 620, .5), (230, 616, .56), (560, 620, .5), (650, 612, .6), (750, 616, .66))],
     ship(400, 470, .94, [("princess", "happy", RAIL), ("youngest", "smile", RAIL), ("listener", "smile", RAIL), ("swift", "asleep", RAIL), ("far", "smile", RAIL), ("eater", "asleep", RAIL), ("straw", "asleep", RAIL), ("stick", "smile", RAIL), ("tsar", "happy", RAIL)], step=62, size=.72),
     folk("old", 390, 594, .42, "happy", ((-48, -86), (60, -214)))])
