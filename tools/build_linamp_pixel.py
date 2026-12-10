#!/usr/bin/env python3
"""Builds themes/Linamp/LinampPixel.ttf from Pixelify Sans (OFL 1.1).

Pixelify Sans cuts every corner off, so at small sizes 2 looks like 8, 2 like Z and 5 like S.
This makes its regular and bold weights and replaces the digits and most basic Latin letters with
square-cornered glyphs drawn on its own pixel grid; letters with diagonals (K, N, V, W, X, Y, k,
t, v, w, x) stay as they were; j gets the dot it lacks. Accented letters follow their base letter, and Cyrillic letters
shaped like Latin ones reuse them (О and П, missing from Pixelify Sans, are added; its К carried a stray accent).

    pip install fonttools
    python3 tools/build_linamp_pixel.py

Renamed, as the OFL asks of a modified font.
"""

from pathlib import Path

from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import Glyph, GlyphComponent
from fontTools.varLib.instancer import instantiateVariableFont

THEME = Path(__file__).resolve().parent.parent / "themes" / "Linamp"
SOURCE = THEME / "PixelifySans.ttf"
FAMILY = "Linamp Pixel"
# (wght of Pixelify Sans, file, style). Bold's pixels are its own glyphs' grown the way Pixelify
# Sans Bold grows them: strokes ~30 units wider and taller, the advance 17 wider.
WEIGHTS = [(400, "LinampPixel.ttf", "Regular"), (700, "LinampPixel-Bold.ttf", "Bold")]
BOLD_WIDER, BOLD_TALLER, BOLD_ADVANCE = 32, 16, 17

# Pixelify Sans' own grid: 93 units a column from x = 60, rows from the baseline (-12) up to the
# cap height (631), the x-height at 450 and two rows of descender.
COLUMN = 93
LEFT = 60
ROW_EDGES = {-2: -192, -1: -102, 0: -12, 1: 80, 2: 172, 3: 264, 4: 355, 5: 450, 6: 540, 7: 631}

# name: (top row, lines from the top, advance or None to keep, first column)
CAPS, X_HEIGHT = 6, 4
GLYPHS = {
    "zero": (CAPS, ["#####", "#...#", "#..##", "#.#.#", "##..#", "#...#", "#####"]),
    "one": (CAPS, [".#.", "##.", ".#.", ".#.", ".#.", ".#.", "###"]),
    "two": (CAPS, ["#####", "....#", "....#", "#####", "#....", "#....", "#####"]),
    "three": (CAPS, ["#####", "....#", "....#", ".####", "....#", "....#", "#####"]),
    "four": (CAPS, ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."]),
    "five": (CAPS, ["#####", "#....", "#....", "#####", "....#", "....#", "#####"]),
    "six": (CAPS, ["#####", "#....", "#....", "#####", "#...#", "#...#", "#####"]),
    "seven": (CAPS, ["#####", "....#", "...#.", "..#..", "..#..", "..#..", "..#.."]),
    "eight": (CAPS, ["#####", "#...#", "#...#", ".###.", "#...#", "#...#", "#####"]),
    "nine": (CAPS, ["#####", "#...#", "#...#", "#####", "....#", "....#", "#####"]),
    "A": (CAPS, [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"]),
    "B": (CAPS, ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."]),
    "C": (CAPS, ["#####", "#....", "#....", "#....", "#....", "#....", "#####"]),
    "D": (CAPS, ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."]),
    "E": (CAPS, ["#####", "#....", "#....", "####.", "#....", "#....", "#####"]),
    "F": (CAPS, ["#####", "#....", "#....", "####.", "#....", "#....", "#...."]),
    "G": (CAPS, ["#####", "#....", "#....", "#..##", "#...#", "#...#", "#####"]),
    "H": (CAPS, ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"]),
    "J": (CAPS, ["....#", "....#", "....#", "....#", "#...#", "#...#", "#####"]),
    "L": (CAPS, ["#....", "#....", "#....", "#....", "#....", "#....", "#####"]),
    "M": (CAPS, ["#.....#", "##...##", "#.#.#.#", "#..#..#", "#.....#", "#.....#", "#.....#"]),
    "O": (CAPS, ["#####", "#...#", "#...#", "#...#", "#...#", "#...#", "#####"]),
    "P": (CAPS, ["#####", "#...#", "#...#", "#####", "#....", "#....", "#...."]),
    "Q": (CAPS, ["#####", "#...#", "#...#", "#...#", "#...#", "#...#", "#####", "..#..", "...##"]),
    "R": (CAPS, ["#####", "#...#", "#...#", "#####", "#.#..", "#..#.", "#...#"]),
    "S": (CAPS, [".####", "#....", "#....", ".###.", "....#", "....#", "####."]),
    "T": (CAPS, ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."]),
    "U": (CAPS, ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", "#####"]),
    "Z": (CAPS, ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"]),
    "Lslash": (CAPS, [".#...", ".#...", ".##..", "##...", ".#...", ".#...", ".####"]),
    "a": (X_HEIGHT, ["#####", "....#", "#####", "#...#", "#####"], 586),
    "b": (CAPS, ["#....", "#....", "#####", "#...#", "#...#", "#...#", "#####"]),
    "c": (X_HEIGHT, ["#####", "#....", "#....", "#....", "#####"]),
    "d": (CAPS, ["....#", "....#", "#####", "#...#", "#...#", "#...#", "#####"]),
    "e": (X_HEIGHT, ["#####", "#...#", "#####", "#....", "#####"]),
    "f": (CAPS, ["..###", "..#..", "####.", "..#..", "..#..", "..#..", "..#.."]),
    "g": (X_HEIGHT, ["#####", "#...#", "#...#", "#...#", "#####", "....#", "#####"]),
    "h": (CAPS, ["#....", "#....", "#####", "#...#", "#...#", "#...#", "#...#"]),
    "j": (CAPS, ["..#", "...", "..#", "..#", "..#", "..#", "..#", "..#", "###"], 400),
    "lslash": (CAPS, [".#.", ".#.", ".##", "##.", ".#.", ".#.", ".#."], 315, -1),
    "m": (X_HEIGHT, ["#######", "#..#..#", "#..#..#", "#..#..#", "#..#..#"]),
    "n": (X_HEIGHT, ["#####", "#...#", "#...#", "#...#", "#...#"]),
    "o": (X_HEIGHT, ["#####", "#...#", "#...#", "#...#", "#####"]),
    "p": (X_HEIGHT, ["#####", "#...#", "#...#", "#...#", "#####", "#....", "#...."]),
    "q": (X_HEIGHT, ["#####", "#...#", "#...#", "#...#", "#####", "....#", "....#"]),
    "r": (X_HEIGHT, ["#.###", "##...", "#....", "#....", "#...."]),
    "s": (X_HEIGHT, ["#####", "#....", "#####", "....#", "#####"]),
    "u": (X_HEIGHT, ["#...#", "#...#", "#...#", "#...#", "#####"]),
    "y": (X_HEIGHT, ["#...#", "#...#", "#...#", "#...#", "#####", "....#", "#####"]),
    "z": (X_HEIGHT, ["#####", "...#.", "..#..", ".#...", "#####"]),
}

# Cyrillic letters drawn as the Latin ones (code point: Latin glyph).
CYRILLIC_AS_LATIN = {
    0x0410: "A", 0x0412: "B", 0x0415: "E", 0x041A: "K", 0x041C: "M", 0x041D: "H", 0x041E: "O", 0x0420: "P",
    0x0421: "C", 0x0422: "T", 0x0430: "a", 0x0435: "e", 0x043E: "o", 0x0440: "p", 0x0441: "c",
    0x0443: "y",
}
ADDED = {0x041F: ("uni041F", (CAPS, ["#####", "#...#", "#...#", "#...#", "#...#", "#...#", "#...#"]))}


def rectangles(top, lines, first_column):
    """The glyph's pixels as rectangles: runs in a row, joined with identical runs below."""
    runs = {}
    for index, line in enumerate(lines):
        row = top - index
        column = 0
        while column < len(line):
            if line[column] != "#":
                column += 1
                continue
            start = column
            while column < len(line) and line[column] == "#":
                column += 1
            runs.setdefault((start, column), []).append(row)
    boxes = []
    for (start, end), rows in runs.items():
        rows.sort()
        bottom = previous = rows[0]
        for row in rows[1:] + [None]:
            if row is not None and row == previous + 1:
                previous = row
                continue
            boxes.append((
                LEFT + COLUMN * (start + first_column),
                ROW_EDGES[bottom],
                LEFT + COLUMN * (end + first_column),
                ROW_EDGES[previous + 1],
            ))
            if row is not None:
                bottom = previous = row
    return boxes


def draw(font, top, lines, first_column=0, bold=False):
    pen = TTGlyphPen(font.getGlyphSet())
    for x0, y0, x1, y1 in rectangles(top, lines, first_column):
        if bold:
            # Overlapping, all clockwise: TrueType fills their union.
            x1 += BOLD_WIDER
            y0 -= BOLD_TALLER
            y1 += BOLD_TALLER
        # Clockwise: TrueType's outer contours.
        pen.moveTo((x0, y0))
        pen.lineTo((x0, y1))
        pen.lineTo((x1, y1))
        pen.lineTo((x1, y0))
        pen.closePath()
    return pen.glyph()


def composite(base):
    glyph = Glyph()
    component = GlyphComponent()
    component.glyphName = base
    component.x = component.y = 0
    component.flags = 0x4  # ROUND_XY_TO_GRID
    glyph.components = [component]
    glyph.numberOfContours = -1
    return glyph


def build(weight, target, style):
    bold = style == "Bold"
    font = instantiateVariableFont(TTFont(SOURCE), {"wght": weight})
    glyf, hmtx = font["glyf"], font["hmtx"]

    order = font.getGlyphOrder()
    for code, (name, _) in ADDED.items():
        order.append(name)
    font.setGlyphOrder(order)
    glyf.glyphOrder = order

    def put(name, spec):
        top, lines, *rest = spec
        if rest and rest[0]:
            advance = rest[0] + (BOLD_ADVANCE if bold else 0)
        else:
            advance = hmtx[name][0] if name in hmtx.metrics else 586 + (BOLD_ADVANCE if bold else 0)
        first_column = rest[1] if len(rest) > 1 else 0
        glyf[name] = draw(font, top, lines, first_column, bold)
        hmtx[name] = (advance, 0)

    for name, spec in GLYPHS.items():
        put(name, spec)
    cmaps = [t for t in font["cmap"].tables if t.isUnicode()]
    for code, (name, spec) in ADDED.items():
        put(name, spec)
        for table in cmaps:
            table.cmap[code] = name
    best = font.getBestCmap()
    for code, latin in CYRILLIC_AS_LATIN.items():
        name = best.get(code)
        if name is None:
            name = f"uni{code:04X}"
            order.append(name)
            font.setGlyphOrder(order)
            glyf.glyphOrder = order
            for table in cmaps:
                table.cmap[code] = name
        glyf[name] = composite(latin)
        hmtx[name] = (hmtx[latin][0], 0)

    # Accented letters keep their marks and take their base letter's new width.
    for name in order:
        glyph = glyf[name]
        if glyph.isComposite() and glyph.components[0].glyphName in GLYPHS:
            old, new = hmtx[name][0], hmtx[glyph.components[0].glyphName][0]
            if old != new:
                for component in glyph.components[1:]:
                    # An ogonek hangs from the right edge, other marks sit in the middle.
                    shift = new - old if component.glyphName == "uni0328" else (new - old) // 2
                    component.x += shift
                hmtx[name] = (new, 0)

    for name in order:
        glyph = glyf[name]
        glyph.recalcBounds(glyf)
        hmtx[name] = (hmtx[name][0], getattr(glyph, "xMin", 0))

    names = font["name"]
    for record in list(names.names):
        if record.nameID in (1, 3, 4, 6, 16, 17):
            names.removeNames(nameID=record.nameID)
    names.setName(FAMILY, 1, 3, 1, 0x409)
    names.setName(style, 2, 3, 1, 0x409)
    names.setName(f"{FAMILY} {style}", 3, 3, 1, 0x409)
    names.setName(f"{FAMILY} {style}", 4, 3, 1, 0x409)
    names.setName(f"LinampPixel-{style}", 6, 3, 1, 0x409)
    os2 = font["OS/2"]
    os2.usWeightClass = weight
    # fsSelection: BOLD (bit 5) or REGULAR (bit 6); macStyle: bold (bit 0).
    os2.fsSelection = (os2.fsSelection & ~0b1100001) | (0b100000 if bold else 0b1000000)
    font["head"].macStyle = (font["head"].macStyle & ~1) | (1 if bold else 0)
    names.setName(
        "Linamp Pixel is a modified version of Pixelify Sans by The Pixelify Sans Project "
        "Authors: square-cornered digits and letters for Leina Player's Linamp theme.",
        10, 3, 1, 0x409,
    )
    font.save(THEME / target)
    print(f"Wrote {THEME / target}")


def main():
    for weight, target, style in WEIGHTS:
        build(weight, target, style)


if __name__ == "__main__":
    main()
