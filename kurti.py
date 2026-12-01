"""Builds Raidynas Pixel (TTF + OTF-less WOFF2-free TTF only) and a specimen PNG.

python -X utf8 kurti.py  ->  dist/RaidynasPixel-Regular.ttf, dist/specimen.png
"""
import os
import sys
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.agl import UV2AGL

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glifai import all_glyphs  # noqa: E402

U = 100            # one pixel in font units
UPM = 1000
ASC, DESC = 9 * U, 2 * U
VERSION = '1.000'
FAMILY = 'Raidynas Pixel'
DESIGNER = 'Justas'
URL = 'https://kokybiskasvetaine.lt/'
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, 'dist')


def glyph_name(ch):
    cp = ord(ch)
    if ch == ' ':
        return 'space'
    return UV2AGL.get(cp, 'uni%04X' % cp)


def outline(rows):
    """rows: dict row(-2..8) -> string. One rectangle per horizontal run."""
    pen = TTGlyphPen(None)
    for r, s in rows.items():
        y0 = (6 - r) * U
        x = 0
        while x < len(s):
            if s[x] == '#':
                start = x
                while x < len(s) and s[x] == '#':
                    x += 1
                x0, x1, y1 = start * U, x * U, y0 + U
                # clockwise contour (TrueType outer contour)
                pen.moveTo((x0, y0))
                pen.lineTo((x0, y1))
                pen.lineTo((x1, y1))
                pen.lineTo((x1, y0))
                pen.closePath()
            else:
                x += 1
    return pen.glyph()


def build():
    glyphs = all_glyphs()
    order = ['.notdef'] + [glyph_name(c) for c in glyphs]
    cmap = {ord(c): glyph_name(c) for c in glyphs}
    fb = FontBuilder(UPM, isTTF=True)
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap(cmap)

    notdef = TTGlyphPen(None)
    for (x0, y0, x1, y1) in [(0, 0, 500, 700)]:
        notdef.moveTo((x0, y0)); notdef.lineTo((x0, y1)); notdef.lineTo((x1, y1)); notdef.lineTo((x1, y0)); notdef.closePath()
        notdef.moveTo((100, 100)); notdef.lineTo((400, 100)); notdef.lineTo((400, 600)); notdef.lineTo((100, 600)); notdef.closePath()
    tt = {'.notdef': notdef.glyph()}
    metrics = {'.notdef': (600, 0)}
    for c, rows in glyphs.items():
        n = glyph_name(c)
        tt[n] = outline(rows)
        w = len(rows[0])
        metrics[n] = ((w + 1) * U, 0)
    fb.setupGlyf(tt)
    # left side bearing = xMin of each glyph
    hm = {}
    for n, (adv, _) in metrics.items():
        g = fb.font['glyf'][n]
        g.recalcBounds(fb.font['glyf'])
        hm[n] = (adv, getattr(g, 'xMin', 0) if g.numberOfContours else 0)
    fb.setupHorizontalMetrics(hm)
    fb.setupHorizontalHeader(ascent=ASC, descent=-DESC, lineGap=U)
    fb.setupNameTable({
        'copyright': 'Copyright 2026 Justas (https://kokybiskasvetaine.lt/)',
        'familyName': FAMILY,
        'styleName': 'Regular',
        'uniqueFontIdentifier': 'RaidynasPixel-Regular;' + VERSION,
        'fullName': FAMILY + ' Regular',
        'version': 'Version ' + VERSION,
        'psName': 'RaidynasPixel-Regular',
        'manufacturer': 'KokybiskaSvetaine.lt',
        'designer': DESIGNER,
        'description': '5x7 pixel font with every Lithuanian, Latvian and Estonian letter.',
        'vendorURL': URL,
        'designerURL': URL,
        'licenseDescription': 'This Font Software is licensed under the SIL Open Font License, Version 1.1.',
        'licenseInfoURL': 'https://openfontlicense.org',
    })
    fb.setupOS2(sTypoAscender=ASC, sTypoDescender=-DESC, sTypoLineGap=U,
                usWinAscent=ASC, usWinDescent=DESC, sxHeight=5 * U, sCapHeight=7 * U,
                achVendID='KSV ', fsType=0, usWeightClass=400)
    fb.setupPost(isFixedPitch=0, underlinePosition=-U, underlineThickness=U)
    fb.setupHead(unitsPerEm=UPM, fontRevision=float(VERSION))
    os.makedirs(DIST, exist_ok=True)
    path = os.path.join(DIST, 'RaidynasPixel-Regular.ttf')
    fb.save(path)
    return path, glyphs


SPECIMEN = [
    ('Raidynas Pixel', 6),
    ('', 2),
    ('AĄBCČDEĘĖFGHIĮYJKLMNOPRSŠTUŲŪVZŽ', 3),
    ('aąbcčdeęėfghiįyjklmnoprsštuųūvzž', 3),
    ('ĀĒĪĢĶĻŅ āēīģķļņ  ÄÖÕÜ äöõü', 3),
    ('0123456789 €„“”–—!?#%&*()[]{}<>@', 3),
    ('', 2),
    ('Įlinkdama fechtuotojo špaga sublykčiojusi', 3),
    ('pragręžė apvalų arbūzą.', 3),
    ('Glāžšķūņa rūķīši dzērumā čiepj Baha', 3),
    ('koncertflīģeļu vākus.', 3),
    ('Põdur Zagrebi tšellomängija-följetonist', 3),
    ('Ciqo külmetas kehvas garaažis.', 3),
    ('', 2),
    ('5x7 · OFL 1.1 · by Justas – kokybiskasvetaine.lt', 2),
]


def specimen(glyphs):
    from PIL import Image, ImageDraw
    pad = 40
    lines = []
    for text, scale in SPECIMEN:
        w = sum((len(glyphs.get(c, glyphs['?'])[0]) + 1) for c in text) * scale
        lines.append((text, scale, w))
    W = max(l[2] for l in lines) + pad * 2
    H = pad * 2 + sum(13 * s for _, s, _ in lines)
    img = Image.new('RGB', (W, H), (246, 241, 231))
    d = ImageDraw.Draw(img)
    ink = (34, 34, 34)
    y = pad
    for text, s, _ in lines:
        x = pad
        for c in text:
            rows = glyphs.get(c, glyphs['?'])
            for r, row in rows.items():
                for j, px in enumerate(row):
                    if px == '#':
                        d.rectangle([x + j * s, y + (r + 2) * s, x + (j + 1) * s - 1, y + (r + 3) * s - 1], fill=ink)
            x += (len(rows[0]) + 1) * s
        y += 13 * s
    out = os.path.join(DIST, 'specimen.png')
    img.save(out)
    return out


if __name__ == '__main__':
    p, g = build()
    print(p, len(g), 'glyphs')
    print(specimen(g))
