// Raidynas Pixel on a 128x64 SSD1306 OLED (Arduino, ESP32, RP2040).
// Copy ../../raidynas_pixel.h into this sketch folder, then build.
#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include "raidynas_pixel.h"

Adafruit_SSD1306 display(128, 64, &Wire, -1);

static void px(int x, int y) { display.drawPixel(x, y, SSD1306_WHITE); }

void setup() {
  display.begin(SSD1306_SWITCHCAPVCC, 0x3C);
  display.clearDisplay();
  rp_draw_text("Labas, pasauli!", 0, 0, 1, px);
  rp_draw_text("Ąžuolas, ūkis, šešėlis", 0, 13, 1, px);
  rp_draw_text("Rīga, Tallinn, õhtu", 0, 26, 1, px);
  rp_draw_text("€ 12,50", 0, 41, 2, px);
  display.display();
}

void loop() {}
