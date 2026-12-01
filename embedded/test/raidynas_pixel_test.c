/* Smoke test for raidynas_pixel.h: glyph table, lookup, UTF-8 decoding and scaling. */
#include <stdio.h>
#include "raidynas_pixel.h"

static int count;
static void px(int x, int y) { (void)x; (void)y; count++; }

int main(void) {
    int w, w2, n1;
    if (RP_GLYPH_COUNT != 147) { printf("expected 147 glyphs, got %d\n", (int)RP_GLYPH_COUNT); return 1; }
    if (!rp_find(0x0161) || !rp_find(0x20AC) || !rp_find(0x201E)) { puts("missing š, € or „"); return 2; }
    if (rp_find(0x4E2D)) { puts("unexpected CJK glyph"); return 3; }
    w = rp_draw_text("\xC4\x84\xC5\xBEuolas", 0, 0, 1, px); /* "Ąžuolas" */
    n1 = count;
    if (w <= 0 || n1 == 0) { puts("nothing drawn"); return 4; }
    count = 0;
    w2 = rp_draw_text("\xC4\x84\xC5\xBEuolas", 0, 0, 2, px);
    if (w2 != 2 * w || count != 4 * n1) { puts("scale 2 mismatch"); return 5; }
    puts("ok");
    return 0;
}
