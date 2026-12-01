# Builds the bitmap versions of Raidynas Pixel for small displays:
#   dist/RaidynasPixel-11.bdf          – BDF (X11, U8g2 bdfconv, LVGL / embedded converters)
#   embedded/raidynas_pixel.h          – plain C header: glyph table + UTF-8 text drawing
# Rows -2..8 of glifai.py become an 11 px tall cell (9 above the baseline, 2 below).
import os

from glifai import all_glyphs

H = os.path.dirname(os.path.abspath(__file__))
ROWS = range(-2, 9)
ASC, DESC = 9, 2


def rows_of(d):
    return [d[r] for r in ROWS]


def main():
    g = all_glyphs()
    if ' ' not in g:
        g[' '] = {r: '...' for r in ROWS}
    items = sorted(g.items(), key=lambda kv: ord(kv[0]))

    # --- BDF ---
    out = ["STARTFONT 2.1", "FONT -Raidynas-Raidynas Pixel-Medium-R-Normal--11-110-75-75-C-60-ISO10646-1",
           "SIZE 11 75 75", f"FONTBOUNDINGBOX 6 {ASC + DESC} 0 -{DESC}", "STARTPROPERTIES 6",
           'FAMILY_NAME "Raidynas Pixel"', 'COPYRIGHT "Justas, kokybiskasvetaine.lt. SIL Open Font License 1.1"',
           f"FONT_ASCENT {ASC}", f"FONT_DESCENT {DESC}", "PIXEL_SIZE 11", 'CHARSET_REGISTRY "ISO10646"',
           "ENDPROPERTIES", f"CHARS {len(items)}"]
    for ch, d in items:
        rs = rows_of(d)
        w = len(rs[0])
        out += [f"STARTCHAR uni{ord(ch):04X}", f"ENCODING {ord(ch)}", "SWIDTH 545 0", f"DWIDTH {w + 1} 0",
                f"BBX {w} {ASC + DESC} 0 -{DESC}", "BITMAP"]
        for s in rs:
            v = 0
            for j, c in enumerate(s):
                if c == '#':
                    v |= 0x80 >> j
            out.append(f"{v:02X}")
        out.append("ENDCHAR")
    out.append("ENDFONT")
    with open(os.path.join(H, "dist", "RaidynasPixel-11.bdf"), "w", encoding="ascii", newline="\n") as f:
        f.write("\n".join(out) + "\n")

    # --- C header ---
    lines = []
    for ch, d in items:
        rs = rows_of(d)
        w = len(rs[0])
        bits = []
        for s in rs:
            v = 0
            for j, c in enumerate(s):
                if c == '#':
                    v |= 1 << (w - 1 - j)
            bits.append(f"0x{v:02X}")
        name = ch if ch.isprintable() and ch not in "\\'" else ' '
        lines.append(f"    {{0x{ord(ch):04X}, {w}, {{{', '.join(bits)}}}}}, /* {name} */")
    hdr = f"""/*
 * Raidynas Pixel – 5x7 pixel font with every Lithuanian, Latvian and Estonian letter.
 * Bitmap version for small displays (SSD1306, ST7735, e-paper, LED matrices).
 * {len(items)} glyphs, cell 11 px high: {ASC} rows above the baseline, {DESC} below.
 * Row bit (w-1) is the left-most pixel. Draw with rp_draw_text(); you supply the pixel function.
 *
 * SIL Open Font License 1.1 – https://github.com/ello-lithuania/raidynas-pixel
 * Made by Justas – https://kokybiskasvetaine.lt/
 */
#ifndef RAIDYNAS_PIXEL_H
#define RAIDYNAS_PIXEL_H

#include <stdint.h>

#define RP_HEIGHT {ASC + DESC}
#define RP_ASCENT {ASC}

typedef struct {{
    uint16_t cp;            /* Unicode code point */
    uint8_t width;          /* pixels; advance is width + 1 */
    uint8_t rows[RP_HEIGHT];
}} rp_glyph_t;

static const rp_glyph_t rp_glyphs[] = {{
{chr(10).join(lines)}
}};

#define RP_GLYPH_COUNT (sizeof(rp_glyphs) / sizeof(rp_glyphs[0]))

/* Binary search by code point; NULL if the font has no such glyph. */
static inline const rp_glyph_t *rp_find(uint32_t cp) {{
    int lo = 0, hi = (int)RP_GLYPH_COUNT - 1;
    while (lo <= hi) {{
        int mid = (lo + hi) / 2;
        if (rp_glyphs[mid].cp == cp) return &rp_glyphs[mid];
        if (rp_glyphs[mid].cp < cp) lo = mid + 1; else hi = mid - 1;
    }}
    return 0;
}}

/* Decodes one UTF-8 character, advances *s. */
static inline uint32_t rp_utf8_next(const char **s) {{
    const unsigned char *p = (const unsigned char *)*s;
    uint32_t cp = p[0];
    int n = 1;
    if (cp >= 0xF0) {{ cp &= 0x07; n = 4; }}
    else if (cp >= 0xE0) {{ cp &= 0x0F; n = 3; }}
    else if (cp >= 0xC0) {{ cp &= 0x1F; n = 2; }}
    for (int i = 1; i < n && p[i]; i++) cp = (cp << 6) | (p[i] & 0x3F);
    *s += n;
    return cp;
}}

/* Draws UTF-8 text with the top of the cell at y; returns the width in pixels.
   scale = 1, 2, 3 … ; set_pixel(x, y) is your display's pixel function. */
static inline int rp_draw_text(const char *text, int x, int y, int scale,
                               void (*set_pixel)(int x, int y)) {{
    int x0 = x;
    while (*text) {{
        const rp_glyph_t *g = rp_find(rp_utf8_next(&text));
        if (!g) g = rp_find('?');
        for (int r = 0; r < RP_HEIGHT; r++)
            for (int c = 0; c < g->width; c++)
                if (g->rows[r] & (1 << (g->width - 1 - c)))
                    for (int dy = 0; dy < scale; dy++)
                        for (int dx = 0; dx < scale; dx++)
                            set_pixel(x + c * scale + dx, y + r * scale + dy);
        x += (g->width + 1) * scale;
    }}
    return x - x0;
}}

#endif /* RAIDYNAS_PIXEL_H */
"""
    os.makedirs(os.path.join(H, "embedded"), exist_ok=True)
    with open(os.path.join(H, "embedded", "raidynas_pixel.h"), "w", encoding="utf-8", newline="\n") as f:
        f.write(hdr)
    print("glyphs", len(items))


if __name__ == "__main__":
    main()
