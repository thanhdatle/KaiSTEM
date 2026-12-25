#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "The Fisherman and His Wife".

Usage: python3 fisherman_gen.py <output-dir>

The cast is fixed: the fisherman = red woolly hat, cream jersey with navy stripes, brown beard, green boots;
Ilsabill = raspberry dress, white apron, auburn bun, bare feet, and a taller hat every time; the fish = gold,
with an orange back fin like a crown. The sea is a different colour on every visit, and the home on the
headland (see HOMES) grows until it is a hut again.
"""
import sys
from functools import partial

from paper import INK, burst, cloud, craft, ell, group, human_face, path, person, rect, stroke, sun, torn, tufts, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "fisherman")
Arms = tuple[tuple[float, float], tuple[float, float]]
RED, RED_D, CREAM, CREAM_D, NAVY = "#D8483A", "#A93228", "#F8EFD9", "#D9C9A6", "#2E4A7A"
ROSE, ROSE_D, HAIR, BEARD, SKIN = "#C2417C", "#932B5B", "#A84E22", "#7A4A2C", "#F0C19C"
GOLD, GOLD_L, ORANGE, ORANGE_D = "#F5B62E", "#FFE08A", "#EE7F2C", "#C75B17"
WOOD, WOOD_D, WOOD_L = "#9B6B45", "#5F4030", "#C19264"
STONE, STONE_D, STONE_L = "#A9AEC2", "#7C829B", "#D3D6E2"
REST: Arms = ((-46, -84), (46, -84))
CALL: Arms = ((-27, -160), (27, -160))
DAY = [(0, "#7CC8EA"), (1, "#EAF6EE")]
NIGHT = [(0, "#18244F"), (1, "#4C5C98")]
BLUE_SEA = ("#8AD3E4", "#4FB4D6", "#2C93C2")


# ---------------------------------------------------------------- hats
def woolly() -> str:
    out = path("M-34 -10 Q-38 -52 0 -54 Q38 -52 34 -10 Q0 -24 -34 -10Z", RED) + ell(0, -58, 14, 14, CREAM)
    return out + stroke("M-33 -13 Q0 -28 33 -13", RED_D, 11) + stroke("M-20 -20 v7 M-7 -24 v7 M7 -24 v7 M20 -20 v7", RED, 3)


def straw_hat() -> str:
    out = path("M-26 -22 Q-26 -62 0 -62 Q26 -62 26 -22Z", "#F1D27A") + path("M-58 -16 Q0 -44 58 -16 Q0 -6 -58 -16Z", "#E3BC55")
    return out + stroke("M-26 -30 Q0 -38 26 -30", "#4C8C5A", 7) + "".join(ell(20 + a, -38 + b, 6, 6, "#fff") for a, b in ((-7, 0), (7, 0), (0, -7), (0, 7))) + ell(20, -38, 5, 5, ORANGE)


def pointy() -> str:
    """The lady-of-the-castle hat, with a veil."""
    return (path("M4 -150 Q74 -130 62 -30 Q46 -70 4 -140Z", "#E9DDF6") + path("M-31 -18 L4 -156 L31 -18 Q0 -34 -31 -18Z", "#7D62B5") + path("M4 -156 L31 -18 Q18 -26 8 -27Z", "#64499B")
            + stroke("M-31 -19 Q0 -36 31 -19", GOLD, 8))


def crown(h: float = 44) -> str:
    """A gold crown h units tall. Tall ones are stacked up in tiers."""
    out, y, w, tiers = "", -18.0, 33.0, max(1, round(h / 48))
    step = h / tiers
    for i in range(tiers):
        t = w - 5
        out += path(f"M{-w} {y} L{-w - 5} {y - step - 8:g} L{-t * .5:g} {y - step * .55:g} L0 {y - step - 14:g} L{t * .5:g} {y - step * .55:g} L{w + 5} {y - step - 8:g} L{w} {y} Q0 {y - 12} {-w} {y}Z", GOLD if i % 2 == 0 else "#FFCB4F")
        out += "".join(ell(a, y - 12 - (a == 0) * 4, 5, 5, c) for a, c in ((-18, RED), (0, "#3E9FBF"), (18, "#4FA05E"))) + ell(0, y - step - 16, 5, 5, RED)
        y, w = y - step, w - 2.2
    return out


def nightcap() -> str:
    return path("M-34 -8 Q-34 -46 0 -48 Q50 -56 60 -4 Q40 -26 30 -22 Q34 -14 34 -8 Q0 -26 -34 -8Z", "#CFE0F2") + ell(60, 2, 10, 10, "#fff") + stroke("M-34 -10 Q0 -28 34 -10", "#fff", 9)


# ---------------------------------------------------------------- people
def head(who: str, mood: str, look: float, hat: str, over: str = "") -> str:
    """A head centred on (0, 0). look: -1 (left) to 1 (right) turns the face."""
    is_man, hair = who == "man", BEARD if who == "man" else HAIR
    out = "" if is_man or hat else ell(-look * 8, -38, 18, 15, HAIR)
    out += ell(-32 - look * 2, 2, 6, 8, SKIN) + ell(32 - look * 2, 2, 6, 8, SKIN) + ell(0, 0, 32, 32, SKIN)
    if is_man:
        out += path("M-33 -4 Q-36 -36 0 -37 Q36 -36 33 -4 Q26 -20 0 -20 Q-26 -20 -33 -4Z", hair)
        out += path(f"M-32 4 Q-36 50 {look * 6:g} 54 Q36 50 32 4 Q{20 + look * 8:g} 10 {14 + look * 8:g} 9 Q{look * 8:g} 4 {-14 + look * 8:g} 9 Q{-20 + look * 8:g} 10 -32 4Z", hair) + ell(look * 8, 18, 14, 10, "#F3C9A8")
    else:
        out += path("M-34 4 Q-38 -37 0 -38 Q38 -37 34 4 Q28 -20 4 -24 Q-24 -20 -34 4Z", hair)
    return out + f'<g transform="translate({look * 8:g} 0)">{human_face(mood, hair)}</g>{hat}{over}'


def toes(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    """The bottom of a bare foot, held up towards us, toes at the top."""
    inner = path("M-24 -28 Q-28 20 -16 46 Q0 60 16 46 Q26 18 26 -28 Q0 -44 -24 -28Z", SKIN) + ell(0, -14, 18, 12, "#E8A98A", .6) + ell(0, 38, 12, 9, "#E8A98A", .6)
    return group(x, y, s, inner + "".join(ell(a, b, r, r + 1, SKIN) + ell(a, b + 1, r * .5, r * .5, "#E8A98A") for a, b, r in ((-20, -44, 10), (-5, -49, 7.5), (8, -48, 6.8), (19, -43, 6), (28, -35, 5.2))), rot=rot)


def folk(who: str, x: float, y: float, s: float, mood: str = "smile", look: float = 0, arms: Arms = REST, hat: str | None = None, front: str = "",
         sit: bool = False, feet: bool = True, tilt: float = 0, rot: float = 0, call: bool = False, cape: bool = False) -> str:
    """The fisherman ("man") or Ilsabill ("wife"), about 230 units tall, 180 when sitting. call: hands cupped round the mouth."""
    is_man, drop = who == "man", 50 if sit else 0
    out, top = "", ""
    if cape:
        out += path(f"M-30 {drop - 152} Q-84 {-60 + drop / 2} -78 -4 Q0 8 78 -4 Q84 {-60 + drop / 2} 30 {drop - 152}Z", "#7B2FA0")
    if is_man:
        legs = "M-12 -34 Q-34 -44 -28 -14 M12 -34 Q34 -44 28 -14" if sit else "M-15 -80 V-20 M15 -80 V-20"
        out += stroke(legs, "#6B5B52", 23)
        out += "".join(path(f"M{a - 12} -30 H{a + 12} V-10 Q{a + b * 20} -8 {a + b * 20} 0 H{a - b * 12}Z", "#3E7253") for a, b in (((-28, -1), (28, 1)) if sit else ((-15, -1), (15, 1))))
        top += path("M-26 -150 Q-38 -113 -40 -74 Q0 -66 40 -74 Q38 -113 26 -150 Q0 -160 -26 -150Z", CREAM)
        top += stroke(" ".join(f"M{-w} {b} Q0 {b + 7} {w} {b}" for b, w in ((-134, 27), (-118, 31), (-102, 34), (-86, 36))), NAVY, 6)
    else:
        if feet:
            out += "".join(ell(a, -5, 15, 8, SKIN) + stroke(f"M{a - 7} -3 v4 M{a} -2 v4 M{a + 7} -3 v4", "#D99A78", 2) for a in (-19, 19))
        if sit:
            out += path("M-28 -62 Q-62 -50 -54 -12 Q0 0 54 -12 Q62 -50 28 -62Z", ROSE) + path("M-24 -60 Q-40 -40 -34 -14 Q0 -6 34 -14 Q40 -40 24 -60Z", "#FFF6E6")
        hem = -56 if sit else -12
        body = path(f"M-26 -150 Q-30 -100 {-34 if sit else -54} {hem - drop} Q0 {hem - drop + 9} {34 if sit else 54} {hem - drop} Q30 -100 26 -150 Q0 -160 -26 -150Z", ROSE)
        body += path("M-11 -152 Q0 -130 11 -152 Q0 -157 -11 -152Z", "#FFF6E6")
        top += body + ("" if sit else path("M-22 -106 H22 L36 -18 Q0 -10 -36 -18Z", "#FFF6E6")) + stroke("M-30 -106 Q0 -101 30 -106", "#FFF6E6", 6)
    if cape:
        top += path("M-34 -152 Q0 -166 34 -152 Q46 -128 40 -112 Q0 -96 -40 -112 Q-46 -128 -34 -152Z", "#FFFDF6") + stroke("M-13 -144 v5 M13 -144 v5 M0 -132 v5 M-15 -118 v5 M15 -118 v5", INK, 3.4)
    col, shade = (CREAM, CREAM_D) if is_man else (ROSE, ROSE_D)
    hands = CALL if call else arms
    sleeves = "".join(stroke(d, shade, 20) + stroke(d, col, 16) for d in (f"M{a * 25} -138 Q{(a * 25 + hx) / 2 + a * (26 if call else 12):g} {(-138 + hy) / 2 + (40 if call else 10):g} {hx} {hy}" for a, (hx, hy) in zip((-1, 1), hands)))
    palms = "" if call else "".join(ell(hx, hy, 9.5, 9.5, SKIN) for hx, hy in hands)
    cupped = "".join(f'<g transform="translate({look * 8 + a * 20:g} 20) rotate({a * -12})">' + ell(0, 0, 9, 17, "#D99A78") + ell(a, 0, 8, 16, SKIN) + stroke(f"M{a * -2} -9 v16", "#D99A78", 2) + "</g>" for a in (-1, 1)) if call else ""
    face = f'<g transform="translate(0 -188) rotate({tilt:g})">{head(who, mood, look, woolly() if hat is None and is_man else hat or "", cupped)}</g>'
    top += f'<rect x="-9" y="-164" width="18" height="18" fill="{SKIN}"/>' + sleeves + front + palms + face
    return group(x, y, s, out + (f'<g transform="translate(0 {drop})">{top}</g>' if sit else top), rot=rot)


def guard(x: float, y: float, s: float, skin: str, coat: str, arms: Arms = REST, front: str = "", mood: str = "smile") -> str:
    hat = path("M-29 -14 L-25 -68 H25 L29 -14 Q0 -26 -29 -14Z", "#3A3550") + ell(0, -46, 8, 8, GOLD)
    return person(x, y, s, robe=coat, robe_d="#2C4F6E", hair="#4A3328", skin=skin, legs="#F1E7D2", shoes="#33303A", mood=mood, arms=arms, front=stroke("M-34 -98 H34", GOLD, 6) + front, hat=hat)


# ---------------------------------------------------------------- the fish
def fish(x: float, y: float, s: float, mood: str = "dry", flip: bool = False, rot: float = 0, shadow: bool = True) -> str:
    """The golden fish from the side, facing right, about 270 long. mood: dry (half-shut eyes), talk, asleep, oh."""
    out = path("M-72 0 Q-120 -66 -158 -62 Q-134 -24 -138 0 Q-134 28 -158 64 Q-116 66 -72 0Z", ORANGE) + stroke("M-92 -4 L-142 -46 M-96 0 H-130 M-92 6 L-142 48", ORANGE_D, 4)
    out += path("M-44 -44 L-42 -84 L-16 -66 L2 -102 L20 -68 L48 -88 L46 -44Z", ORANGE) + ell(-42, -86, 5, 5, GOLD_L) + ell(2, -104, 6, 6, GOLD_L) + ell(49, -90, 5, 5, GOLD_L)
    out += path("M-92 0 Q-50 -60 28 -58 Q98 -52 114 4 Q92 54 24 56 Q-50 56 -92 0Z", GOLD) + path("M-66 22 Q0 34 106 22 Q86 54 24 56 Q-32 56 -66 22Z", GOLD_L, flat=True)
    out += stroke(" ".join(f"M{a} {b} q10 9 0 18" for a, b in ((-58, -10), (-38, -26), (-38, -4), (-18, -38), (-18, -16), (-18, 6), (2, -44), (2, -24))), ORANGE, 4)
    out += stroke("M30 -46 Q16 0 32 42", ORANGE_D, 4) + path("M2 6 Q-34 8 -46 38 Q-14 42 10 24Z", ORANGE) + ell(58, 14, 11, 8, "#F0705F", .5)
    if mood == "asleep":
        out += stroke("M58 -14 q13 11 26 0", INK, 5)
    else:
        out += ell(70, -16, 17, 17, "#fff") + ell(75, -13, 8, 8, INK) + ell(78, -16, 2.6, 2.6, "#fff")
        out += path("M52 -14 Q52 -35 70 -35 Q88 -35 88 -14 Q70 -20 52 -14Z", ORANGE, flat=True) if mood in ("dry", "talk") else ""
        out += stroke("M52 -42 Q70 -52 88 -40", ORANGE_D, 5)
    if mood in ("talk", "oh"):
        out += path("M112 6 Q96 6 84 14 Q90 34 104 26 Q110 18 112 6Z", "#8E3B33", flat=True)
    else:
        out += stroke("M110 14 Q96 22 82 16", "#8E3B33", 5)
    return group(x, y, s, out, flip, shadow, rot)


# ---------------------------------------------------------------- homes, small to large
def hut(mended: bool = False, lit: str = "") -> str:
    """An old pigsty: about 200 wide and 170 tall, origin at the middle of the ground line."""
    out = path("M-86 0 L-92 -92 L88 -100 L84 0Z", WOOD_D)
    out += "".join(path(f"M{a} 0 L{a - 3 + i % 3 * 2} {-92 - i % 2 * 5} H{a + 23} L{a + 25} 0Z", (WOOD, WOOD_L, "#86593A")[i % 3]) for i, a in enumerate(range(-86, 80, 28)))
    out += path("M-58 0 L-60 -68 L-18 -70 L-16 0Z", "#3A2820") + (path("M-58 0 L-60 -68 L-18 -70 L-16 0Z" if lit else "M-58 0 L-60 -68 L-24 -62 L-22 4Z", "#7C9A8E") + ell(-28, -30, 3.5, 3.5, INK))
    out += rect(14, -72, 52, 42, "#FFD970" if lit else "#5B7480") + lit + stroke("M14 -72 H66 V-30 H14Z" + ("" if lit else " M40 -72 V-30"), "#6B4A34", 6)
    out += path("M-112 -84 L-72 -150 Q0 -166 74 -156 L110 -90 Q0 -106 -112 -84Z", "#8D7B52") + stroke("M-94 -92 L-64 -142 M-62 -96 L-42 -148 M-26 -100 L-16 -152 M22 -102 L16 -154 M58 -100 L44 -152 M88 -96 L66 -148", "#6B5C3A", 4)
    if mended:
        return out + path("M-6 -148 L56 -152 L60 -112 L-2 -108Z", RED) + "".join(ell(a, b, 5, 5, "#fff") for a, b in ((12, -136), (34, -140), (22, -122), (46, -124))) + stroke("M0 -143 l4 4 M50 -146 l-3 4 M4 -114 l3 -4 M54 -118 l-4 -3", INK, 3)
    return out + path("M2 -142 L18 -150 L30 -140 L50 -146 L54 -122 L36 -114 L22 -120 L6 -112Z", "#2C2230")


def cottage() -> str:
    """White walls, a warm red roof, about 250 wide and 210 tall."""
    out = rect(48, -206, 26, 60, "#B5603F") + path("M-108 0 V-112 H108 V0Z", "#FFF3DA") + stroke("M-108 -56 H108 M-34 -110 V0 M34 -110 V0", WOOD, 6)
    out += path("M-132 -104 L-84 -190 H84 L132 -104Z", "#CF5F3C") + path("M0 -190 H84 L132 -104 H0Z", "#B84F30") + stroke("M-118 -128 H118 M-104 -152 H104 M-94 -172 H94", "#9A3F26", 3)
    out += path("M-24 0 V-62 Q0 -90 24 -62 V0Z", "#3F7F86") + ell(14, -32, 4, 4, GOLD)
    return out + "".join(rect(a, -92, 40, 40, "#BFE3EE") + stroke(f"M{a} -92 h40 v40 h-40Z M{a + 20} -92 v40 M{a} -72 h40", "#FFFDF6", 4) + rect(a - 4, -52, 48, 11, ORANGE) for a in (-90, 50))


def flag(x: float, y: float, col: str) -> str:
    return stroke(f"M{x} {y} v-34", WOOD_D, 4) + path(f"M{x} {y - 34} l34 9 l-34 11Z", col)


def tower(x: float, w: float, h: float, col: str, roof: str) -> str:
    out = path(f"M{x - w / 2} 0 V{-h} H{x + w / 2} V0Z", col) + path(f"M{x - w / 2 - 10} {-h} L{x} {-h - w * 1.3:g} L{x + w / 2 + 10} {-h}Z", roof)
    return out + path(f"M{x} {-h - w * 1.3:g} L{x + w / 2 + 10} {-h} H{x + 6}Z", "#00000022", flat=True) + rect(x - 7, -h + 24, 14, 28, "#3F4664", 6)


def castle(col: str = STONE, roof: str = "#4C6FA8", tall: float = 1) -> str:
    """A stone castle, about 380 wide and 330 tall. tall > 1 stretches the towers into a palace."""
    out = flag(-70, -270 * tall, RED) + flag(76, -300 * tall, GOLD) + tower(-70, 62, 200 * tall, STONE_D if col == STONE else col, roof) + tower(76, 70, 220 * tall, STONE_D if col == STONE else col, roof)
    out += path("M-130 0 V-130 H-108 V-114 H-84 V-130 H-60 V-114 H-36 V-130 H-12 V-114 H12 V-130 H36 V-114 H60 V-130 H84 V-114 H108 V-130 H130 V0Z", col)
    out += tower(-150, 70, 150 * tall, col, roof) + tower(150, 70, 160 * tall, col, roof) + path("M-36 0 V-58 Q0 -104 36 -58 V0Z", "#4B3428") + stroke("M-18 -72 V0 M0 -80 V0 M18 -72 V0 M-34 -30 H34", "#8A6A4A", 3)
    return out + stroke("M-100 -60 h20 M-90 -84 h20 M70 -50 h20 M82 -78 h20 M-160 -70 h18 M144 -90 h18 M-104 -26 h20 M94 -22 h20", STONE_L if col == STONE else "#FFE9A6", 5)


def gold_palace() -> str:
    return castle("#E8B84A", "#B8432F", 1.35)


def gold_tower() -> str:
    """The emperor's palace: the golden palace with one tower that goes up and up."""
    return tower(0, 84, 520, "#F0C14F", "#7B2FA0") + gold_palace()


HOMES = {"hut": hut, "cottage": cottage, "castle": castle, "palace": gold_palace, "tower": gold_tower}


def headland(kind: str, col: str, x: float = 690, y: float = 330, s: float = .5) -> str:
    """The same far hill every time, with whichever home stands on it now."""
    return group(x, y, s, HOMES[kind]()) + torn(f"M{x - 190} 640 Q{x - 170} {y + 20} {x - 70} {y - 2} Q{x} {y - 10} {x + 80} {y - 2} Q{x + 160} {y + 12} {x + 190} 640Z", col)


# ---------------------------------------------------------------- the sea
def waves(y: float, amp: float, n: int, col: str, phase: float = 0, core: str = "#FFFDF6") -> str:
    """One torn sheet of sea with n pointed crests, amp high."""
    step, x = 900 / n, -40 - phase
    d = f"M{x:g} {y:g}"
    for i in range(n + 2):
        d += f" Q{x + step * (i + .5):g} {y + amp * 2:g} {x + step * (i + 1):g} {y:g}"
    return torn(d + f" V660 H{x:g}Z", col, core)


def curls(pts: list, col: str = "#fff", w: float = 7) -> str:
    """Curling foam; each point is (x, y, scale)."""
    return "".join(group(a, b, s, stroke("M-60 22 Q-30 -34 14 -26 Q44 -16 34 6 Q22 22 8 8 Q6 -4 18 -4", col, w), shadow=False) for a, b, s in pts)


def glints(pts: list) -> str:
    return stroke(" ".join(f"M{a} {b} q14 -7 28 0" for a, b in pts), "#fff", 4, .8)


def shore(col: str = "#EBD49C", far: float = 330, y: float = 470) -> str:
    return torn(f"M-20 {y} Q{far * .5:g} {y - 26} {far * .8:g} {y + 24} Q{far} {y + 60} {far + 50} 640 H-20Z", col)


def bubbles(pts: list) -> str:
    return "".join(ell(a, b, r, r, "#fff", .55) + ell(a - r * .3, b - r * .3, r * .3, r * .3, "#fff") for a, b, r in pts)


def rock(x: float, y: float, s: float, col: str = "#6C7186") -> str:
    return group(x, y, s, path("M-80 0 Q-84 -60 -40 -84 Q0 -108 44 -78 Q86 -50 80 0Z", col) + path("M-40 -84 Q0 -108 44 -78 L10 -50Z", "#fff3", flat=True))


def drops(pts: list, col: str = "#6FC3E8") -> str:
    return "".join(path(f"M{a} {b} q-9 14 0 20 q9 -6 0 -20Z", col) for a, b in pts)


def bolt(x: float, y: float, s: float) -> str:
    return group(x, y, s, path("M20 0 L-24 74 L4 70 L-20 150 L44 52 L14 56 L44 0Z", "#FFE27A"))


def stars(pts: list) -> str:
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in pts)


# ---------------------------------------------------------------- land, rooms, animals
def hill(col: str = "#8FC06A", y: float = 450) -> str:
    return torn(f"M-20 {y + 20} Q200 {y - 40} 430 {y - 14} Q640 {y - 30} 820 {y + 16} V640 H-20Z", col)


def hen(x: float, y: float, s: float, col: str = "#fff", flip: bool = False) -> str:
    out = stroke("M-6 -14 V0 M8 -14 V0", ORANGE, 4) + path("M-40 -52 Q-26 -36 0 -40 Q18 -44 20 -66 Q40 -70 40 -46 Q38 -10 0 -10 Q-34 -12 -40 -52Z", col)
    return group(x, y, s, out + path("M22 -66 q0 -12 7 -8 q6 -8 9 2 q8 0 2 10Z", RED) + path("M40 -56 l13 5 l-13 5Z", ORANGE) + ell(32, -56, 3, 3, INK) + stroke("M-16 -32 q12 12 24 0", "#C9A46C", 4), flip)


def duck(x: float, y: float, s: float, flip: bool = False) -> str:
    out = stroke("M-4 -12 V0 M10 -12 V0", ORANGE, 4) + path("M-44 -40 Q-20 -36 6 -40 Q8 -72 28 -72 Q46 -70 42 -48 Q44 -8 0 -8 Q-36 -10 -44 -40Z", "#F7D65A")
    return group(x, y, s, out + path("M42 -60 q16 -2 18 6 q-10 6 -19 2Z", ORANGE) + ell(32, -58, 3, 3, INK), flip)


def deer(x: float, y: float, s: float, flip: bool = False) -> str:
    out = stroke("M-34 -44 V0 M-20 -44 V0 M22 -44 V0 M36 -44 V0", "#8E5C36", 8) + ell(0, -56, 48, 23, "#B97B48") + stroke("M36 -64 L54 -104", "#B97B48", 18)
    out += ell(64, -112, 21, 13, "#B97B48") + ell(83, -110, 4, 4, INK) + ell(64, -116, 3, 3, INK) + stroke("M52 -122 L42 -152 M46 -138 L32 -144 M60 -124 L64 -154 M62 -140 L76 -148", "#6B4327", 5)
    return group(x, y, s, out + ell(-48, -62, 8, 7, "#fff") + "".join(ell(a, b, 3.6, 3.6, "#F5DDBB") for a, b in ((-20, -66), (-4, -70), (12, -64), (-10, -56))), flip)


def flowers(pts: list) -> str:
    return "".join(stroke(f"M{x} {y} v-18", "#4F7F3B", 4) + ell(x, y - 23, 8, 8, c) + ell(x, y - 23, 3, 3, "#fff") for x, y, c in pts)


def planks(cols: tuple, y: float, h: float, n: int = 10) -> str:
    w = 800 / n
    return "".join(rect(i * w, y, w - 3, h, cols[i % len(cols)], 2) for i in range(n))


def window(x: float, y: float, w: float, h: float, view: str, uid: str, frame: str = WOOD_D) -> str:
    """A framed window; view is drawn in page coordinates and clipped to the glass."""
    return (f'<clipPath id="{uid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#{uid})">{view}</g>'
            + stroke(f"M{x} {y} h{w} v{h} h{-w}Z", frame, 14))


def pot(x: float, y: float, s: float) -> str:
    return group(x, y, s, path("M-48 -62 H48 Q62 -6 28 0 H-28 Q-62 -6 -48 -62Z", "#5B6478") + ell(0, -62, 50, 14, "#3B4356") + ell(0, -60, 40, 9, "#8CCDE8"))


def curtain(x: float, col: str, col_d: str, flip: bool = False) -> str:
    return group(x, -10, 1, path("M0 0 H150 Q130 210 60 330 Q40 460 54 620 H0Z", col) + stroke("M36 10 Q40 200 20 330 M74 10 Q78 180 40 320 M112 10 Q104 160 62 300", col_d, 5) + stroke("M0 338 H62", GOLD, 14), flip)


def pillow(x: float, y: float, s: float, rot: float = 0) -> str:
    return group(x, y, s, path("M-70 -34 Q0 -46 70 -34 Q80 0 70 36 Q0 46 -70 36 Q-80 0 -70 -34Z", "#FFFDF6"), rot=rot)


def quilt(y: float, cols: tuple, x0: float = 150, x1: float = 650) -> str:
    out, n = path(f"M{x0} {y} Q{(x0 + x1) / 2} {y - 26} {x1} {y} L{x1 + 24} 610 H{x0 - 24}Z", cols[0]), 6
    w = (x1 - x0) / n
    return out + "".join(rect(x0 + 8 + i * w, y + 18 + j * 62, w - 14, 50, cols[1 + (i + j) % (len(cols) - 1)], 6) for i in range(n) for j in range(3))


def throne(x: float, y: float, s: float, h: float = 300) -> str:
    out = path(f"M-84 0 V{-h} Q-84 {-h - 60} -40 {-h - 34} Q0 {-h - 96} 40 {-h - 34} Q84 {-h - 60} 84 {-h} V0Z", GOLD) + path(f"M-60 -40 V{-h + 6} Q0 {-h - 50} 60 {-h + 6} V-40Z", "#A52F4B")
    return group(x, y, s, out + ell(0, -h - 58, 12, 12, "#3E9FBF") + rect(-100, -66, 200, 66, "#DD9E22") + stroke("M-84 -34 H84", GOLD_L, 6))


# ---------------------------------------------------------------- pages
ALL_SEAS = ["#8AD3E4", "#C9CF4B", "#3A5FA8", "#7D879B", "#2B2C3E"]

svg(1, "The Fisherman and His Wife",
    "A great golden fish leaps up between torn-paper waves of blue, yellow-green, dark blue, grey and black. On the shore the fisherman, in a red woolly hat, cups his hands to call. Ilsabill stands beside him in a raspberry dress and a tall gold crown.", DAY,
    [sun(90, 86, 38), cloud(400, 84, .9), headland("hut", "#8FC06A", 700, 226, .62), waves(300, 14, 7, ALL_SEAS[0]), waves(352, 18, 6, ALL_SEAS[1], 40), waves(404, 20, 7, ALL_SEAS[2], 10),
     fish(566, 340, 1.35, "dry", True, 30), waves(462, 22, 6, ALL_SEAS[3], 60), waves(522, 24, 7, ALL_SEAS[4], 20), shore(far=390, y=470),
     folk("man", 262, 566, 1.32, "talk", 1, call=True), folk("wife", 112, 572, 1.26, "happy", .8, ((-44, -84), (48, -120)), crown(92))])

svg(2, "The hut by the sea",
    "A tiny crooked hut stands by a blue sea, with a big hole in its roof. The fisherman, in a red woolly hat and striped jersey, and Ilsabill, in a raspberry dress and bare feet, stand on either side of it and smile at each other.", [(0, "#A9C7D6"), (1, "#EDF1E2")],
    [cloud(150, 96, 1.2, "#DCE4EA"), cloud(420, 70, 1.4, "#CFD9E2"), cloud(680, 100, 1.1, "#DCE4EA"), waves(300, 7, 9, BLUE_SEA[0]), waves(346, 8, 8, BLUE_SEA[1], 40), hill("#9DBB70", 430),
     group(400, 500, 1.75, hut()), drops([(290, 130), (350, 170), (470, 120), (540, 180), (238, 190), (610, 230)]),
     folk("man", 128, 570, 1.2, "smile", 1), folk("wife", 676, 574, 1.2, "talk", -1, ((-58, -118), (40, -92))), tufts([(40, 584), (270, 580), (540, 588), (770, 570)], "#5E8A44", 4)])

svg(3, "Heave!",
    "The fisherman sits on a rock by a clear blue sea and leans back, pulling hard on his bending fishing rod. Under the water at the end of the line is a big golden fish. The little hut stands on the far headland.", DAY,
    [sun(330, 90, 40), cloud(540, 80, .8), headland("hut", "#8FC06A"), waves(350, 7, 10, BLUE_SEA[0]), fish(560, 500, 1.05, "oh", True, 16, False),
     f'<g opacity=".34">{waves(400, 8, 9, BLUE_SEA[1], 30)}</g>', glints([(420, 440), (660, 420), (720, 540), (380, 560), (560, 590)]), shore(far=290), rock(160, 560, 1.15),
     folk("man", 160, 500, 1.3, "oh", 1, ((22, -96), (54, -104)), front=stroke("M4 -84 L92 -130 Q170 -176 206 -128", WOOD_D, 7), sit=True, rot=-8),
     stroke("M430 366 L444 470", "#fff", 3), ell(434, 396, 9, 12, RED), burst(434, 398, 20, "#fff", 4)])

svg(4, "Good morning, said the fish",
    "Close up, the fisherman stands in the shallow blue water with the great golden fish in his arms. The fish is talking, and the fisherman looks down at him with his mouth open in surprise.", DAY,
    [sun(110, 100, 46), cloud(650, 110, 1.1), waves(330, 9, 8, BLUE_SEA[0]), waves(400, 10, 7, BLUE_SEA[1], 50),
     folk("man", 370, 640, 2.35, "oh", .9, ((-58, -46), (56, -42)), front=fish(6, -72, .74, "talk", shadow=False), tilt=8), waves(556, 11, 7, BLUE_SEA[2], 20),
     drops([(210, 500), (250, 526), (560, 520), (610, 500)]), glints([(100, 480), (640, 470), (690, 600), (90, 600)])])

svg(5, "What did you ask him for?",
    "Inside the dark little hut, rain drips through a hole in the roof into a pot. Ilsabill sits on a stool with her arms out wide and her toes wiggling. The fisherman stands on the other side of the pot, one hand up.", NIGHT,
    [rect(-10, -10, 820, 620, "#33231B", 0), planks(("#6E4C38", "#7B5640", "#64432F"), 0, 480), rect(0, 470, 800, 140, "#4A3428"), path("M-20 -20 H820 V70 Q400 120 -20 70Z", "#54402F"), path("M336 26 L372 12 L404 24 L452 10 L470 48 L430 72 L402 58 L356 74Z", "#8FB4CC"),
     stroke("M-10 84 Q400 132 810 84", "#3A2820", 16), window(262, 170, 96, 84, waves(210, 5, 14, BLUE_SEA[1]), "v5"), rect(66, 250, 110, 12, WOOD_L), ell(100, 236, 13, 13, "#C76B4A"), ell(140, 236, 13, 13, "#7C9A8E"),
     drops([(400, 130), (412, 230), (398, 320), (408, 410)], "#A9DDF2"), pot(404, 566, 1.25), burst(404, 480, 20, "#A9DDF2", 4), rect(136, 500, 136, 22, WOOD_L), stroke("M156 520 V582 M252 520 V582", WOOD, 12),
     folk("wife", 204, 584, 1.6, "talk", 1, ((-70, -132), (72, -130)), sit=True), stroke("M146 590 l-14 6 M262 590 l14 6 M144 572 l-14 -4 M264 572 l14 -4", "#FFE08A", 5), folk("man", 624, 584, 1.45, "smile", -1, ((-54, -128), (46, -86)))])

svg(6, "The sea was yellow and green",
    "The sea is yellow and green. The fisherman stands on the sand and calls through his cupped hands, and the golden fish puts his head up out of the waves. Far off on the headland is the little hut.", [(0, "#E8E3A0"), (1, "#F8F3D4")],
    [cloud(180, 90, 1, "#FFFBE6"), headland("hut", "#A9B85E", 700, 300), waves(330, 10, 8, "#E3DC72"), waves(384, 13, 7, "#B9CB4C", 40), fish(508, 420, 1.15, "talk", True, 36), waves(456, 15, 7, "#8FB540", 90),
     waves(530, 16, 6, "#6C9C3C", 20), shore("#F0DCA6"), folk("man", 178, 566, 1.5, "talk", 1, call=True)])

svg(7, "A snug little cottage",
    "Where the hut was, there is a white cottage with a red roof. Ilsabill stands by the door in a straw hat with a flower, one arm up. The fisherman holds out his arms. Three white hens and two yellow ducks walk in the flower garden.", DAY,
    [sun(96, 92, 42), cloud(640, 80, .9), waves(320, 6, 9, BLUE_SEA[0]), hill("#98CB6B", 420), group(400, 482, 1.7, cottage()), path("M372 482 H430 Q470 540 560 640 H300 Q360 560 372 482Z", "#EBD49C"),
     folk("wife", 520, 536, 1.15, "happy", -1, ((-50, -96), (54, -176)), straw_hat()), folk("man", 226, 566, 1.2, "happy", 1, ((-62, -124), (62, -124))),
     hen(80, 586, .95), hen(344, 592, .85, flip=True), hen(700, 540, .85, flip=True), duck(616, 592, .95), duck(728, 592, .8), flowers([(40, 500, RED), (92, 488, "#F0B72F"), (640, 494, ROSE), (770, 510, RED), (146, 498, "#8A62C0")])])

svg(8, "Itch, itch, itch",
    "Ilsabill leans back in a green armchair in the cottage, still in her straw hat, with her bare feet up on a stool and all ten toes towards us. She has one hand in the air. Behind her the fisherman holds a blue mug and looks worried.", DAY,
    [rect(-10, -10, 820, 500, "#F6DDB0", 0), stroke(" ".join(f"M{a} 0 V480" for a in range(50, 800, 100)), "#EBC98F", 10), rect(-10, 474, 820, 140, "#B47B4E", 0), window(70, 100, 170, 150, rect(60, 90, 200, 170, "#F7B26A") + ell(150, 200, 30, 30, "#FFE08A") + torn("M40 214 Q150 190 270 214 V270 H40Z", "#6FA85A"), "v8", "#FFFDF6"),
     folk("man", 640, 560, 1.5, "sad", -1, ((-40, -104), (46, -84)), front=group(-46, -88, 1, rect(-15, -22, 30, 32, "#3E7FB8") + stroke("M-16 -14 q-14 4 0 16", "#3E7FB8", 5), shadow=False)),
     group(350, 560, 1, path("M-150 0 V-190 Q-150 -300 0 -304 Q150 -300 150 -190 V0Z", "#5C9A7C") + path("M-108 -20 V-200 Q-100 -270 0 -272 Q100 -270 108 -200 V-20Z", "#79B596")),
     folk("wife", 350, 566, 1.75, "talk", .7, ((-54, -84), (58, -182)), straw_hat(), sit=True, feet=False), group(350, 560, 1, rect(-176, -130, 48, 136, "#4B8468", 20) + rect(128, -130, 48, 136, "#4B8468", 20)),
     path("M236 552 H464 Q476 580 460 610 H240 Q224 580 236 552Z", "#C76B4A"), toes(300, 520, 1.15, -10), toes(400, 520, 1.15, 10), stroke("M246 452 l-14 -10 M236 474 h-16 M454 452 l14 -10 M464 474 h16", RED, 6)])

svg(9, "The sea was dark blue",
    "Seen from out at sea, the big golden fish floats in front of us in a dark blue, gloomy sea and blows one bubble. The fisherman, small and far away, calls from the end of a wooden jetty. The cottage stands on the headland.", [(0, "#5F7FB0"), (1, "#B3C3DA")],
    [cloud(330, 80, 1.3, "#8FA5C6"), cloud(560, 120, 1.1, "#9DB1CF"), headland("cottage", "#5F8A6E", 690, 270, .48), waves(300, 9, 9, "#5C80BA"), stroke("M30 380 V470 M120 376 V470 M210 370 V470", "#4A3428", 14), path("M-20 366 L250 356 V376 L-20 396Z", WOOD_L),
     folk("man", 200, 372, .86, "talk", 1, call=True), waves(410, 13, 7, "#3A5FA8", 60), fish(470, 474, 1.75, "dry", True, 10), waves(520, 15, 6, "#294A8C", 20), waves(574, 12, 7, "#1D3670", 70), bubbles([(262, 412, 17)])])

svg(10, "It was enormous!",
    "A huge grey stone castle with blue roofs and flags fills the hill. At the gate stand Ilsabill, in a tall pointed purple hat with a veil, and the fisherman, tipping his head back to look up. Two deer and a white sheep graze in the park.", DAY,
    [cloud(90, 90, .9), cloud(720, 60, .8), waves(350, 6, 9, BLUE_SEA[0]), hill("#86BE62", 430), group(400, 474, 1.3, castle()), path("M352 474 H448 Q480 540 590 640 H210 Q320 550 352 474Z", "#EBD49C"),
     folk("wife", 474, 574, .98, "happy", -1, ((-64, -136), (46, -84)), pointy()), folk("man", 330, 580, .98, "oh", 1, ((-46, -84), (46, -84)), tilt=-14),
     deer(104, 548, .95), deer(700, 520, .85, True), group(676, 590, 1, stroke("M-20 -20 V0 M16 -20 V0", INK, 7) + "".join(ell(a, b, 17, 15, "#FFFDF6") for a, b in ((-22, -34), (0, -42), (20, -34), (0, -26))) + ell(-38, -40, 13, 11, "#4A4048") + ell(-42, -43, 2.4, 2.4, "#fff")), tufts([(40, 590), (180, 584), (780, 560)], "#4F8A44", 4)])

svg(11, "Poke!",
    "Early morning in a grand castle bedroom with purple curtains. Ilsabill sits up in bed in a pale blue nightcap, one arm in the air, and pokes the fisherman with her elbow. He is beside her under the patchwork quilt, with his eyes still shut.", [(0, "#F7C98B"), (1, "#FBE8C4")],
    [rect(-10, -10, 820, 620, "#C9B7DC", 0), stroke(" ".join(f"M{a} 40 l14 18 l-14 18 l-14 -18Z M{a + 50} 130 l14 18 l-14 18 l-14 -18Z" for a in range(150, 700, 100)), "#B7A2CF", 5), group(400, 420, 1, path("M-280 0 V-190 Q-140 -300 0 -240 Q140 -300 280 -190 V0Z", "#A8722F") + path("M-250 0 V-176 Q-130 -270 0 -214 Q130 -270 250 -176 V0Z", "#C98F42")),
     pillow(270, 346, 1.5), pillow(530, 350, 1.5, 4), folk("man", 512, 576, 1.35, "asleep", -.4, ((-44, -84), (44, -84)), nightcap(), tilt=14), folk("wife", 312, 550, 1.45, "talk", .9, ((-62, -204), (30, -98)), nightcap(), front=stroke("M25 -138 L88 -112 L30 -98", ROSE_D, 20) + stroke("M25 -138 L88 -112 L30 -98", ROSE, 16)),
     quilt(430, ("#4C8C8A", "#F0B72F", "#E98A5B", "#F8EFD9", "#7FB6A8")), burst(452, 384, 20, RED, 5), curtain(0, "#7D62B5", "#5E4594"), curtain(800, "#7D62B5", "#5E4594", True)])

svg(12, "The sea was dark grey",
    "The sea is dark grey, with big waves and curls of white foam. The golden fish rides on top of a wave, looking down his nose. The fisherman stands on a black rock and calls to him through his cupped hands. The castle is on the headland.", [(0, "#8B94A6"), (1, "#CDD2DA")],
    [cloud(140, 80, 1.3, "#747D92"), cloud(420, 60, 1.5, "#69728A"), headland("castle", "#67776F", 716, 290, .4), waves(330, 20, 6, "#99A2B2"), waves(400, 24, 5, "#7A8499", 60),
     fish(262, 330, 1.2, "dry", False, -14), torn("M-20 460 Q60 330 260 366 Q400 380 440 470 Q560 520 820 470 V660 H-20Z", "#5F6980"), curls([(90, 424, .9), (330, 420, .9), (420, 508, .7), (130, 520, .9)]),
     rock(536, 590, 1.5, "#3F4353"), folk("man", 536, 462, 1.2, "talk", -1, call=True), waves(556, 22, 6, "#4A5369", 30), curls([(300, 566, .8), (720, 572, .8)])])

svg(13, "I am king",
    "Ilsabill sits on a golden throne in a golden crown and a purple cape with a white fur collar, over her raspberry dress. One guard beats a drum and another blows a trumpet. The fisherman stands in front and looks up at her.", [(0, "#F2C879"), (1, "#F9E6BC")],
    [rect(-10, -10, 820, 520, "#E7A95C", 0), *[rect(a, 0, 54, 480, "#F6D79A", 4) + rect(a - 10, 456, 74, 30, "#DDA94F") for a in (30, 190, 556, 716)], torn("M-20 480 H820 V640 H-20Z", "#B65A50"), path("M190 640 L262 470 H402 L480 640Z", "#7E2440"),
     rect(182, 474, 300, 36, "#DD9E22"), throne(332, 480, 1.12, 270), folk("wife", 332, 470, 1.4, "smile", -.8, ((-58, -94), (58, -94)), crown(50), sit=True, cape=True),
     guard(716, 574, 1.15, "#C98F66", "#3E7FB8", ((-40, -96), (40, -96)), front=rect(-36, -104, 72, 52, RED) + ell(0, -104, 36, 12, CREAM) + stroke("M-36 -80 L-18 -56 L0 -80 L18 -56 L36 -80", GOLD, 4) + stroke("M-40 -96 L-10 -118 M40 -96 L10 -118", WOOD_D, 6)),
     guard(598, 556, 1.05, "#F0C19C", "#3E7FB8", ((-26, -168), (-54, -170)), mood="smile") + group(598, 556, 1.05, stroke("M-10 -170 L-88 -182", "#B8701C", 11) + path("M-82 -192 L-126 -212 V-158 L-82 -172Z", "#D98A24") + ell(-26, -170, 9, 9, SKIN) + ell(-52, -174, 9, 9, SKIN), shadow=False),
     folk("man", 108, 580, 1.3, "oh", 1, ((-46, -84), (54, -124)), tilt=-8)])

svg(14, "The sea was black",
    "Under a dark sky the sea is black, and a whirlwind spins over the water. The fisherman leans into the wind on the shore, one hand holding his hat on and one beside his mouth. The golden fish looks at him from the waves. A golden palace gleams on the headland.", [(0, "#2B2A45"), (1, "#7B6F8E")],
    [cloud(120, 70, 1.5, "#3E3B5A"), cloud(620, 60, 1.6, "#3A3654"), headland("palace", "#3C4250", 690, 300, .36), waves(340, 22, 6, "#4A4A62"),
     group(420, 330, 1, stroke("M-90 -230 Q0 -270 90 -230 Q0 -196 -76 -214 M-70 -186 Q0 -216 72 -184 Q0 -154 -58 -168 M-50 -136 Q4 -160 54 -134 Q4 -110 -40 -122 M-32 -88 Q4 -104 36 -86 Q4 -68 -24 -78 M-16 -44 Q4 -54 20 -42 Q4 -30 -8 -36", "#C9C3DC", 9, .85), shadow=False),
     waves(410, 26, 5, "#32324A", 70), fish(536, 466, 1.05, "dry", True, 26), waves(486, 26, 6, "#232338", 20), curls([(440, 520, .7), (700, 500, .8)], "#B9B4CC"), waves(562, 20, 6, "#17172A", 80), shore("#9A8A78", 320),
     folk("man", 196, 574, 1.45, "oh", 1, ((-34, -226), (40, -164)), rot=9), stroke("M20 250 h70 M10 300 h50 M40 200 h40", "#C9C3DC", 6, .7)])

svg(15, "Too high up",
    "Ilsabill sits high up on a golden throne as tall as a house, in a golden crown taller than a man. Six guards stand in a row, from a giant down to one as small as a finger. Far below, the fisherman cups his hands and shouts up to her.", [(0, "#8A2F5C"), (1, "#E8935E")],
    [*[rect(a, -10, 40, 520, "#A84468", 2) for a in (20, 700)], torn("M-20 500 H820 V640 H-20Z", "#5E2147"), group(300, 540, 1, path("M-120 0 L-86 -190 H86 L120 0Z", GOLD) + path("M10 -190 H86 L120 0 H10Z", "#DD9E22") + stroke("M-112 -40 H112 M-104 -84 H104 M-96 -128 H96", GOLD_L, 6)),
     throne(300, 356, .84, 170), folk("wife", 300, 352, .84, "talk", -.8, ((-60, -118), (58, -94)), crown(236), sit=True, cape=True), folk("man", 96, 584, .76, "talk", 1, call=True, tilt=-12),
     *[guard(a, 584, k, c, "#3E7FB8") for a, k, c in ((500, 1.75, "#C98F66"), (606, 1.2, "#F0C19C"), (674, .82, "#8E5A3C"), (720, .54, "#F0C19C"), (750, .34, "#C98F66"), (772, .2, "#F0C19C"))]])

svg(16, "I did not tell it to do that!",
    "A huge orange sun is rising in the bedroom window. Ilsabill, in her pale blue nightcap, stands beside it with a cross face and one arm stretched towards it. The fisherman sits on the floor by the golden bed in his nightcap, tangled in a blanket, with his mouth open.", NIGHT,
    [rect(-10, -10, 820, 510, "#6B4A86", 0), stroke(" ".join(f"M{a} 0 V490" for a in range(20, 800, 60)), "#7A5896", 8), torn("M-20 490 H820 V640 H-20Z", "#8E3A5A"),
     window(50, 60, 320, 340, rect(40, 50, 340, 360, "#FBC27A", 0) + "".join(path(f"M210 330 L{a} {b} L{c} {d}Z", "#FFDD95", flat=True) for a, b, c, d in ((40, 200, 40, 130), (110, 40, 170, 40), (260, 40, 320, 40), (390, 130, 390, 210))) + ell(210, 330, 92, 92, "#F58A2E") + ell(210, 330, 72, 72, "#FFC247") + waves(344, 6, 9, "#4A6FA8"), "v16", GOLD),
     folk("wife", 440, 556, 1.45, "grump", -1, ((-92, -150), (40, -92)), nightcap()), group(690, 560, 1, rect(-90, -150, 230, 130, "#DD9E22") + rect(-90, -186, 230, 60, "#F8EFD9", 20) + path("M-90 -160 H140 V-80 H-90Z", "#4C8C8A")),
     folk("man", 606, 590, 1.3, "oh", -1, ((-66, -96), (60, -100)), nightcap(), sit=True, tilt=-10), path("M548 566 Q606 520 668 560 Q700 470 690 420 L740 430 Q750 560 700 596 Q620 580 560 594Z", "#4C8C8A")])

svg(17, "The biggest waves in the world",
    "A great storm. Black waves with white tops stand up like mountains, and lightning flashes in a red and black sky. The fisherman, very small, stands on a rock and calls. The golden fish sits calmly on top of the biggest wave. A golden tower stands far away.", [(0, "#1C1A30"), (.55, "#7A2A3A"), (1, "#C4533E")],
    [headland("tower", "#33283A", 78, 330, .3), cloud(140, 56, 1.7, "#2C2942"), cloud(400, 40, 1.9, "#25233A"), cloud(680, 60, 1.7, "#2C2942"), bolt(300, 84, 1.05), bolt(724, 100, .8),
     torn("M-20 420 Q120 330 220 400 Q300 420 360 400 Q520 300 640 250 Q740 330 820 340 V660 H-20Z", "#4A4863"), fish(520, 212, .95, "dry", True, 8),
     torn("M-20 520 Q180 500 290 420 Q400 250 520 240 Q610 236 640 292 Q590 300 600 360 Q640 470 820 480 V660 H-20Z", "#2E2D48"), curls([(620, 300, 1.15), (420, 330, .9), (380, 420, .9), (720, 490, .9), (560, 430, .9)], "#fff", 9),
     waves(520, 34, 5, "#1D1C33", 90), rock(222, 584, 1.35, "#55516A"), folk("man", 222, 482, .92, "oh", 1, call=True), waves(580, 22, 6, "#121127", 20), curls([(330, 560, .8), (640, 566, .9)])])

svg(18, "And what do YOU want?",
    "Close up, the fisherman and the golden fish look each other in the eye, nose to nose. The fisherman has one hand on his chest. Behind them the dark clouds are opening, and a patch of blue sky and sunbeams shows through.", [(0, "#8ED0EC"), (1, "#F3F3DC")],
    [*[path(f"M420 -20 L{a} 460 L{a + 80} 460Z", "#FFF3BF", flat=True) for a in (130, 330, 540)], torn("M-20 -30 H330 Q360 60 290 110 Q180 150 90 210 Q30 230 -20 220Z", "#56556F", "#D9D6E6"), torn("M820 -30 H500 Q470 50 560 100 Q650 120 700 190 Q760 220 820 210Z", "#56556F", "#D9D6E6"),
     waves(400, 14, 6, "#5F7FA0"), folk("man", 236, 690, 2.3, "talk", 1, ((-46, -80), (12, -112))), waves(480, 14, 6, "#41668E", 50), fish(566, 380, 1.85, "talk", True, 14), waves(530, 16, 6, "#2F4F78", 20), glints([(440, 580), (90, 590), (700, 590)])])

svg(19, "The old hut again",
    "The sea is clear and blue again. In front of the old hut with the hole in its roof, the fisherman and Ilsabill, with no hat at all, sit side by side on a long step and laugh. She rubs her neck with one hand.", DAY,
    [sun(690, 92, 42), cloud(130, 90, .9), waves(300, 6, 10, BLUE_SEA[0]), waves(340, 7, 9, BLUE_SEA[1], 40), hill("#9DBB70", 420), group(400, 476, 2.05, hut()), rect(210, 506, 380, 34, STONE), rect(190, 536, 420, 40, STONE_L),
     folk("wife", 318, 584, 1.5, "happy", .9, ((-34, -156), (44, -90)), sit=True, tilt=8), folk("man", 490, 584, 1.5, "happy", -.9, ((-42, -92), (46, -86)), sit=True, tilt=-8), flowers([(90, 540, "#F0B72F"), (130, 556, "#fff"), (700, 548, ROSE)]), tufts([(50, 580), (730, 590)], "#5E8A44", 4)])

svg(20, "Bang, bang, bang!",
    "Ilsabill sits up on the roof of the hut with a hammer in the air, beside a red spotted patch that covers the hole. The fisherman stands on a ladder and holds up a plank. The sky is pink and gold.", [(0, "#F2A98C"), (1, "#FCE9BE")],
    [sun(110, 130, 44), cloud(270, 70, .9, "#FFF1DE"), waves(400, 7, 9, "#6FBFD0"), hill("#93B565", 500), group(400, 580, 2.1, hut(True)),
     folk("wife", 300, 330, 1.15, "happy", 1, ((-42, -92), (60, -176)), front=group(60, -176, 1, stroke("M0 12 V-44", WOOD_L, 9) + rect(-22, -62, 44, 22, "#5B6478"), rot=16, shadow=False), sit=True), stroke("M598 590 L574 250 M680 590 L640 250", WOOD_L, 13) + stroke("M578 300 H648 M582 350 H654 M586 400 H660 M588 450 H666 M592 500 H672 M596 550 H676", WOOD_L, 11),
     folk("man", 628, 494, 1.2, "happy", -1, ((-52, -112), (42, -118)), front=group(-8, -115, 1, rect(-86, -12, 150, 22, WOOD), rot=-5, shadow=False))])

svg(21, "Goodnight, fish",
    "Night, and soft rain. Two sleepy faces lie side by side in the warm lit window of the little hut, which has a red spotted patch on its roof. In the calm dark sea in front, the golden fish is asleep.", NIGHT,
    [cloud(620, 80, 1.4, "#5C6CA6"), cloud(170, 70, 1.2, "#53639C"), stars([(330, 60), (400, 110), (460, 50), (40, 160), (760, 180)]),
     hill("#3E6658", 360), group(400, 412, 2.0, hut(True, rect(17, -45, 46, 13, "#FFFDF6") + group(27, -46, .33, head("wife", "asleep", .5, ""), shadow=False, rot=10) + group(53, -46, .33, head("man", "asleep", -.5, woolly()), shadow=False, rot=-10))),
     stroke(" ".join(f"M{a} {b} l-5 20" for a, b in ((60, 230), (110, 300), (150, 180), (90, 390), (640, 200), (690, 280), (740, 220), (660, 350), (760, 360), (250, 60), (540, 50), (30, 320))), "#A9C4EA", 3, .7),
     waves(452, 7, 8, "#3A5C96"), fish(330, 536, 1.05, "asleep"), waves(562, 7, 8, "#2A447A", 40), bubbles([(480, 500, 6), (496, 478, 9)])])
