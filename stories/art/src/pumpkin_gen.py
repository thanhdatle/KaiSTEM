#!/usr/bin/env python3
"""Generates the 13 Rolling-Pumpkin flip-book SVGs.

Usage: python3 pumpkin_gen.py <output-dir>
Journey rule: home is on the left and the daughter's house is on the right, so Grandma walks to the
right on the way out and the pumpkin rolls to the left on the way back.
"""
import sys
from functools import partial

from paper import INK, beast, beast_run, cloud, ell, group, path, person, stroke, sun, tufts, write_svg

svg = partial(write_svg, sys.argv[1], "pumpkin")
ORANGE, ORANGE_D, ORANGE_L, STEM = "#EE8A2E", "#C9661A", "#F7AE57", "#5E7F3A"
GRASS, GRASS_D, GRASS_L = "#A9C66C", "#7C9E4A", "#C8DB92"
SAND, SAND_D = "#EBCF9B", "#CBA566"
BRICK, BRICK_D, TURQ, TURQ_D = "#DDB27C", "#B98852", "#3FA7A8", "#2A7C84"
ROSE, ROSE_D, PLUM = "#C9476B", "#9C2F50", "#7A4A86"
DAY = [(0, "#7CC4EA"), (1, "#F2F8F4")]
EVE = [(0, "#8DB4DE"), (.6, "#FBDDB4"), (1, "#F9C58C")]
GS = 1.18  # Grandma's fixed size out on the road


# ---------------------------------------------------------------- characters
def flowers(pts: list, col: str = "#FFF3DA") -> str:
    return "".join(ell(a, b, 4, 4, col) + ell(a, b, 1.6, 1.6, "#F2BE3E") for a, b in pts)


def stick(x: float, top: float = -112) -> str:
    return stroke(f"M{x} 0 V{top} q0 -12 -12 -10", "#7A5230", 7)


def grandma(x: float, y: float, s: float = GS, mood: str = "smile", arms: tuple = ((-44, -92), (52, -104)), cane: bool = True, front: str = "") -> str:
    """Grandma: a rose headscarf with flowers, a plum dress, grey hair."""
    dots = flowers([(-18, -34), (0, -38), (18, -34), (-33, -8), (33, -8)])
    body = flowers([(-22, -60), (6, -44), (26, -70), (-6, -86), (-30, -28), (24, -26)], "#E9C7EE")
    return person(x, y, s, robe=PLUM, robe_d="#5E3569", hair=ROSE, style="scarf", mood=mood, arms=arms, skin="#EBBE98",
                  front=body + (stick(arms[1][0]) if cane else "") + front, hat=dots)


def daughter(x: float, y: float, s: float = 1.3, mood: str = "happy", arms: tuple = ((-44, -92), (44, -92)), front: str = "") -> str:
    return person(x, y, s, robe=TURQ, robe_d=TURQ_D, hair="#F2BE3E", style="scarf", mood=mood, arms=arms, skin="#EBBE98", front=front,
                  hat=path("M-27 -14 Q-20 -30 0 -30 Q20 -30 27 -14 Q12 -22 0 -22 Q-12 -22 -27 -14Z", "#4A3328"))


def pumpkin(x: float, y: float, s: float = 1, rot: float = 0, peek: str = "", opened: bool = False) -> str:
    """The great pumpkin, about 230 wide; (x, y) is the ground under it. peek: the mood of the
    grandma looking out of a round hole, or "" for none. opened: the top is off."""
    out = "" if opened else path("M-12 -78 Q-14 -112 -34 -116 L-18 -126 Q8 -118 12 -78Z", STEM)
    out += "".join(ell(a, 0, 46, 84 - abs(a) * .16, ORANGE_D) + ell(a, 0, 41, 80 - abs(a) * .16, ORANGE) for a in (-74, 74, -42, 42, 0))
    out += "".join(stroke(d, ORANGE_L, 6, .8) for d in ("M-84 -34 Q-98 -4 -88 26", "M-44 -50 Q-54 -10 -46 34", "M40 -58 Q52 -20 46 20"))
    if opened:
        out += ell(0, -68, 62, 18, ORANGE_D) + ell(0, -67, 53, 13, "#8A3F10")
    out = f'<g transform="rotate({rot:g})">{out}</g>'
    if peek:
        eyes = (stroke("M-18 -2 q6 -7 12 0 M6 -2 q6 -7 12 0", INK, 3.4) if peek == "happy"
                else "".join(ell(a, -3, 6, 6, INK) + ell(a + 2, -5, 2, 2, "#fff") for a in (-12, 12)))
        out += ell(0, 0, 41, 37, "#5E2A0C") + path("M-35 8 Q-38 -32 0 -32 Q38 -32 35 8 Q30 32 0 33 Q-30 32 -35 8Z", ROSE) + ell(0, 4, 27, 25, "#EBBE98")
        out += eyes + ell(-18, 9, 6, 4, "#F0705F", .4) + ell(18, 9, 6, 4, "#F0705F", .4) + stroke("M-8 14 q8 7 16 0", "#8E3B33", 3)
        out += flowers([(-14, -27), (0, -30), (14, -27)])
    return group(x, y - 82 * s, s, out)


def half_pumpkin(x: float, y: float, s: float, flip: bool = False) -> str:
    out = path("M0 -150 Q-120 -150 -116 -74 Q-112 0 0 0 L-14 -34 L8 -62 L-12 -94 L10 -122Z", ORANGE) + path("M-2 -140 Q-92 -134 -90 -74 Q-88 -14 -8 -10 L-22 -36 L-2 -62 L-22 -94 L0 -122Z", "#F9C27A")
    out += "".join(ell(a, b, 7, 4, "#FFF3DA") for a, b in [(-50, -60), (-42, -84), (-58, -90), (-36, -50), (-60, -44)])
    return group(x, y, s, out, flip)


# ---------------------------------------------------------------- scenery
def cypress(x: float, y: float, s: float = 1) -> str:
    return group(x, y, s, '<rect x="-5" y="-14" width="10" height="16" fill="#76543A"/>' + path("M0 -170 Q-40 -60 -22 -10 Q0 0 22 -10 Q40 -60 0 -170Z", "#3F7A50") + path("M0 -150 Q-26 -60 -14 -16 Q-6 -60 0 -150Z", "#5B9A66"))


def land(evening: bool = False, trees: tuple = ((90, 372, 1), (150, 380, .75), (720, 374, .95))) -> list:
    """A snow-topped mountain, dry hills, green meadows and a sandy road right across the page."""
    return [sun(690, 92, 42), "" if evening else cloud(150, 84, 1), cloud(560, 60, .7, op=.8),
            path("M130 340 L380 96 Q400 82 420 96 L680 340Z", "#8FA3C4"),
            path("M304 170 L380 96 Q400 82 420 96 L500 172 L462 160 L436 184 L402 158 L366 186 L340 162Z", "#FFFFFF"),
            path("M0 350 Q150 280 320 330 Q520 270 800 330 V600 H0Z", "#CDBE8E"), path("M0 372 Q240 336 460 364 Q660 336 800 366 V600 H0Z", GRASS_L),
            *[cypress(*t) for t in trees], path("M0 392 Q400 372 800 392 V600 H0Z", GRASS, True),
            path("M0 478 Q200 456 400 474 Q600 492 800 470 V566 Q600 584 400 566 Q200 552 0 570Z", SAND) + stroke("M60 520 h26 M250 540 h30 M470 528 h24 M640 548 h30", SAND_D, 4),
            tufts([(40, 440), (230, 430), (560, 432), (760, 438), (120, 592), (420, 596), (690, 594)], GRASS_D)]


def house(x: float, y: float, s: float = 1, door: str = TURQ) -> str:
    """A little mud-brick house with a flat roof, an arched turquoise door and an arched window."""
    out = f'<rect x="-120" y="-170" width="240" height="172" fill="{BRICK}"/><rect x="-132" y="-184" width="264" height="22" rx="6" fill="{BRICK_D}"/>'
    out += stroke("M-100 -140 h24 M-60 -140 h24 M70 -140 h24 M-108 -20 h24 M72 -24 h24 M-104 -60 h16", BRICK_D, 4, .6)
    out += path("M-34 0 V-84 Q-34 -122 0 -128 Q34 -122 34 -84 V0Z", "#FFF3DA") + path("M-27 0 V-82 Q-27 -114 0 -119 Q27 -114 27 -82 V0Z", door) + stroke("M0 -116 V0", "#1F5F66", 3)
    out += path("M60 -58 V-94 Q60 -114 78 -118 Q96 -114 96 -94 V-58Z", "#FFF3DA") + path("M65 -63 V-93 Q65 -109 78 -112 Q91 -109 91 -93 V-63Z", "#8CCBD6") + stroke("M78 -112 V-63 M65 -86 H91", "#FFF3DA", 3)
    out += ell(-82, -92, 14, 14, TURQ) + ell(-82, -92, 6, 6, "#F2BE3E")
    return group(x, y, s, out)


def speed(x: float, y: float) -> str:
    """Lines trailing to the right of something rolling left."""
    return stroke(f"M{x} {y} h46 M{x + 10} {y - 34} h60 M{x + 4} {y + 30} h34", "#fff", 6)


def room() -> list:
    """The daughter's house: a warm wall, a tiled band, and a big red carpet."""
    tiles = "".join(path(f"M{a} 330 l20 -20 l20 20 l-20 20Z", TURQ if i % 2 else "#F2BE3E") for i, a in enumerate(range(0, 800, 40)))
    carpet = path("M70 470 H730 L790 600 H10Z", ROSE_D, True) + path("M92 484 H708 L752 590 H48Z", ROSE) + stroke("M110 496 H690 L724 580 H76Z", "#F2BE3E", 4)
    window = path("M330 260 V130 Q330 70 400 52 Q470 70 470 130 V260Z", "#FFF8EA", True) + path("M342 250 V134 Q342 84 400 66 Q458 84 458 134 V250Z", "#9AD3EA") + path("M342 250 V214 L384 170 L420 206 L458 180 V250Z", "#8FA3C4") + stroke("M400 66 V250 M342 160 H458", "#FFF8EA", 6)
    return ['<rect width="800" height="470" fill="#F8E3BD"/><rect y="306" width="800" height="48" fill="#FFF3DA"/>', tiles, window,
            '<rect y="420" width="800" height="180" fill="#D9AE78"/>', carpet]


def rice(x: float, y: float, s: float = 1) -> str:
    """A big plate of saffron rice."""
    grains = stroke("M-40 -26 l8 -3 M-20 -38 l7 4 M4 -44 l8 -2 M22 -32 l8 4 M-6 -24 l8 -2 M38 -22 l7 3", "#F2A93B", 4)
    return group(x, y, s, path("M-60 -8 Q-44 -52 0 -54 Q44 -52 60 -8Z", "#FFFBEF") + path("M-30 -42 Q0 -62 30 -42 Q0 -30 -30 -42Z", "#F7C948") + grains + path("M-84 -12 H84 Q70 12 0 12 Q-70 12 -84 -12Z", TURQ) + stroke("M-84 -12 H84", "#FFF3DA", 5)
                 + stroke("M-26 -68 q-8 -12 0 -22 q8 -10 0 -20 M18 -72 q-8 -12 0 -22 q8 -10 0 -20", "#fff", 5, .85))


def samovar(x: float, y: float, s: float = 1) -> str:
    out = path("M-30 0 L-22 -16 H22 L30 0Z", "#A8761E") + path("M-22 -14 Q-56 -54 -36 -104 H36 Q56 -54 22 -14Z", "#E2AE45") + path("M-22 -14 Q-56 -54 -36 -104 H-18 Q-34 -54 -8 -14Z", "#C48E2A")
    out += stroke("M-42 -84 Q-64 -78 -50 -58 M42 -84 Q64 -78 50 -58", "#A8761E", 6) + stroke("M0 -34 v12 M-8 -34 h16", "#7A5414", 6) + '<rect x="-20" y="-116" width="40" height="14" rx="4" fill="#A8761E"/>'
    out += path("M-18 -116 Q-30 -140 0 -144 Q30 -140 18 -116Z", "#FFF8EA") + stroke("M18 -134 l16 -8", "#FFF8EA", 6) + ell(0, -146, 5, 5, ROSE)
    return group(x, y, s, out + stroke("M34 -150 q-6 -10 0 -18 q6 -8 0 -16", "#fff", 4, .85))


def neighbour(x: float, y: float, s: float, robe: str, robe_d: str, style: str, hair: str, arms: tuple = ((-58, -190), (58, -190)), mood: str = "happy", legs: str = "", beard: str = "") -> str:
    return person(x, y, s, robe=robe, robe_d=robe_d, hair=hair, style=style, skin="#E6B68E", mood=mood, arms=arms, legs=legs, beard=beard)


# 01 cover
svg(1, "The Rolling Pumpkin", "A great big orange pumpkin rolls along a sandy road with white speed lines behind it. A smiling grandma in a rose-coloured headscarf peeks out of a round hole in its side. Behind are cypress trees, green meadows and a tall mountain with snow on top.", DAY,
    land() + [pumpkin(370, 560, 1.75, -18, "happy"), speed(600, 420)])

# 02 grandma sets off
svg(2, "Off to see my daughter", "Grandma, in a rose headscarf with little flowers and a plum-coloured dress, walks along the sandy road with her stick. Behind her on the left is her small mud-brick house with an arched blue-green door. A snowy mountain stands far away.", DAY,
    land(trees=((640, 376, 1), (710, 380, .8))) + [house(170, 450, 1.15), grandma(440, 545, GS, "happy"), stroke("M516 552 l10 8 M530 544 l14 4", SAND_D, 4)])

# 03-05 the three hungry animals
svg(3, "The wolf", "On the road, a big grey wolf sits in front of Grandma and looks at her with a sly smile. She stands on the left with her stick, one hand up, quite calm.", DAY,
    land() + [grandma(250, 545, GS, "talk", ((-44, -92), (56, -112))), beast("wolf", 540, 560, 1.4, "sly", -4)])
svg(4, "The leopard", "Further along the road, a golden leopard with dark spots sits in front of Grandma, its mouth open to speak. Grandma stands on the left with her stick and smiles up at it.", DAY,
    land(trees=((60, 374, .8), (640, 372, 1.1), (700, 378, .8))) + [grandma(250, 545, GS, "talk", ((-40, -120), (56, -112))), beast("leopard", 540, 560, 1.4, "talk", -4)])
svg(5, "The lion", "Further still, a great big lion with a thick brown mane roars on the road, showing his teeth. Grandma leans on her stick on the left and looks up at him with her eyebrows raised.", DAY,
    land(trees=((110, 374, 1.1), (170, 380, .8), (760, 374, .8))) + [grandma(230, 545, GS, "oh", ((-44, -92), (56, -112))), beast("lion", 545, 562, 1.55, "roar", -4)])

# 06 rice at her daughter's house
svg(6, "Rice and more rice", "Inside a cosy house with a tiled wall and a red carpet, Grandma smiles behind an enormous plate of steaming yellow and white rice, with a spoon in her hand. Her daughter, in a yellow headscarf and a blue-green dress, stands beside her with her arms open.", DAY,
    room() + [samovar(130, 486, 1.15), grandma(310, 560, 1.4, "happy", ((-58, -78), (60, -118)), False, stroke("M60 -118 L46 -146", "#C9CED6", 5) + ell(44, -150, 6, 9, "#C9CED6")), daughter(560, 550, 1.45, "happy", ((-66, -128), (66, -128))), rice(330, 572, 1.25)])

# 07 into the pumpkin
svg(7, "Into the pumpkin", "Grandma stands up inside a huge hollow pumpkin with its top cut off, waving both hands. Her daughter stands on the right, laughing, holding the pumpkin's round lid with its green stem.", DAY,
    land(trees=((60, 374, 1),)) + [house(680, 440, 1), pumpkin(310, 566, 1.6, opened=True),
      f'<clipPath id="in"><path d="M0 0 H800 V338 H394 Q310 360 226 338 H0Z"/></clipPath><g clip-path="url(#in)">{grandma(310, 480, 1.3, "happy", ((-62, -176), (62, -176)), False)}</g>',
      daughter(575, 556, 1.35, "happy", ((-34, -100), (34, -100)), path("M-46 -96 Q0 -134 46 -96 Q0 -80 -46 -96Z", ORANGE) + path("M-6 -112 Q-6 -132 -16 -136 L-4 -142 Q8 -134 8 -112Z", STEM))])

# 08-10 rolling home past the lion, the leopard and the wolf
svg(8, "Roll, roll past the lion", "The big orange pumpkin has rolled up to the lion on the road. Two eyes and a rose headscarf peek out of the hole in its side. The lion, on the left, looks at the pumpkin with raised eyebrows, puzzled.", DAY,
    land(trees=((110, 374, 1.1), (170, 380, .8), (760, 374, .8))) + [beast("lion", 190, 562, 1.45, "hmm", 4), pumpkin(550, 566, 1.45, -14, "open"), speed(720, 440)])
svg(9, "Roll, roll past the leopard", "The leopard, on the left, lifts both front paws to give the big orange pumpkin a push. Grandma smiles out of the hole in its side, and white speed lines show it is rolling.", DAY,
    land(trees=((60, 374, .8), (640, 372, 1.1), (700, 378, .8))) + [beast("leopard", 190, 562, 1.4, "happy", 4, paws="up"), pumpkin(535, 560, 1.45, 24, "happy"), speed(715, 430), stroke("M440 572 q20 10 40 2 M500 582 q20 6 36 0", SAND_D, 5)])
svg(10, "Crack!", "The big pumpkin has bumped into a grey rock in the road and split into two halves. Grandma sits between them in the road, surprised, her hands in the air, with pumpkin seeds flying around her. The wolf, on the left, stares with wide eyes and an open mouth.", DAY,
    land() + [beast("wolf", 130, 556, 1.2, "oh", 4), stroke("M508 300 V262 M430 312 L408 280 M586 312 L608 280 M366 344 L338 322 M650 344 L678 322", "#FFF3C4", 8), half_pumpkin(430, 572, 1.35), half_pumpkin(590, 572, 1.35, True), path("M290 576 Q284 520 330 512 Q376 512 384 576Z", "#9A9CA6", True) + stroke("M312 534 q14 -10 30 -6", "#C4C6CE", 5),
              grandma(508, 566, 1.0, "oh", ((-60, -178), (60, -178)), False), "".join(ell(a, b, 9, 5, "#FFF3DA") for a, b in [(400, 350), (460, 316), (556, 316), (616, 350), (470, 278), (546, 278)])])

# 11 poof!
svg(11, "Poof!", "Beside the brick wood stove outside her own front door, Grandma throws a big soft cloud of grey ash into the air. The wolf sits beside the ash cloud on the right with his eyes squeezed shut, about to sneeze.", DAY,
    land(trees=((740, 376, 1),)) + [house(150, 450, 1.25), group(90, 560, 1, path("M-64 0 V-60 Q-64 -96 0 -98 Q64 -96 64 -60 V0Z", "#B7764C") + path("M-30 0 V-34 Q-30 -60 0 -62 Q30 -60 30 -34 V0Z", "#3B2A24") + path("M-26 0 Q0 -26 26 0Z", "#B9B4B0")),
      grandma(290, 552, GS, "happy", ((-44, -92), (74, -140)), False), beast("wolf", 600, 560, 1.4, "squint"),
      group(466, 318, 1.2, "".join(ell(a, b, r, r * .85, c, .82) for a, b, r, c in [(-70, 10, 34, "#D8D4D0"), (-30, -20, 42, "#E6E3E0"), (20, -26, 46, "#D8D4D0"), (66, -4, 40, "#E6E3E0"), (0, 22, 36, "#E6E3E0")]), shadow=False),
      stroke("M386 366 q14 -18 28 -20 M390 386 q16 -10 28 -8", "#E6E3E0", 8)])

# 12 achoo! away runs the wolf
svg(12, "Achoo!", "The wolf runs away to the right, towards the mountain, with his mouth open in a big sneeze and puffs of ash around him. On the left, Grandma and two neighbours, a man with a beard and a woman in a green dress, wave their arms and cheer.", DAY,
    land(trees=((740, 376, 1),)) + [house(60, 430, .9), neighbour(90, 556, 1.1, "#5F8F5A", "#3F6C42", "scarf", "#F7E0B0"), neighbour(330, 552, 1.15, "#F3EAD8", "#D5C7AA", "cap", "#8A5A3A", legs="#5B6477", beard="#3B2E28"),
      grandma(210, 566, GS, "happy", ((-60, -180), (60, -180)), False), beast_run("wolf", 590, 530, 1.05, "oh"),
      "".join(ell(a, b, r, r * .8, "#E6E3E0", .9) for a, b, r in [(478, 470, 16), (450, 500, 11), (740, 400, 14), (764, 424, 10), (520, 430, 10)]), stroke("M712 440 l22 4 M706 456 l20 12", "#fff", 5)])

# 13 tea and pumpkin
svg(13, "Home again", "In the golden evening outside her little house, Grandma sits behind a red carpet laid with a shining samovar, glasses of tea and a big bowl of orange pumpkin stew. Her two neighbours sit with her, smiling, under the pink sky and the snowy mountain.", EVE,
    land(True, ((740, 376, 1),)) + [house(130, 440, 1.1), neighbour(170, 566, 1.2, "#5F8F5A", "#3F6C42", "scarf", "#F7E0B0", ((-40, -96), (40, -96))), grandma(400, 560, 1.3, "happy", ((-52, -120), (52, -120)), False),
      neighbour(630, 566, 1.25, "#F3EAD8", "#D5C7AA", "cap", "#8A5A3A", ((-40, -96), (40, -96)), beard="#3B2E28"),
      path("M60 496 H740 L790 600 H10Z", ROSE_D, True) + path("M78 506 H722 L762 592 H38Z", ROSE) + stroke("M98 516 H702 L732 584 H68Z", "#F2BE3E", 4), samovar(225, 562, .95),
      group(400, 562, 1.05, ell(0, -26, 80, 20, "#E9822A") + ell(-28, -30, 17, 9, ORANGE_L) + ell(16, -24, 18, 9, ORANGE_L) + ell(40, -32, 13, 7, ORANGE_L) + path("M-84 -26 Q0 4 84 -26 Q74 18 0 18 Q-74 18 -84 -26Z", TURQ) + stroke("M-24 -56 q-8 -12 0 -22 M14 -56 q-8 -12 0 -22", "#fff", 5, .85)),
      "".join(group(a, 572, 1, path("M-13 -34 Q-6 -18 -12 0 H12 Q6 -18 13 -34Z", "#C8622A") + stroke("M-14 -36 H14", "#fff", 3) + ell(0, 2, 22, 5, "#FFF8EA")) for a in (520, 575, 630))])
