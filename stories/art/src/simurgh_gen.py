#!/usr/bin/env python3
"""Generates the 20 flip-book SVGs for "Zal and the Simurgh" (from the Shahnameh).

Usage: python3 simurgh_gen.py <output-dir>

The cast is fixed (see CAST): Zal = white hair, saffron tunic, turquoise trousers (as a baby, a saffron
wrap); Sam = lapis robe, coral turban, a dark beard that has gone grey by picture 12; Mama = plum robe,
cream headscarf; three whispering neighbours in green, rose and brown. The Simurgh has a coral head, a
saffron chest and coral, turquoise and lapis wings. Her chicks are coral, turquoise and lilac.
Hands are given as page coordinates, so they can be put exactly on the thing they touch.
"""
import math
import sys
from functools import partial

from paper import CHEEK, INK, LIP, craft, ell, group, path, person, rect, stroke, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "simurgh")
CORAL, CORAL_D, SAFF, SAFF_D = "#E5583F", "#B93B2B", "#F4B437", "#CB8420"
TURQ, TURQ_D, LAPIS, LAPIS_D = "#2FAFA8", "#1D7F80", "#2F55B0", "#1F3B85"
PLUM, PLUM_D, LILAC, CREAM, GOLD = "#8E4A8C", "#6B3369", "#B79AD6", "#FFF4DC", "#FFD465"
SKIN, WHITE, WHITE_D, WOOD, WOOD_D = "#E8B78C", "#FDFCF8", "#B9C0D4", "#9A6540", "#6B4229"
GOLDEN = [(0, "#EFB445"), (1, "#FCEBC0")]
AQUA = [(0, "#43B4B8"), (1, "#E2F3DC")]
ROSE = [(0, "#E47F74"), (1, "#FCE3B4")]
NIGHT = [(0, "#152259"), (1, "#4C5DA8")]
STORM = [(0, "#232B57"), (1, "#5D6296")]


# ---------------------------------------------------------------- feathers
def quill(x: float, y: float, rot: float, ln: float, w: float, col: str, rib: str) -> str:
    """One feather, growing from (x, y) in the direction rot (0 = right, -90 = up)."""
    d = f"M0 {-w * .3:.1f} Q{ln * .6:.1f} {-w * 1.3:.1f} {ln * .92:.1f} {-w * .55:.1f} Q{ln * 1.04:.1f} 0 {ln * .92:.1f} {w * .55:.1f} Q{ln * .6:.1f} {w * 1.3:.1f} 0 {w * .3:.1f}Z"
    return f'<g transform="translate({x:g} {y:g}) rotate({rot:.1f})">{path(d, col)}{stroke(f"M{ln * .2:.0f} 0 H{ln * .86:.0f}", rib, 2.4)}</g>'


def wing(x: float, y: float, a0: float, a1: float, ln: float, dim: bool = False, w: float = 0) -> str:
    """A fan of feathers from the shoulder (x, y), spread between the angles a0 (longest) and a1. w: feather width."""
    rows = [(1, 8, LAPIS, "#7FA0E8"), (.76, 7, TURQ, "#A5E4DA"), (.52, 6, CORAL, "#FFB199"), (.3, 5, SAFF, "#FFE6A3")]
    if dim:
        rows = [(1, 8, LAPIS_D, LAPIS), (.76, 7, TURQ_D, TURQ), (.52, 6, CORAL_D, CORAL)]
    out = ""
    for size, n, col, rib in rows:
        for i in range(n - 1, -1, -1):
            t = i / (n - 1)
            out += quill(x, y, a0 + (a1 - a0) * t, ln * size * (1 - .24 * t), w or max(9, ln * .085), col, rib)
    return out + ell(x, y, ln * .1, ln * .1, SAFF)


def plume(d: str, tip: tuple, col: str, light: str) -> str:
    """A long tail plume with a peacock eye at its tip."""
    x, y = tip
    return stroke(d, col, 15) + stroke(d, light, 4) + ell(x, y, 21, 21, col) + ell(x, y, 13, 13, GOLD) + ell(x, y, 7, 7, LAPIS_D)


def big_feather(x: float, y: float, s: float, rot: float) -> str:
    """The gift: a gold and turquoise feather. (x, y) is the end of its stem."""
    out = stroke("M0 0 Q4 -30 0 -66", GOLD, 6) + path("M0 -40 Q-40 -70 -34 -130 Q-28 -180 6 -206 Q40 -170 34 -118 Q32 -70 0 -40Z", TURQ)
    out += path("M2 -84 Q-20 -104 -18 -136 Q-12 -166 4 -180 Q22 -160 20 -130 Q18 -102 2 -84Z", CORAL) + ell(3, -134, 10, 14, GOLD) + ell(3, -134, 5, 7, LAPIS_D)
    return group(x, y, s, out + stroke("M0 -40 V-84 M-22 -84 l10 12 M-29 -112 l10 10 M24 -80 l-11 12 M31 -108 l-10 10", "#BDF0E4", 3), rot=rot)


# ---------------------------------------------------------------- the Simurgh
def bird_head(mood: str) -> str:
    """Her head in profile, facing right. mood: smile, happy, talk, sad."""
    out = "".join(stroke(d, c, 8) + ell(a, b, 9, 9, c) + ell(a, b, 4, 4, GOLD) for d, a, b, c in (
        ("M-14 -20 Q-44 -34 -62 -26", -66, -24, LAPIS), ("M-8 -24 Q-30 -56 -52 -62", -56, -64, TURQ), ("M0 -26 Q-8 -62 -26 -84", -29, -88, SAFF)))
    drop = 9 if mood == "talk" else 0
    out += path(f"M22 6 Q36 {12 + drop} 48 {13 + drop} Q38 {25 + drop} 20 18Z", SAFF_D)
    out += ell(0, 0, 33, 30, CORAL) + path("M22 -14 Q58 -16 66 18 Q50 9 38 12 Q28 13 20 9Z", GOLD) + ell(36, -4, 2.6, 2, SAFF_D) + ell(-3, 13, 9, 6, "#FFC2A6", .75)
    if mood == "happy":
        out += stroke("M-2 -7 q10 -11 20 0", INK, 4)
    else:
        out += ell(8, -8, 11, 12, "#fff") + ell(11, -7, 6.4, 7.4, INK) + ell(13, -10, 2.2, 2.2, "#fff")
        out += stroke("M-6 -18 Q6 -27 19 -20" if mood != "sad" else "M-6 -16 Q4 -24 18 -27", CORAL_D, 4)
    return out


def simurgh(x: float, y: float, s: float, mood: str = "smile", head: tuple = (62, -290), near: tuple = (112, 166, 150), far: tuple = (), hrot: float = 0, flip: bool = False, legs: bool = True) -> str:
    """She stands facing right, about 340 tall. head: where it is; near, far: (angle, angle, length) of each wing."""
    out = "".join(plume(*p) for p in (
        ("M-30 -110 Q-120 -90 -170 -160 Q-204 -230 -160 -262", (-156, -266), LAPIS, "#7FA0E8"), ("M-30 -100 Q-150 -50 -220 -110 Q-262 -156 -238 -200", (-236, -206), CORAL, "#FFB199"),
        ("M-30 -92 Q-140 -14 -236 -44 Q-290 -70 -284 -110", (-284, -116), TURQ, "#A5E4DA")))
    if far:
        out += wing(40, -176, *far, dim=True)
    if legs:
        out += stroke("M-6 -70 V-8 M28 -70 V-8", SAFF_D, 11) + stroke("M-6 -8 l-14 6 M-6 -8 l2 8 M-6 -8 l18 5 M28 -8 l-12 6 M28 -8 l4 8 M28 -8 l20 5", SAFF_D, 7)
    out += path("M44 -214 Q100 -150 62 -84 Q20 -46 -32 -76 Q-80 -110 -40 -168 Q0 -218 44 -214Z", SAFF)
    out += stroke("M36 -92 q9 9 18 0 M50 -112 q9 9 18 0 M28 -112 q9 9 18 0 M56 -134 q8 8 15 0 M38 -134 q8 8 16 0", SAFF_D, 3)
    hx, hy = head
    out += stroke(f"M34 -168 Q{44 + (hx - 34) * .75:g} {(-168 + hy) / 2:g} {hx - 6} {hy + 10}", CORAL, 46)
    out += f'<g transform="translate({hx} {hy}) rotate({hrot}) scale(1.2)">{bird_head(mood)}</g>'
    return group(x, y, s, out + (wing(4, -164, *near) if near else ""), flip)


def simurgh_fly(x: float, y: float, s: float, near: tuple, far: tuple, mood: str = "smile", rider: str = "", load: str = "", flip: bool = False) -> str:
    """She flies to the right. rider: on her back (drawn at 34, -30); load: held in her feet (at 6, 74)."""
    out = wing(26, -16, *far, dim=True)
    out += "".join(plume(*p) for p in (
        ("M-60 0 Q-150 -60 -210 -20 Q-260 20 -300 -20", (-306, -26), LAPIS, "#7FA0E8"), ("M-60 6 Q-150 -4 -200 44 Q-250 80 -296 50", (-302, 46), CORAL, "#FFB199"),
        ("M-60 14 Q-120 40 -160 90 Q-200 130 -246 116", (-252, 114), TURQ, "#A5E4DA")))
    out += load + (stroke("M-8 30 L0 58 M18 30 L16 58", SAFF_D, 9) if load else stroke("M-40 28 L-76 44 M-20 32 L-54 52", SAFF_D, 8))
    out += stroke("M56 -4 Q92 -14 98 -52", CORAL, 42) + f'<g transform="translate(104 -74) scale(1.1)">{bird_head(mood)}</g>' + rider + path("M84 -22 Q50 -46 -10 -36 Q-64 -24 -92 10 Q-40 46 22 36 Q70 26 84 -22Z", SAFF)
    out += stroke("M36 18 q9 9 18 0 M50 2 q9 9 18 0 M14 20 q9 9 18 0 M30 0 q9 9 18 0", SAFF_D, 3)
    return group(x, y, s, out + wing(-14, -8, *near), flip)


def chick(x: float, y: float, s: float, col: str, dark: str, mood: str = "smile", wings: str = "down", rot: float = 0) -> str:
    """A round fluffy chick facing us, about 110 tall. mood: smile, cheep, asleep, sad. wings: down or up."""
    tips = {"down": "M-34 -52 Q-62 -34 -48 -12 Q-34 -20 -30 -34Z M34 -52 Q62 -34 48 -12 Q34 -20 30 -34Z", "up": "M-32 -44 Q-84 -66 -88 -98 Q-52 -92 -28 -66Z M32 -44 Q84 -66 88 -98 Q52 -92 28 -66Z"}[wings]
    out = stroke("M-12 -10 V-1 M12 -10 V-1 M-18 0 h12 M6 0 h12", SAFF_D, 5) + stroke("M0 -92 Q-4 -108 -14 -112 M0 -92 Q4 -110 12 -116", dark, 5)
    out += path(tips, dark) + ell(0, -50, 42, 44, col) + ell(0, -34, 26, 24, CREAM, .8)
    if mood == "asleep":
        out += stroke("M-23 -62 q7 6 14 0 M9 -62 q7 6 14 0", INK, 3.4)
    else:
        out += "".join(ell(a, -63, 9, 10, "#fff") + ell(a, -62, 5.4, 6, INK) + ell(a + 2, -65, 1.8, 1.8, "#fff") for a in (-16, 16))
        if mood == "sad":
            out += stroke("M-26 -74 L-10 -79 M26 -74 L10 -79", INK, 3)
    out += path("M-11 -51 Q0 -60 11 -51 L0 -28Z", SAFF_D) + path("M-6 -49 Q0 -52 6 -49 L0 -35Z", LIP, flat=True) if mood == "cheep" else path("M-10 -52 Q0 -60 10 -52 L0 -40Z", SAFF_D)
    return group(x, y, s, out, rot=rot)


BROOD = ((CORAL, CORAL_D), (TURQ, TURQ_D), (LILAC, "#8468AE"))


# ---------------------------------------------------------------- people
def turban(col: str, fold: str, jewel: bool = False) -> str:
    out = path("M-37 -12 Q-46 -46 -8 -56 Q38 -58 38 -14 Q0 -30 -37 -12Z", col) + stroke("M-34 -18 Q-4 -50 32 -44 M-26 -40 Q8 -46 36 -22", fold, 3.4)
    return out + (stroke("M4 -48 Q8 -74 24 -80", WHITE, 7) + ell(4, -44, 7, 7, GOLD) if jewel else "")


HAIR = path("M-30 20 L-44 38 Q-52 10 -44 -14 L-54 -16 Q-46 -36 -30 -42 L-34 -54 Q-16 -54 -6 -50 L2 -64 Q12 -56 16 -49 L34 -52 Q32 -42 34 -36 L50 -30 Q44 -20 44 -12 Q52 12 44 38 L30 20 Q32 4 27 -8 L18 -22 L14 -10 L4 -25 L-4 -11 L-12 -25 L-20 -9 L-27 -12 Q-32 4 -30 20Z", WHITE)
HAIR += stroke("M0 -46 Q-4 -38 -4 -30 M10 -44 Q16 -36 18 -30 M-14 -42 Q-22 -34 -24 -24 M26 -36 Q34 -26 35 -14 M-36 -6 Q-40 8 -38 20 M36 0 Q40 10 38 22", WHITE_D, 2.6)
GREYS = stroke("M-14 34 Q-12 46 -5 54 M14 34 Q12 46 5 54 M0 34 V58", WHITE, 5)
CROWN = path("M-32 -18 V-54 L-16 -38 L0 -64 L16 -38 L32 -54 V-18 Q0 -30 -32 -18Z", GOLD) + ell(0, -36, 6, 6, CORAL) + ell(-19, -30, 4, 4, TURQ) + ell(19, -30, 4, 4, TURQ)


def trim(sash: str, edge: str) -> str:
    """A sash and a bright front edge, so a robe looks Persian and not plain."""
    return stroke("M0 -146 V-108", edge, 7) + stroke("M-31 -104 Q0 -97 31 -104", sash, 13) + stroke("M12 -98 l5 26", sash, 9)


CAST = {
    "zal": (dict(robe=SAFF, robe_d=SAFF_D, hair=WHITE, skin=SKIN, legs=TURQ, shoes=SKIN, hat=HAIR), trim(CORAL, CREAM)),
    "sam": (dict(robe=LAPIS, robe_d=LAPIS_D, hair="#35261F", skin="#D9A071", beard="#35261F", hat=turban(CORAL, CORAL_D, True)), trim(GOLD, TURQ)),
    "oldsam": (dict(robe=LAPIS, robe_d=LAPIS_D, hair="#8C8480", skin="#D9A071", beard="#8C8480", hat=turban(CORAL, CORAL_D, True) + GREYS), trim(GOLD, TURQ)),
    "mama": (dict(robe=PLUM, robe_d=PLUM_D, hair="#FBE6C2", style="scarf", skin=SKIN), trim(TURQ, GOLD)),
    "green": (dict(robe="#6E9E4F", robe_d="#4D7636", hair="#4A342A", skin="#C98B5E", beard="#4A342A", hat=turban(CREAM, "#D3C4A0")), trim(CORAL, CREAM)),
    "rose": (dict(robe="#E07A8E", robe_d="#B7536A", hair=TURQ, style="scarf", skin="#D9A071"), trim(LAPIS, CREAM)),
    "brown": (dict(robe="#A9683F", robe_d="#7E4829", hair="#2E211E", skin="#B97B50", hat=turban(SAFF, SAFF_D)), trim(TURQ, CREAM)),
    "man": (dict(robe=TURQ, robe_d=TURQ_D, hair="#4A342A", skin="#C98B5E", legs=CREAM, hat=path("M-36 -10 Q-38 -46 0 -56 Q38 -46 36 -10 Q0 -24 -36 -10Z", GOLD) + stroke("M0 -54 V-70", SAFF_D, 6)), trim(CORAL, CREAM)),
    "sage": (dict(robe=CREAM, robe_d="#DDCBA2", hair=WHITE, skin="#C98B5E", beard=WHITE, hat=turban(TURQ, TURQ_D)), trim(LILAC, GOLD)),
    "king": (dict(robe=CORAL, robe_d=CORAL_D, hair="#4A342A", skin="#D9A071", beard="#4A342A", hat=CROWN), trim(GOLD, LAPIS)),
}


def who(name: str, x: float, y: float, s: float, mood: str = "smile", left: tuple = (), right: tuple = (), hold: str = "", extra: str = "") -> str:
    """One of the cast. left, right: where each hand is on the page. hold: a thing in the right hand,
    drawn at (0, 0) under the fingers. extra: drawn on the head."""
    look, front = CAST[name]
    arms = tuple(((p[0] - x) / s, (p[1] - y) / s) if p else (sgn * 46, -84) for p, sgn in ((left, -1), (right, 1)))
    held = f'<g transform="translate({arms[1][0]:g} {arms[1][1]:g})">{hold}</g>' if hold else ""
    return person(x, y, s, mood=mood, arms=arms, front=front + held, **{**look, "hat": look["hat"] + extra if "hat" in look else extra})


def kneel(name: str, x: float, y: float, s: float, mood: str, left: tuple, right: tuple) -> str:
    """The same person down on their knees, about 200 units tall."""
    drop, look = y + 34 * s, CAST[name][0]
    top = f'<clipPath id="kn"><rect x="{x - 150 * s:g}" y="{y - 260 * s:g}" width="{300 * s:g}" height="{226 * s:g}"/></clipPath><g clip-path="url(#kn)">{who(name, x, drop, s, mood, left, right)}</g>'
    skirt = path("M-35 -62 Q-80 -46 -88 -5 Q-40 6 0 2 Q44 6 86 -4 Q78 -46 35 -62 Q0 -56 -35 -62Z", look["robe"]) + path("M-35 -62 Q-80 -46 -88 -5 Q-60 3 -34 2 Q-40 -30 -18 -59Z", look["robe_d"], flat=True)
    return top + group(x, y, s, skirt + stroke("M12 -8 Q28 -34 62 -26", look["robe_d"], 4))


def baby(x: float, y: float, s: float, mood: str = "smile", rot: float = 0, hand: tuple = ()) -> str:
    """Zal in his saffron wrap, lying along the ground with his head to the left; (x, y) is the middle."""
    out = path("M-44 -30 Q30 -44 84 -8 Q96 6 82 16 Q20 42 -44 32Z", SAFF) + stroke("M-6 -34 Q8 0 -6 34 M34 -28 Q46 2 34 28", CORAL, 7)
    face = ell(0, 0, 34, 33, SKIN) + path("M-33 -6 Q-36 -42 0 -42 Q36 -42 33 -6 Q22 -22 8 -20 Q2 -28 -4 -20 Q-22 -22 -33 -6Z", WHITE) + stroke("M0 -40 Q2 -54 12 -56 M-6 -40 Q-10 -52 -18 -52", WHITE, 7)
    face += ell(-18, 11, 7, 5, CHEEK, .5) + ell(18, 11, 7, 5, CHEEK, .5)
    if mood == "asleep":
        face += stroke("M-18 1 q6 5 12 0 M6 1 q6 5 12 0 M-5 14 q5 5 10 0", INK, 3)
    else:
        face += ell(-12, 1, 4.8, 5.4, INK) + ell(12, 1, 4.8, 5.4, INK) + ell(-10.6, -1, 1.6, 1.6, "#fff") + ell(13.4, -1, 1.6, 1.6, "#fff")
        face += ell(0, 17, 6, 8, LIP) if mood == "cry" else stroke("M-7 13 q7 8 14 0", LIP, 3)
        face += ell(-23, 8, 3, 5, "#7FD0F0") + ell(23, 8, 3, 5, "#7FD0F0") if mood == "cry" else ""
    arm = stroke(f"M-16 14 L{hand[0]} {hand[1]}", SAFF, 15) + ell(hand[0], hand[1], 9, 9, SKIN) if hand else ""
    return group(x, y, s, out + f'<g transform="translate(-58 0) rotate({-rot})">{face}</g>' + arm, rot=rot)


# ---------------------------------------------------------------- places
def crag(x: float, y: float, w: float, h: float, col: str, light: str) -> str:
    """A lumpy rock like coral, as in old Persian paintings, standing on (x, y)."""
    pts = [(-.5, .05), (-.47, -.24), (-.36, -.3), (-.37, -.54), (-.22, -.6), (-.2, -.86), (0, -1), (.17, -.84), (.19, -.62), (.36, -.55), (.36, -.28), (.49, -.22), (.52, .05)]

    def lumps(k: float, close: bool) -> str:
        p = [(x + a * w * k, y + b * h * k) for a, b in pts]
        d = f"M{p[0][0]:.0f} {p[0][1]:.0f}"
        for (a, b), (c, e) in zip(p, p[1:]):
            d += f" Q{(a + c) / 2 + (e - b) * .5:.0f} {(b + e) / 2 - (c - a) * .5:.0f} {c:.0f} {e:.0f}"
        return d + ("Z" if close else "")

    return path(lumps(1, True), col, True) + stroke(lumps(.78, False), light, 6, .8) + stroke(lumps(.54, False), light, 4, .6)


def cypress(x: float, y: float, s: float = 1) -> str:
    out = stroke("M0 0 V-34", WOOD_D, 13) + path("M0 -250 Q52 -150 44 -70 Q38 -24 0 -22 Q-38 -24 -44 -70 Q-52 -150 0 -250Z", "#2E7D62") + path("M0 -250 Q52 -150 44 -70 Q38 -24 0 -22Z", "#24664F", flat=True)
    return group(x, y, s, out + stroke("M-20 -120 q8 -10 12 -24 M-24 -80 q10 -8 14 -22 M10 -90 q10 -10 14 -26 M8 -140 q8 -10 10 -22 M-8 -48 q12 -6 16 -16", "#6DB58E", 3))


def curl(x: float, y: float, s: float = 1, flip: bool = False, line: str = "#8FC9DB") -> str:
    """A curling ribbon of cloud."""
    d = "M-150 14 Q-110 26 -74 6 Q-66 -30 -34 -22 Q-16 -58 20 -36 Q56 -50 66 -16 Q100 -14 92 12 Q80 28 66 12 M-34 -22 Q-14 -14 -24 2 M20 -36 Q40 -24 26 -8 M-74 6 Q0 26 92 12"
    return group(x, y, s, stroke(d, WHITE, 19) + stroke(d, line, 4), flip, shadow=False)


def stars(pts: tuple) -> str:
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in pts)


def moon(x: float, y: float, r: float) -> str:
    return ell(x, y, r + 16, r + 16, "#FFF3C4", .16) + ell(x, y, r, r, "#FFF3C4")


def blossoms(pts: tuple) -> str:
    return "".join(stroke(f"M{a} {b} q2 -10 0 -20", "#3E8560", 3) + "".join(ell(a + 6 * math.cos(k * 1.257), b - 24 + 6 * math.sin(k * 1.257), 4.6, 4.6, c) for k in range(5)) + ell(a, b - 24, 3.2, 3.2, GOLD) for a, b, c in pts)


def nest(x: float, y: float, s: float, front: bool = True) -> str:
    """A huge nest of branches, 480 wide. Draw the back first, then who sits in it, then the front."""
    if not front:
        return group(x, y, s, ell(0, -92, 236, 44, "#5A3826") + stroke("M-226 -96 Q0 -150 226 -96 M-216 -110 Q0 -160 216 -110", WOOD, 11))
    out = path("M-244 -96 Q0 -30 244 -96 Q220 10 0 14 Q-220 10 -244 -96Z", WOOD_D)
    out += stroke("M-238 -86 Q0 -14 238 -86 M-214 -46 Q-20 14 216 -48 M-176 -14 Q20 26 180 -16", WOOD, 13) + stroke("M-250 -104 Q-80 -34 40 -36 M-40 -38 Q120 -40 254 -108 M-226 -64 Q-120 -20 -20 -8 M40 -4 Q140 -18 228 -66", "#C48D5C", 9)
    return group(x, y, s, out + stroke("M-190 -66 l-34 34 M-110 -42 l24 36 M120 -44 l-26 38 M196 -66 l30 32 M0 -30 l-20 32", "#C48D5C", 7))


def arch(x: float, y: float, w: float, h: float, col: str) -> str:
    """A pointed archway standing on (x, y); w is half its width."""
    return path(f"M{x - w} {y} V{y - h * .6:g} Q{x - w} {y - h * .86:g} {x} {y - h} Q{x + w} {y - h * .86:g} {x + w} {y - h * .6:g} V{y}Z", col)


def tiles(y: float, a: str, b: str, back: str) -> str:
    """A band of star tiles right across the page."""
    return f'<rect y="{y - 24}" width="800" height="48" fill="{back}"/>' + "".join(path(f"M{x} {y - 18} l18 18 l-18 18 l-18 -18Z", a if i % 2 else b, flat=True) + ell(x, y, 5, 5, CREAM) for i, x in enumerate(range(25, 800, 50)))


def room(wall: str, band: str, floor: str, rug: str) -> list:
    """A palace room: painted wall, a tile band, a floor with a rug."""
    out = [f'<rect width="800" height="600" fill="{wall}"/>', tiles(40, GOLD, CORAL, band), torn("M-20 456 H820 V640 H-20Z", floor)]
    return out + [path("M90 500 H710 L770 588 H30Z", rug, True), path("M122 512 H678 L716 576 H84Z", GOLD, flat=True), path("M134 518 H666 L698 570 H102Z", rug, flat=True)]


def house(x: float, y: float, w: float, h: float, wall: str, dome: str, door: str = LAPIS_D) -> str:
    out = path(f"M{-w * .36:g} {-h + 4} Q{-w * .48:g} {-h - w * .42:g} 0 {-h - w * .6:g} Q{w * .48:g} {-h - w * .42:g} {w * .36:g} {-h + 4}Z", dome) + stroke(f"M0 {-h - w * .6:g} v-14", GOLD, 5)
    out += rect(-w / 2, -h, w, h, wall) + stroke(f"M{-w / 2 + 7} {-h + 15} H{w / 2 - 7}", TURQ, 8)
    return group(x, y, 1, out + arch(0, 0, w * .18, h * .62, door))


def hills(y: float, near: str, far: str) -> list:
    return [torn(f"M-20 {y - 50} Q180 {y - 110} 380 {y - 56} Q600 {y - 100} 820 {y - 44} V640 H-20Z", far), torn(f"M-20 {y} Q240 {y - 26} 460 {y} Q660 {y + 18} 820 {y - 10} V640 H-20Z", near)]


def lamp(x: float, y: float, s: float = 1) -> str:
    """A little lamp with a flame and a soft light; (x, y) is its foot."""
    out = ell(0, -34, 58, 58, GOLD, .22) + ell(0, -34, 34, 34, GOLD, .3) + path("M-24 -18 H22 L38 -26 Q34 0 6 0 H-8 Q-24 -2 -24 -18Z", SAFF_D) + path("M34 -58 Q48 -38 36 -26 Q22 -36 34 -58Z", "#FF9A3C", flat=True)
    return group(x, y, s, out, shadow=False)


def goat(x: float, y: float, s: float, flip: bool = False) -> str:
    """A wild goat with great curved horns, standing sideways."""
    out = stroke("M-40 -50 V-4 M-22 -48 V-4 M30 -48 V-4 M46 -52 V-4", "#8A5F3C", 11) + path("M-58 -84 Q0 -104 54 -88 L74 -122 L96 -104 Q74 -44 40 -42 H-40 Q-64 -50 -58 -84Z", "#B98654")
    out += stroke("M80 -132 Q64 -190 22 -178 M92 -132 Q84 -200 40 -200", WOOD_D, 9) + path("M66 -134 Q88 -148 106 -128 L126 -104 Q120 -92 98 -98 Q72 -102 66 -134Z", "#B98654") + ell(94, -122, 4, 4.6, INK)
    return group(x, y, s, out + stroke("M106 -96 l-2 16", CREAM, 8) + stroke("M108 -103 q6 3 12 -1", INK, 2.6) + stroke("M-58 -82 l-12 -8", "#8A5F3C", 9), flip)


def helmet() -> str:
    return path("M-42 0 Q-44 -50 0 -62 Q44 -50 42 0 Q0 -14 -42 0Z", GOLD) + stroke("M0 -60 V-84 M-40 -8 Q0 -22 40 -8", SAFF_D, 6) + ell(0, -34, 8, 8, CORAL)


STARS = stars(((60, 60), (150, 130), (250, 50), (380, 90), (470, 40), (590, 110), (680, 50), (760, 140), (320, 160)))
PINK, PINK_L, MAUVE, MAUVE_L, SEA, SEA_L = "#E98E86", "#FFD0C2", "#A98BC4", "#DCC9EC", "#5FB5AE", "#BFE8DC"


def zal_back(x: float, y: float, s: float) -> str:
    """Zal sitting on the ground, seen from behind."""
    out = path("M-30 -92 Q-52 -40 -50 0 H50 Q52 -40 30 -92 Q0 -102 -30 -92Z", SAFF) + stroke("M-46 -30 Q0 -20 46 -30", CORAL, 9)
    hair = path("M-46 -84 Q-54 -120 -44 -142 L-52 -148 Q-40 -168 -28 -168 L-30 -180 Q-12 -180 -4 -174 L6 -186 L16 -172 L34 -176 L36 -162 L52 -152 L44 -140 Q54 -118 46 -84 L32 -98 L22 -80 L10 -96 L0 -78 L-12 -96 L-22 -80 L-32 -98Z", WHITE)
    return group(x, y, s, out + hair + stroke("M-20 -156 Q-28 -130 -24 -106 M2 -164 V-106 M22 -156 Q30 -130 26 -106", WHITE_D, 3))


def bed(x: float, y: float, s: float, name: str, mood: str, quilt: str, band: str) -> str:
    """Somebody tucked up in bed, sitting against a big pillow."""
    out = rect(-130, -190, 260, 180, WOOD, 26) + ell(0, -128, 92, 52, CREAM) + who(name, 0, 38, .92, mood)
    out += path("M-124 -84 Q0 -104 124 -84 L146 50 H-146Z", quilt) + path("M-124 -84 Q0 -104 124 -84 L127 -64 Q0 -84 -127 -64Z", CREAM, flat=True)
    return group(x, y, s, out + "".join(path(f"M{a} -46 l12 14 l-12 14 l-12 -14Z", band, flat=True) for a in (-90, -45, 0, 45, 90)))


# ---------------------------------------------------------------- pages
svg(1, "Zal and the Simurgh",
    "A boy with snow-white hair and a saffron tunic rides on the back of the Simurgh, a huge bird with a coral head, a saffron chest, great wings of coral, turquoise and blue, and long curling tail plumes. They fly over pink and purple rocks in a golden sky.", GOLDEN,
    [curl(150, 110, .9), curl(690, 400, .8, True), crag(90, 620, 260, 190, PINK, PINK_L), crag(700, 620, 300, 150, MAUVE, MAUVE_L), crag(400, 640, 260, 120, SEA, SEA_L), cypress(250, 600, .6), cypress(560, 604, .5),
     simurgh_fly(430, 340, 1.28, (-168, -118, 230), (-98, -52, 215), "happy", rider=who("zal", 26, 34, .66, "happy", right=(76, -36)))])

svg(2, "A baby with white hair",
    "In a palace room with a tile band, a baby with snow-white hair lies in a wooden cradle. Mama, in a plum robe and a cream headscarf, smiles at him. Sam, a big man in a blue robe and coral turban with a dark beard, looks on in surprise.", AQUA,
    room("#F6D9A4", TURQ_D, "#C9805A", CORAL) + [arch(400, 340, 88, 250, TURQ), arch(400, 340, 72, 224, "#A9DDE4"), cypress(400, 344, .62), who("mama", 212, 560, 1.4, "happy", right=(318, 380)), who("sam", 640, 566, 1.55, "oh"),
     baby(424, 432, 1.15), group(424, 548, 1.1, path("M-124 -84 Q0 -52 124 -84 Q112 -14 60 -12 H-60 Q-112 -14 -124 -84Z", WOOD) + stroke("M-84 -10 Q0 14 84 -10", WOOD_D, 13) + "".join(path(f"M{a} -52 l11 12 l-11 12 l-11 -12Z", GOLD, flat=True) for a in (-60, -20, 20, 60)))])

svg(3, "Whisper, whisper",
    "In a street of domed houses, three neighbours, a man in green, a woman in rose and a man in brown, whisper together, each with a hand up by the mouth. Sam stands apart with his hands over his ears, looking sad.", GOLDEN,
    [curl(520, 80, .8)] + hills(430, "#E8B871", "#D9925F") + [house(110, 450, 170, 180, "#F8E2B8", TURQ), house(300, 440, 150, 150, "#F3CDA0", CORAL), house(500, 446, 160, 190, "#F8E2B8", LAPIS), house(700, 440, 170, 150, "#F3CDA0", TURQ),
     who("green", 110, 574, 1.2, "talk", right=(160, 380)), who("rose", 238, 584, 1.12, "oh", left=(192, 396)), who("brown", 366, 574, 1.2, "talk", left=(316, 380)), who("sam", 636, 584, 1.4, "sad", left=(582, 326), right=(690, 326)),
     stroke("M430 300 q14 -14 28 0 t28 0 M440 330 q14 -14 28 0 t28 0 t28 0 M434 360 q14 -14 28 0 t28 0", CORAL_D, 5)])

svg(4, "Look up",
    "The white-haired baby in his saffron wrap lies on a flat rock high in the mountains. Down below, Sam walks away, small and sad. Above the baby the Simurgh is already swooping down with her great wings spread.", ROSE,
    [curl(130, 90, .8), crag(130, 480, 260, 270, MAUVE, MAUVE_L), crag(740, 600, 260, 330, SEA, SEA_L), torn("M-20 520 Q140 490 300 530 V640 H-20Z", "#C98468"), crag(470, 660, 470, 230, PINK, PINK_L), torn("M270 474 Q440 446 640 470 Q676 490 640 512 Q450 528 280 510 Q250 490 270 474Z", "#F8D9B8"),
     who("sam", 96, 588, .62, "sad"), baby(440, 460, 1.0, "cry"), simurgh_fly(570, 226, 1.0, (-168, -112, 200), (-92, -48, 190), "talk", flip=True)])

svg(5, "Not breakfast",
    "Very close, the Simurgh bends her huge coral head down to the baby. He has stopped crying, and he reaches up and holds on to the tip of her golden beak.", AQUA,
    [curl(150, 100, .9), crag(60, 420, 260, 250, MAUVE, MAUVE_L), torn("M-20 500 Q300 450 820 510 V640 H-20Z", "#F0A892"), simurgh(690, 800, 2.1, "smile", head=(104, -226), near=(118, 160, 150), hrot=14, flip=True), baby(232, 508, 1.75, "smile", 0, (52, -58))])

svg(6, "Up, up, up",
    "The Simurgh flies high above the clouds with her wings spread wide. She carries the baby tucked safely in her feet. Far below are tiny rocks and tiny cypress trees.", AQUA,
    [ell(690, 100, 62, 62, "#FFF0B8", .6), ell(690, 100, 44, 44, GOLD), torn("M-20 540 Q200 500 420 536 Q640 500 820 540 V640 H-20Z", "#E9B87A"), crag(90, 580, 110, 80, PINK, PINK_L), crag(700, 584, 140, 90, MAUVE, MAUVE_L), *[cypress(a, 580, .24) for a in (190, 220, 420, 560, 590)],
     curl(170, 470, 1), curl(620, 460, 1.1, True), curl(130, 90, .7), simurgh_fly(440, 280, 1.15, (-172, -122, 225), (-100, -56, 215), "happy", load=baby(28, 92, .8))])

svg(7, "One, two, three, four",
    "In a huge nest of branches sit three fluffy chicks, one coral, one turquoise and one lilac, with the white-haired baby between them. The chicks cheep at the Simurgh, who looks down at them all.", GOLDEN,
    [curl(150, 90, .9), curl(420, 150, .6, True), crag(400, 660, 760, 150, PINK, PINK_L), nest(400, 580, 1.5, False), simurgh(650, 580, 1.1, "talk", head=(84, -262), hrot=10, flip=True, legs=False), chick(120, 494, 1.15, *BROOD[0], "cheep", "up"), chick(236, 480, 1.05, *BROOD[1], "cheep"), baby(384, 436, 1.05), chick(520, 496, 1.05, *BROOD[2], "cheep"), nest(400, 590, 1.5)])

svg(8, "Under my wing",
    "On a stormy night the Simurgh spreads one great wing like a blanket. Three chicks and the white-haired baby sleep in a row beneath it, with only their heads peeping out, while rain falls and lightning flashes far away.", STORM,
    [path("M96 40 L60 130 L92 126 L66 210 L136 100 L102 104 L130 40Z", GOLD), stroke(" ".join(f"M{(i * 137) % 800} {(i * 71) % 330} l-10 30" for i in range(34)), "#A9B9E8", 4, .7), nest(400, 580, 1.5, False), simurgh(640, 590, 1.25, "happy", head=(72, -250), near=(), hrot=18, flip=True, legs=False),
     chick(112, 464, 1.0, *BROOD[0], "asleep"), chick(216, 460, 1.0, *BROOD[1], "asleep"), baby(386, 395, 1.0, "asleep"), chick(436, 457, 1.0, *BROOD[2], "asleep"), wing(650, 462, 173, 183, 610, w=27), nest(400, 604, 1.5)])

svg(9, "Lessons",
    "At sunset on a mountain ledge, the Simurgh points one wing at the evening star. Zal, now a boy with thick white hair, a saffron tunic and turquoise trousers, points at it too. The three chicks beside him have their beaks wide open.", ROSE,
    [path("M640 60 l9 24 l26 1 l-20 16 l7 25 l-22 -14 l-22 14 l7 -25 l-20 -16 l26 -1Z", CREAM), curl(180, 90, .8), crag(730, 500, 220, 230, MAUVE, MAUVE_L), cypress(60, 520, .9), torn("M-20 500 Q300 470 820 506 V640 H-20Z", "#D98A6E"), simurgh(330, 566, 1.12, "talk", head=(22, -294), hrot=-14, far=(-50, -20, 270)),
     who("zal", 500, 566, .9, "talk", right=(566, 372)), chick(596, 582, .8, *BROOD[0], "cheep"), chick(670, 572, .8, *BROOD[1], "cheep"), chick(744, 586, .75, *BROOD[2], "cheep")])

svg(10, "Zal tries to fly",
    "The three chicks flap in the air. Zal has jumped off a rock with his arms out wide and is tumbling down towards the big nest, mouth open. The Simurgh watches from the side.", AQUA,
    [curl(660, 80, .8, True), curl(90, 60, .6), crag(60, 640, 300, 300, MAUVE, MAUVE_L), nest(520, 590, 1.15, False), chick(300, 170, .8, *BROOD[0], "cheep", "up", -10), chick(440, 130, .8, *BROOD[1], "smile", "up", 8), chick(580, 190, .8, *BROOD[2], "cheep", "up", 6),
     simurgh(190, 590, 1.05, "smile"), group(530, 330, 1, who("zal", 0, 90, .95, "oh", left=(-96, -76), right=(96, -76)), rot=38, shadow=False), nest(520, 600, 1.15)])

svg(11, "A little light",
    "At night, Zal sits on the dark mountaintop, seen from behind, with the Simurgh standing beside him. They look out at a tiny faraway town, where one window shines gold.", NIGHT,
    [STARS, moon(660, 110, 40), torn("M-20 440 Q200 400 420 440 Q640 410 820 436 V640 H-20Z", "#2C3F86"), *[house(a, 508, 46, 40, "#6B78B8", c, "#26336F") for a, c in ((560, "#3E7F9C"), (616, "#7A5C9A"), (734, "#3E7F9C"))], ell(676, 482, 60, 60, GOLD, .28), ell(676, 482, 42, 42, GOLD, .5), house(676, 508, 54, 52, "#8390CC", "#7A5C9A", "#8390CC"), rect(666, 472, 20, 22, GOLD),
     torn("M-20 500 Q240 474 440 506 Q500 540 520 640 H-20Z", "#5A4A8C"), simurgh(230, 500, .95, "smile", head=(74, -276), hrot=10), zal_back(380, 520, .95)])

svg(12, "Sam's dream",
    "Sam, his beard now grey, sleeps in a big wooden bed. Above him in a dream cloud stands a white-haired boy in saffron holding a coral banner, and beside him an old man in cream points down at Sam.", NIGHT,
    room("#3A4A93", LAPIS_D, "#5B4A86", PLUM) + [bed(190, 580, 1.25, "oldsam", "asleep", CORAL, GOLD), ell(352, 340, 12, 12, CREAM), ell(386, 306, 18, 18, CREAM),
     path("M400 250 Q360 200 414 168 Q400 96 480 100 Q520 50 586 84 Q650 50 690 104 Q766 104 760 180 Q800 230 752 276 Q766 350 690 352 Q640 398 582 364 Q510 392 470 346 Q396 340 400 250Z", CREAM, True), path("M430 300 Q580 270 730 296 Q728 330 684 330 Q640 366 582 340 Q510 362 482 324 Q430 326 430 300Z", "#F3C08A", flat=True),
     who("sage", 516, 326, .84, "talk", left=(452, 262)), stroke("M690 330 V98", WOOD_D, 7), path("M690 100 Q650 88 622 108 Q646 120 620 142 Q656 152 690 144Z", CORAL), who("zal", 640, 330, .84, "smile", right=(690, 240))])

svg(13, "Not Zal",
    "On the mountainside, two of Sam's men in turquoise tunics and golden helmets search among the rocks. One holds the beard of a goat with great curved horns, the other peers round a purple rock.", AQUA,
    [curl(420, 70, .8), crag(90, 480, 260, 260, PINK, PINK_L), crag(420, 470, 200, 170, SEA, SEA_L), torn("M-20 460 Q300 420 820 470 V640 H-20Z", "#E9B87A"), who("man", 660, 520, 1.0, "oh", left=(606, 400)), crag(730, 620, 230, 290, MAUVE, MAUVE_L),
     goat(240, 584, 1.5), who("man", 500, 574, 1.15, "hmm", left=(406, 452)), blossoms(((60, 580, CORAL), (560, 584, LILAC)))])

svg(14, "I was wrong",
    "Sam, small and grey-bearded, stands on a steep mountain path with one arm raised and calls up. High above him, over the edge of the great nest, look the Simurgh, Zal and a turquoise chick.", GOLDEN,
    [curl(640, 90, .9, True), curl(420, 300, .7), crag(720, 640, 260, 280, SEA, SEA_L), crag(210, 660, 520, 470, PINK, PINK_L), nest(220, 250, .92, False), simurgh(130, 262, .62, "smile", head=(92, -250), hrot=16, legs=False), kneel("zal", 262, 262, .72, "oh", (228, 220), (298, 220)), chick(366, 200, .6, *BROOD[1], "smile"), nest(220, 258, .92),
     torn("M380 530 Q560 500 820 520 V640 H340Z", "#D98A6E"), who("oldsam", 560, 574, .95, "talk", right=(618, 372)), cypress(740, 560, .7)])

svg(15, "A hug",
    "The Simurgh bends her head over Zal and folds a wing around him. Zal leans on her, sad. Two chicks, one coral and one lilac, look up sadly beside them.", ROSE,
    [curl(660, 110, .9), crag(740, 560, 240, 260, MAUVE, MAUVE_L), torn("M-20 520 Q300 480 820 524 V640 H-20Z", "#C9738A"), simurgh(290, 600, 1.45, "sad", head=(112, -262), near=(), hrot=24), who("zal", 470, 596, 1.12, "sad", left=(404, 440), right=(520, 480)), wing(330, 420, 12, 48, 250), chick(650, 580, 1.05, *BROOD[0], "sad"), chick(748, 588, .85, *BROOD[2], "sad")])

svg(16, "The feather",
    "Very close, Zal holds up a long shining feather of turquoise, coral and gold. The Simurgh looks at him kindly. The turquoise chick holds out a pink worm.", GOLDEN,
    [ell(400, 250, 190, 190, "#FFF3C4", .6), torn("M-20 540 Q400 500 820 540 V640 H-20Z", "#E48A6A"), simurgh(690, 690, 1.75, "smile", head=(70, -270), flip=True), who("zal", 190, 690, 1.75, "smile", right=(356, 420), hold=big_feather(0, 24, .95, 8)), chick(440, 596, 1.0, *BROOD[1], "smile"), stroke("M410 556 q10 -14 22 -4 t22 0 t24 -6", "#F08FA0", 9)])

svg(17, "Sorry",
    "Sam kneels on the grass in front of Zal and holds out both hands. Zal, with the feather in one hand, puts his other hand in his father's. The Simurgh stands behind Zal and watches.", AQUA,
    [curl(300, 90, .9), crag(90, 470, 240, 230, PINK, PINK_L), crag(400, 450, 200, 150, MAUVE, MAUVE_L), torn("M-20 450 Q300 420 820 456 V640 H-20Z", "#9CBF72"), simurgh(640, 566, 1.12, "smile", head=(70, -286), flip=True), kneel("oldsam", 230, 572, 1.4, "sad", (170, 470), (346, 464)), who("zal", 440, 580, 1.0, "smile", left=(352, 460), right=(500, 484), hold=big_feather(0, 14, .5, 14)), blossoms(((70, 590, CORAL), (350, 596, GOLD), (760, 594, CORAL)))])

svg(18, "The lamp in the window",
    "At night, outside a domed house with a lamp shining in its window, Mama kneels and hugs Zal, both of them smiling. Sam stands beside them. The three neighbours, in green, rose and brown, look at Zal with wide eyes.", NIGHT,
    [STARS, torn("M-20 470 Q300 440 820 476 V640 H-20Z", "#4E5C9A"), group(470, 490, 1, path("M-120 -276 Q-160 -390 0 -440 Q160 -390 120 -276Z", TURQ) + rect(-190, -280, 380, 280, "#E9C7A0") + stroke("M-176 -254 H176", TURQ_D, 12) + arch(90, 0, 58, 190, LAPIS_D) + arch(-122, -80, 56, 140, WOOD_D) + arch(-122, -86, 46, 122, "#FFE08A")), lamp(346, 402, .8),
     who("green", 66, 566, .98, "oh"), who("rose", 156, 580, .92, "oh"), who("brown", 244, 568, .98, "oh"), kneel("mama", 440, 584, 1.25, "happy", (400, 480), (530, 470)), who("zal", 536, 588, .86, "happy", left=(476, 476)), who("oldsam", 690, 580, 1.3, "smile")])

svg(19, "The golden helmet",
    "In a blue throne room, the king, in a coral robe and golden crown, laughs. Zal holds a golden helmet in his hand, off his head, so that all his white hair shows. Sam stands behind him, smiling.", GOLDEN,
    room("#3E6FC0", LAPIS_D, "#D9A35E", TURQ_D) + [arch(600, 470, 130, 380, GOLD), arch(600, 470, 112, 350, CORAL_D), who("king", 600, 566, 1.45, "happy", left=(520, 430)), who("oldsam", 140, 560, 1.4, "smile"), who("zal", 330, 578, 1.12, "happy", right=(420, 420), hold=group(12, 6, .95, helmet()))])

svg(20, "Goodnight",
    "Zal sleeps in a wooden bed under a turquoise quilt. The long shining feather stands in a jar beside him. Through the arched window, under a round moon, the Simurgh flies past a faraway mountain.", NIGHT,
    room("#2B3878", LAPIS_D, "#4B3F78", PLUM) + [arch(560, 400, 150, 330, WOOD_D), arch(560, 392, 134, 302, "#4C62B4"), moon(620, 200, 30), crag(540, 396, 190, 130, "#8C79C0", "#B8A8E0"), simurgh_fly(560, 222, .26, (-168, -118, 230), (-98, -52, 215), "happy"), rect(406, 388, 308, 20, WOOD),
     bed(210, 580, 1.3, "zal", "asleep", TURQ, GOLD), rect(420, 500, 130, 22, WOOD), stroke("M436 524 V586 M534 524 V586", WOOD_D, 12), big_feather(486, 476, .95, 8), path("M462 440 H508 Q504 454 520 474 Q522 500 486 500 Q448 500 452 474 Q466 454 462 440Z", CORAL)])
