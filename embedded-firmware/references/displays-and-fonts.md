# Displays and fonts

How to drive HUB75 LED panels from an ESP32, generate bitmap fonts for non-Latin scripts, lay out UTF-8 text on a small pixel display, and where to start with OLED, TFT and e-paper. The patterns come from the reference design described at the top of `architecture.md`; the font generator is `scripts/make_font.py`.

## 1. HUB75 panels: hardware facts to settle first

HUB75 panels are rows of shift registers multiplexed by address lines. Before writing code, get these facts from the seller or the panel's back side and record them in the README:

- **Size and scan.** The reference design supports 64×32 panels at 1/16 scan (address lines A to D; E unused, `PIN_HUB_E -1`). Many outdoor P4 and P5 modules of the same size are 1/8 scan and need a different pixel mapping; the library's virtual-panel helpers cover some of these, so check its examples for the exact scan type before promising support.
- **Driver IC.** Plain shift-register drivers (ICN2037 and similar) work with the default setting. FM6124, FM6126A, ICN2038S and MBI5124 panels need the library's driver-specific initialisation. Make the driver a setting (the reference design stores it in the settings record and offers it on the web page) and apply it at the next restart, because it is used in `begin()`.
- **Logic level.** Panels expect 5 V logic. Put 74HCT245 buffers between the ESP32 and the HUB75 connector (the reference design does), with small series resistors (33 Ω) on CLK and LAT.
- **Blanking at boot.** Pull the panel's OE line to "dark" with a resistor so the panel shows nothing until the driver starts.
- **Connector.** The board plugs into the panel's input connector (often labelled PUT_IN or IN), not the output used for chaining.
- **Power.** A 64×32 panel at full white draws several amperes at 5 V (budget about 4 A for a P4 module and measure). Feed it from its own converter, never from the logic regulator, and keep it off the hold-up capacitor.
- **GPIO choice.** On ESP32-S3 modules with 1.8 V flash and PSRAM (part numbers ending in V), GPIO47 and 48 run at 1.8 V, which breaks a HUB75 clock placed there. A pin map with the HUB75 clock on GPIO47 therefore assumes a 3.3 V module; say so in `config.h`.

## 2. Configure ESP32-HUB75-MatrixPanel-DMA

Use the "ESP32 HUB75 LED MATRIX PANEL DMA Display" library (mrcodetastic, version 3.x, header `ESP32-HUB75-MatrixPanel-I2S-DMA.h`). It refreshes the panel by DMA without CPU load and builds on Adafruit GFX by default, so GFX drawing primitives are available.

```cpp
static MatrixPanel_I2S_DMA* dma = nullptr;

bool displayBegin() {
  HUB75_I2S_CFG::i2s_pins pins = {PIN_HUB_R1, PIN_HUB_G1, PIN_HUB_B1, PIN_HUB_R2, PIN_HUB_G2, PIN_HUB_B2,
                                  PIN_HUB_A, PIN_HUB_B, PIN_HUB_C, PIN_HUB_D, PIN_HUB_E,
                                  PIN_HUB_LAT, PIN_HUB_OE, PIN_HUB_CLK};
  HUB75_I2S_CFG cfg(PANEL_W, PANEL_H, 1, pins);      // width, height, panels in the chain
  cfg.double_buff = true;                            // draw off-screen, swap with flipDMABuffer()
  cfg.clkphase = false;
  cfg.i2sspeed = HUB75_I2S_CFG::HZ_10M;
  switch (gSet.panelDriver) {
    case DRV_FM6126A: cfg.driver = HUB75_I2S_CFG::FM6126A; break;
    case DRV_FM6124:  cfg.driver = HUB75_I2S_CFG::FM6124;  break;
    default:          cfg.driver = HUB75_I2S_CFG::SHIFTREG; break;
  }
  dma = new MatrixPanel_I2S_DMA(cfg);
  if (!dma->begin()) { delete dma; dma = nullptr; return false; }   // report, do not halt
  dma->setBrightness8(128);
  dma->clearScreen(); dma->flipDMABuffer(); dma->clearScreen();     // both buffers blank
  return true;
}
```

Settings to know:

- `double_buff`: two frame buffers. Draw the whole frame into the back buffer, then `flipDMABuffer()`. No tearing or half-drawn frames; costs twice the buffer memory.
- `clkphase`: some panels show the image shifted by one column with the default clock phase; the reference design uses `false`. Try the other value if the first column is wrong.
- `i2sspeed`: the output clock. Lower it for long ribbon cables or ghosting, raise it for a higher refresh rate.
- `driver`: see section 1.
- If `begin()` fails (wrong pins, not enough DMA memory), the reference design leaves `dma` null and the display task idles. The rest of the machine keeps working.

## 3. The render task

Render on its own task on the core that does not run the control loop (core 1 in the reference design), at a fixed frame rate:

```cpp
void displayTask(void*) {
  esp_task_wdt_add(NULL);
  char title[48]; uint32_t lastCopy = 0, lastBright = 0; uint8_t curBright = 0;
  for (;;) {
    esp_task_wdt_reset();
    uint32_t now = millis();
    if (!dma) { vTaskDelay(pdMS_TO_TICKS(1000)); continue; }
    Status s; statusGet(s);                                   // snapshot from the control task
    if (lastCopy == 0 || now - lastCopy > 300) {              // texts change rarely: copy under the lock
      settingsLock(); memcpy(title, gSet.title, sizeof(title)); settingsUnlock();
      lastCopy = now;
    }
    if (now - lastBright > 500) {
      uint8_t pct = gSet.brightness > BRIGHT_CAP_PCT ? BRIGHT_CAP_PCT : gSet.brightness;
      uint8_t b8 = (uint8_t)(pct * 255 / 100);
      if (b8 != curBright) { dma->setBrightness8(b8); curBright = b8; }   // only on change
      lastBright = now;
    }
    dma->clearScreen();
    bool blink = (now / 500) & 1;
    switch (s.state) { /* one screen per state, see below */ }
    dma->flipDMABuffer();
    vTaskDelay(pdMS_TO_TICKS(40));                            // 25 frames per second
  }
}
```

Rules:

- Draw only from the snapshot and local copies of settings. Never hold the settings lock while drawing.
- Write one screen per state in a `switch`, including the abnormal states (power fail with the measured voltage, out of service, updating). An installer reads the panel before anything else.
- Derive blinking and scrolling from `millis()` (`(now / 500) & 1`), not from frame counters, so speed does not depend on frame rate.
- Use a small status indicator for background conditions (the reference design lights the top-right pixel while the hotspot is on).
- Cap brightness in firmware (`BRIGHT_CAP_PCT`) to keep full-white current inside the panel converter's rating. One board caps at 90 % for a 5 A converter, a smaller one at 60 % for a 3 A converter. Measure the current at full white at the cap and adjust; record the measurement in the README.
- Treat colours as settings where operators care (the reference design stores one 0xRRGGBB colour per mode and converts with `color565()`).

## 4. Bitmap fonts for non-Latin scripts

Built-in GFX fonts work on single bytes and cannot render UTF-8 text such as Georgian, Armenian or Cyrillic. Generate a bitmap font from a TTF instead, and draw it pixel by pixel.

The data format (a header generated by `scripts/make_font.py`, never edited by hand):

```cpp
typedef struct { uint32_t cp; uint32_t off; uint8_t w, h, adv; int8_t xo, yo; } BitmapGlyph;
typedef struct { const uint8_t* bmp; const BitmapGlyph* g; uint16_t n; int8_t ascent, descent; } BitmapFont;
// FONT_S_bmp[]: glyph bitmaps, 1 bit per pixel, MSB first, rows packed continuously per glyph
// FONT_S_glyphs[]: sorted by code point, so lookup is a binary search
// static const BitmapFont FONT_S = { FONT_S_bmp, FONT_S_glyphs, count, ascent, descent };
```

- `cp`: Unicode code point. `off`: byte offset of the glyph's bitmap. `w`, `h`: bitmap size. `adv`: horizontal advance. `xo`, `yo`: offset of the bitmap's top-left corner from the pen position on the baseline (`yo` negative = above the baseline).

`scripts/make_font.py` produces it, one font per call:

```sh
python3 scripts/make_font.py --font DejaVuSans-Bold.ttf --size 10 --name FONT_S --chars ascii,U+10D0-U+10F0 \
    --chars "₾·°" --fallback FreeSansBold.ttf --fallback-size 8 -o font_s.h --preview font_s.png --sample "12:30 ₾"
```


1. It renders each character with Pillow at a given pixel size with anti-aliasing off (`ImageDraw.fontmode = "1"`), anchored on the baseline, and crops to the bounding box.
2. It packs the bits MSB first and records offset, size, advance and offsets.
3. Characters missing from the main TTF come from a fallback TTF (the reference design takes the Lari sign ₾ from FreeSans because DejaVu lacks it); it checks coverage with fontTools.
4. It writes the header with one bitmap array, one glyph table and one font struct, and a comment naming the font (`--credit` adds its licence). The two typedefs are guarded, so the headers of several sizes can be included together.
5. With `--preview` it draws a sample string from the generated bitmaps, magnified, to judge legibility.

The reference design defines three fonts: `FONT_S` (DejaVu Sans Bold 10 px, ASCII + Georgian + ₾ · °), `FONT_M` (13 px, same set) and `FONT_L` (DejaVu Sans Condensed Bold 20 px, digits, colon, minus and space only, for the clock). Limiting the large font to the characters it needs keeps flash use small.

To adapt the generator to another project:

- Change the character lists: for example Cyrillic U+0410 to U+044F plus Ё/ё (U+0401, U+0451), Armenian U+0531 to U+0587, Greek U+0391 to U+03C9. Add currency signs and symbols the product shows.
- Point `--font` at a font that covers the script (Noto Sans families cover most scripts). Keep a `--fallback` for symbols. `--text-file` takes the characters from the product's own strings.
- Pick sizes by looking at the preview: 1-bit rendering makes some sizes look broken and the next size up clean. Fix a broken glyph by choosing another size or font for it, never by editing the generated header.
- Install the dependencies: `pip install pillow fonttools`. Pillow renders; fontTools lets the script report characters the font lacks (`--strict` fails on them).
- Record the font licences in the generated header (`--credit`) and the README. DejaVu uses the Bitstream Vera licence; GNU FreeFont is GPL with a font exception.
- Regenerate and commit the header together with the preview image whenever the character set changes.

## 5. UTF-8 text handling

Decode UTF-8 to code points on the fly, look up each glyph, and fall back to `?` for anything missing:

```cpp
static uint32_t nextCp(const char*& s) {
  uint8_t c = (uint8_t)*s;
  if (!c) return 0;
  uint32_t cp; int extra;
  if (c < 0x80)      { cp = c; extra = 0; }
  else if (c < 0xE0) { cp = c & 0x1F; extra = 1; }
  else if (c < 0xF0) { cp = c & 0x0F; extra = 2; }
  else               { cp = c & 0x07; extra = 3; }
  s++;
  while (extra-- > 0) {
    if (((uint8_t)*s & 0xC0) != 0x80) return '?';   // malformed sequence
    cp = (cp << 6) | ((uint8_t)*s & 0x3F);
    s++;
  }
  return cp;
}

static const Glyph* findGlyph(const Font& f, uint32_t cp) {
  int lo = 0, hi = f.n - 1;
  while (lo <= hi) {
    int mid = (lo + hi) / 2;
    if (f.g[mid].cp == cp) return &f.g[mid];
    if (f.g[mid].cp < cp) lo = mid + 1; else hi = mid - 1;
  }
  return cp == '?' ? nullptr : findGlyph(f, '?');
}
```

Size buffers in bytes, not characters. A Georgian letter takes 3 bytes in UTF-8, so the reference design's 48-byte mode names hold 15 letters plus the terminator, and the web form uses `maxlength="15"`. When copying user text into a fixed buffer, never cut a multi-byte sequence in half (a copy helper that steps back to the last complete character). Store default texts in the source as UTF-8 literals; make sure the source files are saved as UTF-8.

## 6. Text layout on a small panel

Draw relative to a baseline, clip every pixel to the panel, and measure before placing:

```cpp
static void drawText(const Font& f, int x, int baseline, const char* s, uint16_t color) {
  uint32_t cp;
  while ((cp = nextCp(s)) != 0) {
    const Glyph* g = findGlyph(f, cp);
    if (!g) continue;
    if (x > PANEL_W) break;
    if (x + g->adv >= 0) {
      for (int yy = 0; yy < g->h; yy++) {
        int py = baseline + g->yo + yy;
        if (py < 0 || py >= PANEL_H) continue;
        for (int xx = 0; xx < g->w; xx++) {
          uint32_t bit = (uint32_t)yy * g->w + xx;
          int px = x + g->xo + xx;
          if ((f.bmp[g->off + (bit >> 3)] & (0x80 >> (bit & 7))) && px >= 0 && px < PANEL_W)
            dma->drawPixel(px, py, color);
        }
      }
    }
    x += g->adv;
  }
}

// centred if it fits, otherwise scrolls right to left at 25 px/s
static void drawLine(const Font& f, int baseline, const char* s, uint16_t color, uint32_t now) {
  int w = textWidth(f, s);
  int x = (w <= PANEL_W) ? (PANEL_W - w) / 2 : PANEL_W - (int)((now / 40) % (w + PANEL_W + 12));
  drawText(f, x, baseline, s, color);
}
```

Layout rules from the reference design:

- Plan each screen on a pixel grid: on a 32-px panel, two lines sit on baselines 9 and 28 (small over medium) or 12 and 29 (medium over medium); a large clock sits on baseline 17 with a small line on 29.
- Centre text that fits; scroll text that does not. Users can type texts longer than the panel, so every line must cope with any length.
- Keep numbers from jumping: draw a clock as hours, colon and minutes at fixed positions computed once, and leave the colon's space empty when it blinks off. The reference design's v1.1 changelog lists "clock digits no longer shift when the colon blinks" as a fix, and a host test checks that only colon pixels differ between the two frames.
- Show a placeholder (`--:--`) instead of a wrong value when the data is not valid (clock never set).
- Blink to draw attention (low balance, pause), and change colour with meaning (red for low or fault, amber for waiting).

## 7. Test display code on the host

A display test that includes `shared.cpp` and `display.cpp` directly can call their `static` functions; it mocks the panel class with a 64×32 array:

- `drawPixel()` in the mock reports any out-of-bounds coordinate, which catches clipping bugs.
- A coverage check walks every text the firmware can show (defaults, menu labels, fixed strings) through `nextCp()` and `findGlyph()` and fails if a code point falls back to `?`. Run it after every font regeneration and after changing default texts.
- Formatting functions (money, menu values) are checked against expected strings, including the currency sign.
- The fixed-clock test renders the clock twice and compares frames.

Build it with `g++ -std=gnu++17 -Imock -I.. test_display.cpp -o test_display` from the `tests/` folder (see `testing-and-release.md`).

## 8. Other display types

Use these as starting points; verify library APIs against their current documentation.

- **I2C OLED (SSD1306, SH1106, 128×64):** U8g2 or Adafruit_SSD1306. A full-frame update moves about 1 KB over I2C, around 25 ms at 400 kHz. If the OLED shares the bus with FRAM and expanders, take the bus mutex per transfer and keep the frame rate low, or put it on the ESP32-S3's second I2C controller (`Wire1`) with its own pins. U8g2 offers `drawUTF8()` and Unifont-based fonts covering many scripts.
- **SPI TFT (ST7789, ILI9341 and similar):** TFT_eSPI (pins set in its setup header) or LovyanGFX. Use DMA transfers and off-screen sprites for flicker-free updates. For non-Latin text, use the library's Unicode font support (for example TFT_eSPI smooth fonts) or the generated bitmap font approach above, drawn through the library's pixel or bitmap functions.
- **E-paper:** GxEPD2. Full refreshes take seconds and flash the screen; use partial refresh for changing values and a full refresh periodically to clear ghosting. Design screens for infrequent updates.
- **Character LCD (HD44780 with a PCF8574 I2C backpack):** cheap and readable, but limited to the controller's built-in character set plus eight custom glyphs, so not suitable for full non-Latin scripts.

Whatever the display, keep the same structure: one render task, a snapshot as input, one screen per state, text that copes with any length, and host tests for formatting and font coverage.
