# Displays

Use this file when you choose a display, wire it to a microcontroller, size its power and memory, or pick a driver library. It covers character LCDs, monochrome graphic LCDs, OLEDs, colour TFTs (SPI, parallel, RGB, MIPI), e-paper, 7-segment and matrix LEDs, addressable LEDs used as displays, smart serial displays and VFDs. HUB75 panels, the render-task structure and custom bitmap fonts are in `embedded-firmware/references/displays-and-fonts.md`; do not repeat them. Level-shifter circuits are in `electronics-fundamentals/references/digital-interfaces.md`, transistor switches in `electronics-fundamentals/references/semiconductors.md`, ESP32-S3 pin limits in `pcb-design/references/esp32-hardware.md`, MCU RAM budgets in `microcontrollers/references/mcu-selection.md`.

Markers: **(common practice)** widely used without an authoritative source; **(unverified: reason)** not checked in a primary document, with the reason; **(computed)** arithmetic from cited values.

## Quick rules

- Choose by content, viewing conditions and power budget first (section 1), then controller, then library.
- Check each logic pin's supply: TFT, OLED and e-paper controllers use 3.3 V I/O or less; HD44780 and ST7920 modules, MAX7219, HT16K33 and WS2812B are usually 5 V. Level-shift between domains.
- A 5 V HD44780 module on 3.3 V shows faint or no characters. Buy the 3.3 V version or generate a negative contrast voltage.
- PCF8574 backpacks answer at 0x20-0x27, PCF8574A at 0x38-0x3F. Scan the bus; the PCF8574 is specified for 100 kHz.
- An SSD1306 frame is 1024 bytes, about 23 ms over 400 kHz I2C (computed). Use SPI above about 20 fps.
- SH1106 has 132-column RAM (128-pixel panels start at column 2) and no horizontal addressing. Use an SH1106 driver.
- Avoid static bright content on OLEDs: dim, blank after inactivity, shift content.
- Frame time = width x height x bits per pixel / SPI clock. 240 x 320 RGB565 at 40 MHz = 30.7 ms (computed).
- On ESP32 put display SPI on IO_MUX pins for clocks above 40 MHz; through the GPIO matrix, reads and full-duplex transfers are limited to about 26.6 MHz.
- Switch TFT backlights with a transistor and PWM them at 5-25 kHz (common practice).
- Frame buffer bytes = width x height x bpp / 8. If it does not fit, use partial buffers.
- RGB panels on ESP32-S3: frame buffer in PSRAM, bounce buffers, restart-in-VSYNC enabled.
- E-paper: full refresh after several partials, sleep after every update, 0-50 °C for typical panels.
- Multiplexed LEDs: peak segment current = average x digits; each digit common through a transistor.
- MAX7219 and WS2812B need 3.5 V high level at 5 V: buffer 3.3 V MCU outputs with a 5 V AHCT/HCT gate.
- XPT2046 resistive touch shares the TFT SPI bus at about 2 MHz with its own CS; FT6206 and GT911 use I2C plus INT and RST.
- GT911 address: INT low at reset gives 0x5D, high gives 0x14.
- "SCL/SDA" on 7- and 8-pin SPI TFT modules are SPI clock and MOSI, not I2C (common practice).

## 1. Display selection

| Type | Sizes, resolution | Interface | Strengths and limits | Use for |
|---|---|---|---|---|
| HD44780 character LCD | 16x2, 20x4 | 4-bit parallel or I2C backpack | Cheap, readable; fixed character set | Menus, status, industrial boxes |
| ST7920 graphic LCD | 128 x 64 | Parallel or serial | Cheap large mono graphics; slow serial | Simple graphic UIs |
| PCD8544 (Nokia 5110) | 84 x 48 | SPI | Microamp logic; low contrast | Hobby, very low power |
| Mono OLED (SSD1306, SH1106, SSD1309) | 0.91-2.42", 128 x 32 / 64 | I2C or SPI | High contrast; burn-in, weak in sun | Small status screens |
| Colour or grey OLED (SSD1351, SSD1327) | 128 x 128 | SPI | Excellent contrast | Small premium UIs |
| SPI TFT (ST7735, ST7789, ILI9341, GC9A01) | 0.96-3.2", to 320 x 240 | SPI, parallel | Colour, cheap; backlight power | General colour UI |
| Larger TFT (ILI9488, ST7796) | 3.5-4", 480 x 320 | SPI, parallel | Big; SPI frame rate low | Larger MCU UI |
| RGB / MIPI DSI panel | 4.3-10", 480 x 272 to 1024 x 600+ | RGB, DSI | Smooth graphics; needs PSRAM | ESP32-S3 / P4 HMIs with LVGL |
| E-paper | 1.54-13.3" | SPI + BUSY | Sunlight readable, zero hold power; slow | Battery labels, signage |
| 7-segment LED | 1-8 digits | Direct, MAX7219, TM1637, HT16K33 | Bright, wide angle | Numbers, clocks, counters |
| Matrix / addressable LED | 8 x 8 upward | MAX7219, HT16K33, WS2812B | Bright; high current | Signs, effects |
| Smart display (Nextion, CYD) | 2.4-7" | UART, or self-contained ESP32 | Fast to prototype | Offloading UI |
| VFD | Character or graphic | Module-specific | Very bright; HV supply | Retro, high visibility |

Rule of thumb (common practice): months on a battery or outdoor use means e-paper or reflective LCD; numbers read at a distance mean 7-segment LED; a menu on a mains box means HD44780 or a small TFT; touch plus graphics means a TFT with LVGL.

## 2. Character LCDs (HD44780 and compatibles)

### 2.1 Controller facts (HD44780U datasheet)

| Parameter | Value |
|---|---|
| VCC | 2.7-5.5 V |
| LCD drive VCC - V5 | 3.0-11.0 V |
| Clear, return home | 1.52 ms at 270 kHz |
| Other instructions | 37 µs |
| DDRAM / CGRAM | 80 characters / 8 custom 5 x 8 glyphs |
| VIH at 5 V | 2.2 V minimum (except OSC1) |

A 3.3 V MCU can therefore write to a 5 V module. Never read (R/W high): the module would drive 5 V into your pins. Tie R/W to GND and use delays instead of the busy flag (common practice).

Row addresses: row 0 at 0x00, row 1 at 0x40; on a 20x4, row 2 starts at 0x14 and row 3 at 0x54 (computed: rows 2 and 3 continue rows 0 and 1 after 20 characters). ROM A00 is Japanese, A02 European with Cyrillic; other scripts need the 8 CGRAM glyphs, so HD44780 cannot show full non-Latin scripts.

### 2.2 Wiring in 4-bit mode

Pins: 1 VSS (GND), 2 VDD, 3 V0 (contrast), 4 RS, 5 R/W (GND), 6 E, 11-14 D4-D7, 15 A (LED+), 16 K (LED-); D0-D3 unconnected.

Initialisation (datasheet): wait more than 15 ms after VCC reaches 4.5 V (40 ms after 2.7 V); send nibble 0x3, wait more than 4.1 ms; 0x3, wait more than 100 µs; 0x3; then 0x2 for 4-bit; then function set, display off, clear, entry mode. Afterwards send every byte as two nibbles, high first.

### 2.3 Contrast, supply and backlight

- Contrast: 10 kΩ pot between VDD and GND, wiper to V0; a 5 V module usually wants V0 near 0.3-1 V at room temperature (common practice). Contrast drifts with temperature; keep it adjustable.
- At 3.3 V a 5 V module cannot reach its drive voltage. Use a 3.3 V module (it has a negative-voltage generator) or a charge-pump inverter on V0 (common practice).
- Backlight: many modules already carry a series resistor; check. Worked example (computed): white LED, Vf 3.2 V at 20 mA, 5 V supply: R = (5.0 - 3.2) / 0.020 = 90 Ω, use 91 Ω, 36 mW. Yellow-green arrays can exceed 100 mA: Newhaven's NHD-0216K1Z-FL-YBW backlight draws 130 mA typical, 156 mA maximum at 5 V, against 32 mA typical for the white NSW version. Switch those with a transistor.

### 2.4 PCF8574 I2C backpacks

| Expander | 7-bit addresses | Usual backpack default |
|---|---|---|
| PCF8574(T) | 0x20-0x27 (0100 A2 A1 A0) | 0x27 (common practice) |
| PCF8574A(T) | 0x38-0x3F (0111 A2 A1 A0) | 0x3F (common practice) |

- TI specifies 100 kHz. Many backpacks run at 400 kHz, outside the datasheet; test before relying on it.
- Supply 2.5-6 V; ports sink 25 mA but source only a 30-310 µA pull-up, so the backlight is switched by a transistor on one bit.
- Usual mapping P0 RS, P1 R/W, P2 E, P3 backlight, P4-P7 D4-D7 (common practice). Some boards differ; check continuity or try the library's alternative maps.
- 5 V backpacks pull SDA/SCL up to 5 V. With a 3.3 V MCU remove those pull-ups and use a BSS138 or PCA9306 shifter; at 5 V the expander needs a high level of at least 0.7 x VCC = 3.5 V (TI recommended operating conditions; computed at 5 V).
- Each character costs several I2C writes; rewrite only changed characters (common practice).

## 3. Monochrome graphic LCDs

**ST7920 (128 x 64 "12864").** PSB = 1 selects 8/4-bit parallel, PSB = 0 serial: RS becomes CS (active high), R/W becomes SID, E becomes SCLK; serial is write-only. Minimum cycle 400 ns at 4.5 V (about 2.5 MHz) and 600 ns at 2.7 V (about 1.67 MHz) (computed). VDD 2.7-5.5 V, but most modules are 5 V with a 5 V backlight (common practice): level-shift from 3.3 V. GDRAM is 64 x 256 bits; the lower screen half sits at columns 128-255 of rows 0-31 (common practice). Clear 1.6 ms, other instructions 72 µs. Use U8g2.

**PCD8544 (Nokia 5110, 84 x 48).** VDD 2.7-3.3 V, not 5 V tolerant; VLCD 6.0-8.5 V generated internally. SPI up to 4 MHz (SCE, D/C, SDIN, SCLK, RES). Sources disagree: the datasheet AC table gives 30 ms from VDD to the RES pulse, section 8.1 gives 100 ms. Default: drive RES from a GPIO held low at boot and release it once VDD is stable. About 240 µA typical, 1.5 µA power-down, plus backlight. Contrast (VOP) is set in software and drifts with temperature; expose it as a setting.

## 4. OLED displays

| Controller | Resolution | Interfaces | Key facts |
|---|---|---|---|
| SSD1306 | 128 x 64 / 32, mono | I2C, SPI, parallel | VDD 1.65-3.3 V; VCC 7-15 V or internal pump; I2C 0x3C/0x3D (D/C pin acts as SA0) |
| SH1106 | 132 x 64 RAM, mono | I2C 400 kHz, SPI | Page addressing only; pump VPP 6.4-9.0 V; SPI cycle 250 ns minimum (about 4 MHz, computed) |
| SSD1309 | 128 x 64, mono | I2C, SPI, parallel | 2.42" modules; VDD 1.65-3.3 V, VCC 7.0-16.0 V; Solomon lists no charge pump (its SSD1306 page does), so 3.3/5 V modules such as Waveshare's 2.42" generate VCC on the board |
| SSD1351 | 128 x 128, 65k/262k colour | SPI, 8/16/18-bit parallel | VCI 2.4-3.5 V, VCC 10-18 V external |
| SSD1327 | 128 x 128, 16 grey levels | I2C, SPI, 6800/8080 parallel | 128 x 128 x 4-bit RAM; VCI 1.65-3.5 V (with VCI above 2.6 V the chip regulates VDD itself); VCC 8-18 V external, no charge pump listed; 300 µA maximum per segment |

**SSD1306.** On 3.3 V modules enable the charge pump: 0x8D then 0x14 (0x10 for external VCC); Adafruit_SSD1306 does this for `SSD1306_SWITCHCAPVCC`. A blank screen that acknowledges I2C usually means the pump is off (common practice). Typical 0.96" boards carry a 3.3 V regulator and pull-ups and accept 3.3-5 V (common practice); check where the pull-ups go. "0x78/0x7A" on the silkscreen are 8-bit forms of 0x3C/0x3D (computed). Frame time: about 23 ms at 400 kHz I2C, about 1 ms at 8 MHz SPI (computed). For bus sharing see `embedded-firmware/references/displays-and-fonts.md`.

**SH1106 offset.** 128-column panels are centred in 132-column RAM, so image column 0 is RAM column 2 (common practice). SSD1306 code that uses horizontal addressing shows a 2-pixel shift or garbage; select an SH1106 constructor in U8g2.

**Burn-in, lifetime, power.**

- Pixels lose brightness with on-time; static logos and frames burn in (common practice). Blank or dim after inactivity, lower contrast (256 steps, 100 µA maximum per segment on the SSD1306), move static elements 1-2 pixels every few minutes, avoid permanent full-white areas.
- Module datasheets give lifetime as hours until half brightness with 50 % of pixels lit, and the figure depends on colour: Newhaven's NHD-0420DZW character OLED is rated 100,000 h typical (80,000 h minimum) in yellow and 50,000 h typical (40,000 h minimum) in blue. Blue ages fastest (common practice). For 24/7 static screens prefer LCD or e-paper.
- Current scales with lit pixels: a 0.96" SSD1306 module draws 5 mA typical, 10 mA maximum at 50 % checkerboard; operating range -30 to +70 °C.

## 5. Colour TFTs

### 5.1 Controllers

| Controller | Panels | Interfaces | Notes |
|---|---|---|---|
| ST7735R/S | 132 x 162 RAM; 128 x 160, 128 x 128, 80 x 160 | SPI, parallel | SPI write cycle 66 ns minimum (about 15 MHz); VDD 2.3-4.8 V, VDDI 1.65-3.7 V; set offsets on small panels |
| ST7789V | 240 x 320 RAM; 240 x 240, 135 x 240, 170 x 320, 240 x 320 | SPI (12/16/18 bpp), 8080 8-18 bit, RGB, TE | VDDI 1.65-3.3 V; 240 x 240 panels need a row offset in some rotations (common practice) |
| ILI9341 | 240 x 320 | SPI, 8080 8-18 bit, RGB, TE | VCI 2.5-3.3 V, VDDI 1.65-3.3 V; datasheet SPI write cycle 100 ns (unverified: the copy's extracted text ends in section 7, before the section 18 AC tables); 40 MHz used in practice (common practice) |
| ILI9488 | 320 x 480 | SPI, parallel | SPI takes 18-bit pixels as 3 bytes (common practice); no SPI DMA in TFT_eSPI |
| ST7796 | 320 x 480 | SPI, parallel | 80 MHz reported on ESP32 with TFT_eSPI |
| GC9A01 | 240 x 240 round | SPI | Often paired with CST816S touch |

Overclocked SPI usually works for writes and fails first on reads; test the exact module at temperature extremes (common practice). Parallel 8080 buses give several times the SPI bandwidth for 12-21 pins (ESP32-S3 esp_lcd I80, RP2040 PIO).

### 5.2 Frame-rate maths (worked example)

| Case | Bits per frame | 40 MHz | 80 MHz |
|---|---|---|---|
| 240 x 240 RGB565 | 921,600 | 23.0 ms, 43 fps | 11.5 ms, 87 fps |
| 240 x 320 RGB565 | 1,228,800 | 30.7 ms, 32.6 fps | 15.4 ms, 65 fps |
| 320 x 480 RGB565 | 2,457,600 | 61.4 ms, 16 fps | 30.7 ms, 32.6 fps |
| 320 x 480 18-bit (ILI9488 SPI) | 3,686,400 | 92.2 ms, 10.8 fps | 46.1 ms, 21.7 fps |

All computed. Subtract 10-20 % for commands and DMA gaps (common practice). Redraw only changed regions: a 100 x 40 RGB565 box is 64,000 bits, 1.6 ms at 40 MHz (computed). Sources disagree: on ESP32 the SPI master documentation limits the GPIO matrix to 40 MHz, but also allows 80 MHz write-only transfers through it with `SPI_DEVICE_NO_DUMMY`. Default to IO_MUX pins for anything above 40 MHz.

### 5.3 Tearing

The panel scans its RAM at about 60 Hz (16.7 ms). A 30.7 ms write spans two scans, so moving content shows half-old frames. Redraw small regions, start writes on the TE pulse where the module exposes TE, lower the panel's frame rate where the controller allows, or use two frame buffers swapped at VSYNC on RGB panels.

### 5.4 Touch controllers

| Part | Type, bus | Key facts |
|---|---|---|
| XPT2046 | Resistive, SPI | ADS7843-compatible (common practice): 12-bit, 125 kHz throughput, 2 MHz typical clock; PENIRQ needs a 10-100 kΩ pull-up |
| FT6206 | Capacitive, I2C 400 kHz | Address 0x38 as used by common libraries (unverified: the FT6x06 datasheet gives no address); VDDA 2.8-3.6 V; RST low at least 5 ms, data 300 ms after reset; up to 80 Hz |
| GT911 | Capacitive 5-point, I2C | 0x5D if INT low at reset, 0x14 if high; drive INT during reset, then make it an input |
| CST816S | Capacitive, I2C | Round GC9A01 boards; supported by LovyanGFX |

Slow the bus to about 2 MHz for XPT2046 transactions; calibrate resistive touch and store the result.

### 5.5 Backlight driving

- Module LED/BL pins are often anodes through a resistor, sometimes with a transistor on board (the CYD switches IO21). Measure full-brightness current first.
- Logic-level low-side N-MOSFET when you have the cathode; high-side P-MOSFET or PNP when cathodes go to GND on the module (common practice).
- PWM at 5-25 kHz with the ESP32 LEDC or any timer; hold the switch off until the panel is initialised to hide power-up garbage (common practice; see `embedded-firmware/references/io-patterns.md` for boot-safe outputs).

## 6. RGB and MIPI panels, LVGL basics

**ESP32-S3 RGB.** 8, 16 or 24 data lines; RGB565 on 16 lines plus PCLK, HSYNC, VSYNC, DE is 20 GPIOs (computed), plus a 3-wire SPI for init on many ST7701 480 x 480 boards (common practice). Frame buffers: internal RAM, PSRAM (`num_fbs` up to 3), PSRAM with bounce buffers (`bounce_buffer_size_px`, for example 10 x H_RES), or bounce buffers only. PSRAM bandwidth is shared between DMA and CPU; too high a PCLK makes the image drift. Enable `CONFIG_LCD_RGB_RESTART_IN_VSYNC`, lower PCLK with `esp_lcd_rgb_panel_set_pclk()`, and with bounce buffers enable `CONFIG_SPIRAM_XIP_FROM_PSRAM`. Choose octal PSRAM modules (common practice).

Refresh = PCLK / (H total x V total). Example (computed): 800 x 480 with HBP 40, HFP 20, VBP 8, VFP 4, sync width 1: 861 x 493 = 424,473 clocks; at 16 MHz that is 37.7 fps and 32 MB/s from PSRAM.

**ESP32-P4 MIPI DSI.** Set `num_data_lanes` (2 in the examples) and `lane_bit_rate_mbps` from the panel datasheet; RGB888 is recommended. The D-PHY needs 2.5 V, which the internal LDO can supply if configured before the DSI driver starts. DMA2D can do the bitmap copy, PPA can rotate or scale. Panel drivers such as ILI9881C are in the component registry.

**LVGL v9.** Needs more than 64 kB flash (180 kB recommended), stack over 2 kB (8 kB recommended), heap over 2 kB (48 kB recommended, `LV_MEM_SIZE`), C99. Call `lv_display_create()`, `lv_display_set_buffers()` and `lv_display_set_flush_cb()`; the flush callback must end with `lv_display_flush_ready()`. PARTIAL mode uses buffers of at least 1/10 screen; DIRECT and FULL use screen-sized buffers (RGB/DSI frame buffers). Two buffers let DMA send one while LVGL draws the other. Provide a millisecond tick and call `lv_timer_handler()` every few milliseconds from one task (common practice).

## 7. E-paper

- Panels: Good Display (GDEY, GDEW series) and Waveshare modules using the same glass; GxEPD2 supports known, documented panels.
- Power (Waveshare 2.9"): 26.4 mW typical during refresh, below 0.01 µA standby. A 3 s refresh costs 79 mJ (computed). Sleep after each update; GxEPD2 calls `powerOff()` after full refresh and offers `hibernate()`.
- Refresh rules (Waveshare): full refresh after several partials; at least 180 s between refreshes and at least one refresh per 24 hours; data sent while asleep is ignored, so re-initialise after waking. Partial support varies by panel; some 3-colour panels support full refresh only.
- BUSY: held during the waveform; polarity depends on controller (common practice). Use the library driver for the exact panel; GxEPD2 `setBusyCallback()` runs code while waiting.
- Temperature: 0-50 °C operating, -25 to 60 °C storage for the 2.9" module; seven-colour panels 15-35 °C. Refresh slows in the cold (common practice).
- Logic is 3.3 V: GxEPD2 recommends a 4k7/10k divider or level converter; a series resistor alone is not reliable.
- Bare panels on a 24-pin 0.5 mm FPC need the reference booster circuit (inductor, MOSFET, diodes); modules include it (common practice).
- Memory: 296 x 128 at 1 bpp = 4,736 bytes; 800 x 480 = 48,000 bytes (computed). GxEPD2 paged drawing fits large panels into small RAM.

## 8. LED displays

### 8.1 Multiplexed 7-segment maths (computed)

- Average segment current = peak / N digits: 5 mA average on 4 digits needs 20 mA peak.
- Common current = segments lit x peak: 8 x 20 mA = 160 mA, so use a transistor per digit.
- Refresh each digit at 100 Hz or more (common practice): 2.5 ms per digit for 4 digits.
- Resistors on segment lines, not commons; blank all digits briefly between patterns to avoid ghosting (common practice). Check LED peak-current ratings at your duty cycle.

### 8.2 Driver ICs

| Driver | Interface, capacity | Supply | Key facts |
|---|---|---|---|
| MAX7219 / MAX7221 | 3-wire 10 MHz; 8 digits or 8 x 8 | 4.0-5.5 V | RSET 9.53 kΩ minimum (about 40 mA); 11.8 kΩ for 40 mA with 2.0 V LEDs; scan about 800 Hz; VIH 3.5 V; 10 µF + 0.1 µF at V+; MAX7221 SPI-compatible, slew-limited |
| TM1637 | 2-wire CLK/DIO, not I2C; up to 6 digits plus keys | 5 V | 8 brightness levels; typical 4-digit clock modules (unverified: Titan Micro's site blocks automated reads) |
| HT16K33 | I2C 400 kHz, 0x70-0x77 on SOP-28; 16 x 8 LEDs, 13 x 3 keys | 4.5-5.5 V | 16 dimming steps, blink 2/1/0.5 Hz, commons sink 160 mA minimum; A2 tied low on SOP-24, fixed address on SOP-20 |

Do not blank MAX7219 digits with the scan-limit register; it changes brightness. With all 8 segments at 40 mA the peak is 320 mA from V+ (computed). 8 x 8 matrices chain MAX7219s DOUT to DIN; large RGB panels use HUB75 (see the firmware file above).

### 8.3 Addressable LEDs (WS2812B)

| Parameter | Value |
|---|---|
| Supply | 4.5-5.5 V (3.5-5.3 V absolute) |
| Data high | 0.7 x VDD minimum |
| Timing | 800 kbps; T0H 0.4 µs, T1H 0.8 µs, T0L 0.85 µs, T1L 0.45 µs, ±150 ns; reset low over 50 µs |
| Decoupling | 100 nF per LED |

- 24 bits x 1.25 µs = 30 µs per LED (computed): 256 LEDs take 7.7 ms per frame. The datasheet states 1024 pixels at 30 fps.
- Plan about 60 mA per LED at full white (common practice): 256 LEDs = 15.4 A (computed). Cap brightness in firmware and inject power along long runs.
- From 3.3 V MCUs use a 74AHCT125 or 74HCT245 at 5 V near the first LED; a 300-500 Ω series resistor and bulk capacitor on the strip are common practice. Drive with ESP32 RMT, RP2040 PIO or SPI rather than bit-banging (common practice).

## 9. Smart displays and VFDs

**Nextion.** UI lives on the display; the MCU sends text commands over UART. Default 9600 baud; `baud=` changes the rate, `bauds=` stores the power-on default (2400-921600). Commands and return codes end with 0xFF 0xFF 0xFF; `bkcmd` (default 2) selects which codes return. Logic level and supply current differ by model, so read your model's datasheet. Example, the 3.5" NX4832T035: 4.75-7 V supply (5 V typical), about 145 mA at full backlight and 15 mA asleep, 5 V 500 mA supply recommended; the serial port is 3.3 V TTL (output high 3.0 V minimum) and its input-high rating goes up to 5.0 V.

**ESP32 "Cheap Yellow Display" (ESP32-2432S028R).** ESP32, 2.8" 320 x 240 TFT, resistive touch, SD slot.

| Function | GPIO |
|---|---|
| TFT (HSPI) | DC 2, MISO 12, MOSI 13, SCK 14, CS 15; backlight 21 |
| Touch XPT2046 | CLK 25, MOSI 32, CS 33, IRQ 36, MISO 39 |
| SD (VSPI) | CS 5, SCK 18, MISO 19, MOSI 23 |
| RGB LED (active low), LDR, speaker | 4/16/17, 34, 26 |
| Free | 35 (input only), 22, 27; IO0 as input |

Touch has its own pins, so it needs a second SPI host or software SPI. Variants with a different display controller are sold under similar names; check the repository's Variants folder before reusing this pin map (unverified which: that folder page is blocked by robots.txt).

**VFD.** Needs a low-voltage filament supply (AC or high-frequency pulses, kept within the tube's rated filament voltage) and an anode/grid supply within the tube's maximum ratings; Noritake notes that statically driven tubes light at about 10-15 V DC. Use a complete module with converter and controller, and keep high-voltage clearances (`pcb-design/references/protection-and-mains-safety.md`).

## 10. Libraries by platform

| Library | Platforms | Use when |
|---|---|---|
| U8g2 / U8x8 | Any Arduino core, portable C | Mono displays (SSD1306, SH1106, ST7920, PCD8544); `_1`/`_2` page buffers for small RAM, `_F` full buffer, U8x8 text without buffer |
| Adafruit GFX + drivers | Most Arduino cores | Simple portable code (SSD1306, ST7735, ST7789, ILI9341); slower |
| TFT_eSPI | ESP32 (80 MHz), RP2040, STM32 (55 MHz), ESP8266 (40 MHz) | Fast SPI TFTs, DMA, sprites, smooth fonts; configured in `User_Setup.h`; S2/S3/C3 need Arduino core 2.x+ |
| LovyanGFX | ESP-IDF, Arduino ESP32, SAMD51, RP2040 | Many panels and touch chips (FT5x06, GT911, CST816S, XPT2046); RGB on ESP32-S3 |
| Arduino_GFX | Wide, AVR to ESP32 | Parallel and RGB panels (ST7701, GC9A01); its ESP32 LCD8/16 and RGB-panel classes target arduino-esp32 2.x, not 3.0 |
| LVGL | Any, on a driver | Touch GUIs with widgets |
| ESP-IDF esp_lcd | ESP32 family | SPI, I2C, I80, RGB, DSI; ST7789 and SSD1306 built in, others in the component registry |
| Zephyr display API | Zephyr targets | Devicetree drivers, MIPI DBI/DSI; `display_write()`, `display_blanking_off()`, `display_get_capabilities()`, `display_set_pixel_format()` |
| GxEPD2 | Arduino | E-paper, paged drawing |
| LiquidCrystal and I2C variants | Arduino | HD44780 |

Defaults (common practice): AVR with 2 KB RAM uses U8g2 page mode or U8x8; ESP32 SPI TFTs use TFT_eSPI or LovyanGFX; RGB/DSI panels use esp_lcd with LVGL; RP2040 uses TFT_eSPI (PIO parallel needs Earle Philhower's core) or Arduino_GFX; Zephyr boards use the display API with LVGL. Toolchains: `embedded-firmware/references/arduino-and-platformio.md`, `embedded-firmware/references/vendor-sdks.md`.

## 11. Memory needs (computed)

| Display | Format | Bytes |
|---|---|---|
| SSD1306 128 x 64 | 1 bpp, WIDTH x ((HEIGHT + 7) / 8) | 1,024 |
| SSD1327 128 x 128 | 4 bpp | 8,192 |
| ST7735 128 x 160 | RGB565 | 40,960 |
| ST7789 240 x 240 | RGB565 | 115,200 |
| ILI9341 320 x 240 | RGB565 | 153,600 |
| ILI9488 480 x 320 | RGB565 in RAM | 307,200 |
| RGB 800 x 480 | RGB565 | 768,000 (1,536,000 double) |
| RGB 1024 x 600 | RGB565 | 1,228,800 |

Worked example: ESP32 without PSRAM, 320 x 240 ILI9341, LVGL. A full buffer (153,600 bytes) would eat most of the heap. Use two PARTIAL buffers of 1/10 screen: 320 x 24 x 2 = 15,360 bytes each, 30,720 total, in DMA-capable internal RAM. TFT_eSPI limits a 16-bit sprite on ESP32 without PSRAM to about 200 x 200 (80,000 bytes). An ATmega328P has 2 KB SRAM, so an SSD1306 full buffer takes half; use page mode.

## 12. Connectors, pinouts and level shifting

Typical module headers (common practice; verify the silkscreen):

- 4-pin SSD1306 I2C: GND, VCC, SCL, SDA (some swap GND and VCC).
- 7-pin SSD1306 SPI: GND, VCC, D0 (SCK), D1 (MOSI), RES, DC, CS.
- 8-pin ST7789/ST7735: GND, VCC, SCL (SCK), SDA (MOSI), RES, DC, CS, BLK.
- 14-pin 2.8" ILI9341 with touch: VCC, GND, CS, RESET, DC, SDI, SCK, LED, SDO, T_CLK, T_CS, T_DIN, T_DO, T_IRQ. On the MSP2807 module VCC takes 3.3-5 V while the I/O level stays 3.3 V (LCDwiki); check the documentation of other modules.
- Some ILI9488 modules are reported not to release MISO, breaking shared buses (unverified: neither LCDwiki's MSP3520 page nor TFT_eSPI's README states it). LCDwiki allows SDO (MISO) to stay unconnected when you never read the panel; do that.
- Bare panels use 0.5 mm FPC tails: check top or bottom contact and that a folded tail reverses pin order (common practice); ZIF rules are in `pcb-design/references/flex-and-single-sided.md`.

KiCad footprints (standard library): `Display:WC1602A`, `Display:RC1602A`, `Display:HY1602E` (16x2), `Display:NHD-0420H1Z` (20x4), `Display:Adafruit_SSD1306`, `Connector_FFC-FPC:Hirose_FH12-12S-0.5SH_1x12-1MP_P0.50mm_Horizontal`, `Connector_FFC-FPC:Hirose_FH12-24S-0.5SH_1x24-1MP_P0.50mm_Horizontal` (24-pin e-paper), `Package_SO:SOIC-24W_7.5x15.4mm_P1.27mm` (MAX7219 SO).

Level shifting (common practice):

| Direction | Use |
|---|---|
| 3.3 V MCU to 5 V input (MAX7219, WS2812B, 5 V ST7920) | 74AHCT125 / 74HCT245 at 5 V |
| 5 V output to 3.3 V MCU | 74LVC125 at 3.3 V or a divider |
| I2C 3.3 V to 5 V (PCF8574, HT16K33) | BSS138 pair or PCA9306 |
| 5 V MCU to 3.3 V panel (TFT, e-paper, PCD8544) | 74LVC125 at 3.3 V, or 4k7/10k dividers on slow lines |

## 13. Power per display type

| Display | Typical current | Notes |
|---|---|---|
| HD44780 16x2 | 1.0 mA typ, 2-3 mA max logic (Newhaven NHD-0216K1Z, ST7066U controller, 5 V) | Backlight at 5 V: 32 mA typ white, 130 mA typ (156 mA max) yellow-green (same series) |
| PCD8544 | 240 µA typ, 1.5 µA power-down | Plus backlight |
| SSD1306 0.96" | 5 mA typ, 10 mA max at 50 % pixels | Scales with content |
| SPI TFT 2-3.5" | 46 mA max at 3.3 V (Waveshare 2" ST7789V); 0.31 W (2.8" ILI9341) to 0.62 W (3.5" ILI9488) total (LCDwiki) | Mostly backlight; controller a few mA (common practice) |
| E-paper 2.9" | 26.4 mW during refresh, under 0.01 µA standby | Count energy per refresh |
| MAX7219, 8 digits | 320 mA peak at 40 mA per segment (computed) | Average = peak / digits |
| WS2812B | About 60 mA per LED full white (common practice) | Limit brightness |

Size regulators for backlight and LED peaks, not averages, and add bulk capacitance at LED drivers. See `pcb-design/references/power-and-thermal.md` and `electronics-fundamentals/references/power-and-batteries.md`.

## Sources

- https://soldered.com/cdn/shop/files/Soldered_HD44780_datasheet.pdf
- https://en.wikipedia.org/wiki/Hitachi_HD44780_LCD_controller
- https://www.ti.com/lit/ds/symlink/pcf8574.pdf
- https://www.ti.com/lit/ds/symlink/pcf8574a.pdf
- https://www.waveshare.com/datasheet/LCD_en_PDF/ST7920.pdf
- https://cdn.sparkfun.com/assets/b/1/b/e/f/Nokia5110.pdf
- https://cdn-shop.adafruit.com/datasheets/SSD1306.pdf
- https://raw.githubusercontent.com/adafruit/Adafruit_SSD1306/master/Adafruit_SSD1306.cpp
- https://download.unisystem.com/OLED-displays/WEO009616BWPP3N0Y000/WEO009616BWPP3N0Y000.pdf
- https://ssd1306.readthedocs.io/en/1.5.0/_downloads/SH1106.pdf
- https://cdn-shop.adafruit.com/datasheets/SSD1351-Revision+1.3.pdf
- https://www.crystalfontz.com/controllers/SolomonSystech/SSD1309
- https://www.waveshare.com/product/2.42inch-oled-module.htm
- https://cdn-shop.adafruit.com/datasheets/ST7735R_V0.2.pdf
- https://www.newhavendisplay.com/appnotes/datasheets/LCDs/ST7789V.pdf
- https://cdn-shop.adafruit.com/datasheets/ILI9341.pdf
- https://cdn-shop.adafruit.com/datasheets/FT6x06+Datasheet_V0.1_Preliminary_20120723.pdf
- https://raw.githubusercontent.com/espressif/esp-bsp/master/components/lcd_touch/esp_lcd_touch_gt911/include/esp_lcd_touch_gt911.h
- https://www.ti.com/lit/ds/symlink/ads7843.pdf
- https://github.com/Bodmer/TFT_eSPI
- https://github.com/lovyan03/LovyanGFX
- https://github.com/moononournation/Arduino_GFX
- https://github.com/olikraus/u8g2/wiki/u8g2setupcpp
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/lcd/index.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/lcd/rgb_lcd.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32p4/api-reference/peripherals/lcd/dsi_lcd.html
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/spi_master.html
- https://lvgl.io/docs/open/main-modules/display/setup
- https://lvgl.io/docs/open/introduction/requirements
- https://docs.zephyrproject.org/latest/hardware/peripherals/display/index.html
- https://docs.zephyrproject.org/latest/doxygen/html/group__display__interface.html
- https://github.com/ZinggJM/GxEPD2
- https://www.waveshare.com/wiki/2.9inch_e-Paper_Module_Manual
- https://www.analog.com/media/en/technical-documentation/data-sheets/MAX7219-MAX7221.pdf
- https://cdn-shop.adafruit.com/datasheets/ht16K33v110.pdf
- https://cdn-shop.adafruit.com/datasheets/WS2812B.pdf
- https://nextion.tech/instruction-set/
- https://github.com/witnessmenow/ESP32-Cheap-Yellow-Display
- https://github.com/witnessmenow/ESP32-Cheap-Yellow-Display/blob/main/PINS.md
- https://www.solomon-systech.com/product/ssd1309/
- https://www.solomon-systech.com/product/ssd1306/
- https://www.solomon-systech.com/product/ssd1327/
- https://newhavendisplay.com/content/specs/NHD-0216K1Z-FL-YBW.pdf
- https://newhavendisplay.com/content/specs/NHD-0216K1Z-NSW-BBW-L.pdf
- https://newhavendisplay.com/content/specs/NHD-0420DZW-AY5.pdf
- https://newhavendisplay.com/content/specs/NHD-0420DZW-AB5.pdf
- https://nextion.tech/datasheets/nx4832t035/
- https://www.noritake-elec.com/technology/general-technology/vfd-operation
- http://www.lcdwiki.com/2.8inch_SPI_Module_ILI9341_SKU:MSP2807
- http://www.lcdwiki.com/3.5inch_SPI_Module_ILI9488_SKU:MSP3520
- https://www.waveshare.com/wiki/2inch_LCD_Module
