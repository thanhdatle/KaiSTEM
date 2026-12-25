#!/usr/bin/env python3
"""Generates the 21 flip-book SVGs for "Thumbelina".

Usage: python3 thumbelina_gen.py <output-dir>

The cast is fixed: Thumbelina has chestnut hair, a two-leaf sprout on her head, a coral petal dress and a
green sash. Her mother wears blue. Mrs Toad has a yellow flower and her son does not. The field mouse has a
blue apron, Mr Mole a black velvet coat with a red bow tie, and the swallow is navy with a rust throat.
Everything is seen from flower height, so leaves, drops and snowflakes are huge.
"""
import sys
from functools import partial
from typing import NamedTuple

from paper import CHEEK, INK, LIP, cloud, craft, ell, group, hair_back, hair_front, human_face, path, rect, stroke, sun, torn, write_svg

craft()
svg = partial(write_svg, sys.argv[1], "thumbelina")
NAVY, NAVY_M, NAVY_L, RUST, CREAM = "#27386E", "#35509A", "#4A6BB8", "#C75B39", "#FBEFD9"
STEM, LEAF, LEAF_L, LEAF_D = "#5B9150", "#4C9A5C", "#74B768", "#2F7350"
EARTH, EARTH_D, ROOM = "#5A3B33", "#3C2729", "#E2A765"
STRAW, STRAW_D, SKIN = "#E5BE62", "#B5873A", "#F3C6A2"
CORAL = ("#C93F4C", "#E65E5A", "#F58A6C")
WHITE = ("#D9DDF0", "#EDEFFA", "#FFFFFF")
DAWN = [(0, "#F7B7A3"), (.6, "#FCE0B8"), (1, "#FFF3D6")]
NIGHT = [(0, "#17224F"), (1, "#4D5C9C")]
MIST = [(0, "#BFE3D8"), (1, "#F7F1CC")]
GOLD = [(0, "#FFD27A"), (1, "#FFF1C4")]
SNOW = [(0, "#5F74AE"), (1, "#C5D3EC")]
SUNSET = [(0, "#6F4C8C"), (.45, "#E8705F"), (1, "#FFC76B")]
SOUTH = [(0, "#4FC3DC"), (1, "#FFF0D0")]


class Look(NamedTuple):
    """One tiny person's colours. dress: dark, middle and light petals."""
    dress: tuple
    hair: str
    skin: str
    style: str = "long"
    sprout: bool = False


THUMB = Look(CORAL, "#7A3F2B", SKIN, sprout=True)
PRINCE = Look(("#D9B44A", "#F3D878", "#FFF3C2"), "#3A2A2A", "#C98F63", "short")
FOLK = [Look(("#7A4FA3", "#9A6CC4", "#BE95DD"), "#E0B04C", SKIN), Look(("#2C7FA8", "#4AA5CB", "#86CBE3"), "#2B2320", "#8A5A3C", "short"),
        Look(("#C7487F", "#E56E9F", "#F7A3C2"), "#2F2430", "#E3AE80"), Look(("#D98A1E", "#F2AE3A", "#FAD06E"), "#A4502C", SKIN, "short")]


# ---------------------------------------------------------------- tiny people
def tiny_head(who: Look, mood: str = "smile", gaze: tuple = (0, 0)) -> str:
    """A head centred on (0, 0), 70 wide. gaze slides the features, so the head seems to turn."""
    out = path("M-38 -6 Q-42 -42 0 -42 Q42 -42 38 -6 Q46 28 27 37 H-27 Q-46 28 -38 -6Z", who.hair) if who.style == "long" else ""
    out += ell(0, 0, 32, 31, who.skin) + f'<g transform="translate({gaze[0]:g} {gaze[1]:g})">{human_face(mood, who.hair)}</g>' + hair_front("short", who.hair)
    if who.sprout:
        out += stroke("M0 -36 V-50", STEM, 4) + path("M0 -48 Q-26 -50 -28 -70 Q-4 -70 0 -48Z", LEAF_L) + path("M0 -48 Q26 -46 32 -64 Q8 -70 0 -48Z", LEAF)
    return out


def fairy_wings() -> str:
    return "".join(f'<g transform="translate(0 -88) rotate({a})">' + path(f"M0 0 Q-28 -{ln * .7:g} 0 -{ln} Q28 -{ln * .7:g} 0 0Z", c) + stroke(f"M0 -8 V-{ln * .8:g}", "#C9D3EE", 2.4) + "</g>"
                   for a, ln, c in ((-116, 70, "#E9EEFC"), (116, 70, "#E9EEFC"), (-58, 104, "#FFFFFF"), (58, 104, "#FFFFFF")))


def tiny(x: float, y: float, s: float, who: Look = THUMB, mood: str = "smile", arms: tuple = ((-40, -62), (40, -62)), gaze: tuple = (0, 0), legs: str = "stand",
         front: str = "", wings: bool = False, cloak: bool = False, crown: bool = False, rot: float = 0, tilt: float = 0, shadow: bool = True) -> str:
    """A tiny person facing us, about 170 tall. legs: stand, fly or none. front: a thing held, under the hands."""
    out = fairy_wings() if wings else ""
    if legs == "stand":
        out += stroke("M-10 -42 V-8 M10 -42 V-8", who.skin, 9) + ell(-13, -4, 10, 5.5, who.dress[0]) + ell(13, -4, 10, 5.5, who.dress[0])
    elif legs == "fly":
        out += stroke("M-8 -42 Q-18 -22 -38 -14 M8 -42 Q4 -16 -12 2", who.skin, 9) + ell(-41, -12, 9, 6, who.dress[0]) + ell(-15, 5, 9, 6, who.dress[0])
    out += path("M-15 -100 Q-52 -60 -38 -30 Q-20 -24 -4 -40Z M15 -100 Q52 -60 38 -30 Q20 -24 4 -40Z", who.dress[0])
    out += path("M-17 -100 Q-34 -54 -14 -24 Q0 -30 4 -60Z M17 -100 Q34 -54 14 -24 Q0 -30 -4 -60Z", who.dress[1]) + path("M-17 -101 Q-20 -50 0 -26 Q20 -50 17 -101 Q0 -106 -17 -101Z", who.dress[2])
    if who.sprout:
        out += stroke("M-19 -72 Q0 -66 19 -72", LEAF_D, 7)
    for sgn, (hx, hy) in zip((-1, 1), arms):
        out += stroke(f"M{sgn * 16} -92 Q{(sgn * 16 + hx) / 2 + sgn * 8:g} {(-92 + hy) / 2 + 6:g} {hx} {hy}", who.skin, 9.5)
    if cloak:
        out += path("M-20 -104 Q-66 -58 -46 -18 Q-20 -6 0 -14 Q20 -6 46 -18 Q66 -58 20 -104 Q0 -94 -20 -104Z", "#A9672F") + path("M0 -98 Q30 -96 20 -104 Q66 -58 46 -18 Q20 -6 0 -14Z", "#C4833F") + stroke("M0 -96 V-18 M0 -74 l-26 14 M0 -50 l-30 14 M0 -74 l26 14 M0 -50 l30 14", "#7C4722", 2.6)
    out += front + "".join(ell(hx, hy, 6.8, 6.8, who.skin) for hx, hy in arms)
    head = tiny_head(who, mood, gaze)
    if crown:
        head += path("M-22 -30 L-26 -58 L-11 -44 L0 -64 L11 -44 L26 -58 L22 -30 Q0 -38 -22 -30Z", "#F6C338")
    return group(x, y, s, out + f'<g transform="translate(0 -130) rotate({tilt:g})">{head}</g>', rot=rot, shadow=shadow)


def bust(x: float, y: float, s: float, dress: str, dark: str, hair: str, style: str, mood: str, gaze: tuple, arms: tuple, skin: str = SKIN, extra: str = "") -> str:
    """A big person from the waist up. The origin is the base of the neck; gaze as in tiny_head."""
    out = f'<g transform="translate(0 -44)">{hair_back(style, hair)}</g>' + path("M-22 -8 Q-62 2 -68 54 L-78 240 H78 L68 54 Q62 2 22 -8Z", dress) + extra + rect(-10, -22, 20, 26, skin)
    for sgn, (hx, hy) in zip((-1, 1), arms):
        d = f"M{sgn * 52} 28 Q{(sgn * 52 + hx) / 2 + sgn * 14:g} {(28 + hy) / 2 + 26:g} {hx} {hy}"
        out += stroke(d, dark, 27) + stroke(d, dress, 22) + ell(hx, hy, 12, 12, skin)
    head = ell(-33, 2, 6, 8, skin) + ell(33, 2, 6, 8, skin) + ell(0, 0, 33, 33, skin) + f'<g transform="translate({gaze[0]} {gaze[1]})">{human_face(mood, hair)}</g>' + hair_front(style, hair)
    return group(x, y, s, out + f'<g transform="translate(0 -44)">{head}</g>')


def mother(x: float, y: float, s: float, mood: str, gaze: tuple, arms: tuple) -> str:
    return bust(x, y, s, "#3F6FA8", "#2C5282", "#B9763B", "bun", mood, gaze, arms, extra=path("M-34 40 H34 L44 240 H-44Z", "#FBF3E2") + stroke("M-34 40 L-24 -4 M34 40 L24 -4", "#FBF3E2", 9))


# ---------------------------------------------------------------- creatures
def swallow(x: float, y: float, s: float, wing: str = "glide", rot: float = 0, shut: bool = False, rider: str = "", flip: bool = False, sing: bool = False) -> str:
    """A swallow from the side, facing right, about 320 long. wing: glide, up or folded. rider sits behind the near wing."""
    out = path("M-74 0 Q-130 -14 -204 -36 Q-140 6 -84 16Z", NAVY_M) + path("M-80 4 Q-130 20 -192 48 Q-130 42 -70 24Z", NAVY)
    if wing != "folded":
        out += path("M56 -28 Q50 -120 -34 -204 Q-34 -110 -16 -28Z", NAVY_M) + stroke("M30 -44 Q22 -100 -16 -160 M8 -40 Q4 -80 -18 -124", NAVY, 3)
    out += rider if wing == "glide" else ""
    out += path("M-96 4 Q-50 -34 10 -38 Q60 -42 92 -30 Q104 -10 92 10 Q60 40 0 34 Q-50 28 -96 4Z", NAVY) + path("M-80 10 Q-20 12 40 6 Q70 4 94 -2 Q94 22 70 32 Q40 42 0 34 Q-46 28 -80 10Z", CREAM)
    out += path("M110 -24 L134 -26 L112 -14Z M110 -10 L130 2 L108 -2Z" if sing else "M110 -22 L134 -12 L110 -5Z", "#2A2630")
    out += ell(84, -17, 31, 28, NAVY) + path("M60 4 Q86 -10 113 -12 Q112 16 84 20 Q66 18 60 4Z", RUST)
    out += stroke("M88 -22 q7 6 14 0", "#fff", 3.4) if shut else ell(95, -22, 8, 8, "#fff") + ell(97, -22, 5, 5, INK) + ell(98.5, -24, 1.7, 1.7, "#fff")
    out += ell(80, -8, 6.5, 4.5, CHEEK, .6)
    if wing == "glide":
        out += path("M56 -14 Q22 66 -92 132 Q-66 48 -30 -12Z", NAVY_L) + stroke("M34 6 Q0 62 -56 98 M10 6 Q-10 44 -48 72", NAVY, 3)
    elif wing == "up":
        out += path("M42 -20 Q16 -112 -92 -172 Q-72 -80 -40 -10Z", NAVY_L) + stroke("M20 -34 Q-8 -92 -66 -138 M-4 -28 Q-22 -66 -58 -96", NAVY, 3)
    else:
        out += path("M56 -18 Q10 -34 -50 -12 Q-110 8 -156 34 Q-60 38 10 22 Q50 10 56 -18Z", NAVY_L) + stroke("M34 0 Q-30 4 -110 24 M20 14 Q-20 20 -70 26", NAVY, 3)
    return group(x, y, s, out, flip, rot=rot)


def toad(x: float, y: float, s: float, col: str, dark: str, gaze: float = 0, arms: tuple = ((-60, -40), (60, -40)), flower: bool = False, talk: bool = False, front: str = "", rot: float = 0, legs: str = "sit") -> str:
    """A wide friendly toad facing us, about 150 tall. legs: sit or leap."""
    if legs == "leap":
        out = stroke("M-54 -26 Q-110 -30 -120 26 M54 -26 Q110 -30 124 20", dark, 27) + stroke("M-120 26 l-26 14 M-120 26 l-4 26 M124 20 l26 12 M124 20 l6 26", dark, 10)
    else:
        out = ell(-72, -24, 34, 27, dark) + ell(72, -24, 34, 27, dark) + stroke("M-88 -4 h-22 M88 -4 h22", dark, 12)
    out += path("M-78 -12 Q-98 -92 -42 -114 Q0 -124 42 -114 Q98 -92 78 -12 Q0 14 -78 -12Z", col) + ell(0, -34, 50, 32, "#EBE3A4")
    out += "".join(ell(a, b, r, r * .8, dark, .6) for a, b, r in ((-70, -62, 7), (72, -66, 8), (-60, -44, 5), (62, -46, 5), (0, -110, 6)))
    for a in (-40, 40):
        out += ell(a, -118, 25, 24, col) + ell(a, -120, 16, 16, "#FFF6CF") + ell(a + gaze, -118, 9, 7, INK) + ell(a + gaze + 3, -121, 2.4, 2.4, "#fff")
    out += ell(-60, -84, 11, 7, CHEEK, .5) + ell(60, -84, 11, 7, CHEEK, .5)
    out += path("M-48 -86 Q0 -74 48 -86 Q34 -52 0 -52 Q-34 -52 -48 -86Z", "#7A2E3A") + ell(0, -60, 18, 7, "#E57F86") if talk else stroke("M-52 -86 Q0 -60 52 -86", INK, 4.5)
    for sgn, (hx, hy) in zip((-1, 1), arms):
        out += "" if front else stroke(f"M{sgn * 60} -62 Q{sgn * 84} -40 {hx} {hy}", dark, 17)
    out += front
    if front:
        out += "".join(stroke(f"M{sgn * 66} -62 Q{sgn * 92} -30 {hx} {hy}", dark, 17) for sgn, (hx, hy) in zip((-1, 1), arms))
    if flower:
        out += "".join(ell(62 + a, -142 + b, 9, 9, "#FFD23F") for a, b in ((0, -11), (11, -3), (7, 10), (-7, 10), (-11, -3))) + ell(62, -142, 7, 7, "#D9822B")
    return group(x, y, s, out, rot=rot)


MRS, SON = ("#8DA552", "#667F3A"), ("#A8B85A", "#7F9242")


def mouse(x: float, y: float, s: float, mood: str = "smile", gaze: float = 0, arms: tuple = ((-44, -66), (44, -66)), front: str = "") -> str:
    """The field mouse standing up, facing us, about 200 tall."""
    fur, dark = "#C39A74", "#97704F"
    out = stroke("M36 -18 Q92 -4 96 -50 Q98 -78 116 -74", "#E3A79A", 7) + ell(-20, -6, 20, 9, "#E3A79A") + ell(20, -6, 20, 9, "#E3A79A")
    out += path("M-28 -112 Q-62 -50 -50 -14 Q0 0 50 -14 Q62 -50 28 -112Z", fur) + path("M-24 -92 H24 L40 -18 Q0 -6 -40 -18Z", "#5C8FC0") + stroke("M-30 -92 H30", "#FBF3E2", 7) + "".join(ell(a, b, 3.4, 3.4, "#FBF3E2") for a, b in ((-16, -70), (12, -62), (-10, -40), (22, -34), (0, -24)))
    out += front
    for sgn, (hx, hy) in zip((-1, 1), arms):
        out += stroke(f"M{sgn * 28} -96 Q{(sgn * 28 + hx) / 2 + sgn * 10:g} {(-96 + hy) / 2 + 8:g} {hx} {hy}", dark, 14) + ell(hx, hy, 8, 8, "#E3A79A")
    out += "".join(ell(a, -176, 26, 26, fur) + ell(a, -175, 17, 17, "#EFB9AC") for a in (-36, 36)) + ell(0, -144, 44, 38, fur)
    face = ell(0, 14, 24, 17, CREAM) + ell(-28, 10, 8, 6, CHEEK, .5) + ell(28, 10, 8, 6, CHEEK, .5) + stroke("M-20 12 L-52 6 M-20 17 L-50 22 M20 12 L52 6 M20 17 L50 22", dark, 2)
    face += "".join(ell(a, -6, 6.4, 6.4, INK) + ell(a + 2, -8, 2.2, 2.2, "#fff") for a in (-17, 17)) + ell(0, 5, 8, 6, "#E07A82")
    face += path("M-9 17 Q0 20 9 17 Q6 28 0 28 Q-6 28 -9 17Z", LIP) if mood == "talk" else stroke("M-9 16 q4.500 6 9 0 q4.500 6 9 0", INK, 2.8)
    return group(x, y, s, out + f'<g transform="translate({gaze:g} -144)">{face}</g>')


def paw(x: float, y: float, rot: float) -> str:
    """One of Mr Mole's big digging hands."""
    return f'<g transform="translate({x} {y}) rotate({rot})">' + stroke("M-13 -6 L-19 -22 M-5 -10 L-7 -27 M5 -10 L7 -27 M13 -6 L19 -22", "#F0B7AE", 7) + ell(0, 0, 20, 17, "#E89C96") + "</g>"


def mole(x: float, y: float, s: float, gaze: float = 0, arms: tuple = ((-70, -60, 0), (70, -60, 0)), talk: bool = True) -> str:
    """Mr Mole, facing us, about 215 tall. arms: x, y and turn of each hand. His eyes are always shut."""
    coat, fold = "#2B2836", "#454053"
    out = ell(-26, -6, 28, 11, "#E89C96") + ell(26, -6, 28, 11, "#E89C96")
    out += path("M-40 -138 Q-90 -70 -74 -14 Q0 6 74 -14 Q90 -70 40 -138Z", coat) + path("M-22 -128 Q-34 -60 -16 -10 H16 Q34 -60 22 -128Z", "#8D2F45") + path("M-38 -136 L-6 -92 L-26 -84 L-52 -108Z M38 -136 L6 -92 L26 -84 L52 -108Z", fold)
    out += "".join(ell(0, b, 4, 4, "#F2C14A") for b in (-76, -56, -36))
    for sgn, (hx, hy, turn) in zip((-1, 1), arms):
        d = f"M{sgn * 46} -112 Q{(sgn * 46 + hx) / 2 + sgn * 16:g} {(-112 + hy) / 2 + 12:g} {hx} {hy}"
        out += stroke(d, fold, 29) + stroke(d, coat, 24) + paw(hx, hy, turn)
    out += path("M-46 -140 Q-58 -216 0 -218 Q58 -216 46 -140 Q0 -112 -46 -140Z", "#4B4656")
    out += path("M0 -122 L-28 -136 V-108Z M0 -122 L28 -136 V-108Z", "#D8433F") + ell(0, -122, 6, 7, "#A92D32")
    face = stroke("M-28 -8 q6 5 12 0 M16 -8 q6 5 12 0", "#F3E7E1", 3.4) + ell(0, 12, 27, 20, "#E89C96") + ell(0, 5, 13, 10, "#D4686F") + stroke("M-24 14 l-24 -4 M-23 20 l-22 8 M24 14 l24 -4 M23 20 l22 8", "#A79FB2", 2)
    face += ell(0, 24, 9, 6, "#7A2E3A") if talk else stroke("M-9 24 q9 5 18 0", "#7A2E3A", 3)
    return group(x, y, s, out + f'<g transform="translate({gaze:g} -174)">{face}</g>')


def beetle(x: float, y: float, s: float, gaze: float, mood: str = "oh") -> str:
    """A cockchafer standing on two of its six legs, facing us, about 175 tall."""
    out = stroke("M-26 -34 L-44 -4 h-12 M26 -34 L44 -4 h12 M-36 -62 L-64 -48 l-8 14 M36 -62 L64 -48 l8 14 M-32 -88 L-62 -98 l-6 -16 M32 -88 L62 -98 l6 -16", "#3E2620", 7)
    out += "".join(stroke(f"M{a * 12} -134 Q{a * 16} -156 {a * 26} -162 M{a * 26} -162 l{a * 2} -20 M{a * 26} -162 l{a * 12} -17 M{a * 26} -162 l{a * 19} -9", "#C9792F", 5) for a in (-1, 1))
    out += path("M0 -104 Q-48 -100 -44 -50 Q-38 -14 0 -8Z", "#9A4E28") + path("M0 -104 Q48 -100 44 -50 Q38 -14 0 -8Z", "#B8662F") + stroke("M-14 -92 Q-24 -56 -14 -24 M-28 -84 Q-36 -56 -26 -34 M14 -92 Q24 -56 14 -24 M28 -84 Q36 -56 26 -34", "#6E351F", 3)
    out += ell(0, -100, 30, 15, "#5B3022") + ell(0, -124, 31, 26, "#5B3022") + "".join(ell(a, -128, 11, 11, "#fff") + ell(a + gaze, -127, 5.5, 5.5, INK) for a in (-14, 14))
    return group(x, y, s, out + (ell(gaze * .6, -110, 5, 6, "#E9A07E") if mood == "oh" else stroke("M-10 -112 q10 9 20 0", "#E9A07E", 3.6)))


def fish(x: float, y: float, s: float, col: str, dark: str, flip: bool = False, rot: float = 0) -> str:
    """A little fish facing right; its mouth is 60 units ahead of the origin."""
    out = path("M-40 0 L-78 -28 Q-68 0 -78 28Z", dark) + path("M-10 -26 Q6 -52 28 -24Z", dark) + path("M-50 0 Q-10 -40 40 -20 Q58 -10 60 0 Q56 14 36 22 Q-10 38 -50 0Z", col)
    out += stroke("M-22 -10 q8 10 0 20 M-6 -14 q9 14 0 28 M12 -16 q9 16 0 32", dark, 3) + ell(38, -6, 8, 8, "#fff") + ell(41, -6, 4.4, 4.4, INK) + stroke("M58 2 q-8 6 -13 3", LIP, 3)
    return group(x, y, s, out, flip, rot=rot)


def butterfly(x: float, y: float, s: float, rot: float = 0) -> str:
    out = path("M-4 0 Q-20 -84 40 -92 Q62 -60 6 0Z", "#E3E6F6") + path("M0 2 Q-70 -92 -92 -56 Q-104 -18 0 4Z", "#fff") + path("M0 4 Q-72 -2 -58 36 Q-34 50 2 6Z", "#F1F2FC")
    out += ell(-62, -48, 9, 9, "#F3B0A0") + ell(-40, 22, 7, 7, "#F3B0A0") + stroke("M-26 12 L24 -4", "#6B5A6E", 10) + ell(30, -7, 9.5, 9.5, "#6B5A6E") + stroke("M34 -14 q8 -18 20 -18 M30 -15 q0 -18 9 -24", "#6B5A6E", 2.6) + ell(33, -9, 2, 2, "#fff")
    return group(x, y, s, out, rot=rot)


# ---------------------------------------------------------------- plants and props
def leaf(x: float, y: float, ln: float, wd: float, rot: float, a: str = LEAF, b: str = LEAF_L) -> str:
    """A big folded leaf growing up from (x, y); rot leans it. Two tones, one for each side of the fold."""
    return group(x, y, 1, path(f"M0 0 Q{-wd:g} {-ln * .45:g} 0 {-ln:g}Z", a) + path(f"M0 0 Q{wd:g} {-ln * .45:g} 0 {-ln:g}Z", b) + stroke(f"M0 0 V{-ln * .92:g}", LEAF_D, 3), rot=rot)


def blades(pts: list, col: str) -> str:
    """Giant grass; each blade is (x, height, lean) and grows from below the page."""
    return "".join(path(f"M{x - 17} 620 Q{x - 8 + k * .3:g} {600 - h * .6:g} {x + k} {600 - h} Q{x + 16 + k * .4:g} {600 - h * .5:g} {x + 19} 620Z", col) for x, h, k in pts)


def dew(x: float, y: float, r: float) -> str:
    return ell(x, y, r, r, "#CFEFF6", .85) + ell(x + r * .15, y + r * .25, r * .7, r * .62, "#8FD0E4", .5) + ell(x - r * .35, y - r * .4, r * .26, r * .2, "#fff")


def flower(x: float, y: float, s: float, cols: tuple = CORAL, inside: str = "", rot: float = 0) -> str:
    """An open tulip-shaped flower, 170 wide and 150 tall, on its base; inside goes between the petals."""
    out = path("M-20 -6 Q-104 -70 -84 -150 Q-40 -130 -16 -70Z M20 -6 Q104 -70 84 -150 Q40 -130 16 -70Z", cols[0]) + path("M-34 -20 Q-62 -110 -28 -164 Q4 -130 6 -40Z M34 -20 Q62 -110 28 -164 Q-4 -130 -6 -40Z", cols[1])
    out += inside + path("M0 0 Q-84 -8 -82 -92 Q-44 -92 -6 -44Z", cols[1]) + path("M0 0 Q84 -8 82 -92 Q44 -92 6 -44Z", cols[1]) + path("M0 2 Q-46 -14 -44 -62 Q-20 -78 0 -88 Q20 -78 44 -62 Q46 -14 0 2Z", cols[2])
    return group(x, y, s, out, rot=rot)


def bud(x: float, y: float, s: float, cols: tuple = CORAL) -> str:
    return group(x, y, s, path("M0 0 Q-56 -20 -36 -100 Q-10 -80 0 -30Z M0 0 Q56 -20 36 -100 Q10 -80 0 -30Z", cols[0]) + path("M0 0 Q-40 -50 0 -116 Q40 -50 0 0Z", cols[2]))


def pot(x: float, y: float, s: float) -> str:
    return group(x, y, s, path("M-50 -84 H50 L38 0 H-38Z", "#C8683F") + rect(-60, -106, 120, 28, "#DE8152", 6) + ell(0, -106, 50, 6, "#4A2F2A"))


def walnut(x: float, y: float, s: float, rot: float = 0, shadow: bool = True) -> str:
    """Half a walnut shell with Thumbelina asleep under a rose petal, about 150 wide."""
    out = ell(0, -52, 74, 15, "#5E3A25") + ell(-40, -62, 28, 14, "#8C7BD0") + f'<g transform="translate(-34 -74) rotate(-16) scale(.8)">{tiny_head(THUMB, "asleep")}</g>'
    out += path("M-14 -50 Q-8 -88 34 -84 Q72 -78 72 -50 Q30 -38 -14 -50Z", "#F4A6B8") + stroke("M4 -56 Q26 -74 58 -64", "#D97F98", 3)
    out += path("M-76 -54 Q0 -30 76 -54 Q74 0 0 2 Q-74 0 -76 -54Z", "#B47A48") + stroke("M-60 -36 Q-40 -12 -14 -8 M-30 -36 Q-20 -20 -4 -14 M8 -34 Q12 -20 30 -14 M40 -38 Q42 -22 52 -20", "#855330", 4)
    return group(x, y, s, out, rot=rot, shadow=shadow)


def pad(x: float, y: float, rx: float, ry: float) -> str:
    return ell(x, y + ry * .16, rx, ry, LEAF_D) + ell(x, y, rx * .98, ry * .93, "#66AE62") + stroke(" ".join(f"M{x} {y} L{x + rx * a:g} {y + ry * b:g}" for a, b in ((-.85, -.2), (.85, -.2), (-.6, .6), (.6, .6), (0, .8), (-.4, -.75), (.4, -.75))), "#8FCB7C", 3)


def flake(x: float, y: float, r: float) -> str:
    arms = " ".join(f"M{x - r * a:.1f} {y - r * b:.1f} L{x + r * a:.1f} {y + r * b:.1f}" for a, b in ((1, 0), (.5, .87), (.5, -.87)))
    tips = " ".join(f"M{x + r * a * .6:.1f} {y + r * b * .6:.1f} l{r * c:.1f} {r * d:.1f}" for a, b, c, d in ((1, 0, .3, .28), (1, 0, .3, -.28), (-1, 0, -.3, .28), (-1, 0, -.3, -.28), (.5, .87, .38, .12), (-.5, -.87, -.38, -.12), (.5, -.87, .38, -.12), (-.5, .87, -.38, .12)))
    return stroke(arms, "#fff", r * .2) + stroke(tips, "#fff", r * .15)


def stubble(pts: list, a: str = STRAW, b: str = STRAW_D) -> str:
    """Cut corn stalks as thick as trees: (x, y of the foot, height, width)."""
    return "".join(path(f"M{x} {y} L{x + 4} {y - h} L{x + w} {y - h - w * .5:g} L{x + w + 3} {y}Z", a) + path(f"M{x + w * .62:g} {y} L{x + w * .62:g} {y - h - w * .3:g} L{x + w} {y - h - w * .5:g} L{x + w + 3} {y}Z", b, flat=True) + stroke(f"M{x + 2} {y - h * .5:g} h{w}", b, 5) for x, y, h, w in pts)


def poppy(x: float, y: float, s: float) -> str:
    out = stroke("M0 0 Q-10 -90 0 -196", STEM, 11) + path("M-6 -40 Q-60 -50 -74 -92 Q-20 -90 -6 -40Z", LEAF)
    return group(x, y, s, out + path("M0 -190 Q-84 -190 -72 -254 Q-30 -286 0 -236Z M0 -190 Q84 -190 72 -254 Q30 -286 0 -236Z", "#C22F2F") + path("M0 -186 Q-60 -200 -40 -256 Q0 -272 40 -256 Q60 -200 0 -186Z", "#E5473C") + ell(0, -206, 15, 11, "#3A2430"))


def stars(pts: list) -> str:
    return "".join(ell(a, b, 3, 3, "#FFF7D6") for a, b in pts)


def spider(x: float, y: float) -> str:
    return stroke(f"M{x} 0 V{y - 14}", "#F2E8DA", 2.4) + stroke(f"M{x} {y} m-10 -4 q-14 -14 -20 2 M{x} {y} m-10 2 q-16 -2 -18 14 M{x} {y} m10 -4 q14 -14 20 2 M{x} {y} m10 2 q16 -2 18 14", "#2A2230", 3.4) + ell(x, y, 16, 15, "#6D5A86") + ell(x - 5, y, 4, 4, "#fff") + ell(x + 6, y, 4, 4, "#fff") + ell(x - 5, y + 1, 2, 2, INK) + ell(x + 6, y + 1, 2, 2, INK)


def word(x: float, y: float, text: str, size: int = 44, col: str = "#A5313B", rot: float = 0) -> str:
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" text-anchor="middle" font-family="Georgia, serif" font-weight="bold" '
            f'font-size="{size}" fill="{col}" stroke="#FFF6E2" stroke-width="7" paint-order="stroke">{text}</text>')


def soil(col: str = EARTH, dark: str = EARTH_D) -> list:
    """Solid earth, with pebbles, for the underground pages."""
    return [f'<rect width="800" height="600" fill="{col}"/>'] + [ell(a, b, r, r * .7, dark) for a, b, r in ((40, 300, 18), (766, 250, 22), (26, 520, 24), (772, 480, 16), (740, 80, 15), (60, 90, 17))]


def barley(x: float, y: float, s: float, rot: float = 0) -> str:
    return group(x, y, s, path("M0 -24 Q17 0 0 24 Q-17 0 0 -24Z", "#F2BE45") + stroke("M0 -15 V15", STRAW_D, 3), rot=rot, shadow=False)


def orange_tree(x: float, y: float, s: float) -> str:
    out = stroke("M0 0 V-120", "#8A5A3C", 22) + ell(-46, -150, 58, 50, "#2F8A5B") + ell(46, -152, 58, 52, "#3C9C66") + ell(0, -196, 62, 54, "#49AC70")
    return group(x, y, s, out + "".join(ell(a, b, 14, 14, "#F6932E") for a, b in ((-60, -150), (-18, -180), (24, -210), (58, -160), (6, -140))))


# ---------------------------------------------------------------- pages
svg(1, "Thumbelina",
    "At sunrise, a tiny girl in a coral petal dress, with a two-leaf sprout in her hair, stands inside an enormous red tulip and lifts her arms to a navy blue swallow flying above her. Giant leaves and round drops of dew are all around.", DAWN,
    [sun(140, 130, 62), torn("M-20 400 Q180 330 400 380 Q620 420 820 350 V640 H-20Z", "#A9CF8C"), torn("M-20 490 Q240 440 460 480 Q640 500 820 450 V640 H-20Z", "#74B07A"),
     stroke("M380 620 Q386 540 380 470", STEM, 26), leaf(370, 620, 330, 110, -46), leaf(392, 620, 330, 110, 48, LEAF_L, LEAF),
     flower(380, 490, 1.9, inside=tiny(0, -26, .98, mood="happy", arms=((-46, -146), (52, -150)), gaze=(6, -5), legs="none", shadow=False)),
     swallow(610, 170, 1.0, "up", rot=8, flip=True), blades([(30, 260, 30), (90, 190, -20), (730, 230, -36), (786, 300, -20)], LEAF_D), dew(176, 452, 26), dew(606, 470, 30), dew(560, 530, 18), dew(66, 400, 17), dew(744, 430, 20)])

svg(2, "One golden seed",
    "Over a garden wall, an old fairy with grey hair, wings and a plum shawl holds out one golden seed. A woman in a blue dress reaches out her hand for it. An empty flowerpot stands on the wall.", [(0, "#B9A3D6"), (1, "#FBD9BE")],
    [ell(660, 110, 44, 44, "#FFF3C4"), torn("M-20 330 Q200 250 430 310 Q620 340 820 270 V640 H-20Z", "#8E9BC0"), torn("M-20 410 Q240 370 460 400 Q660 420 820 380 V640 H-20Z", "#7FA98A"),
     group(110, 400, .8, rect(-80, -110, 160, 110, "#F6E3C0") + path("M-110 -100 L0 -200 L110 -100Z", "#B5603F") + rect(-20, -66, 40, 66, "#7A4B34") + rect(34, -84, 32, 30, "#FFD970")),
     mother(230, 300, 1.35, "talk", (8, 2), ((-60, 130), (124, 46))),
     group(576, 290, 1.35, path("M-40 40 Q-130 -60 -104 -120 Q-40 -100 -20 20Z M40 40 Q130 -60 104 -120 Q40 -100 20 20Z", "#E8E4FA")),
     bust(576, 300, 1.35, "#7C4F8C", "#5C376C", "#C9C5D2", "bun", "smile", (-8, 2), ((-104, 24), (60, 130)), extra=path("M-60 6 Q0 60 60 6 L70 76 Q0 130 -70 76Z", "#C78FB6")),
     ell(424, 300, 40, 40, "#FFE9A8", .55), barley(426, 306, 1.15, 14),
     torn("M-20 500 H820 V640 H-20Z", "#B9877B"), stroke("M-10 548 H810 M90 510 V546 M250 510 V546 M410 510 V546 M570 510 V546 M730 510 V546 M170 550 V600 M330 550 V600 M490 550 V600 M650 550 V600", "#8F5F5B", 4), pot(404, 512, .95)])

svg(3, "Pop! goes the tulip",
    "On a sunny window sill, a red tulip in a clay pot has opened. A tiny girl stands inside it with her arms out, and the woman in the blue dress leans close and smiles at her.", GOLD,
    [f'<rect width="800" height="600" fill="#F2C9A0"/>', rect(300, -20, 440, 470, "#9FD8E8"), sun(660, 80, 40), torn("M300 380 Q420 330 540 370 Q640 390 740 350 V452 H300Z", "#9CC97E"), stroke("M300 -20 V446 H740 V-20 M300 170 H740", "#FFF6E4", 20),
     rect(-20, 470, 840, 150, "#B9784C"), stroke("M0 520 H800 M0 566 H800", "#935A38", 4),
     mother(196, 330, 2.5, "happy", (9, 3), ((-66, 100), (66, 84))),
     stroke("M560 460 Q568 400 560 340", STEM, 15), leaf(558, 452, 160, 54, -42), leaf(564, 452, 150, 54, 46, LEAF_L, LEAF), pot(560, 566, 1.2),
     flower(560, 366, 1.12, inside=tiny(0, -30, .84, mood="happy", arms=((-54, -104), (54, -104)), gaze=(-8, 2), legs="none", shadow=False)), dew(662, 358, 12)])

svg(4, "A sea in a dinner plate",
    "On a table, Thumbelina rows a red petal boat across a dinner plate full of water with two thin white oars. Flowers lie round the rim. A teacup and a silver spoon beside the plate are far bigger than she is.", GOLD,
    [f'<rect width="800" height="600" fill="#F7DDA6"/>', torn("M-20 210 H820 V640 H-20Z", "#7FA6A0"), path("M430 210 L800 210 L800 470 L620 600 L250 600Z", "#A9C6B0", flat=True), stroke("M0 330 H800 M0 460 H800", "#6A918D", 4),
     group(140, 268, 1.35, stroke("M56 -96 q56 -4 44 40 q-14 30 -52 26", "#F6EFE4", 14) + path("M-74 -120 H74 Q72 -10 34 0 H-34 Q-72 -10 -74 -120Z", "#F6EFE4") + ell(0, -120, 74, 15, "#DCCFC0") + ell(0, -118, 62, 10, "#9C5A34") + "".join(ell(a, -56, 11, 11, "#D7576A") + ell(a, -56, 4, 4, "#FFD96B") for a in (-40, 0, 40))),
     ell(420, 440, 350, 134, "#FFFFFF"), ell(420, 436, 296, 104, "#5FB6CF"), ell(420, 446, 260, 82, "#7CCADC"), stroke("M210 470 q24 -10 48 0 t48 0 M540 490 q24 -10 48 0 t48 0 M250 400 q20 -8 40 0 M600 410 q20 -8 40 0", "#E8F8FA", 5),
     *[ell(x + a, y + b, 11, 11, c) for x, y, c in ((112, 470, "#F2A0B8"), (178, 530, "#FFD25E"), (300, 562, "#B79BE0"), (556, 558, "#F2A0B8"), (672, 522, "#FFD25E"), (734, 452, "#B79BE0")) for a, b in ((-11, 0), (11, 0), (0, -11), (0, 11))],
     *[ell(x, y, 7, 7, "#FFF6E2") for x, y in ((112, 470), (178, 530), (300, 562), (556, 558), (672, 522), (734, 452))],
     tiny(424, 494, 1.35, mood="happy", arms=((-46, -58), (46, -58)), legs="none"), stroke("M362 416 L270 480 M486 416 L580 480", "#FFFDF4", 7),
     group(424, 480, 1.35, path("M-104 -44 Q-40 -12 40 -18 Q84 -24 112 -52 Q96 24 0 26 Q-84 24 -104 -44Z", CORAL[1]) + stroke("M-78 -20 Q0 14 84 -24", CORAL[0], 4)),
     group(640, 250, 1, stroke("M-40 -10 L110 -60", "#C9CED8", 12) + ell(-66, 0, 42, 20, "#DDE1E8") + ell(-66, -2, 30, 12, "#B9C0CC"))])

svg(5, "Plop! Plop! Plop!",
    "By the light of a big full moon, a green toad with a yellow flower leaps across the garden. In her arms is half a walnut shell, with Thumbelina fast asleep in it. Behind her is a house with a broken window pane.", NIGHT,
    [stars([(420, 60), (500, 150), (300, 40), (760, 60), (740, 330), (370, 220), (30, 40)]), ell(590, 190, 146, 146, "#FFF0B8", .35), ell(590, 190, 118, 118, "#FFF3C4"),
     torn("M-20 420 Q200 360 420 400 Q640 430 820 380 V640 H-20Z", "#33507A"), rect(-20, 70, 250, 470, "#6D6494"), rect(50, 150, 130, 150, "#22305F"), path("M124 160 L168 160 L170 214 L150 200 L140 222 L128 196Z", "#0F1838", flat=True), stroke("M50 150 H180 V300 H50Z M115 150 V300 M50 225 H180", "#CFC6E2", 9), rect(34, 300, 164, 18, "#CFC6E2"),
     stroke("M176 330 Q240 200 330 270", "#DDE6FF", 5, .6), torn("M-20 520 Q220 480 440 516 Q640 540 820 500 V640 H-20Z", "#25446A"),
     toad(500, 400, 1.6, *MRS, arms=((-66, -14), (66, -14)), flower=True, front=walnut(0, 8, .84, shadow=False), rot=-7, legs="leap"),
     blades([(40, 130, 20), (110, 90, -14), (260, 110, 20), (690, 150, -20), (760, 210, -30)], "#17324F")])

svg(6, "No, thank you!",
    "On a misty morning, Thumbelina stands on a round lily pad with one hand held up flat, looking at two toads in the water: a big one with a yellow flower, talking, and a smaller one.", MIST,
    [torn("M-20 220 Q180 150 400 200 Q620 240 820 170 V640 H-20Z", "#A6CDB4"), torn("M-20 290 H820 V640 H-20Z", "#6DB3A9"), *[stroke(f"M{x} 300 Q{x + k} 200 {x + k} {y}", "#4E8C63", 9) + stroke(f"M{x + k} {y + 6} v-44", "#7C4E33", 17) for x, y, k in ((40, 130, -8), (92, 90, 10), (750, 110, 8))],
     stroke("M430 350 q30 -10 60 0 t60 0 M60 400 q30 -10 60 0 M600 330 q24 -8 48 0", "#D9F0E4", 5), pad(690, 356, 80, 22), group(690, 356, .5, flower(0, 0, 1, ("#E58DAE", "#F2AFC6", "#FBD6E0")), shadow=False),
     toad(584, 540, 1.18, *MRS, gaze=-6, flower=True, talk=True), toad(736, 548, .7, *SON, gaze=-6),
     torn("M-20 540 Q200 500 420 520 Q640 536 820 512 V640 H-20Z", "#5AA39D"), stroke("M450 556 q30 -10 60 0 t60 0 t60 0 M660 580 q24 -8 48 0 t48 0", "#CDEBE0", 5),
     pad(230, 500, 206, 66), tiny(230, 508, 1.75, mood="grump", arms=((-34, -66), (60, -116)), gaze=(9, 0))])

svg(7, "Five little fish",
    "A view above and below the water. Thumbelina stands on the lily pad and looks down. Under it, five little fish, orange, yellow, pink, blue and purple, nibble at the long green stalk.", MIST,
    [torn("M-20 150 Q200 110 420 140 Q640 160 820 120 V300 H-20Z", "#9CCBA6"), torn("M-20 218 H820 V640 H-20Z", "#2F93A5"), torn("M-20 340 Q200 320 420 344 Q640 360 820 330 V640 H-20Z", "#23798F"), torn("M-20 548 Q240 510 460 540 Q660 560 820 520 V640 H-20Z", "#1B5570"),
     path("M250 226 L550 226 L700 600 L60 600Z", "#BFF0E6", flat=True).replace("/>", ' opacity=".13"/>'),
     *[stroke(f"M{x} 610 Q{x - 30} 540 {x} 490 T{x + 6} {y}", c, 15) for x, y, c in ((60, 380, "#3FA07A"), (110, 440, "#2E8468"), (716, 400, "#3FA07A"), (766, 350, "#2E8468"))],
     stroke("M400 226 Q386 330 402 400 Q412 500 396 620", "#7DBB5C", 20), tiny(400, 216, 1.0, mood="oh", arms=((-46, -58), (46, -58)), gaze=(0, 9)), pad(400, 218, 190, 25),
     fish(312, 330, 1.25, "#F2853B", "#C95B22", rot=8), fish(300, 432, 1.35, "#F4C63D", "#D0952A", rot=-6), fish(492, 368, 1.35, "#F08CA8", "#CE5F81", True, rot=-6), fish(492, 474, 1.2, "#8FB6F0", "#5D85CC", True, rot=8), fish(330, 528, 1.0, "#A98BD8", "#7E5FB4", rot=-10),
     *[ell(a, b, r, r, "#DDF6F6", .6) for a, b, r in ((220, 300, 7), (206, 276, 5), (590, 310, 8), (604, 284, 5), (640, 440, 7), (160, 480, 6))]])

svg(8, "Whoosh, down the river",
    "In golden sunshine, Thumbelina rides the lily pad down a river with her arms in the air. A green ribbon runs from the leaf to a big white butterfly that pulls her along, past a little town on the bank.", GOLD,
    [sun(120, 110, 54), cloud(330, 80, .8), torn("M-20 300 Q160 220 380 260 Q600 290 820 220 V640 H-20Z", "#A8C56B"),
     *[group(x, y, .5, rect(-50, -80, 100, 80, w) + path("M-64 -74 L0 -140 L64 -74Z", r) + rect(-12, -44, 24, 44, "#7A4B34")) for x, y, w, r in ((30, 312, "#F6E3C0", "#C4583C"), (90, 300, "#E8C6A8", "#8C4B5A"), (640, 296, "#F6E3C0", "#C4583C"), (744, 280, "#E8C6A8", "#8C4B5A"))],
     group(152, 296, .5, rect(-24, -130, 48, 130, "#E8D3B8") + path("M-34 -124 L0 -210 L34 -124Z", "#5E7D94")),
     torn("M-20 370 Q200 330 430 350 Q640 366 820 310 V640 H-20Z", "#4FA9B8"), torn("M-20 470 Q220 430 460 460 Q640 476 820 420 V640 H-20Z", "#3C93AA"),
     stroke("M40 420 h110 M90 446 h70 M30 520 h120 M600 520 h120 M520 560 h150 M640 400 h90", "#FFE9A8", 6), group(310, 500, 1, pad(0, 0, 176, 44), rot=-7),
     stroke("M470 476 Q550 400 592 252", LEAF_D, 7), tiny(300, 506, 1.6, mood="happy", arms=((-62, -138), (62, -138)), gaze=(9, -3), rot=-8), butterfly(620, 230, 1.45, -14),
     stroke("M140 520 Q170 560 240 560 M120 490 q-20 10 -50 6", "#fff", 7), blades([(740, 130, -20), (790, 200, -30)], LEAF_D)])

svg(9, "Only two legs?",
    "High in a tree, among big leaves, Thumbelina points down at her two legs and smiles. Three brown beetles with feelers like fans stand on the branch and stare at her.", [(0, "#CFE9A8"), (1, "#F3F2C6")],
    [ell(620, 100, 170, 130, "#9CCB76", .6), ell(160, 160, 190, 150, "#B2D987", .7), leaf(60, 140, 260, 100, 160), leaf(740, 110, 260, 110, -150, LEAF_L, LEAF), leaf(400, -30, 190, 90, 190), leaf(560, -40, 170, 80, 168, LEAF_L, LEAF),
     torn("M-20 480 Q200 440 420 470 Q640 490 820 440 V530 Q600 570 400 546 Q180 520 -20 570Z", "#8B5A3F"), stroke("M40 520 q120 -26 240 -8 M420 512 q140 20 300 -12", "#6B4030", 6),
     tiny(170, 484, 1.75, mood="smile", arms=((-40, -30), (40, -30)), gaze=(9, 0)), beetle(410, 494, 1.25, -5), beetle(560, 500, 1.45, -5, "smile"), beetle(712, 484, 1.2, -5),
     leaf(320, 600, 170, 80, -76), leaf(560, 610, 190, 90, 78, LEAF_L, LEAF), word(560, 226, "Bzzz?", 46, "#7A3A20", -4)])

svg(10, "Dew for breakfast",
    "Thumbelina sits in a hammock of woven grass under a giant clover leaf and holds a round drop of dew in both hands. Above her a swallow sings on a twig. More dewdrops shine on the grass.", [(0, "#A9DCC6"), (1, "#FFF6CF")],
    [ell(660, 330, 120, 120, "#FFF7D0", .7), torn("M-20 440 Q220 390 460 430 Q640 450 820 400 V640 H-20Z", "#8CC57F"),
     stroke("M100 620 Q130 420 150 220", STEM, 20), stroke("M560 620 Q540 460 520 330", STEM, 20), group(160, 210, 1, "".join(f'<g transform="rotate({a})">' + path("M0 10 Q-120 -30 -78 -120 Q-40 -160 0 -120 Q40 -160 78 -120 Q120 -30 0 10Z", c) + path("M-52 -76 Q0 -116 52 -76 Q0 -92 -52 -76Z", "#C9E8B0", flat=True) + "</g>" for a, c in ((-84, LEAF), (84, LEAF), (0, LEAF_L)))),
     leaf(520, 340, 130, 60, 30), stroke("M800 60 Q700 110 590 128", "#7A5140", 14), swallow(650, 86, .72, "folded", rot=-24, flip=True, sing=True), stroke("M640 104 v18 M656 102 v16", "#7A5140", 5),
     tiny(330, 506, 1.45, mood="happy", arms=((-23, -78), (23, -78)), gaze=(4, -5), legs="none", front=dew(0, -80, 25)),
     path("M128 400 Q330 550 532 392 Q500 590 330 592 Q170 590 128 400Z", "#B7C65A"), stroke("M150 440 Q330 580 514 434 M176 490 Q330 602 486 488 M200 470 l20 70 M250 502 l14 76 M310 516 l4 74 M370 516 l-6 74 M430 498 l-20 74 M476 466 l-26 72", "#8C9E3C", 5),
     blades([(30, 220, 20), (640, 170, 20), (700, 260, -20), (770, 200, -26)], LEAF_D), dew(690, 356, 22), dew(748, 420, 16), dew(56, 398, 18), dew(646, 442, 14)])

svg(11, "Snowflakes like pillows",
    "Snowflakes as big as Thumbelina's head fall among cut corn stalks as tall as trees. She walks through the snow with a dry brown leaf wrapped round her, towards a small round door that glows at the foot of a mound.", SNOW,
    [stubble([(20, 420, 270, 34), (150, 400, 330, 30), (300, 390, 260, 28), (440, 396, 350, 32), (590, 380, 240, 28)], "#A79FA6", "#7F7C93"), torn("M-20 400 Q220 350 440 390 Q640 410 820 360 V640 H-20Z", "#DCE6F6"),
     path("M470 548 Q500 340 660 330 Q790 330 830 440 V560Z", "#C2D0EA"), path("M486 470 Q540 326 664 318 Q790 320 830 420 Q740 372 660 384 Q560 392 486 470Z", "#FFFFFF"), ell(650, 480, 76, 76, "#FFD97A", .5), ell(650, 486, 58, 62, "#8A5636"), stroke("M650 426 V546 M622 436 V536 M678 436 V536", "#6A3F28", 4), ell(650, 462, 19, 19, "#FFE28A"), ell(684, 494, 5, 5, "#F2C14A"),
     torn("M-20 520 Q220 490 440 530 Q640 556 820 530 V640 H-20Z", "#F6F9FF"), stubble([(-14, 590, 420, 58), (372, 600, 150, 40)]),
     tiny(230, 566, 1.12, mood="sad", arms=((-10, -88), (10, -88)), gaze=(8, 0), cloak=True, rot=4), *[ell(a, b, 9, 5, "#C7D5EE") for a, b in ((184, 574), (156, 562), (128, 574), (100, 562))],
     *[flake(a, b, r) for a, b, r in ((110, 90, 34), (250, 180, 28), (352, 70, 30), (400, 260, 24), (540, 130, 36), (700, 90, 30), (720, 240, 26), (300, 330, 22), (90, 300, 26), (590, 270, 22), (430, 470, 20))]])

svg(12, "The field mouse's house",
    "A cutaway view under a snowy field. In a warm round room, a field mouse in a blue spotted apron gives Thumbelina a big golden grain of barley. Next to it is a store room piled with grain.", SNOW,
    [stubble([(60, 90, 70, 18), (190, 90, 84, 18), (420, 90, 66, 18), (560, 90, 80, 18), (700, 90, 70, 18)]), torn("M-20 100 Q220 74 440 98 Q640 110 820 84 V640 H-20Z", EARTH, "#FFFFFF"),
     *[ell(a, b, r, r * .7, EARTH_D) for a, b, r in ((30, 180, 16), (300, 150, 15), (770, 190, 18), (780, 560, 20), (270, 580, 16))], stroke("M120 110 q-14 30 4 60 M480 110 q20 26 6 54 M650 104 q-10 30 10 50", "#8C6650", 6),
     path("M240 520 V400 Q266 380 292 400 V540Z", "#A9703F", flat=True), path("M40 520 Q10 280 140 264 Q262 270 250 520Z", "#A9703F", True), path("M280 560 Q250 210 520 190 Q790 210 764 560Z", ROOM, True), path("M286 548 H760 Q764 556 764 566 H280Z", "#B77B45"), 
     *[barley(a, b, 1.3, r) for a, b, r in ((70, 494, 60), (112, 498, 80), (156, 494, 100), (200, 498, 70), (90, 460, 40), (134, 462, 110), (178, 460, 60), (112, 426, 80), (156, 426, 20), (134, 392, 50))],
     stroke("M500 192 V262", "#7A4B34", 4), ell(500, 290, 44, 44, "#FFF0B0", .5), path("M478 306 Q500 240 522 306Z", "#FFD25E"),
     mouse(620, 556, 1.35, "talk", -8, ((-86, -88), (44, -60))), tiny(400, 558, 1.3, mood="happy", arms=((-34, -60), (62, -86)), gaze=(8, -4)), barley(492, 440, 1.6, 20)])

svg(13, "Mr Mole comes to tea",
    "In the mouse's room, Mr Mole, in a black velvet coat and a red bow tie, waves a big pink paw as he talks, with his eyes shut. Thumbelina looks up at him from beside a table with a teapot. The field mouse stands listening on the other side.", GOLD,
    [f'<rect width="800" height="600" fill="{EARTH}"/>', torn("M-20 60 Q200 -10 420 24 Q640 -10 820 50 V640 H-20Z", "#D08F58", "#F5D6A6"), stroke("M60 0 q30 60 0 110 M720 0 q-20 70 14 120 M400 0 q10 40 -8 70", "#8C6650", 9),
     ell(640, 150, 90, 90, "#FFE9A8", .4), path("M612 176 Q640 84 668 176Z", "#FFD25E"), stroke("M640 0 V104", "#7A4B34", 4), torn("M-20 490 H820 V640 H-20Z", "#A2643E"),
     mole(212, 570, 2.05, 8, ((-66, -58, -20), (84, -142, 24))), mouse(690, 546, 1.35, "smile", -9),
     rect(492, 420, 150, 18, "#8A5636"), stroke("M516 438 V570 M618 438 V570", "#6A3F28", 13), group(584, 420, .8, stroke("M34 -40 q26 4 18 26 q-8 12 -22 8", "#F6EFE4", 8) + stroke("M-32 -26 q-20 -4 -28 -24", "#F6EFE4", 10) + ell(0, -30, 36, 30, "#F6EFE4") + ell(0, -62, 9, 7, "#D7576A")), group(524, 420, .6, path("M-22 -34 H22 Q18 0 0 0 Q-18 0 -22 -34Z", "#D7576A")),
     tiny(442, 574, 1.35, mood="talk", arms=((-44, -70), (38, -62)), gaze=(-9, -4))])

svg(14, "Thump. Thump. Thump.",
    "A close view in a dark tunnel. A big swallow lies with his eyes shut, tucked under a blanket of woven hay. Thumbelina leans her head on his chest, listening, with her eyes wide. A stick of glowing wood lights the tunnel.", NIGHT,
    soil("#2B2440", "#1D1830") + [ell(500, 330, 420, 270, "#4C3B5E"), ell(520, 340, 320, 210, "#6E5470"), ell(560, 350, 200, 150, "#93706E", .8), torn("M-20 500 Q240 476 460 500 Q640 510 820 480 V640 H-20Z", "#3A2C46"),
     stroke("M120 0 q-20 70 20 130 M330 0 q20 40 -4 80 M690 0 q-24 60 10 110", "#4F3E58", 9), swallow(390, 400, 2.7, "folded", shut=True),
     path("M20 350 Q200 270 420 310 Q470 420 436 530 Q230 560 0 530Z", "#D9B45A", True), stroke("M36 390 Q230 320 440 350 M24 440 Q230 376 454 400 M14 490 Q230 436 450 456 M90 330 Q70 440 80 536 M180 304 Q160 430 176 544 M270 298 Q262 420 270 546 M360 300 Q366 420 358 540", "#A67C30", 6),
     tiny(484, 572, 1.5, mood="oh", arms=((-44, -84), (46, -104)), gaze=(5, -3), tilt=20), ell(690, 520, 84, 70, "#B8F5CC", .3), group(690, 548, 1, stroke("M-44 0 L40 -16 M14 -10 L30 -40", "#6E5A44", 22) + stroke("M-40 -4 L36 -19 M16 -14 L28 -36", "#A9F0BE", 9)),
     word(190, 130, "thump", 44, "#C8454E", -8), word(330, 180, "thump", 50, "#C8454E", 5), word(180, 226, "thump", 44, "#C8454E", -4)])

svg(15, "Sunlight through the roof",
    "Spring sunlight pours through a hole in the tunnel roof, with grass and flowers round its edge. The swallow flies up towards the blue sky. Thumbelina stays below beside the folded hay blanket and waves.", SOUTH,
    [cloud(330, 60, .6), path("M-20 110 Q120 90 260 120 Q240 170 270 210 Q160 330 150 640 H-20Z", EARTH, True), path("M820 100 Q700 90 560 118 Q584 170 552 212 Q660 330 672 640 H820Z", EARTH, True),
     path("M270 210 Q410 250 552 212 Q660 330 672 640 H150 Q160 330 270 210Z", "#A77A5C", flat=True), path("M276 120 H546 L640 600 H190Z", "#FFF3B8", flat=True).replace("/>", ' opacity=".62"/>'),
     *[ell(a, b, r, r * .7, EARTH_D) for a, b, r in ((60, 220, 18), (110, 420, 15), (40, 520, 22), (740, 230, 20), (710, 420, 16), (766, 540, 20))],
     stroke(" ".join(f"M{a} 118 l{k} -44" for a, k in ((20, -6), (60, 8), (100, -8), (150, 6), (200, -6), (244, 14), (570, -14), (620, 6), (670, -8), (720, 8), (770, -6))), LEAF, 13),
     *[stroke(f"M{a} 116 q4 -30 0 -60", STEM, 6) + ell(a, 48, 19, 19, "#FFFFFF") + ell(a, 48, 8, 8, "#FFD25E") for a in (124, 696)],
     torn("M-20 540 Q220 516 420 536 Q640 550 820 524 V640 H-20Z", "#6B473A"), swallow(478, 244, 1.05, "up", rot=-52),
     group(540, 560, 1, rect(-70, -30, 140, 34, "#D9B45A", 10) + rect(-62, -58, 124, 32, "#E7C873", 10) + stroke("M-56 -12 H56 M-48 -42 H48", "#A67C30", 4)), tiny(246, 568, 1.4, mood="sad", arms=((-42, -66), (52, -152)), gaze=(6, -9))])

svg(16, "Mr Mole has decided",
    "In front of a black tunnel, Mr Mole spreads his big pink paws. Thumbelina faces him with one hand held up flat. The field mouse stands behind her. Four purple spiders hang on threads from the ceiling.", NIGHT,
    soil("#6A4A5C", "#4C3346") + [torn("M-20 500 Q240 470 460 494 Q640 510 820 480 V640 H-20Z", "#4C3346"), path("M400 510 V270 Q410 90 590 84 Q776 92 784 270 V510Z", "#8C6470", True), path("M436 510 V276 Q446 128 590 122 Q740 128 748 276 V510Z", "#17111F"), path("M500 510 V310 Q506 200 590 196 Q676 200 684 310 V510Z", "#0D0913", flat=True),
     mole(594, 560, 1.75, -9, ((-104, -108, -38), (104, -108, 38))), mouse(106, 540, 1.2, "talk", 9), tiny(306, 572, 1.35, mood="grump", arms=((-38, -60), (56, -118)), gaze=(9, -4)),
     path("M170 0 H400 L392 60 Q346 84 330 56 Q300 92 270 58 Q236 90 214 58 Q190 80 176 56Z", "#CFC4DA"), stroke("M184 20 H396 M182 42 H394 M220 0 V60 M270 0 V58 M330 0 V58", "#A396B6", 3), *[spider(a, b) for a, b in ((60, 150), (190, 170), (290, 130), (376, 190))]])

svg(17, "Goodbye, sun?",
    "At sunset, among tall cut stalks, Thumbelina hugs a red poppy and looks up. The swallow swoops down out of the orange sky towards her, in front of an enormous sun.", SUNSET,
    [ell(520, 330, 210, 210, "#FFE08A", .45), ell(520, 330, 168, 168, "#FFD765"), cloud(120, 100, .9, "#F3A38C"), cloud(720, 150, .7, "#F7B78C"), torn("M-20 400 Q200 370 420 396 Q640 410 820 380 V640 H-20Z", "#B0583F"),
     stubble([(40, 470, 200, 30), (350, 450, 110, 24), (470, 456, 90, 24), (590, 450, 130, 24), (736, 470, 210, 32)], "#D98A48", "#8E4A34"), torn("M-20 480 Q240 450 460 476 Q640 490 820 460 V640 H-20Z", "#7E3F3B"),
     poppy(270, 570, 1.35), tiny(196, 574, 1.35, mood="oh", arms=((-20, -76), (56, -84)), gaze=(9, -7)), stubble([(660, 610, 120, 44), (20, 612, 90, 40)]), swallow(540, 210, 1.15, "up", rot=14, flip=True)])

svg(18, "Over the mountains",
    "The swallow glides high over snowy mountains and a blue sea. Thumbelina's head pokes out from the feathers on his back, and she is looking down at the world.", [(0, "#3F8FD0"), (1, "#D7EEF6")],
    [sun(690, 90, 46), torn("M-20 330 Q200 300 420 320 Q640 330 820 300 V640 H-20Z", "#3B86B5"), stroke("M60 366 h60 M170 390 h50 M640 350 h70 M560 380 h50", "#BFE3F0", 5),
     *[path(f"M{x - w} 640 L{x} {y} L{x + w} 640Z", "#7587B8", True) + path(f"M{x} {y} L{x + w} 640 H{x + w * .2:g}Z", "#5A6CA0", flat=True) + path(f"M{x} {y} L{x - w * .34:g} {y + (640 - y) * .34:g} L{x - w * .12:g} {y + (640 - y) * .27:g} L{x + w * .04:g} {y + (640 - y) * .38:g} L{x + w * .16:g} {y + (640 - y) * .26:g} L{x + w * .34:g} {y + (640 - y) * .34:g}Z", "#fff") for x, y, w in ((110, 420, 190), (690, 400, 200), (300, 470, 170), (520, 480, 190))],
     cloud(110, 130, 1.0), torn("M-20 590 Q120 560 260 584 Q460 610 620 576 Q720 560 820 584 V640 H-20Z", "#FFFFFF"),
     swallow(400, 270, 1.75, rot=-6, rider=f'<g transform="translate(10 -76) scale(.86)">{tiny_head(THUMB, "smile", (6, 5))}</g>' + path("M-34 -24 Q-32 -54 -16 -38 Q-8 -54 4 -38 Q14 -54 24 -38 Q40 -54 48 -24Z", NAVY_L)), cloud(690, 220, .7)])

svg(19, "Yes, please!",
    "Beside a blue lake in a warm land, a boy with a gold crown and white wings stands in a big white flower and holds out his hand. Thumbelina stands on a broad leaf, reaching out to him. The swallow sits on a broken marble pillar, and an orange tree grows behind.", SOUTH,
    [sun(410, 90, 48), torn("M-20 280 Q160 220 380 256 Q600 280 820 226 V640 H-20Z", "#7DB8A4"), torn("M-20 330 H820 V640 H-20Z", "#2FA5C4"), stroke("M330 366 h70 M440 390 h60 M360 412 h50", "#D5F3F6", 5), torn("M-20 440 Q200 400 440 436 Q640 456 820 410 V640 H-20Z", "#9CCB6A"), orange_tree(720, 430, 1.25),
     group(120, 540, 1, rect(-54, -270, 108, 280, "#F4F1EA") + stroke("M-30 -250 V0 M0 -250 V0 M30 -250 V0", "#D2CDC6", 6) + path("M-66 -262 L-60 -300 L-20 -282 L10 -306 L36 -284 L66 -296 L66 -262Z", "#FFFDF8")), group(690, 560, 1, rect(-90, -60, 200, 66, "#F4F1EA", 14) + stroke("M-70 -42 H90 M-70 -16 H90", "#D2CDC6", 5)),
     swallow(124, 196, .92, "folded", rot=-18), stroke("M118 224 v24 M136 222 v24", "#7A5140", 5), stroke("M540 620 V540", STEM, 22), leaf(520, 616, 330, 90, -74, LEAF, LEAF_L), leaf(556, 616, 220, 80, 66, LEAF_L, LEAF),
     flower(540, 552, 1.75, WHITE, tiny(0, -38, .86, PRINCE, "talk", ((-74, -88), (42, -64)), (-8, 0), "none", wings=True, crown=True, shadow=False)), tiny(318, 562, 1.4, mood="happy", arms=((-42, -72), (56, -92)), gaze=(9, -2))])

svg(20, "Wings!",
    "Thumbelina flies up into the air on new white wings, laughing. Below her, the prince with the gold crown and four other tiny flower people, each in a different flower, wave and look up.", [(0, "#F59CB0"), (.6, "#FFD6B0"), (1, "#FFF3CF")],
    [ell(400, 210, 230, 200, "#FFF6D8", .6), torn("M-20 420 Q200 360 420 400 Q640 430 820 370 V640 H-20Z", "#79C2B4"), torn("M-20 500 Q240 460 460 490 Q640 510 820 460 V640 H-20Z", "#5FAE78"),
     *[stroke(f"M{x} 620 V{y - 10}", STEM, 17) + flower(x, y, s, c, tiny(0, -34, .84, w, "happy", ((-50, -140), (50, -140)), (g, -8), "none", crown=w is PRINCE, wings=w is PRINCE, shadow=False)) for x, y, s, c, w, g in (
         (100, 500, 1.02, ("#D9A92C", "#F2C94A", "#FBE08A"), FOLK[0], 7), (248, 570, 1.02, ("#E07AA0", "#F29CBA", "#FBC8D8"), FOLK[1], 5), (400, 582, 1.12, WHITE, PRINCE, 0), (552, 570, 1.02, ("#6A86D0", "#8FA8E6", "#BDCCF6"), FOLK[2], -5), (700, 500, 1.02, ("#D65A3E", "#EE7E58", "#F9AC86"), FOLK[3], -7))],
     tiny(400, 330, 1.5, mood="happy", arms=((-62, -124), (62, -124)), gaze=(3, 7), legs="fly", wings=True, rot=8), stroke("M330 372 q-40 20 -60 -10 q-14 -34 14 -40 q24 4 8 26", "#fff", 5)])

svg(21, "Good news at the window",
    "In the evening, Thumbelina's mother leans at her open window and smiles at the swallow perched on the sill. Beside him are a red tulip bud in a pot and a dinner plate of water with a petal boat floating on it.", [(0, "#3C3F7E"), (1, "#C98AA6")],
    [f'<rect width="800" height="600" fill="#C08B86"/>', *[stroke(f"M{x} {y} h46", "#A87174", 7) for x, y in ((20, 60), (60, 200), (14, 350), (724, 100), (706, 260), (740, 390), (30, 560), (680, 570))], rect(130, 30, 540, 430, "#F9CE7C"), ell(400, 230, 200, 150, "#FFE9A8", .7),
     mother(290, 270, 1.75, "happy", (9, 4), ((-60, 98), (52, 98))), rect(-20, 470, 840, 150, "#C08B86"), stroke("M130 30 H670 V460 M130 30 V460", "#FFF6E4", 20), rect(20, 60, 100, 400, "#4C8C86"), rect(682, 60, 100, 400, "#4C8C86"), stroke("M34 120 H106 M34 200 H106 M34 280 H106 M34 360 H106 M696 120 H768 M696 200 H768 M696 280 H768 M696 360 H768", "#376E6B", 8),
     rect(60, 446, 680, 38, "#FFF6E4"), stroke("M632 366 Q636 320 630 270", STEM, 11), leaf(632, 366, 120, 44, -36), leaf(634, 366, 110, 44, 38, LEAF_L, LEAF), bud(630, 276, .85), pot(632, 452, .9),
     swallow(520, 392, .8, "folded", rot=-16, flip=True, sing=True), stroke("M520 416 v30 M536 412 v34", "#7A5140", 5), ell(210, 452, 126, 25, "#FFFFFF"), ell(210, 448, 100, 16, "#5FB6CF"), path("M168 438 Q210 452 252 432 Q244 460 208 460 Q176 460 168 438Z", CORAL[1]),
     torn("M-20 560 Q200 530 420 552 Q640 566 820 536 V640 H-20Z", "#5B7F78")])
