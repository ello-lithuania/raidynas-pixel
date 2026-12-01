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

## Build from source

Glyphs are drawn as 5×7 bitmaps in `glifai.py`; `kurti.py` builds the TTF and the specimen with [fontTools](https://github.com/fonttools/fonttools):

```sh
pip install fonttools pillow
python kurti.py
```

## Licence

SIL Open Font License 1.1 – free for personal and commercial use, see `OFL.txt`.

Made by Justas – [kokybiskasvetaine.lt](https://kokybiskasvetaine.lt/)
