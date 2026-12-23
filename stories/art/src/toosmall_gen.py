#!/usr/bin/env python3
"""Generates the 13 flip-book SVGs for "The House That Was Too Small".

Usage: python3 toosmall_gen.py <output-dir>

The cast is fixed for the whole book (text, pictures and alt text must agree):
  the family at home: Papa, Mama, Grandma and 3 children (red dress, yellow shirt, green dress) = 6
  the animals: 3 hens, 1 goat, 1 cow = 5
The rabbi is the only other person. room() draws the same walls and furniture every time, from
the same viewpoint; only who is in it changes.
"""
import sys
from functools import partial

from paper import cloud, ell, group, path, person, stroke, sun, tufts, write_svg

svg = partial(write_svg, sys.argv[1], "toosmall")
HENS = 3
WOOD, WOOD_D, WOOD_L = "#A97446", "#6F4628", "#C99565"
PLASTER = "#E9CB9A"
STOVE, STOVE_D = "#F4EADB", "#D3C2A8"
SNOW, SNOW_D = "#F3F6FB", "#D5DEEC"
WARM = [(0, PLASTER), (1, PLASTER)]
DAY = [(0, "#8DC3E8"), (1, "#F4F1E4")]
NIGHT = [(0, "#1E2A55"), (1, "#4E5C90")]
WINTER = [(0, "#B4CCE6"), (1, "#F1F4F8")]
DOWN = ((-46, -88), (46, -88))
EARS = "ears"  # arms bent out, hands over the ears
UP = ((-58, -190), (58, -190))


# ---------------------------------------------------------------- the family
def figure(x, y, s, *, robe, robe_d, arms, skin="#F0C19C", front="", hat="", **kw):
    """paper.person, plus the arms=EARS pose."""
    if arms == EARS:
        arms = ((-18, -182), (18, -182))  # tucked behind the head
        for a in (-1, 1):
            d = f"M{a * 24} -140 Q{a * 78} -132 {a * 40} -184"
            front += stroke(d, robe_d, 19) + stroke(d, robe, 15)
        hat += ell(-35, 3, 10, 13, skin) + ell(35, 3, 10, 13, skin)
    return person(x, y, s, robe=robe, robe_d=robe_d, arms=arms, front=front, hat=hat, **kw)


def papa(x, y, s=1.08, mood="smile", arms=DOWN, front=""):
    vest = path("M-27 -148 L-8 -148 L-5 -80 L-36 -78Z M27 -148 L8 -148 L5 -80 L36 -78Z", "#54433A")
    return figure(x, y, s, robe="#F6EEDD", robe_d="#D8CBAE", hair="#33303A", style="cap", mood=mood, arms=arms, front=vest + front, legs="#3F3A48", beard="#6B452C")


def mama(x, y, s=1.0, mood="smile", arms=DOWN, front=""):
    hairline = path("M-27 -14 Q-20 -30 0 -30 Q20 -30 27 -14 Q12 -22 0 -22 Q-12 -22 -27 -14Z", "#6E3F28")
    return figure(x, y, s, robe="#2F7F86", robe_d="#215E66", hair="#B9473C", style="scarf", mood=mood, arms=arms, front=front, apron="#FFF4DF", hat=hairline)


def grandma(x, y, s=.93, mood="smile", arms=DOWN):
    shawl = path("M-34 -150 Q0 -138 34 -150 Q30 -112 0 -94 Q-30 -112 -34 -150Z", "#C9A45C")
    return figure(x, y, s, robe="#5A4770", robe_d="#423356", hair="#8B86A0", style="scarf", mood=mood, arms=arms, front=shawl)


def red_girl(x, y, s=.74, mood="happy", arms=DOWN, front=""):
    return person(x, y, s, robe="#D4553F", robe_d="#AC3D2C", hair="#4A2C1C", style="braids", mood=mood, arms=arms, front=front, apron="#FFF4DF")


def yellow_boy(x, y, s=.68, mood="happy", arms=DOWN):
    return person(x, y, s, robe="#E9B23C", robe_d="#C08D22", hair="#3D4F73", style="cap", mood=mood, arms=arms, legs="#5A4232")


def green_girl(x, y, s=.6, mood="happy", arms=DOWN):
    return person(x, y, s, robe="#6E9A4C", robe_d="#537A37", hair="#8A4B24", style="bun", mood=mood, arms=arms)


def rabbi(x, y, s=1.1, mood="happy", arms=DOWN, front="", over=""):
    cap = path("M-31 -17 Q-32 -46 0 -46 Q32 -46 31 -17 Q0 -30 -31 -17Z", "#201C28")
    specs = stroke("M-21 -2 a9 9 0 1 0 18 0 a9 9 0 1 0 -18 0 M3 -2 a9 9 0 1 0 18 0 a9 9 0 1 0 -18 0 M-3 -3 q3 -3 6 0", "#8A6A2C", 2.2)
    return person(x, y, s, robe="#3D384B", robe_d="#2B2737", hair="#C9C6CE", mood=mood, arms=arms, front=front, beard="#DEDBE2", hat=cap + specs + over)


def feather(x, y, s=1.0):
    return group(x, y, s, path("M0 0 Q14 -34 44 -38 Q34 -8 4 4Z", "#FFFFFF") + stroke("M0 2 Q18 -16 36 -30", "#B9B4AA", 2.5))


# ---------------------------------------------------------------- the animals
def hen(x, y, s=1.0, col="#FBF6EC", dark="#D9CFBC", flip=False, open_beak=True):
    """A hen seen from the side, facing right; (x, y) is between its feet."""
    out = stroke("M-8 -16 V-2 M10 -16 V-2 M-16 0 H0 M2 0 H18", "#D98B2B", 4)
    out += path("M-24 -40 L-54 -66 Q-46 -48 -56 -46 Q-46 -36 -50 -26 L-22 -24Z", dark)
    out += ell(-2, -34, 34, 24, col) + path("M-20 -40 Q0 -54 16 -36 Q2 -18 -20 -28Z", dark)
    out += path("M10 -40 Q16 -76 30 -74 Q46 -70 40 -44 Q30 -30 12 -36Z", col)
    out += ell(24, -78, 6, 7, "#D4392E") + ell(33, -79, 6, 8, "#D4392E")
    if open_beak:
        out += path("M41 -66 L58 -68 L42 -60Z M41 -59 L54 -52 L40 -53Z", "#EFA22E")
    else:
        out += path("M41 -66 L57 -60 L41 -54Z", "#EFA22E")
    out += ell(32, -63, 3.8, 3.8, "#2B2320") + ell(33, -64.5, 1.2, 1.2, "#fff") + ell(38, -48, 4, 7, "#D4392E")
    return group(x, y, s, out, flip)


HEN_LOOKS = (("#FBF6EC", "#D9CFBC"), ("#C8713A", "#9A4E22"), ("#8E8A96", "#66616F"))  # white, brown, grey


def nth_hen(i, x, y, s=1.0, flip=False, open_beak=True):
    col, dark = HEN_LOOKS[i]
    return hen(x, y, s, col, dark, flip, open_beak)


def goat(x, y, s=1.0, mouth=True):
    """A pale grey goat, body to the right of its head, head facing us."""
    coat, dark = "#D9D2C6", "#8C8275"
    out = stroke("M0 -60 L-6 -6 M30 -62 L32 -6 M84 -62 L80 -6 M104 -66 L112 -6", dark, 14)
    out += stroke("M-6 -4 h1 M32 -4 h1 M80 -4 h1 M112 -4 h1", "#3B332C", 17)
    out += ell(55, -82, 70, 38, coat) + stroke("M118 -96 Q136 -112 132 -124", coat, 14) + ell(72, -92, 26, 16, dark)
    head = path("M-30 -28 Q-62 -74 -36 -80 Q-38 -58 -14 -36Z M30 -28 Q62 -74 36 -80 Q38 -58 14 -36Z", "#8A6B45")
    head += path("M-30 -14 Q-72 -24 -70 6 Q-48 14 -28 4Z M30 -14 Q72 -24 70 6 Q48 14 28 4Z", dark)
    head += path("M-34 -30 Q0 -48 34 -30 Q36 4 22 34 Q0 50 -22 34 Q-36 4 -34 -30Z", coat)
    head += path("M-9 44 Q-6 72 0 78 Q8 66 9 44Z", "#F7F3EA")
    head += "".join(ell(a, -10, 13, 13, "#fff") + ell(a, -9, 8.5, 8.5, "#2B2320") + ell(a + 2.8, -12, 2.8, 2.8, "#fff") for a in (-16, 16))
    head += ell(0, 22, 20, 17, "#F2E8DA") + ell(-7, 17, 3, 4, "#8C6A5E") + ell(7, 17, 3, 4, "#8C6A5E")
    head += path("M-10 29 Q0 32 10 29 Q7 42 0 42 Q-7 42 -10 29Z", "#8E3B33") if mouth else stroke("M-8 30 q8 6 16 0", "#8E3B33", 3)
    return group(x, y, s, out + f'<g transform="translate(-4 -122)">{head}</g>')


def cow(x, y, s=1.0, mouth=True):
    """A brown cow, body to the right of its big head."""
    coat, white, dark = "#A8623A", "#F8EFE0", "#6E3C22"
    out = stroke("M20 -90 L18 -12 M62 -90 L66 -12 M160 -90 L156 -12 M198 -96 L204 -12", dark, 24)
    out += stroke("M18 -6 h1 M66 -6 h1 M156 -6 h1 M204 -6 h1", "#3B2A20", 28)
    out += path("M-10 -150 Q60 -190 150 -172 Q232 -166 228 -108 Q222 -58 150 -62 Q70 -56 16 -74 Q-22 -100 -10 -150Z", coat)
    out += path("M100 -172 Q150 -176 162 -140 Q150 -110 112 -122 Q86 -146 100 -172Z M186 -120 Q214 -112 208 -84 Q188 -68 172 -88Z", white)
    out += stroke("M224 -138 Q252 -116 244 -74", coat, 10) + ell(244, -68, 10, 17, dark)
    head = path("M-46 -54 Q-78 -70 -70 -102 Q-56 -78 -28 -66Z M46 -54 Q78 -70 70 -102 Q56 -78 28 -66Z", "#EAD9B0")
    head += path("M-48 -38 Q-98 -58 -100 -28 Q-84 -8 -46 -14Z M48 -38 Q98 -58 100 -28 Q84 -8 46 -14Z", coat)
    head += path("M-54 -52 Q0 -82 54 -52 Q62 0 42 40 H-42 Q-62 0 -54 -52Z", coat)
    head += path("M-14 -66 Q0 -70 14 -66 L20 30 H-20Z", white)
    head += "".join(ell(a, -22, 13, 13, "#fff") + ell(a, -20, 8, 8, "#2B2320") + ell(a + 2.5, -23, 2.6, 2.6, "#fff") for a in (-28, 28))
    head += ell(0, 40, 50, 32, "#F2B6A6") + ell(-18, 30, 7, 9, "#9A5A52") + ell(18, 30, 7, 9, "#9A5A52")
    head += path("M-20 50 Q0 54 20 50 Q14 70 0 70 Q-14 70 -20 50Z", "#8E3B33") if mouth else stroke("M-16 52 q16 10 32 0", "#8E3B33", 4)
    return group(x, y, s, out + f'<g transform="translate(-6 -160)">{head}</g>')


# ---------------------------------------------------------------- props
def candle(x, y, s=1.0):
    out = ell(0, -52, 34, 34, "#FFE08A", .35) + '<rect x="-6" y="-38" width="12" height="38" fill="#FFF7E2"/>'
    out += path("M0 -66 Q12 -48 0 -38 Q-12 -48 0 -66Z", "#FF9E2C") + path("M0 -56 Q6 -46 0 -40 Q-6 -46 0 -56Z", "#FFE27A") + ell(0, 1, 16, 5, "#C79A3B")
    return group(x, y, s, out, shadow=False)


def pot(x, y, s=1.0):
    return group(x, y, s, path("M-30 -40 H30 Q40 -6 18 0 H-18 Q-40 -6 -30 -40Z", "#4C4650") + stroke("M-34 -40 H34", "#35303A", 7))


def spoon(x1, y1, x2, y2):
    return stroke(f"M{x1} {y1} L{x2} {y2}", WOOD_D, 8) + ell(x2, y2, 9, 12, WOOD_L)


def word(x, y, text, size=44, col="#7A2F1C", rot=0):
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


# ---------------------------------------------------------------- the one room
def stove():
    """The big whitewashed stove that fills the left side of the room."""
    out = path("M0 270 H150 Q170 270 170 292 V478 H0Z", STOVE, True) + f'<rect x="0" y="262" width="178" height="18" rx="6" fill="{STOVE_D}"/>'
    out += f'<rect x="28" y="40" width="70" height="222" fill="{STOVE}"/>' + stroke("M98 40 V262", STOVE_D, 6)
    out += path("M34 448 V372 Q84 326 134 372 V448Z", "#4A2E22")
    out += path("M46 446 Q50 404 70 418 Q76 378 92 410 Q112 394 122 446Z", "#F08A34") + path("M62 446 Q70 418 82 432 Q92 408 106 446Z", "#FFD25E")
    out += stroke("M20 338 H150", "#3D74A8", 7) + "".join(ell(a, 312, 9, 9, "#3D74A8") for a in (36, 84, 132))
    return out


def room(calm=False):
    out = [f'<rect width="800" height="600" fill="{PLASTER}"/>', '<rect y="452" width="800" height="148" fill="#9C6B43"/>',
           stroke("M0 498 H800 M0 550 H800 M190 452 V498 M520 452 V498 M90 498 V550 M380 498 V550 M660 498 V550 M250 550 V600 M560 550 V600", WOOD_D, 4, .7),
           stroke("M0 452 H800", WOOD_D, 9),
           f'<rect width="800" height="40" fill="{WOOD_D}"/>', stroke("M220 40 V452 M776 40 V452", WOOD, 18)]
    # the window, with two candles on its sill
    out += [f'<rect x="300" y="74" width="140" height="122" rx="6" fill="{WOOD}" filter="url(#p)"/>', '<rect x="312" y="86" width="116" height="98" fill="#2F3F72"/>',
            ell(398, 112, 15, 15, "#FFF3C4"), ell(336, 108, 3, 3, "#fff"), ell(358, 138, 2.5, 2.5, "#fff"), stroke("M370 86 V184 M312 135 H428", WOOD, 7),
            f'<rect x="290" y="190" width="160" height="14" rx="4" fill="{WOOD_L}"/>', candle(322, 190, .8), candle(418, 190, .8)]
    # a shelf of dishes
    out += [f'<rect x="546" y="150" width="190" height="12" rx="4" fill="{WOOD_D}"/>', stroke("M560 162 v18 M722 162 v18", WOOD_D, 7),
            *[group(a, 150, .8, ell(0, -28, 24, 27, "#FFF8EA") + ell(0, -28, 14, 16, "#3D74A8") + ell(0, -28, 6, 7, "#FFF8EA")) for a in (672, 716)]]
    out.append(stove())
    if calm:
        out += ['<radialGradient id="glow"><stop offset="0" stop-color="#FFD77A" stop-opacity=".45"/><stop offset="1" stop-color="#FFD77A" stop-opacity="0"/></radialGradient>'
                '<rect width="800" height="600" fill="url(#glow)"/>', pot(128, 262, .9)]
    return out


def crowded():
    """Page 3: the six of the family, squashed, before any animal comes in."""
    return room() + [
        grandma(226, 466, mood="sad", arms=EARS),
        mama(352, 470, mood="sad", arms=((-60, -130), (44, -128)), front=spoon(44, -128, 66, -186)),
        papa(486, 476, mood="grump", arms=EARS),
        red_girl(128, 582, arms=((-54, -170), (30, -112)), front=pot(52, -108, .75) + spoon(-54, -170, -74, -214)),
        yellow_boy(302, 590, mood="oh", arms=UP), green_girl(440, 592, mood="talk", arms=((-52, -150), (48, -110))),
        word(106, 190, "BANG!", 40, rot=-8), word(640, 92, "HEY!", 40, rot=7), word(676, 330, "LA LA!", 44, rot=-6)]


def with_hens():
    """Page 5: surprise. Grandma throws up her hands, Mama shoos, the children are delighted."""
    return room() + [
        grandma(222, 466, mood="oh", arms=UP),
        mama(352, 470, mood="oh", arms=((-78, -126), (56, -186)), front=spoon(56, -186, 92, -226)),
        papa(490, 476, mood="oh", arms=((-62, -118), (64, -118))),
        red_girl(128, 582, arms=((-48, -112), (58, -150))),
        yellow_boy(314, 590, mood="happy", arms=((-44, -100), (66, -152))),
        green_girl(440, 592, mood="happy", arms=((-54, -182), (54, -182))),
        nth_hen(0, 112, 264, .95), nth_hen(1, 596, 150, .9), nth_hen(2, 556, 596, 1.0, True),
        word(104, 170, "Cluck!", 40, rot=-8), word(640, 72, "Cluck!", 40, rot=7), word(692, 540, "Cluck!", 40, rot=-5)]


def with_goat():
    """Page 7: the goat has Papa's sleeve in its mouth and will not let go."""
    # the cuff of Papa's right sleeve, stretched out into the goat's mouth
    flap = "M538 393 Q560 392 594 403 L594 412 Q566 408 545 415Z"
    bite = path(flap, "#F6EEDD", True) + stroke(flap, "#B7A582", 2.5) + ell(592, 408, 8, 8, "#8E3B33") + stroke("M583 401 q10 -4 19 2", "#6E2C26", 3.5)
    return room() + [
        grandma(218, 466, mood="sad", arms=EARS),
        mama(344, 470, mood="oh", arms=((-24, -168), (24, -168))),
        papa(472, 476, mood="grump", arms=((-70, -176), (65, -68))),
        goat(590, 492, 1.0, mouth=False),
        bite,
        red_girl(124, 582, mood="oh", arms=UP),
        yellow_boy(318, 590, mood="happy", arms=((-40, -96), (74, -166))),
        green_girl(440, 592, mood="happy", arms=((-24, -104), (24, -104))),
        nth_hen(0, 112, 264, .95), nth_hen(1, 596, 150, .9), nth_hen(2, 566, 596, 1.0, True),
        word(104, 170, "Cluck!", 40, rot=-8), word(640, 72, "Cluck!", 40, rot=7), word(694, 250, "MAAA!", 52, rot=-6)]


def with_cow():
    """Page 9: no room left at all. A hen on Papa's cap and another on the cow's head."""
    return room() + [
        cow(652, 500, 1.25),
        grandma(218, 472, .98, mood="oh", arms=UP),
        mama(344, 476, 1.05, mood="sad", arms=EARS),
        papa(470, 482, 1.12, mood="oh", arms=((-66, -122), (60, -112))),
        goat(668, 602, 1.0),
        red_girl(108, 590, .84, mood="oh", arms=((-56, -186), (44, -96))),
        yellow_boy(238, 594, .78, mood="sad", arms=((-30, -176), (30, -176))),
        green_girl(470, 596, .7, mood="oh", arms=UP),
        nth_hen(0, 470, 232, .82), nth_hen(1, 640, 222, .82), nth_hen(2, 362, 598, 1.0, True),
        word(146, 190, "MAAA!", 46, rot=-7), word(520, 128, "Cluck!", 36, rot=-6), word(644, 64, "MOOOO!", 56, rot=4)]


# ---------------------------------------------------------------- outdoors
def house(x, y, s=1.0, lit=False, inside="", door_open=False, snow=False):
    bars = "M66 -118 V-102 M26 -103 H106" if inside else "M66 -118 V-52 M26 -85 H106"
    """The family's little wooden house: one door, one window, a steep shingle roof. About 260 wide."""
    glass = "#FFD66E" if lit else "#35456E"
    out = '<rect x="-130" y="-170" width="260" height="170" fill="#B98250"/>' + stroke("M-130 -136 H130 M-130 -102 H130 M-130 -68 H130 M-130 -34 H130", "#8D5C35", 4)
    out += path("M-164 -156 L-30 -300 Q0 -312 34 -298 L166 -156Z", "#6A5A62") + stroke("M-108 -192 H110 M-72 -230 H74 M-42 -262 H46", "#4E414A", 5)
    out += '<rect x="56" y="-296" width="34" height="62" fill="#9E5643"/><rect x="50" y="-306" width="46" height="13" fill="#7C3F30"/>'
    if snow:
        out += path("M-168 -154 L-30 -302 Q0 -316 34 -300 L170 -154 Q146 -148 128 -168 Q108 -166 94 -198 Q70 -204 54 -236 Q34 -240 20 -268 Q0 -256 -20 -272 Q-36 -244 -58 -240 Q-70 -208 -96 -204 Q-112 -172 -134 -172 Q-148 -150 -168 -154Z", SNOW, True)
        out += '<rect x="46" y="-316" width="54" height="16" rx="8" fill="#F3F6FB"/>'
    if door_open:
        out += f'<rect x="-100" y="-132" width="74" height="132" rx="5" fill="{WOOD_D}"/><rect x="-92" y="-124" width="58" height="124" fill="#3A281C"/>' + path("M-26 -132 L6 -118 V6 L-26 0Z", WOOD, True)
    else:
        out += f'<rect x="-100" y="-132" width="74" height="132" rx="5" fill="{WOOD_D}"/><rect x="-92" y="-124" width="58" height="124" fill="{WOOD}"/>' + ell(-46, -62, 5, 5, "#F2C14A")
    out += f'<rect x="18" y="-126" width="96" height="82" rx="4" fill="{WOOD_D}"/><rect x="26" y="-118" width="80" height="66" fill="{glass}"/>' + inside + stroke(bars, WOOD_D, 4)
    return group(x, y, s, out)


def village_house(x, y, s=1.0, wall="#C9A57E", roof="#8B5A4A", snow=False):
    out = f'<rect x="-70" y="-90" width="140" height="92" fill="{wall}"/>' + path("M-88 -80 L0 -156 L88 -80Z", roof)
    out += f'<rect x="-44" y="-62" width="32" height="30" fill="#4C5C88"/><rect x="14" y="-62" width="32" height="64" fill="{WOOD_D}"/>'
    if snow:
        out += path("M-92 -80 L0 -162 L92 -80 L76 -80 Q60 -102 44 -102 Q28 -130 0 -134 Q-28 -130 -44 -102 Q-60 -102 -76 -80Z", SNOW)
    return group(x, y, s, out, shadow=False)


def fence(x, y, n=6):
    return stroke(" ".join(f"M{x + i * 30} {y} V{y - 56}" for i in range(n)) + f" M{x - 8} {y - 42} H{x + 30 * n - 22} M{x - 8} {y - 18} H{x + 30 * n - 22}", WOOD_D, 10)


def village(snow=False):
    homes = [village_house(100, 376, .9, snow=snow), village_house(300, 362, .65, "#D9BE94", "#66707E", snow), village_house(690, 372, 1.0, "#B9906A", "#77494A", snow)]
    ground, lane = ("#F3F6FB", "#D5DEEC") if snow else ("#B9C77E", "#DCC08F")
    return homes + [path("M0 372 Q200 350 420 372 Q620 390 800 368 V600 H0Z", ground, True),
                    path("M0 512 Q240 468 470 500 Q640 522 800 488 V600 H0Z", lane)]


def stars(pts):
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in pts)


def snowfall(pts):
    return "".join(ell(a, b, 4, 4, "#fff", .85) for a, b in pts)


# ---------------------------------------------------------------- the rabbi's study
def books(x, y, w, seed=0):
    """A row of standing books from x, on a shelf at y."""
    cols = ("#8C3B32", "#2F5D50", "#5B4A7A", "#A9762F", "#31527A", "#6E4430")
    out, a, i = "", x, seed
    while a < x + w - 24:
        bw, bh = 16 + (i * 7) % 11, 62 + (i * 13) % 22
        out += f'<rect x="{a}" y="{y - bh}" width="{bw}" height="{bh}" rx="2" fill="{cols[i % 6]}"/>' + stroke(f"M{a + 4} {y - bh + 14} h{bw - 8}", "#E7C987", 3)
        a, i = a + bw + 2, i + 1
    return out


def study(window=True):
    out = ['<rect width="800" height="600" fill="#7C5A45"/>', '<rect y="470" width="800" height="130" fill="#5A3B2A"/>']
    for row, y in enumerate((120, 232, 344)):
        if window:
            out += [books(24, y, 324, row * 3), books(468, y, 312, row * 3 + 2),
                    f'<rect x="12" y="{y}" width="340" height="13" fill="{WOOD_L}"/>', f'<rect x="458" y="{y}" width="330" height="13" fill="{WOOD_L}"/>']
        else:
            out += [books(24, y, 752, row * 3), f'<rect x="12" y="{y}" width="776" height="13" fill="{WOOD_L}"/>']
    if window:
        out += [f'<rect x="366" y="40" width="80" height="260" rx="40" fill="{WOOD_L}"/>', '<rect x="376" y="50" width="60" height="240" rx="30" fill="#F3C3A0"/>', stroke("M406 50 V290 M376 170 H436", WOOD_L, 6)]
    return out


def table(x, y, w):
    legs = "".join(f'<rect x="{a}" y="{y + 26}" width="24" height="{600 - y - 26}" fill="{WOOD_D}"/>' for a in (x + 28, x + w - 52))
    return f'<rect x="{x}" y="{y}" width="{w}" height="26" rx="8" fill="{WOOD}" filter="url(#p)"/>' + legs


def open_book(x, y, s=1.0):
    return group(x, y, s, path("M-70 0 L-62 -26 Q-30 -36 0 -22 Q30 -36 62 -26 L70 0 Q34 -10 0 2 Q-34 -10 -70 0Z", "#FFF6DF") + stroke("M0 -20 V0 M-52 -19 l36 -1 M-55 -11 l38 -2 M16 -20 l36 1 M17 -13 l38 2", "#8C7A5E", 2.5))


def tea(x, y, s=1.0):
    return group(x, y, s, '<rect x="-13" y="-38" width="26" height="38" rx="4" fill="#C9782F" opacity=".9"/>' + stroke("M-13 -38 H13", "#FFF6E2", 4) + stroke("M-4 -48 q-7 -8 0 -16 q7 -8 0 -16", "#fff", 3, .8))


# ---------------------------------------------------------------- pages
# 01 cover: a close-up of the squash
svg(1, "The House That Was Too Small",
    "Close up in a crowded little room: a big brown cow's head fills the middle, a goat pokes in on the right, a white hen and a brown hen perch on little shelves, a grey hen stands on the floor, and Papa, Mama, Grandma and three children squeeze in all around.", WARM,
    [f'<rect width="800" height="600" fill="{PLASTER}"/>', f'<rect width="800" height="44" fill="{WOOD_D}"/>',
     '<rect x="330" y="70" width="150" height="120" rx="6" fill="#2F3F72"/>', ell(442, 104, 16, 16, "#FFF3C4"), stroke("M405 70 V190 M330 130 H480", WOOD, 8), stroke("M330 70 H480 V190 H330Z", WOOD, 12),
     *[f'<rect x="{a}" y="150" width="150" height="14" rx="5" fill="{WOOD_D}"/>' + stroke(f"M{a + 20} 164 v24 M{a + 130} 164 v24", WOOD_D, 9) for a in (122, 486)],
     grandma(112, 424, 1.15, "oh", ((-40, -120), (40, -120))), mama(258, 402, 1.12, "oh", EARS), papa(664, 414, 1.2, "sad", EARS),
     cow(410, 650, 1.55),
     goat(664, 640, 1.3),
     red_girl(88, 618, 1.05, "happy", UP), yellow_boy(234, 628, 1.0, "oh"), green_girl(556, 632, .92, "happy", ((-56, -186), (40, -100))),
     nth_hen(0, 196, 151, 1.1), nth_hen(1, 556, 151, 1.15, True), nth_hen(2, 372, 600, 1.3, True)])

# 02 outside: six people, one very little house
svg(2, "A very little house",
    "A very little wooden house with one door and one window stands in a village. In front of it stand Papa with his brown beard, Mama in a red headscarf, Grandma in a purple dress, a girl in red, a boy in yellow and a small girl in green.", DAY,
    [sun(92, 92, 40), cloud(236, 90, .8), cloud(660, 110, 1.0)] + village() + [house(400, 440, 1.05),
     grandma(96, 560, .85), mama(206, 566, .9, "happy"), papa(594, 566, .95, "happy"),
     red_girl(314, 576, .68), yellow_boy(468, 580, .64), green_girl(706, 578, .6),
     tufts([(40, 590), (390, 462), (760, 586), (150, 444)], "#7C9744")])

# 03 too small: the room, six people
svg(3, "Too small",
    "Inside the little house, with its big white stove and its window with two candles, everyone is squashed together. The girl in red bangs a pot, the boy and the small girl shout, Mama holds a spoon, and Papa and Grandma cover their ears.", WARM,
    crowded())

# 04 the first visit: the study
svg(4, "Papa asks the rabbi",
    "In a room lined with books, the rabbi, with a long white beard, round glasses and a black cap, stands behind a table with an open book and a candle and smiles kindly. Papa stands on the left, spreading his hands.", WARM,
    study() + [rabbi(560, 540, 1.45, "smile", ((-56, -80), (56, -80))), papa(190, 586, 1.35, "sad", ((-64, -118), (64, -118))),
               table(390, 432, 370), open_book(560, 434, 1.1), candle(706, 432, 1.1), tea(430, 432, 1.0)])

# 05 three hens
svg(5, "In come the hens",
    "The same little room, now with three hens: a white hen on top of the stove, a brown hen on the shelf and a grey hen on the floor. Grandma throws up her hands, Mama waves her spoon and Papa spreads his arms in surprise, while the three children are delighted.", WARM,
    with_hens())

# 06 the second visit: by the well
well = group(668, 530, 1.1, path("M-70 -80 H70 L62 0 H-62Z", "#A8A29A") + stroke("M-66 -54 H66 M-64 -28 H64 M-24 -80 V-54 M24 -54 V-28 M-24 -28 V0", "#7F7970", 4)
             + ell(0, -80, 72, 14, "#5B5550") + stroke("M-60 -82 V-190 M60 -82 V-190", WOOD_D, 11) + path("M-92 -176 L0 -232 L92 -176Z", "#8B5A4A") + stroke("M0 -188 V-126", "#C9AE7C", 4)
             + path("M-18 -128 H18 L14 -100 H-14Z", WOOD))
BOOK = '<g transform="translate(30 -108) rotate(-8)"><rect x="-18" y="-28" width="36" height="44" rx="3" fill="#8C3B32"/>' + stroke("M-9 -15 H9", "#E7C987", 3) + '</g>'
svg(6, "And your goat?",
    "On a village lane beside a stone well, Papa, with a white feather stuck in his cap, holds out his hands to the rabbi. The rabbi, carrying a red book, raises one finger.", DAY,
    [sun(720, 80, 36), cloud(150, 96, .9)] + village() + [fence(16, 470, 5), well,
     papa(226, 576, 1.3, "sad", ((-60, -112), (58, -130))), feather(248, 296, 1.1),
     rabbi(470, 576, 1.32, "happy", ((-56, -198), (30, -106)), front=BOOK),
     stroke("M396 312 V290", "#F0C19C", 10)])

# 07 hens and goat
svg(7, "In comes the goat",
    "The same little room with three hens and now a goat too. The goat, beside Papa, has his sleeve in its mouth and Papa looks cross. Grandma covers her ears, Mama puts her hands to her face, the girl in red throws up her arms and the boy in yellow points at the goat.", WARM,
    with_goat())

# 08 the third visit: close up at the table
svg(8, "And your cow?",
    "Back in the book-lined study by candlelight, the rabbi, close up, smiles with one hand on his long white beard. Papa, with a white feather in his cap and a torn sleeve, holds his head in both hands.", WARM,
    study(window=False) + [rabbi(268, 700, 2.0, "happy", ((-44, -96), (8, -132)), over=ell(10, 54, 10, 9, "#F0C19C")), papa(612, 636, 1.6, "sad", EARS),
                           feather(634, 290, 1.3), stroke("M680 392 l-10 8 l9 6 l-11 9", "#6B4526", 4),
                           table(30, 512, 740), candle(78, 512, 1.5), open_book(440, 515, 1.2), tea(726, 512, 1.3)])

# 09 hens, goat and cow
svg(9, "In comes the cow",
    "The same little room, now crammed full. A big brown cow fills the right side with a brown hen on top of its head, a white hen sits on Papa's cap, a grey hen stands on the floor and the goat is squeezed in at the front. All six of the family are squashed in among them.", WARM,
    with_cow())

# 10 night: at the rabbi's door
door = ['<rect x="452" y="150" width="270" height="380" fill="#8D5C35"/>', stroke("M452 200 H722 M452 260 H722 M452 320 H722 M452 380 H722 M452 440 H722", "#6F4628", 4),
        path("M424 164 L587 56 L750 164Z", "#5A4A52", True), path("M424 164 L587 56 L750 164 L738 172 L587 74 L436 172Z", SNOW),
        f'<rect x="508" y="214" width="156" height="316" rx="6" fill="{WOOD_D}"/><rect x="520" y="226" width="132" height="304" fill="#FFD77A"/>']
svg(10, "Let them all out",
    "On a snowy night the rabbi stands in his lit doorway holding up a candle. Papa stands in the snow with his arms thrown up, his cap stuck with straw and a white feather.", NIGHT,
    [stars([(60, 60), (150, 120), (260, 50), (330, 150), (400, 70), (770, 40), (90, 210)]), village_house(110, 440, 1.0, "#6D6488", "#C9D3E8"),
     path("M0 420 Q240 396 460 426 Q640 446 800 420 V600 H0Z", SNOW, True)] + door +
    [rabbi(586, 530, 1.35, "happy", ((-58, -150), (30, -108))), candle(508, 327, 1.0),
     ell(250, 566, 110, 12, SNOW_D), papa(250, 568, 1.35, "oh", UP),
     feather(268, 292, 1.2), stroke("M214 268 l-30 -16 M222 262 l-14 -30 M214 276 l-34 4", "#E2B94F", 6),
     path("M0 560 Q300 590 800 548 V600 H0Z", SNOW), snowfall([(40, 300), (130, 380), (360, 240), (420, 340), (300, 90), (760, 280), (200, 30), (500, 30), (56, 520), (400, 470)])])

# 11 morning: everybody out
svg(11, "Out they go",
    "On a bright snowy morning the door of the little house stands open and Papa waves the animals on their way. Three hens hop off, the goat trots and the big brown cow walks to the right, while Mama smiles.", WINTER,
    [sun(92, 92, 34), cloud(560, 80, .9)] + village(snow=True) + [house(206, 462, 1.25, door_open=True, snow=True),
     mama(64, 566, .9, "happy"),
     papa(262, 540, 1.0, "happy", ((-46, -88), (64, -176))),
     cow(548, 548, .92, mouth=False), goat(396, 578, .78, mouth=False),
     nth_hen(0, 176, 596, .95, True), nth_hen(1, 620, 592, .95), nth_hen(2, 722, 598, .95),
     stroke("M498 588 h-26 M314 594 h-28", "#8E9DB8", 5), snowfall([(300, 50), (420, 150), (470, 250), (640, 190), (760, 60), (380, 320), (30, 300), (770, 300)])])

# 12 Ahhhh: the same room
svg(12, "Ahhhh",
    "The very same room, with the same stove, window and shelf, is calm, roomy and glowing. Papa, Mama and Grandma smile with their eyes closed, the girl in red and the boy in yellow watch a spinning top, and the small girl in green stands close to Grandma.", WARM,
    room(calm=True) + [grandma(250, 466, mood="happy", arms=((-18, -106), (18, -106))), mama(374, 470, mood="happy", arms=((-24, -112), (24, -112))), papa(512, 476, mood="happy", arms=((-56, -120), (56, -120))),
                       green_girl(214, 540), red_girl(494, 592), yellow_boy(662, 592),
                       group(578, 572, 1.0, path("M-22 -26 Q0 -38 22 -26 L0 8Z", "#3D74A8") + stroke("M0 -32 V-48", WOOD_D, 6) + stroke("M-34 2 q8 10 22 12 M34 2 q-8 10 -22 12", "#FFF6E2", 3)),
                       word(600, 86, "Ahhhh…", 58, "#8A5A1E")])

# 13 night: a little house, and everyone content
faces = (path("M28 -52 Q28 -72 46 -70 Q64 -72 64 -52Z", "#54433A") + path("M68 -52 Q68 -72 87 -70 Q106 -72 104 -52Z", "#2F7F86")
         + group(46, -82, .52, ell(0, 0, 32, 32, "#F0C19C") + path("M-33 -12 Q-34 -42 0 -42 Q34 -42 33 -12 Q0 -24 -33 -12Z", "#33303A") + path("M-24 14 Q-26 50 0 58 Q26 50 24 14 Q14 30 0 28 Q-14 30 -24 14Z", "#6B452C") + stroke("M-17 -1 q5 -6 10 0 M7 -1 q5 -6 10 0 M-6 20 q6 4 12 0", "#2B2320", 4), shadow=False)
         + group(86, -82, .52, ell(0, 0, 36, 38, "#B9473C") + ell(0, 4, 29, 30, "#F0C19C") + stroke("M-17 -1 q5 -6 10 0 M7 -1 q5 -6 10 0 M-9 14 q9 9 18 0", "#2B2320", 4), shadow=False))
shed = group(638, 500, 1.0, '<rect x="-140" y="-190" width="290" height="190" fill="#4E3626"/>' + path("M-164 -176 L4 -258 L174 -176Z", "#5A4A52") + path("M-164 -176 L4 -258 L174 -176 L160 -168 L4 -240 L-150 -168Z", SNOW)
             + stroke("M-140 -186 V0 M150 -186 V0", WOOD_D, 14))
svg(13, "A big, quiet house",
    "Under the stars the little house, with snow on its roof, glows, and Papa and Mama smile from the window. Next door the cow and the goat rest by a little shed with straw, and the three hens stand beside them in the snow.", NIGHT,
    [stars([(50, 70), (140, 40), (230, 130), (330, 60), (430, 110), (540, 50), (660, 120), (750, 60), (60, 190)]), ell(98, 96, 34, 34, "#FFF3C4"), ell(112, 86, 30, 30, "#27335F"),
     path("M0 430 Q240 408 460 436 Q640 450 800 424 V600 H0Z", SNOW, True), house(230, 500, 1.4, lit=True, inside=faces, snow=True), shed,
     ell(646, 500, 150, 18, "#D9B257"), cow(584, 500, .6, mouth=False), goat(676, 542, .6, mouth=False),
     nth_hen(0, 494, 556, .75, open_beak=False), nth_hen(1, 558, 568, .75, open_beak=False), nth_hen(2, 744, 558, .75, True, False),
     snowfall([(40, 300), (380, 210), (440, 340), (300, 30), (770, 200), (500, 190), (90, 560), (400, 560)])])
