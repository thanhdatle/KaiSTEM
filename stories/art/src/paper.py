#!/usr/bin/env python3
"""Shared paper-cut parts for the flip-book art: strokes, people, sitting and running animals, scenery.

Used by most books from 28 on. Call craft() first (books 34 on) for the papercraft look: every
sizeable piece is its own layer of cut card, with a pale cut edge and a small shadow, under paper
grain. Without craft() the output is the older flat paper-cut style, unchanged. Every figure's origin (x, y) is the
ground between its feet; y grows downwards, so figures are drawn at negative y.
"""
import re

INK, CHEEK, LIP = "#2B2320", "#F0705F", "#8E3B33"
_STYLE = {"craft": False}


def craft() -> None:
    """Switch this process to the papercraft look. Call it once, before drawing anything."""
    _STYLE["craft"] = True


def _layer(shape: str) -> str:
    """A cut piece of card: soft shadow below, a pale edge around. shape: an element with no fill, ending in '/>'."""
    bare = shape[:-2]
    return f'{bare} fill="#1B1B33" opacity=".2" transform="translate(1.6 3.4)"/>', f'{bare} fill="none" stroke="#fff" stroke-opacity=".42" stroke-width="1.5"/>'


# ---------------------------------------------------------------- primitives
def stroke(d: str, col: str = INK, w: float = 5, op: float = 1) -> str:
    o = f' opacity="{op}"' if op != 1 else ""
    under = ""
    if _STYLE["craft"] and w >= 14 and op == 1:
        under = f'<path d="{d}" stroke="#1B1B33" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".18" transform="translate(1.6 3.4)"/>'
    return under + f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"{o}/>'


def ell(x: float, y: float, rx: float, ry: float, col: str, op: float = 1) -> str:
    o = f' opacity="{op}"' if op != 1 else ""
    if _STYLE["craft"] and min(rx, ry) >= 14 and op == 1:
        under, edge = _layer(f'<ellipse cx="{x:g}" cy="{y:g}" rx="{rx:g}" ry="{ry:g}"/>')
        return under + f'<ellipse cx="{x:g}" cy="{y:g}" rx="{rx:g}" ry="{ry:g}" fill="{col}"/>' + edge
    return f'<ellipse cx="{x:g}" cy="{y:g}" rx="{rx:g}" ry="{ry:g}" fill="{col}"{o}/>'


def path(d: str, col: str, shadow: bool = False, flat: bool = False) -> str:
    """A filled shape. flat: a printed detail (a mouth, a stripe) rather than a separate piece of card."""
    if _STYLE["craft"] and not flat and _span(d) >= 34:
        under, edge = _layer(f'<path d="{d}"/>')
        body = f'<path d="{d}" fill="{col}"/>{edge}'
        return f'<g filter="url(#p)">{body}</g>' if shadow else under + body
    return f'<path d="{d}" fill="{col}"' + (' filter="url(#p)"' if shadow else "") + '/>'


def _span(d: str) -> float:
    """Roughly how big a path is: the larger side of the box around its absolute points."""
    nums = [float(v) for v in re.findall(r"-?\d*\.?\d+", d)]
    xs, ys = nums[::2], nums[1::2]
    return max(max(xs) - min(xs), max(ys) - min(ys)) if ys else 0


def rect(x: float, y: float, w: float, h: float, col: str, rx: float = 3, shadow: bool = False) -> str:
    """A rectangle of card (walls, doors, planks)."""
    return path(f"M{x + rx:g} {y:g} H{x + w - rx:g} Q{x + w:g} {y:g} {x + w:g} {y + rx:g} V{y + h - rx:g} Q{x + w:g} {y + h:g} {x + w - rx:g} {y + h:g} "
                f"H{x + rx:g} Q{x:g} {y + h:g} {x:g} {y + h - rx:g} V{y + rx:g} Q{x:g} {y:g} {x + rx:g} {y:g}Z", col, shadow)


def torn(d: str, col: str, core: str = "#FFFDF6") -> str:
    """A big torn sheet (a hill, a sea, a cloud bank): ragged, with the white core of the paper showing
    along its top edge. d must start with M and close with Z. Use two to four on a page."""
    return (f'<g filter="url(#p)"><g filter="url(#torn)"><path d="{d}" fill="{core}" transform="translate(0 -7)"/></g>'
            f'<g filter="url(#torn2)"><path d="{d}" fill="{col}"/></g></g>')


def group(x: float, y: float, s: float, inner: str, flip: bool = False, shadow: bool = True, rot: float = 0) -> str:
    r = f" rotate({rot:g})" if rot else ""
    f = ' filter="url(#p)"' if shadow else ""
    return f'<g transform="translate({x:g} {y:g}){r} scale({-s if flip else s:g} {s:g})"{f}>{inner}</g>'


_FLAT_LIFT = '<filter id="p" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="4" stdDeviation="4" flood-color="#1b1b33" flood-opacity=".3"/></filter>'
# papercraft: a tight contact shadow plus a wide soft one, as if the piece sat on foam pads
_CRAFT_LIFT = ('<filter id="p" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="1" dy="2" stdDeviation="1" flood-color="#1b1b33" flood-opacity=".3" result="a"/>'
               '<feDropShadow in="a" dx="3" dy="9" stdDeviation="7" flood-color="#1b1b33" flood-opacity=".34"/></filter>')
_CRAFT_DEFS = ('<filter id="torn" x="-5%" y="-10%" width="110%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="3" seed="4"/><feDisplacementMap in="SourceGraphic" scale="15"/></filter>'
               '<filter id="torn2" x="-5%" y="-10%" width="110%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="2" seed="9"/><feDisplacementMap in="SourceGraphic" scale="8"/></filter>'
               '<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".55 .7" numOctaves="3" seed="2"/>'
               '<feColorMatrix values="0 0 0 0 .16  0 0 0 0 .12  0 0 0 0 .1  .9 .5 0 0 -.64"/></filter>')


def write_svg(out_dir: str, prefix: str, n: int, title: str, desc: str, stops: list, body: list) -> None:
    grad = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    joined = "\n".join(b for b in body if b)
    lift, extra, grain = _FLAT_LIFT, "", ""
    if _STYLE["craft"]:
        lift, extra = _CRAFT_LIFT, _CRAFT_DEFS
        grain = '\n<rect width="800" height="600" filter="url(#grain)"/>'
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600" role="img" aria-labelledby="t d">\n'
           f'<title id="t">{title}</title>\n<desc id="d">{desc}</desc>\n<defs>'
           '<clipPath id="w"><rect width="800" height="600" rx="36"/></clipPath>'
           f'{lift}{extra}'
           f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">{grad}</linearGradient>'
           '</defs>\n<g clip-path="url(#w)"><rect width="800" height="600" fill="url(#sky)"/>\n' + joined + grain + '\n</g>\n</svg>\n')
    with open(f"{out_dir}/{prefix}-{n:02d}.svg", "w", encoding="utf-8") as fh:
        fh.write(doc)


# ---------------------------------------------------------------- scenery
def sun(x: float, y: float, r: float = 44) -> str:
    return ell(x, y, r + 16, r + 16, "#FFE9A8", .6) + ell(x, y, r, r, "#FFD05A")


def cloud(x: float, y: float, s: float = 1, col: str = "#fff", op: float = .95, shadow: bool = False) -> str:
    inner = ell(-40, 6, 26, 26, col) + ell(-8, -12, 32, 32, col) + ell(32, -4, 28, 28, col) + f'<rect x="-66" y="6" width="126" height="28" rx="14" fill="{col}"/>'
    return f'<g opacity="{op}">{group(x, y, s, inner, shadow=shadow)}</g>'


def tufts(pts: list, col: str, w: float = 3) -> str:
    return stroke(" ".join(f"M{a - 6} {b} l3 -10 M{a} {b} l0 -13 M{a + 6} {b} l-3 -10" for a, b in pts), col, w)


def burst(x: float, y: float, r: float = 30, col: str = "#fff", w: float = 5) -> str:
    """Short rays around a point: a bang, a plop, a surprise."""
    dirs = [(1, 0), (.7, .7), (0, 1), (-.7, .7), (-1, 0), (-.7, -.7), (0, -1), (.7, -.7)]
    return stroke(" ".join(f"M{x + a * r:.0f} {y + b * r:.0f} L{x + a * r * 1.5:.0f} {y + b * r * 1.5:.0f}" for a, b in dirs), col, w)


# ---------------------------------------------------------------- people
def human_face(mood: str, brow: str) -> str:
    out = ell(-20, 10, 7, 5, CHEEK, .4) + ell(20, 10, 7, 5, CHEEK, .4)
    if mood in ("happy", "taste"):
        out += stroke("M-17 -1 q5 -6 10 0 M7 -1 q5 -6 10 0", INK, 3)
    elif mood == "asleep":
        out += stroke("M-17 -2 q5 5 10 0 M7 -2 q5 5 10 0", INK, 3)
    else:
        r = 5.4 if mood == "oh" else 4.4
        out += "".join(ell(a, -2, r, r, INK) + ell(a + 1.5, -3.6, 1.5, 1.5, "#fff") for a in (-12, 12))
    brows = {"grump": "M-19 -15 L-6 -10 M19 -15 L6 -10", "sad": "M-19 -10 L-7 -15 M19 -10 L7 -15"}
    out += stroke(brows.get(mood, "M-18 -13 q6 -4 12 0 M6 -13 q6 -4 12 0"), brow, 2.6)
    out += '<path d="M-4 4 Q0 10 4 4Z" fill="#000" opacity=".18"/>'
    if mood in ("happy", "talk"):
        out += path("M-10 13 Q0 15 10 13 Q8 24 0 24 Q-8 24 -10 13Z", LIP)
    elif mood == "oh":
        out += ell(0, 18, 5, 6.5, LIP)
    elif mood in ("sad", "grump"):
        out += stroke("M-7 19 q7 -6 14 0", LIP, 2.8)
    else:
        out += stroke("M-8 14 q8 8 16 0", LIP, 2.8)
    return out


def hair_back(style: str, hair: str) -> str:
    if style == "scarf":
        return path("M-38 -6 Q-40 -42 0 -42 Q40 -42 38 -6 Q42 30 30 46 H-30 Q-42 30 -38 -6Z", hair)
    if style == "braids":
        return stroke("M-30 6 Q-40 28 -34 48 M30 6 Q40 28 34 48", hair, 12)
    if style == "bun":
        return ell(0, -38, 15, 13, hair)
    return ""


def hair_front(style: str, hair: str) -> str:
    if style == "scarf":  # a headscarf framing the face, with a strip of hair showing
        return (path("M-27 -14 Q-20 -30 0 -30 Q20 -30 27 -14 Q12 -22 0 -22 Q-12 -22 -27 -14Z", "#D9D5D0")
                + path("M-33 18 Q-42 -42 0 -42 Q42 -42 33 18 Q36 -28 0 -29 Q-36 -28 -33 18Z", hair))
    if style == "tonsure":  # a friar's ring of hair
        return stroke("M-31 2 Q-34 -14 -25 -21 Q0 -30 25 -21 Q34 -14 31 2", hair, 9)
    if style == "cap":
        return path("M-33 -12 Q-34 -42 0 -42 Q34 -42 33 -12 Q0 -24 -33 -12Z", hair) + stroke("M-36 -12 Q0 -26 36 -12", hair, 8)
    return path("M-33 -2 Q-36 -38 0 -38 Q36 -38 33 -2 Q26 -20 4 -22 Q-20 -22 -33 -2Z", hair)


def person(x: float, y: float, s: float, *, robe: str, robe_d: str, hair: str, style: str = "short", skin: str = "#F0C19C",
           mood: str = "smile", arms: tuple = ((-46, -88), (46, -88)), legs: str = "", apron: str = "", beard: str = "",
           shoes: str = "#5A4232", front: str = "", hat: str = "", flip: bool = False) -> str:
    """A person facing us, about 230 units tall. arms: the two hand positions. legs: trouser colour
    (short tunic) or "" for a long robe or skirt. front: things held, drawn under the hands."""
    out = ell(-15, -4, 14, 7, shoes) + ell(15, -4, 14, 7, shoes)
    hem, hx = (-76, 40) if legs else (-10, 50)
    if legs:
        out += stroke("M-14 -80 V-14 M14 -80 V-14", legs, 22)
    out += path(f"M-26 -150 Q-38 {(hem - 150) / 2:g} {-hx} {hem} Q0 {hem + 8} {hx} {hem} Q38 {(hem - 150) / 2:g} 26 -150 Q0 -160 -26 -150Z", robe)
    out += path(f"M-26 -150 Q-38 {(hem - 150) / 2:g} {-hx} {hem} Q{-hx * .6:g} {hem + 5} {-hx * .4:g} {hem + 5} Q-22 {(hem - 150) / 2:g} -14 -150Z", robe_d)
    if apron:
        out += path(f"M-20 -104 H20 L30 {hem - 6} Q0 {hem + 2} -30 {hem - 6}Z", apron) + stroke("M-32 -104 H32", apron, 5)
    out += f'<rect x="-8" y="-166" width="16" height="18" fill="{skin}"/>'
    out += f'<g transform="translate(0 -188)">{hair_back(style, hair)}</g>'
    for sgn, (hx_, hy) in zip((-1, 1), arms):
        ex, ey = (sgn * 24 + hx_) / 2 + sgn * 12, (-140 + hy) / 2 + 10
        out += stroke(f"M{sgn * 24} -140 Q{ex:g} {ey:g} {hx_} {hy}", robe_d, 19) + stroke(f"M{sgn * 24} -140 Q{ex:g} {ey:g} {hx_} {hy}", robe, 15)
    out += front + "".join(ell(hx_, hy, 9.5, 9.5, skin) for hx_, hy in arms)
    head = ell(-32, 2, 6, 8, skin) + ell(32, 2, 6, 8, skin) + ell(0, 0, 32, 32, skin) + hair_front(style, hair)
    head += human_face(mood, beard or (hair if style not in ("scarf", "cap") else "#6B5A4E"))
    if beard:
        head += path("M-24 14 Q-26 50 0 66 Q26 50 24 14 Q14 30 0 28 Q-14 30 -24 14Z", beard) + stroke("M-12 13 q6 -4 12 0 q6 -4 12 0", beard, 5)
        head += ell(0, 21, 5, 3, LIP)
    return group(x, y, s, out + f'<g transform="translate(0 -188)">{head}{hat}</g>', flip)


# ---------------------------------------------------------------- animals
BEASTS = {  # coat, dark, light, inner ear, ear shape
    "fox": ("#E07B39", "#B4561F", "#FFF1DF", "#5A3324", "point"),
    "bear": ("#5A4438", "#3E2D25", "#E9D3A8", "#8A6A55", "round"),
    "tiger": ("#F09A3E", "#4A2E20", "#FFF0D8", "#F2B8A0", "round"),
    "wolf": ("#8D93A3", "#646A7B", "#E7E9EF", "#C9A6A6", "point"),
    "leopard": ("#EDBE5C", "#6B4526", "#FFF3D6", "#E9A98F", "round"),
    "lion": ("#E9AE4E", "#B45A28", "#F9DFA8", "#E6918A", "round"),
    "dog": ("#D9A066", "#9C6836", "#FBE9CF", "#B97F55", "flop"),
}
BODY_SPOTS = [(-38, -84), (36, -86), (-48, -54), (48, -52), (-30, -104), (28, -108), (-54, -26), (54, -26)]


def beast_face(mood: str, look: float) -> str:
    out = ell(-30, 14, 8, 6, CHEEK, .35) + ell(30, 14, 8, 6, CHEEK, .35)
    if mood in ("happy", "squint"):
        out += stroke("M-27 -6 q8 -9 16 0 M11 -6 q8 -9 16 0", INK, 3.6)
    else:
        r, p = (12, 5) if mood in ("oh", "scared") else (9.5, 6)
        out += "".join(ell(a, -7, r, r, "#fff") + ell(a + look, -7, p, p, INK) + ell(a + look + 2, -9, 1.8, 1.8, "#fff") for a in (-19, 19))
    if mood in ("sly", "roar"):
        out += stroke("M-31 -21 L-11 -16 M31 -21 L11 -16", INK, 3.6)
    elif mood in ("scared", "hmm", "sad"):
        out += stroke("M-30 -19 L-12 -25 M30 -19 L12 -25", INK, 3.2)
    if mood == "roar":
        out += path("M-20 18 Q0 12 20 18 Q22 44 0 46 Q-22 44 -20 18Z", "#7A2630") + path("M-14 18 l4 8 l4 -9Z M6 17 l4 8 l4 -7Z", "#fff") + ell(0, 38, 10, 5, "#E87A86")
    elif mood in ("oh", "scared"):
        out += ell(0, 28, 6, 8, "#7A2630")
    elif mood in ("happy", "talk"):
        out += path("M-13 21 Q0 25 13 21 Q10 37 0 37 Q-10 37 -13 21Z", "#7A2630")
    elif mood in ("hmm", "sad"):
        out += stroke("M-8 29 q8 -6 16 0", INK, 3)
    else:
        out += stroke("M-12 21 q6 7 12 0 q6 7 12 0", INK, 3)
    return out + path("M-9 6 H9 Q7 15 0 17 Q-7 15 -9 6Z", INK)


def beast_head(kind: str, mood: str = "smile", look: float = 0) -> str:
    """A head facing us, centred on (0, 0), about 100 wide. look: pupils left (-) or right (+)."""
    coat, dark, light, inner, ears = BEASTS[kind]
    out = ""
    if kind == "lion":
        out += "".join(ell(a, b, 24, 24, dark) for a, b in [(-52, -30), (-60, 6), (-46, 40), (-16, 58), (16, 58), (46, 40), (60, 6), (52, -30), (26, -54), (-26, -54), (0, -62)]) + ell(0, 0, 60, 58, dark)
    if ears == "point":
        out += "".join(path(f"M{a * 46} -14 L{a * 44} -70 L{a * 8} -38Z", coat) + path(f"M{a * 39} -26 L{a * 39} -56 L{a * 19} -38Z", inner) for a in (-1, 1))
    elif ears == "round":
        out += "".join(ell(a * 34, -36, 16, 16, coat) + ell(a * 34, -36, 8.5, 8.5, inner) for a in (-1, 1))
    out += ell(0, 0, 48, 42, coat)
    if ears == "flop":
        out += "".join(path(f"M{a * 30} -36 Q{a * 62} -34 {a * 54} 14 Q{a * 40} 18 {a * 38} -10Z", dark) for a in (-1, 1))
    if kind in ("fox", "wolf"):
        out += path("M-47 4 Q-24 2 0 14 Q24 2 47 4 Q40 42 0 42 Q-40 42 -47 4Z", light)
    else:
        out += ell(0, 20, 27, 20, light)
    if kind == "tiger":
        out += stroke("M0 -41 V-26 M-13 -39 L-9 -27 M13 -39 L9 -27 M-47 2 L-36 4 M47 2 L36 4 M-44 16 L-34 15 M44 16 L34 15", dark, 5)
    elif kind == "leopard":
        out += "".join(ell(a, b, 4, 3.4, dark) for a, b in [(0, -32), (-14, -29), (14, -29), (-40, 4), (40, 4), (-37, 18), (37, 18)])
    return out + beast_face(mood, look)


def beast(kind: str, x: float, y: float, s: float = 1, mood: str = "smile", look: float = 0, flip: bool = False, paws: str = "down") -> str:
    """An animal sitting up and facing us, about 200 units tall. paws: down, or up (a big "boo!" or a cheer)."""
    coat, dark, light, _, _ = BEASTS[kind]
    tail_w = 22 if kind in ("fox", "wolf") else 8 if kind == "bear" else 13
    out = ""
    if kind != "bear":
        tip = {"fox": light, "lion": dark, "wolf": dark, "tiger": dark, "leopard": dark}.get(kind, coat)
        out += stroke("M44 -14 Q98 -10 92 -64", coat, tail_w) + stroke("M93 -56 L92 -68", tip, tail_w + (6 if kind == "lion" else 0))
        if kind in ("tiger", "leopard"):
            out += stroke("M72 -22 l7 10 M86 -36 l12 5", dark, 4.5)
    out += path("M-34 -116 Q-66 -40 -56 -8 Q-50 0 0 0 Q50 0 56 -8 Q66 -40 34 -116Z", coat)
    out += ell(-46, -20, 24, 20, coat) + ell(46, -20, 24, 20, coat) + ell(0, -66, 26, 44, light)
    if kind == "tiger":
        out += stroke("M-46 -84 L-30 -78 M-53 -62 L-34 -58 M46 -84 L30 -78 M53 -62 L34 -58 M-62 -28 L-46 -26 M62 -28 L46 -26", dark, 6)
    elif kind == "leopard":
        out += "".join(ell(a, b, 5.5, 4.6, dark) for a, b in BODY_SPOTS)
    if paws == "up":
        out += stroke("M-34 -100 Q-66 -110 -70 -146 M34 -100 Q66 -110 70 -146", coat, 23) + ell(-70, -150, 15, 14, coat) + ell(70, -150, 15, 14, coat)
        out += stroke("M-78 -158 v-6 M-70 -161 v-6 M-62 -158 v-6 M78 -158 v-6 M70 -161 v-6 M62 -158 v-6", light, 3)
        out += ell(-30, -6, 20, 10, coat) + ell(30, -6, 20, 10, coat)
    else:
        out += stroke("M-19 -76 V-12 M19 -76 V-12", dark if kind == "bear" else coat, 22)
        out += ell(-20, -7, 18, 10, light if kind == "fox" else coat) + ell(20, -7, 18, 10, light if kind == "fox" else coat)
        out += stroke("M-25 -7 v5 M-16 -7 v5 M16 -7 v5 M25 -7 v5", dark, 2.2)
    return group(x, y, s, out + f'<g transform="translate(0 -142)">{beast_head(kind, mood, look)}</g>', flip)


def beast_run(kind: str, x: float, y: float, s: float = 1, mood: str = "oh", flip: bool = False) -> str:
    """An animal running to the right (flip: to the left), head turned to us."""
    coat, dark, light, _, _ = BEASTS[kind]
    tail_w = 22 if kind in ("fox", "wolf") else 13
    out = stroke("M-70 -76 Q-112 -90 -130 -62", coat, tail_w) + stroke("M-124 -71 L-131 -60", dark, tail_w)
    out += stroke("M-52 -54 Q-76 -34 -104 -24 M52 -54 Q78 -38 104 -30", dark, 19)
    out += stroke("M-40 -50 Q-52 -22 -80 -8 M38 -50 Q64 -24 90 -10", coat, 20)
    out += ell(0, -70, 78, 34, coat) + ell(0, -54, 54, 14, light, .8)
    if kind == "leopard":
        out += "".join(ell(a, b, 5.5, 4.6, dark) for a, b in [(-50, -78), (-30, -90), (-10, -78), (12, -92), (28, -78), (-28, -68)])
    return group(x, y, s, out + f'<g transform="translate(74 -108) scale(.86)">{beast_head(kind, mood)}</g>', flip)


