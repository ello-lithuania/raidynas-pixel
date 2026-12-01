# Raidynas Pixel

A 5×7 pixel font with every letter of the Lithuanian, Latvian and Estonian alphabets –
ą č ę ė į š ų ū ž, ā ē ī ģ ķ ļ ņ, ä ö õ ü – plus ASCII, € and the „Lithuanian“ quotes.
Made for games, terminals, small screens and retro UI where most pixel fonts drop the Baltic letters.

- Grid: 5×7 (capitals and digits), x-height 5, descenders 2, accents above capitals.
- Use at multiples of 11 px (11, 22, 33 …) for crisp pixels.
- 147 glyphs, TrueType.

![Specimen](dist/specimen.png)

## Download

[RaidynasPixel.zip](dist/RaidynasPixel.zip) – TTF, licence and readme. Single file: [RaidynasPixel-Regular.ttf](dist/RaidynasPixel-Regular.ttf).

## Tiny displays (Arduino, ESP32, e-paper)

![Raidynas Pixel on a 128×64 OLED](dist/oled-128x64.png)

- [`embedded/raidynas_pixel.h`](embedded/raidynas_pixel.h) – one C header, no dependencies: all 147 glyphs as 11-row bitmaps, a UTF-8 decoder and `rp_draw_text(text, x, y, scale, set_pixel)`. Pass your display's pixel function and Lithuanian, Latvian and Estonian text just works.
- [`embedded/examples/ssd1306`](embedded/examples/ssd1306/ssd1306.ino) – Adafruit SSD1306 example (copy the header into the sketch folder).
- [`dist/RaidynasPixel-11.bdf`](dist/RaidynasPixel-11.bdf) – BDF for X11 and embedded font converters. For U8g2:

```sh
bdfconv -f 1 -m '32-382,8364' -n u8g2_font_raidynas_pixel_tf -o raidynas_pixel_u8g2.h dist/RaidynasPixel-11.bdf
```

With Bazel (Bazel Central Registry):

```starlark
# MODULE.bazel
bazel_dep(name = "raidynas_pixel", version = "1.1.0")

# BUILD.bazel
cc_binary(name = "clock", srcs = ["clock.c"], deps = ["@raidynas_pixel"])
```

The cell is 11 px high: 9 rows above the baseline (accents on capitals sit in rows 1–2), 2 below. `python embedded.py` rebuilds both files from `glifai.py`.

## Build from source

Glyphs are drawn as 5×7 bitmaps in `glifai.py`; `kurti.py` builds the TTF and the specimen with [fontTools](https://github.com/fonttools/fonttools):

```sh
pip install fonttools pillow
python kurti.py
```

## Licence

SIL Open Font License 1.1 – free for personal and commercial use, see `OFL.txt`.

Made by Justas – [kokybiskasvetaine.lt](https://kokybiskasvetaine.lt/)
