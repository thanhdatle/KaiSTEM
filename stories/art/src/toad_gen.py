#!/usr/bin/env python3
"""Generates the 13 Toad-Who-Called-the-Rain flip-book SVGs.

Usage: python3 toad_gen.py <output-dir>
Size rule: the friends always keep the same sizes relative to each other (SIZE), so the toad is
always far smaller than the bear and the tiger.
"""
import sys
from functools import partial

from paper import INK, LIP, beast, beast_head, beast_run, burst, cloud, ell, group, path, person, stroke, sun, tufts, write_svg

svg = partial(write_svg, sys.argv[1], "toad")
SIZE = {"toad": .62, "crab": .52, "bee": .6, "fox": .78, "bear": 1.15, "tiger": 1.08}
TOAD, TOAD_D, TOAD_L = "#9A8A4A", "#6E6230", "#E8DCA2"
CRAB, CRAB_D = "#D9593B", "#A83B24"
DRY, DRY_D, DRY_L = "#D9A25E", "#A06E38", "#E8BE80"
RED, RED_D, GOLD, GOLD_D = "#C8402F", "#93291F", "#F2BE3E", "#C98E1E"
GRASS, GRASS_D, GRASS_L = "#6DBE5A", "#43934A", "#A4D872"
HOT = [(0, "#F6B65C"), (1, "#FDEBC2")]
SKY = [(0, "#6FB6E8"), (1, "#E6F3FC")]
RAIN = [(0, "#6E8CA8"), (1, "#CFE3EA")]


# ---------------------------------------------------------------- characters
def toad(x: float, y: float, k: float = 1, mood: str = "smile", arms: str = "down", look: float = 0) -> str:
    """The toad sitting and facing us, about 130 wide and 110 tall. mood: smile, talk, happy, sad, grind."""
    out = ell(-52, -20, 26, 20, TOAD_D) + ell(52, -20, 26, 20, TOAD_D) + ell(-62, -5, 22, 7, TOAD_D) + ell(62, -5, 22, 7, TOAD_D)
    out += ell(0, -40, 58, 42, TOAD) + ell(0, -26, 38, 27, TOAD_L)
    out += ell(-27, -80, 20, 20, TOAD) + ell(27, -80, 20, 20, TOAD)
    out += "".join(ell(a, b, r, r, TOAD_D, .7) for a, b, r in [(-46, -54, 5), (-38, -66, 3.5), (46, -54, 5), (40, -68, 3.5), (0, -78, 4), (-8, -71, 3), (9, -70, 3), (-52, -38, 4), (52, -38, 4)])
    if mood == "happy":
        out += stroke("M-37 -80 q10 -10 20 0 M17 -80 q10 -10 20 0", INK, 4)
    else:
        out += "".join(ell(a, -82, 13, 13, "#FBE68A") + ell(a + look, -82, 8, 8, INK) + ell(a + look + 3, -85, 2.6, 2.6, "#fff") for a in (-27, 27))
    if mood == "talk" or mood == "happy":
        out += path("M-30 -58 Q0 -50 30 -58 Q24 -32 0 -32 Q-24 -32 -30 -58Z", "#7A2630") + ell(0, -39, 13, 5, "#E87A86")
    elif mood == "grind":
        out += '<rect x="-30" y="-60" width="60" height="20" rx="9" fill="#fff" stroke="#2B2320" stroke-width="3.4"/>'
        out += stroke("M-30 -50 H30 M-18 -59 V-41 M-6 -59 V-41 M6 -59 V-41 M18 -59 V-41", INK, 2.2)
    elif mood == "sad":
        out += stroke("M-24 -48 Q0 -62 24 -48", INK, 4)
    else:
        out += stroke("M-34 -60 Q0 -38 34 -60", INK, 4)
    if arms == "up":
        out += stroke("M-40 -36 Q-70 -50 -74 -84 M40 -36 Q70 -50 74 -84", TOAD, 13) + ell(-74, -88, 9, 9, TOAD) + ell(74, -88, 9, 9, TOAD)
    else:
        out += stroke("M-30 -30 Q-40 -14 -30 -4 M30 -30 Q40 -14 30 -4", TOAD, 13) + stroke("M-40 -3 h18 M22 -3 h18", TOAD, 9)
    return group(x, y, SIZE["toad"] * k, out)


def crab(x: float, y: float, k: float = 1, mood: str = "smile") -> str:
    out = stroke("M-40 -26 L-66 -16 L-70 -2 M-38 -18 L-56 -8 L-56 0 M40 -26 L66 -16 L70 -2 M38 -18 L56 -8 L56 0", CRAB_D, 7)
    out += stroke("M-40 -42 Q-74 -48 -72 -76 M40 -42 Q74 -48 72 -76", CRAB, 12)
    for a in (-1, 1):
        out += path(f"M{a * 72} -70 Q{a * 46} -92 {a * 62} -118 L{a * 72} -96 L{a * 88} -116 Q{a * 100} -86 {a * 72} -70Z", CRAB)
    out += ell(0, -32, 50, 30, CRAB) + ell(0, -42, 34, 12, "#EE8465", .8)
    out += stroke("M-15 -58 V-72 M15 -58 V-72", CRAB_D, 5)
    out += "".join(ell(a, -76, 11, 11, "#fff") + ell(a, -76, 5.5, 5.5, INK) for a in (-15, 15))
    out += path("M-14 -30 Q0 -26 14 -30 Q10 -14 0 -14 Q-10 -14 -14 -30Z", LIP) if mood == "happy" else stroke("M-13 -28 q13 12 26 0", INK, 4)
    return group(x, y, SIZE["crab"] * k, out)


def bee(x: float, y: float, k: float = 1, flip: bool = False) -> str:
    """The bee in the air, facing right, centred on (x, y)."""
    out = '<g fill="#EAF6FF" opacity=".9" stroke="#9CC3DA" stroke-width="2"><ellipse cx="-8" cy="-30" rx="13" ry="22" transform="rotate(-18 -8 -30)"/><ellipse cx="12" cy="-30" rx="12" ry="20" transform="rotate(16 12 -30)"/></g>'
    out += ell(0, 0, 34, 23, "#F7C93C") + stroke("M-12 -20 Q-6 0 -12 20 M3 -22 Q9 0 3 22", INK, 9)
    out += ell(28, -2, 18, 17, "#F7C93C") + ell(33, -5, 5, 5.5, INK) + ell(34.5, -7, 1.7, 1.7, "#fff") + stroke("M30 6 q5 4 9 -1", INK, 2.6)
    out += stroke("M26 -18 Q28 -32 38 -34 M34 -16 Q40 -26 48 -26", INK, 2.8) + path("M-33 -5 L-46 0 L-33 5Z", INK)
    return group(x, y, SIZE["bee"] * k, out, flip)


def rooster(x: float, y: float, s: float = 1, flip: bool = False) -> str:
    """Heaven's rooster, running to the right with his beak wide open."""
    out = path("M-30 -50 Q-90 -70 -84 -120 Q-60 -112 -50 -92 Q-60 -124 -38 -136 Q-22 -110 -18 -74Z", "#2F7F86")
    out += path("M-34 -52 Q-70 -70 -64 -98 Q-40 -90 -24 -66Z", "#4CA6A8")
    out += stroke("M-6 -24 L-24 -4 L-38 -6 M12 -24 L30 -6 L44 -10", "#E08A2A", 6)
    out += path("M-40 -54 Q-30 -14 6 -16 Q44 -20 42 -64 L48 -104 Q26 -114 18 -92 Q4 -66 -40 -54Z", "#FFF6E6") + path("M-22 -52 Q-8 -22 20 -42 Q10 -58 -22 -52Z", GOLD)
    out += ell(34, -106, 18, 18, "#FFF6E6") + "".join(ell(a, b, 7.5, 9, RED) for a, b in [(24, -126), (34, -130), (44, -125)])
    out += path("M48 -114 L74 -118 L52 -106Z M50 -104 L70 -94 L48 -97Z", "#E08A2A") + ell(50, -88, 6, 9, RED)
    out += ell(38, -110, 7, 7, "#fff") + ell(39, -110, 3.4, 3.4, INK)
    return group(x, y, s, out, flip)


def thunder_god(x: float, y: float, s: float, mood: str = "oh", arms: tuple = ((-72, -190), (72, -190))) -> str:
    hat = path("M-34 -18 Q-60 -40 -44 -56 Q-34 -48 -28 -50 Q-30 -74 -8 -70 Q0 -84 10 -68 Q32 -72 28 -50 Q38 -48 46 -56 Q58 -38 34 -18 Q0 -34 -34 -18Z", "#34405E")
    hat += stroke("M-34 -20 Q0 -34 34 -20", GOLD, 7)
    return person(x, y, s, robe="#4E6FB0", robe_d="#36508A", hair="#34405E", mood=mood, arms=arms, hat=hat, beard="",
                  front=stroke("M-30 -100 Q0 -92 30 -100", GOLD, 9))


def king(x: float, y: float, s: float, mood: str = "smile", arms: tuple = ((-40, -92), (40, -92))) -> str:
    """Ngoc Hoang, the King of Heaven: a golden robe and a flat-topped crown with bead strings."""
    hat = path("M-28 -24 Q0 -36 28 -24 L26 -46 H-26Z", GOLD_D) + '<rect x="-46" y="-54" width="92" height="11" rx="4" fill="#3B3355"/>'
    hat += "".join(stroke(f"M{a} -43 V-28", GOLD, 2.4) + ell(a, -26, 3.2, 3.2, RED) for a in (-40, -32, 32, 40))
    front = stroke("M-27 -146 L0 -112 L27 -146", RED, 8) + stroke("M-36 -90 Q0 -82 36 -90", RED, 9) + ell(0, -52, 15, 15, RED) + ell(0, -52, 8, 8, GOLD)
    return person(x, y, s, robe=GOLD, robe_d=GOLD_D, hair="#4A4350", beard="#F4F1EC", mood=mood, arms=arms, hat=hat, front=front)


# ---------------------------------------------------------------- scenery
def bare_tree(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M-13 0 Q-6 -60 -10 -120 L8 -120 Q6 -60 14 0Z", "#80603F")
                 + stroke("M-2 -116 Q-12 -160 -46 -184 M0 -116 Q10 -160 42 -190 M-24 -160 Q-30 -186 -22 -206 M20 -162 Q44 -164 62 -158 M0 -90 Q-30 -100 -52 -96", "#80603F", 8))


def dry_land(tree: bool = True, horizon: int = 360) -> list:
    """A hot orange sky and thirsty, cracked ground."""
    h = horizon
    cracks = (f"M60 {h + 70} l70 24 l-20 50 l60 34 M130 {h + 94} l90 -22 l60 30 l-24 56 M280 {h + 102} l110 -10 l40 44 l-30 52 M390 {h + 92} l50 -44 "
              f"M430 {h + 136} l100 -12 l34 -50 M530 {h + 124} l40 56 l-26 50 M570 {h + 180} l120 -26 l30 -60 M690 {h + 154} l60 44 M0 {h + 170} l110 -26 M170 {h + 178} l20 60")
    return [sun(650, 100, 56), stroke("M650 14 V-4 M744 100 H766 M716 34 l14 -14 M584 34 l-14 -14 M556 100 H534 M584 166 l-14 14 M716 166 l14 14 M650 186 v20", "#FFE08A", 8),
            path(f"M0 {h - 20} Q160 {h - 90} 330 {h - 36} Q520 {h - 100} 800 {h - 30} V600 H0Z", "#E3B274"),
            bare_tree(130, h + 30, 1.15) if tree else "",
            path(f"M0 {h + 10} Q400 {h - 16} 800 {h + 10} V600 H0Z", DRY, True), stroke(cracks, DRY_D, 5, .75)]


def cloud_floor(y: int = 470) -> str:
    puffs = "".join(ell(a, y + b, r, r * .72, "#fff") for a, b, r in [(20, 14, 70), (120, 0, 74), (240, 12, 80), (370, 2, 84), (500, 12, 80), (620, 0, 78), (740, 10, 84)])
    return f'<g filter="url(#p)">{puffs}<rect y="{y}" width="800" height="200" fill="#fff"/></g>' + stroke(f"M60 {y + 70} q30 -20 60 0 M330 {y + 96} q30 -20 60 0 M640 {y + 76} q30 -20 60 0", "#CFE2F2", 6)


def gate(x: float, y: float, s: float = 1, is_open: bool = False) -> str:
    """The gate of Heaven: red pillars, a double door, and a curved two-tier roof."""
    out = f'<rect x="-150" y="-210" width="300" height="210" fill="{RED}"/><rect x="-66" y="-170" width="132" height="170" fill="{"#FFE9A8" if is_open else RED_D}"/>'
    if is_open:
        out += path("M-66 -170 L-92 -156 V8 L-66 0Z M66 -170 L92 -156 V8 L66 0Z", RED_D)
    else:
        out += stroke("M0 -168 V0", "#6E1C14", 5) + "".join(ell(a, b, 5, 5, GOLD) for a in (-48, -22, 22, 48) for b in (-140, -105, -70, -35))
    out += "".join(f'<rect x="{a}" y="-214" width="26" height="214" fill="{RED_D}"/><rect x="{a - 5}" y="-12" width="36" height="14" fill="#D8D2C6"/>' for a in (-156, -98, 72, 130))
    out += path("M-212 -206 Q-160 -222 -134 -262 H134 Q160 -222 212 -206 Q206 -190 190 -194 H-190 Q-206 -190 -212 -206Z", GOLD)
    out += stroke("M-100 -256 L-124 -200 M-60 -256 L-74 -200 M-20 -256 L-24 -200 M20 -256 L24 -200 M60 -256 L74 -200 M100 -256 L124 -200", GOLD_D, 4)
    out += f'<rect x="-86" y="-292" width="172" height="32" fill="{RED}"/>'
    out += path("M-150 -286 Q-104 -300 -80 -340 H80 Q104 -300 150 -286 Q144 -272 130 -276 H-130 Q-144 -272 -150 -286Z", GOLD) + ell(0, -346, 13, 13, RED)
    return group(x, y, s, out)


def drum(x: float, y: float, s: float = 1) -> str:
    """Heaven's great drum, standing up, its skin on top at y - 150 * s."""
    out = stroke("M-66 -60 L-80 0 M66 -60 L80 0", "#6E4526", 13)
    out += path("M-72 -150 Q-100 -86 -72 -26 Q0 -6 72 -26 Q100 -86 72 -150Z", RED) + path("M-72 -150 Q-100 -86 -72 -26 Q-58 -20 -42 -18 Q-66 -86 -44 -140Z", RED_D)
    out += "".join(ell(a, b, 4.5, 4.5, GOLD) for a, b in [(-66, -126), (-40, -121), (-13, -118), (13, -118), (40, -121), (66, -126)])
    out += ell(0, -150, 73, 21, "#8A5A32") + ell(0, -152, 66, 17, "#F6E3BF")
    return group(x, y, s, out)


def jar(x: float, y: float, s: float = 1, inside: str = "") -> str:
    """A big brown water jar. inside: whatever peeks out, drawn between the back rim and the front."""
    out = ell(0, -146, 58, 17, "#7A4A2A") + ell(0, -144, 49, 12, "#4CA6A8") + inside
    out += path("M-58 -146 Q0 -118 58 -146 L52 -128 Q104 -80 60 0 Q0 10 -60 0 Q-104 -80 -52 -128Z", "#A5683A") + path("M-52 -128 Q-104 -80 -60 0 L-34 4 Q-72 -70 -30 -122Z", "#86502A")
    return group(x, y, s, out + stroke("M-74 -84 Q0 -62 74 -84", "#E0B070", 5))


def rain(y0: int = 60, y1: int = 600, step: int = 58) -> str:
    d = " ".join(f"M{(a * 61 + b * 37) % 820} {b} l-7 22" for b in range(y0, y1, step) for a in range(14))
    return stroke(d, "#DDF2FF", 4, .85)


def paddy(y: int = 400) -> list:
    """Green hills and rice fields with water shining between the rows."""
    rice = [(a * 64 + (b % 2) * 30 + 20, y + 62 + b * 46) for b in range(4) for a in range(13)]
    return [path(f"M0 {y - 60} Q160 {y - 150} 330 {y - 76} Q520 {y - 160} 800 {y - 70} V600 H0Z", "#8CC59A"),
            path(f"M0 {y - 14} Q240 {y - 70} 460 {y - 20} Q640 {y - 60} 800 {y - 16} V600 H0Z", GRASS_D),
            path(f"M0 {y + 10} Q400 {y - 10} 800 {y + 10} V600 H0Z", "#7CC3CB", True), tufts(rice, GRASS_D, 5)]


ALL = "toad, crab, bear, tiger, bee and fox"

# 01 cover
svg(1, "The Toad Who Called the Rain", "A small brown toad with golden eyes sits on dry, cracked ground under a huge hot sun, looking up at one little white cloud. Behind him stand a bare tree and dusty orange hills.", HOT,
    dry_land() + [cloud(330, 110, 1.1), toad(420, 530, 2.5, "smile", look=-3)])

# 02 no rain
svg(2, "No rain", "The sun blazes in an orange sky over cracked, dusty ground with a bare tree and drooping brown rice. The little toad sits alone in the middle, looking sad.", HOT,
    dry_land() + [stroke("M560 452 q-4 -34 -24 -40 M572 452 q2 -38 20 -44 M640 470 q-4 -34 -24 -40 M652 470 q2 -38 20 -44 M300 462 q-4 -30 -20 -36 M310 462 q2 -32 18 -38", "#A9854A", 6),
                  toad(420, 545, 1.5, "sad")])

# 03 the crab joins
svg(3, "Crab comes too", "On the cracked bed of an empty pond, the little toad holds his arms up and talks. A small red crab with big claws smiles at him from the right.", HOT,
    dry_land() + [path("M150 520 Q400 440 690 520 Q640 590 400 592 Q190 590 150 520Z", "#C48A48"), stroke("M230 530 l70 20 l60 -22 l70 30 l90 -20 l60 18", DRY_D, 5, .7),
                  toad(300, 550, 2, "talk", "up", 3), crab(530, 550, 2)])

# 04 bear and tiger join
svg(4, "Bear and Tiger come too", "A big dark-brown bear and a big orange stripy tiger sit on the dry ground, looking down with interest at the tiny toad and the little red crab in front of them.", HOT,
    dry_land(False) + [beast("bear", 250, 500, SIZE["bear"] * 1.25, "smile", 3), beast("tiger", 560, 500, SIZE["tiger"] * 1.25, "smile", -3),
                       toad(345, 576, 1.25, "talk", look=3), crab(470, 578, 1.2, "happy")])

# 05 six friends
svg(5, "Six friends", "Six friends stand in a row on the dry ground, from left to right: the small toad, the little red crab, the big brown bear, the stripy tiger, the round yellow bee in the air, and the orange fox.", HOT,
    dry_land(False) + [toad(74, 545, 1.05, "happy", "up"), crab(192, 545, 1.05, "happy"), beast("bear", 322, 530, SIZE["bear"] * 1.05, "happy"),
                       beast("tiger", 482, 530, SIZE["tiger"] * 1.05, "happy"), bee(612, 380, 1.3), beast("fox", 692, 530, SIZE["fox"] * 1.05, "happy")])

# 06 up, up, up the clouds to the gate
def step(x: float, y: float, s: float = 1) -> str:
    return cloud(x, y, s, op=1, shadow=True)


svg(6, "Up, up, up to the sky", "Puffy white clouds make a staircase from the bottom left up to a big red gate with golden roofs at the top right. The six friends climb it in a line: toad first, then crab, bear, tiger and fox, with the bee flying above.", SKY, [
    gate(640, 218, .56), cloud(560, 226, 1.1, op=1), cloud(700, 222, 1.2, op=1), cloud(640, 240, 1, op=1),
    step(520, 300, 1), step(440, 350, 1), step(330, 420, 1.25), step(205, 500, 1.3), step(80, 570, 1.35),
    toad(520, 298, .8, "happy"), crab(440, 346, .85), beast("bear", 330, 412, SIZE["bear"] * .68, "happy", 3), beast("tiger", 205, 492, SIZE["tiger"] * .68, "happy", 3),
    beast("fox", 80, 560, SIZE["fox"] * .7, "happy", 3), bee(250, 250, .9)])

# 07 hide!
G = 480  # the cloud floor in front of the gate
svg(7, "Shhh! Hide!", "In front of the closed red gate of Heaven, the friends are hiding. The crab peeks out of a big brown water jar on the left, the bee hovers by the door, the fox peeks from behind a cloud, and the bear and tiger peek over clouds on the right. The toad sits in the middle beside a big red drum.", SKY, [
    gate(330, G, 1), cloud_floor(G), bee(330, 330, 1),
    jar(105, 560, 1, f'<g transform="translate(0 -138)">{crab(0, 16, 1.15)}</g>'),
    group(232, 444, SIZE["fox"], beast_head("fox", "smile", 4)), cloud(232, 500, 1.1, op=1, shadow=True),
    group(590, 384, SIZE["bear"], beast_head("bear", "smile", -4)), group(712, 392, SIZE["tiger"], beast_head("tiger", "smile", -4)),
    cloud(590, 462, 1.3, op=1, shadow=True), cloud(715, 470, 1.4, op=1, shadow=True),
    drum(480, 575, .85), toad(360, 572, 1.1, "smile", look=3)])

# 08 boom boom boom
svg(8, "Tung! Tung! Tung!", "The little toad bounces on top of the big red drum with his arms in the air and his mouth wide open. White sound lines burst out on both sides, in front of the red gate of Heaven.", SKY, [
    gate(400, G - 20, 1.15), cloud_floor(G), drum(400, 585, 1.35), toad(400, 358, 1.7, "happy", "up"),
    stroke("M262 330 q-26 46 0 92 M228 306 q-40 70 0 140 M194 282 q-54 94 0 188 M538 330 q26 46 0 92 M572 306 q40 70 0 140 M606 282 q54 94 0 188", "#F2BE3E", 9)])

# 09 rooster meets fox, dog meets bear
svg(9, "Boo!", "On the left, the fox leaps up with paws in the air, and a white rooster with a red comb runs away from the fox. On the right, the big bear stands up with paws in the air, and a small brown dog runs away from the bear. Both run back towards the open red gate in the middle.", SKY, [
    gate(400, G - 30, .95, True), cloud_floor(G), beast("fox", 110, 560, SIZE["fox"] * 1.15, "happy", 4, paws="up"), rooster(272, 560, .95),
    beast("bear", 675, 570, SIZE["bear"] * 1.15, "happy", -4, paws="up"), beast_run("dog", 470, 572, .62, "scared", True),
    burst(188, 400, 14, "#fff", 4), stroke("M214 520 h-18 M210 536 h-24 M548 530 h16 M552 546 h22", "#8FB6D6", 4)])

# 10 the thunder god in the jar
svg(10, "Thunder hops in the jar", "The Thunder God, in a blue robe and dark spiky hat, has jumped into the big brown water jar and throws his arms up in surprise. The bee buzzes by his head, the little red crab holds on to the rim of the jar, and the tiger roars on the right. The toad watches from the left.", SKY, [
    gate(400, G - 70, .95, True), cloud_floor(G),
    jar(370, 580, 1.45, thunder_god(0, -12, 1.05, "oh")),
    crab(278, 388, 1.0, "happy"), bee(520, 180, 1.5, True), stroke("M560 190 q18 -14 34 2 q16 14 32 0", "#fff", 4),
    beast("tiger", 655, 575, SIZE["tiger"] * 1.2, "roar", -3), toad(120, 570, 1.3, "happy", look=3),
    stroke("M250 330 q-10 -14 -26 -14 M476 352 q10 -12 24 -10", "#6FB7C9", 6)])

# 11 the king of heaven
svg(11, "The King of Heaven", "Inside the golden hall of Heaven, the King of Heaven, in a yellow robe and a flat crown with beads, smiles kindly beside the little toad. The toad stands tall on a red step and talks to him. The fox, the bear and the tiger look in from the right.",
    [(0, "#FCE3A2"), (1, "#F9C877")], [
    "".join(f'<rect x="{a}" y="0" width="44" height="480" fill="{RED}"/><rect x="{a - 8}" y="440" width="60" height="30" fill="{RED_D}"/>' for a in (20, 370, 736)),
    f'<rect width="800" height="46" fill="{RED_D}"/>' + stroke("M0 58 H800", GOLD_D, 10),
    path("M120 470 V170 Q215 90 310 170 V470Z", RED_D, True) + path("M136 470 V180 Q215 112 294 180 V470Z", RED),
    cloud_floor(490), king(215, 540, 1.55, "smile"),
    beast("bear", 640, 520, SIZE["bear"] * .9, "smile", -4), beast("tiger", 712, 560, SIZE["tiger"] * .86, "smile", -4), beast("fox", 568, 580, SIZE["fox"] * .9, "smile", -4),
    f'<rect x="370" y="510" width="130" height="60" rx="8" fill="{RED}" filter="url(#p)"/>' + stroke("M376 524 H494", GOLD, 5), toad(435, 512, 1.5, "talk", look=-4)])

# 12 grind your teeth: down comes the rain
svg(12, "Ken-ket! Ken-ket!", "Back on the cracked ground, the toad grinds his teeth in a big toothy grin, with little wiggly lines on both sides of his mouth. Dark grey rain clouds fill the sky and the first raindrops fall all around him.", RAIN,
    dry_land(False)[2:] + [cloud(140, 90, 2, "#7F93A8", 1), cloud(390, 70, 2.3, "#6F8499", 1), cloud(650, 92, 2.1, "#7F93A8", 1), rain(160),
                           toad(400, 560, 3, "grind"), stroke("M262 430 q-12 8 0 16 q12 8 0 16 M234 424 q-14 10 0 20 q14 10 0 20 M538 430 q12 8 0 16 q-12 8 0 16 M566 424 q14 10 0 20 q-14 10 0 20", "#fff", 5)])

# 13 green again
svg(13, "Splish, splash!", "Soft rain falls on bright green hills and rice fields full of water. All six friends dance and splash together: toad, crab, bear, tiger and fox with happy faces, and the bee under a big green leaf.", [(0, "#8DB9D4"), (1, "#E6F4EE")],
    paddy(380) + [cloud(150, 70, 1.5, "#C3D3E0", 1), cloud(420, 54, 1.7, "#B5C8D8", 1), cloud(670, 74, 1.5, "#C3D3E0", 1), rain(120, 600, 70),
                  beast("bear", 210, 510, SIZE["bear"] * 1.02, "happy", paws="up"), beast("tiger", 566, 505, SIZE["tiger"] * 1.02, "happy", paws="up"), beast("fox", 706, 570, SIZE["fox"] * 1.02, "happy"),
                  bee(400, 260, 1.1), path("M330 226 Q400 160 476 222 Q404 208 330 226Z", GRASS_D, True) + stroke("M346 220 Q404 190 462 216", GRASS_L, 4),
                  toad(375, 575, 1.6, "happy", "up"), crab(85, 574, 1.4, "happy"),
                  stroke("M290 578 q-16 -10 -20 -26 M304 572 q-6 -12 -4 -26 M460 578 q16 -10 20 -26 M446 572 q6 -12 4 -26", "#fff", 5)])
