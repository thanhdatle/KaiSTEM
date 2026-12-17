#!/usr/bin/env python3
"""Generates the 13 Stone-Soup flip-book SVGs.

Usage: python3 stonesoup_gen.py <output-dir>
Pot rule: soup_pot(have) shows exactly what has gone in so far, in story order (ORDER), so every
ingredient stays in the pot from the page where it is added.
"""
import sys
from functools import partial

from paper import cloud, ell, group, path, person, stroke, sun, tufts, write_svg

svg = partial(write_svg, sys.argv[1], "soup")
ORDER = ("salt", "cabbage", "potatoes", "beans", "sausage")
BLUE, BLUE_D = "#3F74B5", "#2B5590"
TILE, TILE_D = "#D9703F", "#B2522A"
GRASS, GRASS_D, GRASS_L = "#A8C060", "#7C9744", "#C9D88C"
POT, POT_D, POT_L = "#A5502E", "#7C371D", "#C77650"
STONE, STONE_D, STONE_L = "#9FA3AD", "#777C88", "#C6C9D0"
WOOD, WOOD_D = "#A97446", "#7F5430"
DAY = [(0, "#79C1EA"), (1, "#F1F8FA")]
EVE = [(0, "#8FB2DE"), (.6, "#FBDDB2"), (1, "#F8C48A")]
DOWN = ((-46, -88), (46, -88))
KS = 1.42  # grown-ups' size in the kitchen


# ---------------------------------------------------------------- characters
def friar(x: float, y: float, s: float = KS, mood: str = "smile", arms: tuple = DOWN, front: str = "", bag: bool = False) -> str:
    """The friar: a brown habit with a white rope belt, and a ring of brown hair."""
    rope = stroke("M-37 -92 Q0 -84 37 -92", "#F6EAD0", 6) + stroke("M12 -87 V-44 M20 -88 V-54", "#F6EAD0", 5) + ell(12, -42, 4.5, 4.5, "#F6EAD0") + ell(20, -52, 4.5, 4.5, "#F6EAD0")
    hood = path("M-30 -150 Q0 -132 30 -150 Q24 -126 0 -122 Q-24 -126 -30 -150Z", "#6A4527")
    sack = stroke("M-24 -148 L34 -84", "#C9AE7C", 6) + path("M22 -92 H62 L68 -48 Q42 -38 18 -48Z", "#DCC392") + stroke("M22 -80 H63", "#B4955F", 4) if bag else ""
    return person(x, y, s, robe="#8A5E38", robe_d="#6E4828", hair="#6A4527", style="tonsure", mood=mood, arms=arms, front=rope + hood + sack + front)


def girl(x: float, y: float, s: float = 1.0, mood: str = "happy", arms: tuple = DOWN, front: str = "") -> str:
    return person(x, y, s, robe="#E2574C", robe_d="#B93E36", hair="#5A3524", style="braids", mood=mood, arms=arms, front=front, apron="#FFF8EA")


def boy(x: float, y: float, s: float = 1.0, mood: str = "happy", arms: tuple = DOWN, front: str = "") -> str:
    return person(x, y, s, robe="#F2C14A", robe_d="#CF9A28", hair="#3E2A20", mood=mood, arms=arms, front=front, legs="#4E6A8E")


def mother(x: float, y: float, s: float = KS, mood: str = "smile", arms: tuple = DOWN, front: str = "") -> str:
    return person(x, y, s, robe=BLUE, robe_d=BLUE_D, hair="#5A3524", style="bun", mood=mood, arms=arms, front=front, apron="#FFF8EA")


def farmer(x: float, y: float, s: float = KS, mood: str = "smile", arms: tuple = DOWN, front: str = "") -> str:
    return person(x, y, s, robe="#F8F1E2", robe_d="#DCCFB4", hair="#3B3B46", style="cap", mood=mood, arms=arms, front=stroke("M-36 -92 Q0 -84 36 -92", "#C8402F", 11) + front, legs="#54503F")


def grandmother(x: float, y: float, s: float = KS * .92, mood: str = "smile", arms: tuple = DOWN, front: str = "") -> str:
    return person(x, y, s, robe="#4A4658", robe_d="#343142", hair="#5C5870", style="scarf", mood=mood, arms=arms, front=front, apron="#B9C7D6")


# ---------------------------------------------------------------- food
def stone(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, path("M-30 6 Q-36 -16 -12 -22 Q14 -28 28 -10 Q38 8 18 16 Q-18 22 -30 6Z", STONE) + path("M-30 6 Q-18 22 18 16 Q28 12 30 4 Q0 14 -30 6Z", STONE_D) + stroke("M-14 -12 q10 -6 20 -4", STONE_L, 5))


def cabbage(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, ell(-20, 0, 24, 22, "#5E9E4A") + ell(20, 0, 24, 22, "#5E9E4A") + ell(0, 4, 28, 26, "#7DBB5E") + ell(0, -4, 20, 20, "#A5D67E") + stroke("M0 24 V-12 M0 10 Q-14 4 -18 -6 M0 10 Q14 4 18 -6", "#D6EEB8", 3))


def potato(x: float, y: float, s: float = 1, rot: float = 0) -> str:
    return group(x, y, s, ell(0, 0, 19, 14, "#D9B06A") + ell(-5, -4, 10, 5, "#EACB90") + ell(8, 3, 1.8, 1.8, "#9A7438") + ell(-8, 5, 1.8, 1.8, "#9A7438"), rot=rot)


def beans(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, "".join(ell(a, b, 7, 4.6, "#A3402F") + ell(a - 1, b - 1.5, 3, 1.4, "#D98070") for a, b in [(-14, 0), (0, -4), (14, 0), (-7, 6), (8, 7)]), shadow=False)


def sausage(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, stroke("M-36 -4 Q0 26 36 -4", "#A93226", 21) + stroke("M-28 -5 Q0 14 28 -5", "#D4604F", 5) + stroke("M-43 -12 l-8 -8 M43 -12 l8 -8", "#E9D3A0", 5))


def bowl(x: float, y: float, s: float = 1, full: bool = True) -> str:
    out = ell(0, -20, 34, 9, "#E2A550" if full else "#E8DCC8") + (ell(-10, -21, 8, 4, "#7DBB5E") + ell(9, -20, 7, 4, "#EACB90") + ell(1, -17, 4, 2.4, "#A3402F") if full else "")
    return group(x, y, s, out + path("M-36 -20 Q0 -6 36 -20 Q30 4 0 4 Q-30 4 -36 -20Z", "#FFF8EA") + stroke("M-31 -8 Q0 4 31 -8", BLUE, 4))


# ---------------------------------------------------------------- the pot
def soup_pot(x: float, y: float, s: float = 1, have: int = 0, water: bool = True, steam: bool = True, bob: str = "", colour: str = "") -> str:
    """The clay pot. have: how many of ORDER are in it. bob: anything drawn on the soup, such as the stone going plop."""
    tint = colour or ("#8FCBE2" if have < 2 else "#E2B45E")
    out = ell(0, -128, 98, 27, POT_D) + ell(0, -124, 86, 20, tint if water else "#5A2A18")
    inside = ORDER[:have]
    if "cabbage" in inside:
        out += "".join(path(f"M{a - 17} {b} Q{a} {b - 15} {a + 17} {b} Q{a} {b + 9} {a - 17} {b}Z", "#7DBB5E") + stroke(f"M{a - 11} {b} H{a + 11}", "#D6EEB8", 2) for a, b in [(-52, -126), (46, -130), (2, -114)])
    if "potatoes" in inside:
        out += "".join(ell(a, b, 14, 7.5, "#EACB90") for a, b in [(-20, -130), (58, -118), (-58, -116)])
    if "beans" in inside:
        out += "".join(ell(a, b, 5.5, 3.4, "#A3402F") for a, b in [(-36, -120), (14, -132), (30, -119), (-4, -122), (22, -113), (-30, -112)])
    if "sausage" in inside:
        out += "".join(ell(a, b, 11, 6, "#A93226") + ell(a, b - 1, 7.5, 3.6, "#D4604F") for a, b in [(-8, -137), (34, -111), (-42, -135)])
    out += bob + path("M-98 -128 Q0 -88 98 -128 Q126 -60 76 -6 Q0 12 -76 -6 Q-126 -60 -98 -128Z", POT) + path("M-98 -128 Q-126 -60 -76 -6 L-46 0 Q-92 -60 -66 -114Z", POT_D)
    out += stroke("M-97 -126 Q0 -86 97 -126", POT_L, 8) + stroke("M-108 -100 Q-138 -92 -118 -66 M108 -100 Q138 -92 118 -66", POT_D, 11)
    if steam:
        out += stroke("M-40 -166 q-14 -18 0 -36 q14 -18 0 -36 M8 -172 q-14 -18 0 -36 q14 -18 0 -36 M52 -166 q-14 -18 0 -36 q14 -18 0 -36", "#FFFFFF", 9, .8)
    return group(x, y, s, out)


def fire(x: float, y: float, s: float = 1) -> str:
    logs = stroke("M-80 0 L70 -14 M-70 -14 L80 0", WOOD_D, 17)
    flames = "".join(path(f"M{a - w} 0 Q{a - w} {-h * .5} {a} {-h} Q{a + w} {-h * .5} {a + w} 0Z", c) for a, w, h, c in [(-46, 20, 50, "#F08A34"), (0, 26, 62, "#F08A34"), (46, 20, 50, "#F08A34"), (-44, 10, 28, "#FFD25E"), (0, 14, 36, "#FFD25E"), (46, 10, 28, "#FFD25E")])
    return group(x, y, s, flames + logs)


def ladle(x: float, y: float, to: tuple) -> str:
    return stroke(f"M{x} {y} L{to[0]} {to[1]}", WOOD_D, 8) + ell(to[0], to[1], 13, 9, WOOD)


# ---------------------------------------------------------------- scenery
def kitchen(shelf: bool = True, sausages: bool = True) -> list:
    """The farmhouse kitchen: white walls, a blue band, a big hearth in the middle."""
    out = ['<rect width="800" height="600" fill="#FBF3E2"/>', f'<rect y="386" width="800" height="70" fill="{BLUE}"/>', stroke("M0 386 H800", "#F2C14A", 6),
           '<rect y="452" width="800" height="148" fill="#C98F5E"/>', stroke("M0 500 H800 M0 552 H800 M130 452 V500 M340 452 V500 M590 452 V500 M60 500 V552 M470 500 V552 M700 500 V552 M220 552 V600 M560 552 V600", "#A9713F", 4, .7),
           path("M212 470 V214 Q212 176 250 168 L300 40 H500 L550 168 Q588 176 588 214 V470Z", "#EFE2C6", True), path("M252 470 V262 Q400 186 548 262 V470Z", "#4A3228"),
           f'<rect x="196" y="196" width="408" height="24" rx="6" fill="{WOOD}" filter="url(#p)"/>']
    if shelf:
        out += [path("M40 96 H160 V230 H40Z", "#FFFFFF", True), path("M50 106 H150 V220 H50Z", "#9AD3EA"), path("M50 220 V188 Q96 160 150 190 V220Z", GRASS), stroke("M100 106 V220 M50 162 H150", "#FFFFFF", 6)]
        out += [f'<rect x="642" y="180" width="136" height="12" rx="4" fill="{WOOD_D}"/>', *[group(a, 180, .8, ell(0, -26, 25, 26, "#fff") + ell(0, -26, 16, 17, BLUE) + ell(0, -26, 8, 8, "#fff")) for a in (670, 712, 754)]]
    if sausages:
        out += [stroke("M640 46 H780", WOOD_D, 8), *[stroke(f"M{a} 48 v12", "#E9D3A0", 4) + stroke(f"M{a} 66 Q{a - 14} 92 {a} 118", "#A93226", 17) for a in (668, 710, 752)]]
    return out


def house(x: float, y: float, s: float = 1) -> str:
    """A white farmhouse with a blue stripe along the bottom and a terracotta roof."""
    out = '<rect x="-170" y="-170" width="340" height="172" fill="#FFFDF6"/>' + f'<rect x="-170" y="-34" width="340" height="36" fill="{BLUE}"/>'
    out += path("M-196 -164 L-150 -244 H150 L196 -164Z", TILE) + stroke(" ".join(f"M{a} -240 L{a * 1.24:.0f} -168" for a in range(-135, 136, 30)), TILE_D, 5) + '<rect x="84" y="-284" width="38" height="56" fill="#FFFDF6"/><rect x="78" y="-292" width="50" height="12" fill="#D9703F"/>'
    out += f'<rect x="-40" y="-120" width="80" height="122" rx="4" fill="{WOOD_D}"/><rect x="-32" y="-112" width="64" height="114" fill="{WOOD}"/>' + stroke("M0 -112 V2", WOOD_D, 4) + ell(18, -54, 5, 5, "#F2C14A")
    out += "".join(f'<rect x="{a}" y="-118" width="58" height="54" fill="{BLUE}"/><rect x="{a + 7}" y="-111" width="44" height="40" fill="#BFE3F0"/>' + stroke(f"M{a + 29} -111 v40 M{a + 7} -91 h44", "#fff", 4) for a in (-136, 78))
    return group(x, y, s, out)


def cork_oak(x: float, y: float, s: float = 1) -> str:
    out = path("M-16 0 Q-8 -50 -16 -96 L14 -96 Q8 -50 18 0Z", "#9C5A3A") + stroke("M0 -90 L-34 -124 M4 -90 L36 -126", "#76543A", 11)
    out += "".join(ell(a, b, rx, ry, "#5C8246") for a, b, rx, ry in [(-50, -130, 44, 30), (50, -132, 44, 30), (0, -156, 56, 38)]) + "".join(ell(a, b, rx, ry, "#7FA35C") for a, b, rx, ry in [(-54, -138, 26, 17), (44, -142, 26, 16), (-6, -168, 34, 20)])
    return group(x, y, s, out)


def country(evening: bool = False) -> list:
    return [sun(110, 100, 42), cloud(330, 80, .9, op=.9), path("M0 340 Q180 270 380 320 Q600 260 800 320 V600 H0Z", "#C3CF9A"), path("M0 380 Q220 330 450 370 Q660 336 800 372 V600 H0Z", GRASS_L),
            path("M0 420 Q400 396 800 420 V600 H0Z", GRASS, True), tufts([(50, 470), (250, 452), (740, 462), (90, 590), (420, 596), (700, 590)], GRASS_D)]


ROAD = path("M0 520 Q260 486 520 506 Q680 516 800 500 V572 Q640 590 440 576 Q200 560 0 592Z", "#EBD3A2")
POT_AT, FIRE_AT = (400, 500, .95), (400, 526, 1.1)


def cooking(have: int, left: str, right: str, *, bob: str = "", steam: bool = True, sausages: bool = True) -> list:
    """The hearth scene: the friar on the left, the pot on the fire, someone on the right."""
    return kitchen(sausages=sausages) + [soup_pot(*POT_AT, have=have, bob=bob, steam=steam), fire(*FIRE_AT), left, right]


def stirring(mood: str = "happy") -> str:
    """The friar with his ladle in the pot."""
    return friar(180, 570, KS, mood, ((-46, -88), (70, -156)), front=ladle(70, -156, (118, -128)))


def tasting() -> str:
    return friar(180, 570, KS, "taste", ((-46, -88), (74, -136)), front=ladle(74, -136, (38, -160)))


# 01 cover
svg(1, "Stone Soup", "In a farmhouse kitchen, a smiling friar in a brown robe with a rope belt holds up a smooth grey stone beside a big clay pot that steams over the fire.", DAY,
    cooking(0, friar(180, 570, KS, "happy", ((-46, -88), (62, -176)), front=stone(62, -196, .95)), girl(640, 572, 1.05, "oh", ((-40, -104), (40, -104)))))

# 02 on the road
svg(2, "A hungry friar", "A friar in a brown robe, with a cloth bag over his shoulder, walks along a sandy road past a cork oak tree, one hand on his tummy. Far ahead on the right stands a white farmhouse with an orange roof and a blue stripe.", DAY,
    country() + [house(650, 420, .5), cork_oak(120, 440, 1.3), ROAD, friar(330, 560, 1.25, "sad", ((-12, -96), (50, -96)), bag=True), stroke("M262 430 q-10 8 0 16 q10 8 0 16 M246 424 q-12 10 0 20 q12 10 0 20", "#fff", 5)])

# 03 no food here
svg(3, "No food here", "At the door of the white farmhouse, the farmer, in a black cap and a red sash, crosses his arms and frowns. The friar stands on the left with his hands together, asking politely.", DAY,
    country() + [house(520, 480, 1.55), friar(220, 570, 1.35, "sad", ((-8, -112), (8, -112)), bag=True), farmer(520, 560, 1.35, "grump", ((16, -112), (-16, -104)))])

# 04 soup from a stone?
svg(4, "Stone soup!", "Outside the farmhouse, the friar happily holds up a smooth grey stone. The farmer, the mother in a blue dress, the little girl with braids and the little boy all laugh.", DAY,
    country() + [house(590, 440, 1.2), friar(170, 570, 1.35, "happy", ((-46, -88), (62, -170)), front=stone(62, -190, .95)), mother(700, 552, 1.2, "happy"), farmer(540, 552, 1.2, "happy"), girl(620, 586, .95, "happy", ((-20, -90), (20, -90))), boy(420, 586, .95, "happy", ((-18, -96), (18, -96)))])

# 05 plop!
svg(5, "Plop!", "In the kitchen, the friar drops the clean grey stone into a big clay pot of water over the fire, and it makes a splash. The mother watches from the right with her hands together and her mouth open in surprise.", DAY,
    cooking(0, friar(180, 570, KS, "happy", ((-46, -88), (84, -190))), mother(650, 570, KS, "oh", ((-12, -112), (12, -112))), steam=False,
            bob=stone(0, -134, .9) + stroke("M-46 -150 q-10 -20 -24 -24 M-22 -164 q-4 -22 -12 -30 M46 -150 q10 -20 24 -24 M22 -164 q4 -22 12 -30", "#8FCBE2", 8)))

# 06 salt (girl)
svg(6, "A little bit of salt", "The friar tastes the soup from a wooden ladle with his eyes closed. On the right, the little girl with braids runs up with a small blue and white bowl of white salt. The pot on the fire holds only clear water.", DAY,
    cooking(1, tasting(), girl(640, 572, 1.1, "happy", ((-34, -124), (6, -120)), front=group(-14, -122, .75, path("M-26 -22 Q0 -46 26 -22Z", "#FFFFFF") + path("M-36 -22 Q0 -10 36 -22 Q30 4 0 4 Q-30 4 -36 -22Z", BLUE) + stroke("M-34 -20 Q0 -8 34 -20", "#fff", 4)))))

# 07 cabbage (mother)
svg(7, "A nice green cabbage", "The mother, in a blue dress and white apron, comes in from the right carrying a big round green cabbage. Green leaves already float in the golden soup, and the friar stirs it with his ladle.", DAY,
    cooking(2, stirring(), mother(650, 570, KS, "happy", ((-26, -108), (26, -108)), front=cabbage(0, -118, 1.15))))

# 08 potatoes (boy)
svg(8, "Three potatoes", "The little boy in a yellow shirt stands on the right, hugging three brown potatoes. The pot now has green cabbage leaves and pieces of potato in it, and the friar tastes the soup with his eyes closed.", DAY,
    cooking(3, tasting(), boy(640, 572, 1.15, "happy", ((-30, -104), (30, -104)), front=potato(-17, -112, 1) + potato(17, -112, 1, 12) + potato(0, -130, 1, -10))))

# 09 beans (grandmother)
svg(9, "A handful of beans", "The grandmother, in a dark dress and headscarf, stands on the right holding out a bowl of red beans. Cabbage, potatoes and red beans float in the golden soup while the friar stirs.", DAY,
    cooking(4, stirring(), grandmother(650, 570, KS * .95, "happy", ((-42, -116), (6, -112)), front=group(-18, -108, .85, beans(-8, -26, 1.1) + beans(10, -24, 1) + path("M-36 -22 Q0 -10 36 -22 Q30 4 0 4 Q-30 4 -36 -22Z", "#FFF8EA") + stroke("M-31 -10 Q0 2 31 -10", BLUE, 4)))))

# 10 sausage (farmer)
svg(10, "The best sausage", "The farmer, smiling now, stands on the right and holds out a fat red sausage in both hands. Slices of sausage float in the soup with the cabbage, potatoes and beans. The friar tastes it with his eyes closed.", DAY,
    cooking(5, tasting(), farmer(650, 570, KS, "happy", ((-38, -118), (38, -118)), front=sausage(0, -120, 1.1)), sausages=False))

# 11 what a smell
svg(11, "Mmmm!", "The full pot bubbles over the fire, and steam curls up from it. The friar holds up a round loaf of bread on the left. The little boy and girl stand on the right with their eyes closed and their noses up, smelling the soup.", DAY,
    cooking(5, friar(170, 570, KS, "happy", ((-46, -88), (48, -120)), front=group(40, -138, 1, ell(0, 0, 32, 19, "#C98A45") + stroke("M-14 -8 l8 12 M0 -10 l8 12 M14 -8 l6 10", "#F0CB8D", 4))), girl(600, 572, 1.1, "taste") + boy(710, 572, 1.1, "taste"), sausages=False))


def eater(fn, x: float, s: float, mood: str = "happy") -> str:
    return fn(x, 566, s, mood, ((-34, -104), (34, -104)))


# 12 everybody eats
TABLE = f'<rect x="30" y="452" width="740" height="30" rx="8" fill="{WOOD}" filter="url(#p)"/><rect x="70" y="482" width="26" height="118" fill="{WOOD_D}"/><rect x="704" y="482" width="26" height="118" fill="{WOOD_D}"/>'
svg(12, "Soup for everyone", "Everybody sits together behind a long wooden table: the friar, the girl, the mother, the farmer, the boy and the grandmother. Each one has a bowl of soup, and the big clay pot and a round loaf of bread stand in the middle.", DAY,
    kitchen(shelf=False, sausages=False)[:4] + [path("M300 60 H500 V200 H300Z", "#FFFFFF", True), path("M312 72 H488 V188 H312Z", "#9AD3EA"), path("M312 188 V150 Q400 116 488 152 V188Z", GRASS), stroke("M400 72 V188 M312 130 H488", "#FFFFFF", 7)]
    + [eater(friar, 90, 1.3), eater(girl, 205, 1.05), eater(mother, 310, 1.3), eater(farmer, 500, 1.3), eater(boy, 605, 1.05), eater(grandmother, 710, 1.25), TABLE,
       soup_pot(405, 462, .62, have=5), *[bowl(a, 456, .95) for a in (90, 200, 296, 512, 610, 712)]])

# 13 the stone goes in his bag
svg(13, "Until next time", "In the golden evening the friar walks away along the road with his bag, smiling and holding up his clean grey stone. Behind him on the right, the family of five stands outside the white farmhouse and waves goodbye.", EVE,
    country(True)[:1] + country(True)[2:] + [house(600, 440, 1.1), cork_oak(60, 430, 1.1), ROAD, friar(220, 572, 1.35, "happy", ((-56, -176), (46, -92)), front=stone(-56, -196, .9), bag=True),
      mother(520, 520, .95, "happy", ((-40, -90), (54, -186))), farmer(630, 520, .95, "happy", ((-40, -90), (54, -186))), grandmother(735, 520, .9, "happy", ((-54, -186), (40, -90))), girl(460, 548, .75, "happy", ((-54, -186), (40, -90))), boy(580, 552, .75, "happy", ((-54, -186), (54, -186)))])
