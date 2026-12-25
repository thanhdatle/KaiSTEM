#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "The Little Daughter of the Snow".

Usage: python3 snowdaughter_gen.py <output-dir>

The cast is fixed: the snow girl = silver hair, blue eyes, white dress with a blue snowflake hem (red boots from
page 8 until she gives them back on page 19); the old woman = coral headscarf, plum sarafan, white sleeves; the old
man = mint coat, white beard, grey fur hat out of doors; one plump cream hen; three village children; bear, wolf, fox.
"""
import sys
from functools import partial

from paper import INK, beast, beast_run, burst, craft, ell, group, path, person, rect, stroke, sun, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "snowdaughter")
Hands = tuple[tuple[float, float], tuple[float, float]]
CORAL, CORAL_D = "#EE6352", "#B93F38"
PLUM, PLUM_D = "#8A6BB0", "#674C8C"
MINT, MINT_D = "#63B5A6", "#3F8A80"
SNOW, SHADE, ICE = "#FFFFFF", "#B4C3E8", "#5FAEE0"
SILVER, SILVER_D = "#C3CDE8", "#93A2CC"
SKIN = "#F3F1FB"
LOG, LOG_D, AMBER = "#C79A86", "#94685F", "#FFD98A"
MORN = [(0, "#F7C9D4"), (1, "#E3F6EE")]
DAY = [(0, "#A9DCE0"), (1, "#EFEAF8")]
LATE = [(0, "#C7B5E6"), (1, "#FFDCC8")]
DUSK = [(0, "#6E66AE"), (1, "#E9B7D3")]
NIGHT = [(0, "#2E2C62"), (1, "#8C83C4")]
DEEP = [(0, "#1F2350"), (1, "#5B5A9C")]
SPRING = [(0, "#A5E0D6"), (1, "#FBF6D2")]
DOWN: Hands = ((-32, -70), (32, -70))
STAND: Hands = ((-12, -5), (12, -5))


# ---------------------------------------------------------------- the snow girl
def girl_head(mood: str = "happy", look: float = 0, snow: bool = False) -> str:
    """Her head, centred on (0, 0). snow: still only a snow figure, all white. look: -1 left to 1 right."""
    skin, hair, line = ("#F7FAFF", "#E4EBFA", "#9FB0DA") if snow else (SKIN, SILVER, SILVER_D)
    out = ell(0, -4, 38, 37, hair) + ell(0, 2, 32, 31, skin)
    face = "" if snow else ell(-20, 12, 7.5, 5.5, "#F79AA6", .6) + ell(20, 12, 7.5, 5.5, "#F79AA6", .6)
    if snow or mood == "asleep":
        face += stroke("M-19 1 q6 5 12 0 M7 1 q6 5 12 0", line if snow else INK, 3)
    elif mood == "happy":
        face += stroke("M-20 2 q7 -9 14 0 M6 2 q7 -9 14 0", "#2F6FA8", 3.6)
    else:
        r = 8.6 if mood == "oh" else 7.4
        face += "".join(ell(a, 0, r, r + 1, "#fff") + ell(a + look, 0, r - 1.4, r - .4, ICE) + ell(a + look, 0, r * .45, r * .5, "#1D3560") + ell(a + 2.4, -3, 2, 2, "#fff") for a in (-13, 13))
    if mood == "sad":
        face += stroke("M-20 -13 L-8 -17 M20 -13 L8 -17", line, 2.8)
    if snow:
        face += stroke("M-6 17 h12", line, 3)
    elif mood in ("happy", "talk"):
        face += path("M-10 13 Q0 16 10 13 Q8 25 0 25 Q-8 25 -10 13Z", CORAL_D, flat=True)
    elif mood == "oh":
        face += ell(0, 19, 4.6, 6, CORAL_D)
    elif mood == "sad":
        face += stroke("M-6 20 q6 -5 12 0", CORAL_D, 3)
    else:
        face += stroke("M-8 15 q8 8 16 0", CORAL_D, 3)
    out += f'<g transform="translate({look * 4:g} 0)">{face}</g>'
    out += path("M-36 4 Q-42 -42 0 -42 Q42 -42 36 4 Q30 -18 8 -26 Q-14 -10 -36 4Z", hair) + stroke("M-28 -14 Q-10 -20 4 -32 M16 -28 Q26 -20 30 -10", line, 2.6)
    return out if snow else out + flakes([(24, -28)], 8, ICE, 2.6)


def girl(x: float, y: float, s: float, mood: str = "happy", arms: Hands = DOWN, feet: Hands = STAND, boots: bool = True, sway: float = 0,
         look: float = 0, snow: bool = False, front: str = "", flip: bool = False, rot: float = 0) -> str:
    """The snow girl, about 190 units tall. feet: where each foot goes. sway: how far hair and hem swing sideways."""
    hair, hair_d = ("#E4EBFA", "#C3CFEE") if snow else (SILVER, SILVER_D)
    w = sway
    out = path(f"M-34 -158 Q-52 -116 {-46 + w * 1.6:g} -74 Q{-30 + w * 1.4:g} -84 {-16 + w * 1.3:g} -68 Q{w:g} -82 {18 + w * 1.3:g} -68 Q{32 + w * 1.4:g} -84 {46 + w * 1.6:g} -76 Q52 -116 34 -158Z", hair_d)
    for sgn, (fx, fy) in zip((-1, 1), feet):
        x0, y0 = sgn * 11 + w * .3, -54
        kx, ky = x0 + (fx - x0) * .5, y0 + (fy - y0) * .5
        out += stroke(f"M{x0:g} {y0} L{fx:g} {fy:g}", "#DDE5F8", 13)
        if boots:
            out += stroke(f"M{kx:g} {ky:g} L{fx:g} {fy:g}", CORAL, 17) + ell(fx + 3, fy, 13, 8, CORAL) + ell(kx, ky, 11, 5.5, "#fff")
        else:
            out += ell(fx + 2, fy, 11, 7, "#DDE5F8")
    out += path(f"M-17 -120 Q-24 -80 {-44 + w:g} -42 Q{w:g} -30 {44 + w:g} -42 Q24 -80 17 -120 Q0 -126 -17 -120Z", SNOW)
    out += path(f"M-17 -120 Q-24 -80 {-44 + w:g} -42 Q{-32 + w:g} -38 {-22 + w:g} -37 Q-14 -80 -9 -122Z", SHADE, flat=True)
    if not snow:
        out += path(f"M{-39 + w * .9:g} -52 Q{w * .9:g} -40 {39 + w * .9:g} -52 L{44 + w:g} -42 Q{w:g} -30 {-44 + w:g} -42Z", ICE, flat=True)
        out += flakes([(-26 + w, -43), (w, -39), (26 + w, -43)], 4.6, "#fff", 1.8) + stroke("M-13 -118 Q0 -108 13 -118", ICE, 4)
    for sgn, (hx, hy) in zip((-1, 1), arms):
        d = f"M{sgn * 16} -112 Q{(sgn * 16 + hx) / 2 + sgn * 6:g} {(-112 + hy) / 2 + 8:g} {hx:g} {hy:g}"
        out += stroke(d, SHADE, 17) + stroke(d, SNOW, 13)
    out += front + "".join(ell(hx, hy, 7.6, 7.6, "#E4EBFA" if snow else SKIN) + ell(hx, hy, 7.6, 7.6, SHADE, .35) for hx, hy in arms)
    return group(x, y, s, out + f'<g transform="translate({w * .1:g} -152)">{girl_head(mood, look, snow)}</g>', flip, rot=rot)


# ---------------------------------------------------------------- the old people and the children
def fur_hat() -> str:
    return path("M-32 -22 Q-34 -58 0 -58 Q34 -58 32 -22Z", "#6D718C") + stroke("M-29 -21 Q0 -31 29 -21", "#8B8FA8", 17)


def sleeves(arms: Hands) -> str:
    """White blouse sleeves over paper.person's arms (same curve)."""
    out = ""
    for sgn, (hx, hy) in zip((-1, 1), arms):
        d = f"M{sgn * 24} -140 Q{(sgn * 24 + hx) / 2 + sgn * 12:g} {(-140 + hy) / 2 + 10:g} {hx} {hy}"
        out += stroke(d, "#D9D3EA", 20) + stroke(d, "#FFFBF4", 16) + ell(hx, hy, 11, 11, CORAL)
    return out


def granny(x: float, y: float, s: float, mood: str = "happy", arms: Hands = ((-46, -88), (46, -88)), front: str = "", flip: bool = False) -> str:
    trim = stroke("M0 -150 V-16", CORAL, 9) + stroke("M-44 -26 Q0 -18 44 -26", CORAL, 9) + "".join(ell(0, a, 3, 3, "#FFF3D6") for a in range(-136, -30, 24))
    return person(x, y, s, robe=PLUM, robe_d=PLUM_D, hair=CORAL, style="scarf", mood=mood, arms=arms, front=trim + sleeves(arms) + front, flip=flip)


def grandpa(x: float, y: float, s: float, mood: str = "happy", arms: Hands = ((-46, -88), (46, -88)), front: str = "", hat: str | None = None, flip: bool = False) -> str:
    belt = stroke("M-33 -100 Q0 -92 33 -100", CORAL, 9) + stroke("M4 -148 V-108", "#F2FBF6", 6)
    return person(x, y, s, robe=MINT, robe_d=MINT_D, hair="#D5D3DF", mood=mood, arms=arms, front=belt + front, legs="#5A5680", beard="#FBFAFF",
                  shoes="#4A4264", hat=fur_hat() if hat is None else hat, flip=flip)


KIDS = (("#E9B25C", "#C08A38", "#4F8FB8"), ("#79A96A", "#557F4B", "#E9B25C"), ("#5C86C4", "#40659C", "#D67FA6"))  # coat, dark, hat


def kid(i: int, x: float, y: float, s: float, mood: str = "happy", arms: Hands = ((-46, -88), (46, -88)), flip: bool = False) -> str:
    coat, dark, hat = KIDS[i]
    cap = path("M-34 -12 Q-36 -46 0 -46 Q36 -46 34 -12 Q0 -24 -34 -12Z", hat) + stroke("M-32 -13 Q0 -26 32 -13", "#fff", 9) + ell(0, -48, 9, 9, "#fff")
    fur = stroke("M0 -148 V-80", "#FFF6E6", 8) + stroke("M-36 -76 Q0 -68 36 -76", "#FFF6E6", 9)
    return person(x, y, s, robe=coat, robe_d=dark, hair="#6B4A34", style="braids" if i == 2 else "short", mood=mood, arms=arms, legs="#5A5680", front=fur, hat=cap, flip=flip)


def hen(x: float, y: float, s: float = 1, flip: bool = False, shut: bool = False) -> str:
    """The plump hen, side on, facing right. shut: beak closed."""
    out = stroke("M-8 -16 V-2 M10 -16 V-2 M-16 0 H0 M2 0 H18", "#D98B2B", 4)
    out += path("M-28 -42 L-60 -70 Q-52 -50 -62 -46 Q-50 -36 -54 -24 L-24 -22Z", "#DDBE94")
    out += ell(-2, -36, 40, 29, "#FFF0D2") + path("M-24 -42 Q0 -58 18 -38 Q2 -16 -24 -28Z", "#DDBE94")
    out += path("M10 -44 Q16 -82 32 -80 Q49 -76 42 -46 Q30 -30 12 -36Z", "#FFF0D2") + ell(26, -84, 6, 7, CORAL) + ell(35, -85, 6, 8, CORAL)
    out += path("M43 -71 L59 -65 L43 -58Z", "#EFA22E") if shut else path("M43 -72 L61 -75 L44 -66Z M43 -64 L57 -56 L42 -57Z", "#EFA22E")
    out += ell(34, -69, 5.4, 5.4, "#fff") + ell(35, -69, 3, 3, INK) + ell(40, -52, 4, 7, CORAL)
    return group(x, y, s, out, flip)


# ---------------------------------------------------------------- snow, sky, trees
def flakes(pts: list, r: float = 11, col: str = "#fff", w: float = 3.2) -> str:
    """Six-armed snowflakes."""
    a, b = r * .5, r * .87
    return stroke(" ".join(f"M{x - r:g} {y:g} h{2 * r:g} M{x - a:g} {y - b:g} l{2 * a:g} {2 * b:g} M{x + a:g} {y - b:g} l{-2 * a:g} {2 * b:g}" for x, y in pts), col, w)


def snowfall(seed: int, count: int = 40, low: int = 600) -> str:
    """Round flakes scattered by a fixed rule, so every run gives the same page."""
    return "".join(ell((i * 197 + seed * 83) % 800, (i * 131 + seed * 47) % low, 2.4 + i % 3, 2.4 + i % 3, "#fff", .85) for i in range(count))


def stars(pts: list) -> str:
    return "".join(path(f"M{x} {y - 9} L{x + 3} {y - 3} L{x + 9} {y} L{x + 3} {y + 3} L{x} {y + 9} L{x - 3} {y + 3} L{x - 9} {y} L{x - 3} {y - 3}Z", "#FFF3C4") for x, y in pts)


def moon(x: float, y: float, r: float) -> str:
    return ell(x, y, r * 1.45, r * 1.45, "#fff", .1) + ell(x, y, r * 1.2, r * 1.2, "#fff", .14) + ell(x, y, r, r, "#FFF9E4") + ell(x - r * .3, y - r * .2, r * .16, r * .13, "#E6DCCB") + ell(x + r * .3, y + r * .28, r * .22, r * .18, "#E6DCCB")


def land(far: str, near: str, y: float = 400) -> list:
    """Two torn sheets of snow."""
    return [torn(f"M-20 {y - 50} Q150 {y - 120} 330 {y - 64} Q540 {y - 126} 820 {y - 50} V640 H-20Z", far), torn(f"M-20 {y + 26} Q210 {y - 14} 430 {y + 20} Q640 {y + 44} 820 {y + 8} V640 H-20Z", near)]


def birch(x: float, y: float, s: float = 1, buds: bool = False, dark: bool = False) -> str:
    """A bare silver birch, about 270 tall. buds: spring has started."""
    bark = "#A9A8D0" if dark else "#F4F2F8"
    limbs = "M0 -120 Q-36 -150 -54 -200 M0 -146 Q36 -172 50 -226 M0 -180 Q-22 -212 -28 -252 M0 -196 Q14 -226 14 -264 M-36 -164 L-66 -172 M34 -180 L64 -186"
    out = stroke(limbs, "#77729E" if dark else "#A79DBB", 7) + path("M-11 0 L-6 -210 H5 L12 0Z", bark) + stroke("M-8 -26 h9 M3 -56 h7 M-7 -86 h8 M1 -112 h7 M-6 -140 h6", "#4B4566", 4.4)
    tips = ((-54, -202), (50, -228), (-28, -254), (14, -266), (-66, -172), (64, -186), (-44, -182), (42, -200))
    return group(x, y, s, out + "".join(ell(a, b, 7, 9, "#7CC59A") if buds else ell(a, b - 3, 9, 5, "#fff", .9) for a, b in tips))


def trunk(x: float, w: float, dark: bool = False, base: float = 620) -> str:
    """A birch so tall that it leaves the top of the page."""
    a, b = ("#A7A6D2", "#8481B6") if dark else ("#F6F4FA", "#D3CDE4")
    marks = " ".join(f"M{x + (-w * .45 if i % 2 else w * .05):g} {40 + i * 66 + (x * 7) % 40:g} h{w * .34:g}" for i in range(9) if 40 + i * 66 < base - 40)
    return path(f"M{x - w / 2:g} -30 H{x + w / 2:g} L{x + w * .66:g} {base} H{x - w * .66:g}Z", a) + path(f"M{x + w * .2:g} -30 H{x + w / 2:g} L{x + w * .66:g} {base} H{x + w * .3:g}Z", b, flat=True) + stroke(marks, "#4B4566", max(3, w * .09))


def branch(d: str, w: float = 24) -> str:
    return stroke(d, "#8481B6", w + 5) + stroke(d, "#A7A6D2", w - 3)


def snowdrop(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, stroke("M0 0 Q-2 -26 8 -34 Q16 -36 16 -28 M-2 0 Q-14 -14 -14 -26", "#5DA377", 4) + '<path d="M16 -32 Q-2 -12 7 -4 L16 -11 L25 -4 Q34 -12 16 -32Z" fill="#fff" stroke="#5DA377" stroke-width="2.4" stroke-linejoin="round"/>', shadow=False)


def word(x: float, y: float, text: str, size: int = 44, rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{PLUM_D}" stroke="#fff" stroke-width="7" paint-order="stroke">{text}</text>')


# ---------------------------------------------------------------- the hut, outside and in
def logs(x: float, y: float, w: float, h: float, step: float = 30) -> str:
    rows = " ".join(f"M{x} {y + i * step:g} h{w}" for i in range(1, int(h / step) + 1))
    return rect(x, y, w, h, LOG) + stroke(rows, LOG_D, 4, .75)


def hut(x: float, y: float, s: float = 1, inside: str = "") -> str:
    """The wooden hut: door on the left, one window with coral shutters. About 280 wide, 260 tall."""
    out = rect(48, -262, 34, 70, "#D9C9D6") + logs(-124, -140, 248, 140, 28) + path("M-160 -128 L0 -244 L160 -128Z", "#7D6E9E") + path("M-112 -130 L0 -212 L112 -130Z", LOG)
    out += path("M-168 -124 L-10 -250 Q0 -258 10 -250 L168 -124 Q150 -112 134 -126 Q112 -130 100 -152 Q70 -156 56 -184 Q24 -196 0 -214 Q-24 -196 -56 -184 Q-70 -156 -100 -152 Q-112 -130 -134 -126 Q-150 -112 -168 -124Z", SNOW) + ell(65, -262, 24, 9, "#fff")
    out += flakes([(0, -166)], 14, "#FFF3E4", 5)
    out += rect(-96, -112, 66, 112, MINT_D) + ell(-42, -54, 4.5, 4.5, AMBER)
    out += rect(22, -106, 62, 62, AMBER) + inside + stroke("M22 -106 H84 V-44 H22Z" + ("" if inside else " M53 -106 V-44 M22 -75 H84"), "#FFF6EA", 6)
    return group(x, y, s, out + rect(4, -108, 14, 66, CORAL) + rect(88, -108, 14, 66, CORAL))


def fence(x: float, y: float, n: int) -> str:
    out = stroke(f"M{x - 12} {y - 42} H{x + 34 * n - 22} M{x - 12} {y - 18} H{x + 34 * n - 22}", "#9C86A8", 8) + stroke(" ".join(f"M{x + i * 34} {y} V{y - 60}" for i in range(n)), "#B7A2C0", 13)
    return out + "".join(ell(x + i * 34, y - 65, 10, 6, "#fff") for i in range(n))


def room(night: bool) -> list:
    """Inside the hut: a white painted stove on the left, plank floor."""
    out = [logs(0, -10, 800, 480, 46), rect(-10, 462, 820, 150, "#A78BA6"), stroke("M0 508 H800 M0 556 H800", "#846A88", 4), rect(-10, -10, 820, 34, LOG_D)]
    oven = rect(-20, 236, 214, 250, "#F6F1F4", 10, True) + rect(14, 0, 88, 240, "#F6F1F4") + rect(-20, 226, 226, 20, "#DCD0DE", 6)
    oven += path("M28 456 V372 Q92 316 156 372 V456Z", "#54344A") + path("M46 454 Q52 406 72 424 Q82 378 100 416 Q124 394 138 454Z", CORAL) + path("M66 454 Q74 424 90 436 Q102 412 118 454Z", AMBER)
    out += [oven + stroke("M14 290 Q54 268 92 290 T170 290", MINT, 6) + "".join(ell(a, 288, 8, 8, CORAL) for a in (34, 92, 150))]
    if night:
        out += [ell(92, 420, 210, 170, "#FFC27A", .22)]
    return out


def boot_pair(x: float, y: float, s: float = 1) -> str:
    one = '<path d="M-10 -36 H10 V-14 Q28 -14 28 0 H-10Z" fill="#EE6352" stroke="#8E2F33" stroke-width="2.5"/>' + stroke("M-9 -37 H9", "#fff", 10)
    return f'<g transform="translate({x:g} {y:g}) scale({s:g})">{one}<g transform="translate(32 5)">{one}</g></g>'


def bowl(x: float, y: float, s: float = 1) -> str:
    """A wooden bowl of crushed ice."""
    ice = path("M-30 -28 L-22 -46 L-8 -40 L-2 -54 L12 -44 L24 -48 L30 -28Z", "#CDEBF5") + stroke("M-14 -40 L-8 -30 M6 -46 L4 -32 M20 -44 L16 -30", "#fff", 3)
    return group(x, y, s, ice + path("M-38 -30 H38 Q34 0 0 0 Q-34 0 -38 -30Z", "#B98067") + stroke("M-30 -18 Q0 -10 30 -18", CORAL, 4))


def pie(x: float, y: float, s: float = 1) -> str:
    out = ell(0, 2, 88, 11, "#E4F1EE") + path("M-70 -26 H70 L56 2 H-56Z", "#D79A5B") + path("M-76 -22 Q-66 -66 0 -68 Q66 -66 76 -22 Q0 -8 -76 -22Z", "#EFC07A")
    out += stroke("M-34 -50 q14 10 6 24 M0 -56 q12 12 0 28 M34 -50 q8 12 -4 24", "#B5733A", 5) + stroke("M-24 -84 q-9 -11 0 -22 t0 -20 M22 -84 q-9 -11 0 -22 t0 -20", "#fff", 5, .8)
    return group(x, y, s, out)


def snow_witch(x: float, y: float, s: float) -> str:
    """The children's snow woman: a long carrot nose and a twig broom."""
    out = ell(0, -40, 58, 46, SNOW) + ell(0, -108, 42, 38, SNOW) + ell(0, -166, 31, 30, SNOW) + stroke("M34 -112 L78 -140 M72 0 L84 -190", "#8A6B62", 7) + stroke("M84 -188 l-16 -36 M84 -188 l0 -42 M84 -188 l16 -36", "#B08A5A", 7)
    out += ell(-10, -172, 4.5, 4.5, INK) + ell(10, -172, 4.5, 4.5, INK) + stroke("M-18 -184 l12 5 M18 -184 l-12 5 M-10 -150 q10 -6 18 2", INK, 3.4) + path("M-2 -166 L-44 -152 L0 -156Z", "#F08A3C")
    return group(x, y, s, out + path("M-32 -178 Q-34 -204 0 -204 Q34 -204 32 -178 Q0 -194 -32 -178Z", MINT_D))


# ---------------------------------------------------------------- pages
svg(1, "The Little Daughter of the Snow",
    "A little girl with silver hair, a white dress and red boots dances in the snow under a huge pale moon. Behind her are bare birch trees and a snowy hut, where an old woman in a coral headscarf and an old man in a mint coat watch with their arms up.", DUSK,
    [moon(430, 210, 150), stars([(80, 70), (190, 130), (700, 60), (640, 150)])] + land("#B9AEE0", "#EDEAFB", 430) + [birch(54, 480, 1.35), birch(756, 500, 1.4), hut(190, 462, .82),
     granny(600, 506, .66, arms=((-56, -150), (56, -150))), grandpa(684, 512, .66, arms=((-56, -150), (56, -150))),
     girl(400, 560, 1.75, "happy", ((-60, -140), (58, -164)), ((-30, -8), (34, -26)), sway=14, rot=-5), snowfall(1, 34), flakes([(270, 250), (560, 330), (250, 560), (620, 570)], 14)])

svg(2, "Noses on the window",
    "An old woman in a coral headscarf and an old man with a white beard look out of the window of their log hut, with a plump cream hen on the sill. Outside in the snow, three children play around a snow woman with a long carrot nose and a broom.", DAY,
    land("#C9DDEB", "#F3F6FD", 380) + [birch(60, 392, .9), snow_witch(216, 520, 1.15), kid(0, 78, 570, .72, "happy", ((-46, -88), (58, -140))), kid(1, 214, 592, .62, "happy", ((-56, -180), (56, -180))), kid(2, 348, 574, .7, "happy", ((-60, -136), (46, -88))),
     logs(440, 70, 400, 480, 40), path("M400 90 L470 -20 H820 V84 Q780 110 740 88 Q690 116 640 90 Q590 118 540 92 Q480 122 400 90Z", SNOW, True), rect(478, 172, 300, 262, AMBER),
     '<clipPath id="pane"><rect x="478" y="172" width="300" height="262"/></clipPath><g clip-path="url(#pane)">' + grandpa(706, 588, 1.45, "smile", hat="") + granny(554, 600, 1.45, "smile") + "</g>",
     stroke("M478 172 H778 V434 H478Z", "#FFF6EA", 13), rect(456, 428, 344, 24, "#FFF6EA", 5, True), hen(632, 430, .84, True, True), snowfall(2, 26)])

svg(3, "Roll, roll, pat, pat",
    "In the yard behind the hut, the old woman pushes a big snowball along, leaving a track in the snow. The old man holds a smaller snowball high above his head.", LATE,
    [sun(120, 110, 40)] + land("#D3C4EA", "#F6F2FC", 390) + [birch(740, 420, 1.1), fence(430, 420, 8), hut(150, 420, .78), path("M-20 560 Q160 520 390 548 L392 580 Q170 556 -20 604Z", "#CFC4E8"),
     ell(390, 498, 88, 86, SNOW) + stroke("M336 464 Q390 424 442 466 M330 512 Q386 474 452 516", "#D5CDEB", 6), granny(262, 584, 1.25, "happy", ((34, -112), (62, -84))),
     grandpa(632, 588, 1.28, "happy", ((-34, -236), (34, -236)), front=ell(0, -276, 42, 40, SNOW)), snowfall(3, 16)])

svg(4, "Wake up, little one",
    "The snow girl is finished, white all over, with her eyes shut and her mouth closed. The old woman bends close with a hand on her shoulder, and the old man stands watching with his mouth open.", LATE,
    land("#BFB0DF", "#E9E4F7", 360) + [fence(-10, 380, 25), birch(60, 420, 1.2, dark=True),
     grandpa(626, 640, 1.62, "oh", ((-18, -104), (18, -104))), girl(412, 590, 1.95, snow=True, boots=False, arms=((-34, -66), (34, -66))),
     granny(196, 640, 1.62, "smile", ((-30, -92), (112, -134)))])

svg(5, "Two blue eyes",
    "Very close up, the snow girl has woken. Her big eyes are bright blue, her cheeks are pink, and she smiles as snowflakes drift around her silver hair.", DUSK,
    [stars([(80, 90), (180, 200), (700, 80), (640, 190), (60, 330)]), torn("M-20 470 Q200 400 420 440 Q640 400 820 460 V640 H-20Z", "#A79AD6"), girl(400, 862, 3.75, "smile", ((-50, -70), (50, -70)), boots=False),
     flakes([(120, 440), (690, 400), (150, 110), (610, 80), (730, 250)], 24, "#fff", 5), snowfall(5, 30)])

svg(6, "The snow dance",
    "In the twilight the snow girl leaps high with her silver hair flying and snowflakes whirling round her. The old woman and the old man throw up their arms on either side.", [(0, "#544E9A"), (1, "#C79FD2")],
    [moon(660, 110, 46), stars([(70, 70), (190, 130), (520, 60), (330, 50)])] + land("#9C90CE", "#DAD4F2", 440) + [stroke("M250 470 Q400 540 560 450 Q640 380 560 320 M560 170 Q420 80 270 170 Q180 240 250 330", "#fff", 7, .6),
     ell(404, 548, 74, 12, "#8E83C4", .7), girl(404, 474, 1.65, "happy", ((-64, -132), (60, -160)), ((-44, -22), (40, -34)), boots=False, sway=-22, rot=8),
     granny(108, 584, 1.05, "happy", ((-54, -190), (54, -190))), grandpa(694, 584, 1.08, "happy", ((-54, -190), (54, -190))), flakes([(250, 260), (560, 240), (240, 420), (580, 420), (300, 120), (500, 120)], 16, "#fff", 4), snowfall(6, 30)])

svg(7, "Too hot!",
    "Inside the hut a white stove glows with fire. The old woman holds out a thick blanket and the old man holds a pair of little red boots. The snow girl stands by the open door, as far from the stove as she can, with drops falling from her hands into a puddle.", NIGHT,
    room(True) + [rect(560, 110, 214, 362, "#4C4486"), stars([(610, 160), (720, 150), (742, 250)]), path("M560 408 Q660 380 774 412 V472 H560Z", "#DAD4F2", flat=True), stroke("M560 474 V110 H774 V474", LOG_D, 16),
     granny(290, 582, 1.22, "smile", ((-40, -104), (40, -104)), front=path("M-66 -116 Q-40 -100 0 -106 Q40 -100 66 -116 L74 -40 Q56 -26 38 -38 Q18 -22 0 -36 Q-18 -22 -38 -38 Q-56 -26 -74 -40Z", "#F3CF8E")
      + stroke("M-38 -106 V-44 M0 -106 V-42 M38 -106 V-44 M-70 -84 Q0 -66 70 -84 M-72 -60 Q0 -42 72 -60", MINT, 5) + stroke("M-70 -36 v12 M-54 -30 v12 M-38 -34 v12 M-20 -28 v12 M0 -32 v12 M20 -28 v12 M38 -34 v12 M54 -30 v12 M70 -36 v12", "#D79A5B", 4)),
     grandpa(462, 588, 1.22, "smile", ((-30, -122), (40, -122)), hat="", front=boot_pair(-18, -106, 1.05)), ell(664, 566, 72, 13, "#A9DDF0", .9),
     girl(664, 560, 1.4, "oh", ((-54, -92), (54, -92)), boots=False, look=-.9),
     "".join(path(f"M{a} {b} q-9 14 0 18 q9 -4 0 -18Z", ICE) for a, b in ((588, 452), (592, 500), (740, 452), (736, 512)))])

svg(8, "Snowballs for the stars",
    "Late at night the snow girl plays alone in the yard in her red boots, throwing snowballs at the stars. Her long shadow stretches over the snow. The old man, in a striped nightcap, peeps out of the hut window.", DEEP,
    [moon(690, 96, 54), stars([(300, 60), (400, 130), (520, 70), (250, 160), (470, 210), (580, 190), (60, 50)])] + land("#7E78BE", "#BDB7E6", 420) + [
     path("M500 566 Q400 556 260 586 L230 566 Q190 570 176 592 Q196 616 236 606 L270 604 Q400 596 510 578Z", "#8A82C6", flat=True),
     hut(150, 500, 1.3, inside='<g transform="translate(53 -73) scale(.62)">' + ell(0, 0, 30, 30, "#F0C19C") + path("M-24 12 Q-20 44 0 48 Q20 44 24 12 Q0 28 -24 12Z", "#FBFAFF") + ell(-11, -2, 5, 5, INK) + ell(11, -2, 5, 5, INK) + ell(0, 19, 5, 6, CORAL_D)
         + path("M-30 -10 Q-26 -44 0 -44 Q26 -44 30 -10 Q0 -22 -30 -10Z", MINT) + stroke("M-22 -28 Q0 -38 22 -28", "#fff", 6) + "</g>"),
     girl(524, 570, 1.5, "talk", ((-54, -90), (52, -172)), ((-22, -5), (26, -8)), sway=-10, look=.8, front=ell(54, -184, 13, 13, "#fff")),
     ell(640, 226, 14, 14, SNOW), ell(560, 150, 12, 12, SNOW), stroke("M618 262 L604 286 M546 176 L536 200", "#fff", 5, .7), burst(470, 210, 18, "#fff", 4), birch(748, 520, 1.1, dark=True)])

svg(9, "Ice porridge",
    "On a pink snowy morning, three sit behind a wooden table in the yard with three bowls of crushed ice. The snow girl, in the middle, lifts a wooden masher. The old man has icicles hanging from his beard and a very round mouth.", MORN,
    [sun(660, 110, 38)] + land("#E3D3EA", "#F8F6FD", 340) + [hut(120, 372, .7), birch(724, 390, 1.0), birch(560, 356, .6),
     granny(170, 640, 1.4, "happy", ((-34, -84), (40, -84))), grandpa(630, 640, 1.42, "oh", ((-40, -84), (34, -84)), hat=fur_hat() + path("M-18 40 L-13 74 L-8 44Z M-5 50 L0 92 L5 50Z M8 44 L13 74 L18 40Z", "#BDE7F6")),
     girl(400, 660, 1.75, "happy", ((-42, -74), (50, -136)), front=stroke("M50 -164 V-116", "#9C6B55", 7) + rect(38, -186, 24, 28, "#B98067", 5)),
     rect(20, 524, 760, 30, "#B98067", 8, True), rect(70, 552, 30, 60, "#8E5D4C"), rect(700, 552, 30, 60, "#8E5D4C"), bowl(166, 528, 1.35), bowl(318, 528, 1.35), bowl(632, 528, 1.35)])

svg(10, "Mind the sledge!",
    "The snow girl and two village children whizz down a steep white hill on a wooden sledge, with snow spraying up behind. At the top of the hill the old man and the old woman wave and shout.", DAY,
    [sun(700, 90, 42), torn("M-20 250 Q300 180 520 300 Q680 370 820 360 V640 H-20Z", "#BFD9E8"), torn("M-20 262 Q180 262 330 372 Q540 520 820 560 V640 H-20Z", "#F7F9FE"), birch(300, 330, .7), birch(740, 420, .9),
     granny(74, 292, .78, "talk", ((-50, -178), (50, -178))), grandpa(176, 304, .78, "talk", ((-50, -178), (50, -178))),
     group(486, 498, 1.3, '<clipPath id="deck"><rect x="-240" y="-300" width="480" height="282"/></clipPath><g clip-path="url(#deck)">' + kid(1, -78, 12, .6, "happy", ((-46, -88), (56, -130))) + kid(2, -16, 12, .6, "oh", ((-46, -88), (46, -88))) + girl(58, 14, .82, "happy", ((-54, -160), (54, -160)), sway=-22) + "</g>"
      + rect(-112, -34, 212, 20, "#B98067", 6) + rect(-112, -16, 212, 9, CORAL) + stroke("M-80 -14 V10 M70 -14 V10", "#8E5D4C", 8) + stroke("M-124 12 H92 Q132 12 128 -30", "#8E5D4C", 9), rot=24),
     "".join(ell(a, b, r, r, SNOW) for a, b, r in ((300, 408, 24), (264, 380, 16), (328, 446, 15), (238, 410, 10), (272, 440, 12), (222, 366, 8))), stroke("M250 330 l-40 -20 M292 318 l-34 -18", "#fff", 6), word(330, 90, "Mind the SLEDGE!", 42, -4)])

svg(11, "Too far",
    "At sunset in a wood of tall birch trees, the last snow is melting and snowdrops are coming up. The snow girl runs on ahead, laughing. Two children have stopped behind her with worried round mouths and their hands up.", [(0, "#F4B79E"), (1, "#F8E8CF")],
    [sun(330, 250, 46), torn("M-20 380 Q220 350 420 372 Q640 350 820 376 V640 H-20Z", "#B9A6CC"), trunk(60, 36, base=420), trunk(250, 28, base=400), trunk(430, 30, base=404), trunk(560, 26, base=398), torn("M-20 440 Q220 410 430 436 Q640 456 820 424 V640 H-20Z", "#A9BF9A"),
     path("M-20 520 Q120 470 300 500 Q380 530 260 560 Q120 580 -20 570Z", "#F4F2FB"), path("M420 560 Q560 500 820 530 V600 Q600 620 420 560Z", "#F4F2FB"), kid(0, 126, 508, .72, "oh", ((-34, -168), (34, -168))), kid(2, 214, 520, .68, "oh", ((-46, -88), (56, -170))),
     trunk(724, 62), girl(536, 566, 1.55, "happy", ((-58, -124), (56, -84)), ((-46, -20), (32, -6)), sway=-20, rot=7), *[snowdrop(a, b, 1.1) for a, b in ((330, 590), (380, 578), (60, 590), (650, 590), (300, 474), (92, 560))]])

svg(12, "Only trees",
    "A wide dark forest of silver birches under a small moon. The snow girl sits tiny and alone on a high branch, one hand on the trunk, looking out with a sad face.", DEEP,
    [moon(150, 100, 30), stars([(330, 60), (560, 90), (690, 50)]), torn("M-20 400 Q180 340 400 372 Q620 330 820 390 V640 H-20Z", "#4A4688"), *[trunk(a, w, True, 440) for a, w in ((40, 22), (120, 18), (236, 24), (316, 16), (560, 18), (636, 24), (720, 18), (776, 24))],
     torn("M-20 470 Q220 430 420 462 Q640 440 820 474 V640 H-20Z", "#6A64A8"), trunk(90, 40, True, 560), trunk(672, 44, True, 570), torn("M-20 548 Q220 520 420 540 Q640 524 820 550 V640 H-20Z", "#8A84C4"), trunk(440, 50, True, 572),
     branch("M440 336 Q390 326 318 330 M330 330 L296 306", 18), girl(388, 372, .95, "sad", ((-30, -86), (40, -104)), ((-12, -4), (12, -4)), look=-1)])

svg(13, "The big brown bear",
    "A huge brown bear sits under the birch tree with a wide smile. Up on a branch, the snow girl leans back against the trunk and looks down at him with wide eyes.", NIGHT,
    land("#6F69B0", "#AFA9DC", 440) + [trunk(60, 30, True, 460), trunk(330, 26, True, 440), trunk(712, 84, True), branch("M716 330 Q620 316 480 326 M520 324 L470 296"), beast("bear", 220, 592, 2.05, "talk", 3.4),
     girl(604, 404, 1.45, "oh", ((-40, -66), (56, -104)), look=-1.6), *[ell(a, b, 13, 6, "#8A84C4") for a, b in ((420, 560), (470, 580), (530, 560), (590, 584))]])

svg(14, "The grey wolf",
    "A grey wolf comes galloping between the dark trees, kicking up snow, with a toothy grin. The snow girl sits on a branch above him, one hand on the trunk, frowning.", DEEP,
    [stars([(400, 60), (560, 110), (700, 60)]), torn("M-20 420 Q220 370 430 400 Q640 370 820 420 V640 H-20Z", "#4F4A8E"), trunk(330, 24, True, 430), trunk(600, 30, True, 440), trunk(752, 34, True, 450), torn("M-20 520 Q220 490 430 512 Q640 500 820 520 V640 H-20Z", "#8F89C8"),
     trunk(100, 92, True), branch("M100 270 Q210 250 340 262 M300 258 L350 226"), girl(220, 340, 1.35, "sad", ((-56, -98), (40, -66)), look=1.6),
     beast_run("wolf", 520, 566, 1.5, "roar", True), stroke("M700 470 h64 M716 500 h60 M704 528 h48", "#fff", 7, .7), "".join(ell(a, b, r, r, SNOW, .9) for a, b, r in ((690, 562, 16), (720, 546, 11), (742, 570, 13), (664, 576, 12)))])

svg(15, "The red fox",
    "A red fox sits under the tree with a friendly smile. The snow girl has scrambled down to the lowest branch and stretches out a hand to him, smiling.", [(0, "#3A2F6C"), (1, "#B58AC4")],
    [moon(110, 110, 44)] + land("#7E70B8", "#C8BFE8", 430) + [trunk(330, 28, True, 440), trunk(40, 34, True, 460), trunk(770, 40, True, 470), trunk(560, 96, True), branch("M560 440 Q480 424 384 436"), girl(466, 508, 1.5, "talk", ((-70, -92), (52, -100)), look=-1.5),
     beast("fox", 200, 584, 1.62, "talk", 3.2), snowfall(9, 18)])

svg(16, "Hold on to my tail",
    "The red fox gallops through the dark forest with the snow girl running behind him, holding his tail and laughing. Ahead, the windows of the village huts glow yellow.", DEEP,
    [stars([(120, 60), (300, 100), (480, 50), (650, 90)]), torn("M-20 400 Q220 400 430 330 Q620 270 820 296 V640 H-20Z", "#5A5499"), hut(540, 318, .42), hut(684, 312, .48), trunk(60, 40, True, 470), trunk(250, 30, True, 440), trunk(430, 26, True, 430), torn("M-20 470 Q220 440 430 462 Q640 470 820 446 V640 H-20Z", "#A29CD4"),
     girl(214, 572, 1.42, "happy", ((-56, -120), (62, -84)), ((-48, -22), (30, -6)), sway=-26, rot=5), beast_run("fox", 506, 574, 1.45, "happy"), stroke("M60 540 h-50 M80 500 h-60 M90 574 h-60", "#fff", 7, .6), snowfall(11, 24)])

svg(17, "A nice plump hen",
    "At the lit door of the hut, the old woman and the old man hug the snow girl between them. The plump hen stands on top of the old man's head and stares at the red fox, who licks his lips and looks back at her.", NIGHT,
    [logs(-20, 60, 560, 500, 44), path("M-20 -20 H590 V70 Q540 96 490 72 Q430 100 370 74 Q300 100 230 72 Q160 100 90 74 Q40 96 -20 72Z", SNOW, True), rect(120, 128, 300, 440, AMBER), stroke("M120 566 V128 H420 V566", CORAL, 14), torn("M-20 552 Q220 530 430 548 Q640 520 820 540 V640 H-20Z", "#C9C3EC"),
     stars([(620, 70), (720, 130), (580, 180), (760, 40)]), granny(172, 590, 1.3, "happy", ((36, -92), (62, -78))), grandpa(384, 592, 1.34, "happy", ((-62, -78), (-36, -92)), hat=""), girl(278, 594, 1.35, "happy", ((-34, -100), (34, -100))),
     hen(384, 300, 1.0), beast("fox", 648, 584, 1.35, "smile", -3), path("M656 420 q12 10 20 -2 l-2 -6Z", "#EE7F8C")])

svg(18, "Breakfast for a fox",
    "In the hut, the old woman carries an enormous steaming pie to the red fox, who sits at the table with a coral napkin round his neck. The plump hen stands on the table beside him. The snow girl leans in at the open window, laughing, and the old man claps.", MORN,
    room(False) + [rect(236, 92, 190, 196, "#CFEBEF"), '<clipPath id="win"><rect x="236" y="92" width="190" height="196"/></clipPath><g clip-path="url(#win)">' + ell(330, 330, 160, 80, "#F6F4FC") + girl(330, 416, 1.4, "happy", ((-40, -100), (40, -100))) + "</g>", stroke("M236 92 H426 V288 H236Z", "#FFF6EA", 12), rect(218, 280, 226, 20, "#FFF6EA", 5, True),
     grandpa(462, 516, 1.12, "happy", ((-12, -112), (12, -112)), hat=""), granny(290, 600, 1.3, "happy", ((-52, -96), (52, -96)), front=pie(0, -98, .86)),
     beast("fox", 656, 560, 1.3, "oh", -3), path("M612 414 Q656 440 700 414 L690 470 L656 492 L622 470Z", CORAL), rect(470, 500, 322, 26, "#B98067", 8, True), rect(496, 526, 24, 80, "#8E5D4C"), rect(736, 526, 24, 80, "#8E5D4C"), hen(528, 502, .85, shut=True)])

svg(19, "Drip, drip, drip",
    "Spring is coming. Icicles drip from the roof, snowdrops push up through the last snow, and the birch trees have green buds. The snow girl, barefoot now, gives her little red boots to the old woman, while the old man stands beside them with a hand on his chest.", SPRING,
    [sun(560, 100, 46), torn("M-20 340 Q220 290 430 330 Q640 290 820 330 V640 H-20Z", "#A9D8B4"), torn("M-20 420 Q220 390 430 414 Q640 430 820 404 V640 H-20Z", "#CBE4A6"), birch(690, 420, 1.15, True), birch(770, 440, .8, True), path("M-20 560 Q160 500 420 522 Q640 510 700 560 Q600 620 300 616 H-20Z", "#F7F6FD"),
     logs(-20, 90, 150, 420, 42), path("M-20 -20 H190 V88 Q150 108 110 88 Q50 110 -20 88Z", SNOW, True), path("M20 92 L30 160 L40 94Z M66 98 L76 180 L88 98Z M112 92 L122 148 L132 92Z M156 94 L164 134 L172 92Z", "#A9DDF0"),
     "".join(path(f"M{a} {b} q-9 14 0 18 q9 -4 0 -18Z", ICE) for a, b in ((30, 186), (76, 214), (122, 176), (164, 166), (122, 226), (30, 250))), grandpa(192, 574, 1.25, "smile", ((-46, -88), (10, -126)), hat=""),
     granny(352, 584, 1.25, "smile", ((-20, -96), (50, -104))), girl(520, 584, 1.42, "smile", ((-66, -86), (46, -72)), boots=False, look=-1.4), boot_pair(414, 470, .95), *[snowdrop(a, b, 1.2) for a, b in ((620, 590), (656, 574), (96, 592), (270, 598), (730, 560), (446, 598))]])

svg(20, "Over the stars",
    "High in a dark sky with green and pink northern lights, the snow girl swings laughing between two tall friendly figures who stand on clouds and hold her hands: Father Frost in icy blue with a long white beard, and Mother Snow in white and lilac. Below them lies a frozen sea.", [(0, "#1B1F4E"), (1, "#4C5AA6")],
    [stroke("M-20 170 Q160 40 330 130 T640 90 T840 130", "#7FE0C0", 60, .35), stroke("M-20 240 Q180 120 360 200 T660 150 T840 210", "#F0A5C8", 44, .3), stars([(60, 60), (380, 50), (420, 110), (740, 70), (300, 40), (500, 60), (40, 300), (770, 330)]),
     torn("M-20 520 Q220 490 430 512 Q640 494 820 520 V640 H-20Z", "#9CCBE4"), path("M60 540 L110 500 L170 540Z M600 548 L670 492 L740 548Z", "#EAF7FC"), stroke("M200 572 l60 -10 l40 16 M480 566 l50 14 l60 -8", "#fff", 4, .7),
     person(176, 486, 1.75, robe="#6FB7DE", robe_d="#4A8FC2", hair="#EAF3FF", mood="happy", arms=((-46, -88), (66, -112)), beard="#FFFFFF", skin="#E3EDFB", shoes="#4A8FC2", front=stroke("M-46 -20 Q0 -10 46 -20", "#fff", 14), hat=path("M-34 -16 L-28 -52 L-14 -34 L0 -62 L14 -34 L28 -52 L34 -16 Q0 -30 -34 -16Z", "#CDEBF9")),
     person(624, 486, 1.7, robe="#F1ECFB", robe_d="#C9BBE8", hair="#B9A3E0", style="scarf", mood="happy", arms=((-66, -114), (46, -88)), skin="#F3EFFB", shoes="#C9BBE8", front=stroke("M-46 -20 Q0 -10 46 -20", "#B9A3E0", 9) + flakes([(-20, -60), (16, -90), (22, -46)], 10, "#B9A3E0", 3.4)),
     girl(402, 432, 1.35, "happy", ((-81, -99), (81, -103)), ((-26, 2), (4, 4)), boots=False, sway=-14), "".join(ell(a, b, r, r * .6, "#E9E6FA") for a, b, r in ((70, 500, 60), (150, 508, 70), (240, 504, 54), (560, 504, 54), (640, 508, 72), (724, 500, 60))), flakes([(330, 470), (470, 480), (400, 520), (300, 210), (500, 210)], 13), snowfall(13, 26)])

svg(21, "The first snow",
    "On a quiet blue night the first snow is falling on the village. The snow girl runs home across the yard with her arms wide. The old woman holds out the little red boots, and the old man opens his arms. The fox watches from beside the glowing hut, with the hen on his head.", [(0, "#4A4A92"), (1, "#C6B4E2")],
    [moon(120, 100, 40)] + land("#9A92D0", "#E6E2F8", 390) + [birch(60, 420, 1.1, dark=True), hut(636, 440, 1.25), beast("fox", 742, 500, .62, "happy"), hen(742, 392, .56, True, True),
     girl(218, 572, 1.35, "happy", ((-60, -128), (60, -128)), ((-44, -20), (30, -5)), boots=False, sway=-20, rot=6), granny(430, 588, 1.06, "happy", ((-74, -104), (-30, -98)), front=boot_pair(-74, -92, 1)), grandpa(586, 590, 1.2, "happy", ((-66, -124), (66, -124))), snowfall(17, 60), flakes([(320, 200), (300, 300), (110, 330), (440, 90)], 15)])
