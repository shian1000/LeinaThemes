#!/usr/bin/env python3
"""Builds themes/Linamp/LinampDigits.ttf: the digital display's time in chunky pixel digits.

Each digit is the seven segments of a clock display drawn as blocks of square pixels (2 pixels
thick, full corners), on a 7 x 12 grid — an old desktop player's time display rather than a
segment LCD. Holds the digits, ":", "-", "−" and the space: the display only shows the time
with it.

    pip install fonttools
    python3 tools/build_linamp_digits.py

Original work, under the SIL Open Font License 1.1 like the theme's other fonts.
"""

from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen

TARGET = Path(__file__).resolve().parent.parent / "themes" / "Linamp" / "LinampDigits.ttf"
FAMILY = "Linamp Digits"

PIXEL = 60
COLUMNS, ROWS = 7, 12
DIGIT_ADVANCE = (COLUMNS + 2) * PIXEL
NARROW_ADVANCE = 4 * PIXEL

# Segments: a top, b upper right, c lower right, d bottom, e lower left, f upper left, g middle.
DIGITS = {
    "zero": "abcdef", "one": "bc", "two": "abged", "three": "abgcd", "four": "fgbc",
    "five": "afgcd", "six": "afgedc", "seven": "abc", "eight": "abcdefg", "nine": "abcdfg",
}


def segment_pixels(segments):
    # Rows 0-1 top, 2-4 upper, 5-6 middle, 7-9 lower, 10-11 bottom; columns 0-1, 2-4, 5-6.
    rows = {"top": range(0, 2), "upper": range(2, 5), "middle": range(5, 7),
            "lower": range(7, 10), "bottom": range(10, 12)}
    left, inner, right = range(0, 2), range(2, 5), range(5, 7)
    blocks = []

    def lit(*names):
        return any(name in segments for name in names)

    if lit("a"):
        blocks.append((rows["top"], inner))
    if lit("d"):
        blocks.append((rows["bottom"], inner))
    if lit("g"):
        blocks.append((rows["middle"], inner))
    if lit("f"):
        blocks.append((rows["upper"], left))
    if lit("b"):
        blocks.append((rows["upper"], right))
    if lit("e"):
        blocks.append((rows["lower"], left))
    if lit("c"):
        blocks.append((rows["lower"], right))
    # The corners join whichever segments meet there.
    corners = [
        (rows["top"], left, ("a", "f")), (rows["top"], right, ("a", "b")),
        (rows["middle"], left, ("f", "e", "g")), (rows["middle"], right, ("b", "c", "g")),
        (rows["bottom"], left, ("e", "d")), (rows["bottom"], right, ("c", "d")),
    ]
    for row_range, column_range, names in corners:
        if lit(*names):
            blocks.append((row_range, column_range))
    return {(row, column) for row_range, column_range in blocks
            for row in row_range for column in column_range}


def glyph_of(pixels, left_columns=1):
    pen = TTGlyphPen(None)
    for row, column in sorted(pixels):
        x0 = (column + left_columns) * PIXEL
        y0 = (ROWS - 1 - row) * PIXEL
        pen.moveTo((x0, y0))
        pen.lineTo((x0, y0 + PIXEL))
        pen.lineTo((x0 + PIXEL, y0 + PIXEL))
        pen.lineTo((x0 + PIXEL, y0))
        pen.closePath()
    return pen.glyph()


def main():
    glyphs = {".notdef": TTGlyphPen(None).glyph(), "space": TTGlyphPen(None).glyph()}
    advances = {".notdef": DIGIT_ADVANCE, "space": DIGIT_ADVANCE}
    for name, segments in DIGITS.items():
        glyphs[name] = glyph_of(segment_pixels(segments))
        advances[name] = DIGIT_ADVANCE
    # A clock's 1 (right segments only) left a gap that read as a space ("0: 13"): a stem in
    # the middle with a flag instead.
    glyphs["one"] = glyph_of(
        {(row, column) for row in range(ROWS) for column in (3, 4)}
        | {(row, column) for row in (1, 2) for column in (1, 2)}
    )
    glyphs["colon"] = glyph_of({(row, column) for row in (3, 4, 7, 8) for column in (0, 1)})
    advances["colon"] = NARROW_ADVANCE
    dash = {(row, column) for row in (5, 6) for column in range(0, 5)}
    glyphs["hyphen"] = glyph_of(dash)
    glyphs["minus"] = glyph_of(dash)
    advances["hyphen"] = advances["minus"] = DIGIT_ADVANCE - 2 * PIXEL

    order = list(glyphs)
    cmap = {ord(" "): "space", ord(":"): "colon", ord("-"): "hyphen", 0x2212: "minus"}
    cmap.update({ord(str(i)): name for i, name in enumerate(DIGITS)})

    fb = FontBuilder(1000, isTTF=True)
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs)
    metrics = {}
    for name in order:
        glyph = glyphs[name]
        glyph.recalcBounds(fb.font["glyf"])
        metrics[name] = (advances[name], getattr(glyph, "xMin", 0))
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=860, descent=-140)
    fb.setupNameTable({
        "familyName": FAMILY,
        "styleName": "Regular",
        "uniqueFontIdentifier": f"{FAMILY} Regular",
        "fullName": f"{FAMILY} Regular",
        "psName": "LinampDigits-Regular",
        "version": "Version 1.000",
        "licenseDescription": "This Font Software is licensed under the SIL Open Font License, "
                              "Version 1.1.",
        "licenseInfoURL": "https://openfontlicense.org",
    })
    fb.setupOS2(sTypoAscender=860, sTypoDescender=-140, usWinAscent=860, usWinDescent=140,
                sCapHeight=ROWS * PIXEL, sxHeight=ROWS * PIXEL)
    fb.setupPost()
    fb.save(TARGET)
    print(f"Wrote {TARGET}")


if __name__ == "__main__":
    main()
