# Testing and release

How to test ESP32 firmware on a PC with mock Arduino headers, what to simulate, how to plan the hardware bring-up, which Arduino IDE settings an ESP32-S3 module needs, how to build with arduino-cli, and what to check before a release. The patterns come from the host tests of the reference design described at the top of `architecture.md` (63 checks of the control logic, 33 of the display). Elsewhere: the test pyramid, HAL mocking, fuzz tests, hardware-in-the-loop (HIL) with pytest and CI with GitHub Actions are in `embedded-firmware/references/testing-hil-ci.md`.

## 1. Why host tests

The logic that decides when a relay switches, what is saved and what happens after a power cut is plain C++. Compiled on a PC against stand-in headers, it runs thousands of simulated hours in a second, with time, supply voltage and bus devices under the test's control. The reference design's tests cover cases that are slow or impossible to reproduce on hardware:

- a relay timer across 24.9 days and the 49.7-day `millis()` wrap (the bug that shipped in version 1.0),
- a power cut mid-operation, then ten simulated minutes waiting for a button,
- a counters write cut after 20 bytes by a power failure,
- loading a settings record written by an older, shorter layout,
- every I2C device NACKing at once, then recovering.

Write host tests from the first module on. Do not wait for hardware.

## 2. Layout

```
Product/
  Product.ino, config.h, shared.*, storage.*, ...
  tests/
    README.md          build commands and the list of what is covered
    mock/              stand-in headers: Arduino.h, Wire.h, freertos/..., WebServer.h, ...
    test_logic.cpp     state machine, storage, power, I/O, with device models
    test_display.cpp   fonts, formatting, layout
```

Arduino IDE compiles the `.cpp` files in the sketch folder and its `src/` folder only, so `tests/` and `tools/` never reach the firmware build.

## 3. Mock headers

Put declarations, constants and minimal types in `tests/mock/`, and define the functions in each test file, so every test decides how the "hardware" behaves. The reference design's mocks:

| Mock | Contents |
| --- | --- |
| `Arduino.h` | Standard includes, `ESP_ARDUINO_VERSION_MAJOR 3`, `CONFIG_IDF_TARGET_ESP32S3 1` (so the sketch's board guard passes), empty `IRAM_ATTR` and `PROGMEM`, pin-mode and level constants, `constrain()`, a small `String` class on `std::string`, `Serial` and `ESP` stubs, declarations of `millis`, `micros`, `pinMode`, `digitalWrite`, `digitalRead`, `attachInterruptArg`, `analogReadMilliVolts`, `ledcAttach`, `ledcWriteTone` |
| `Wire.h` | `TwoWire` with `begin`, `end`, `beginTransmission`, `write`, `endTransmission(bool)`, `requestFrom`, `read` |
| `freertos/FreeRTOS.h`, `semphr.h` | Handle typedefs, `portMUX_TYPE`, `pdMS_TO_TICKS`, task, notification and recursive mutex functions |
| `esp_task_wdt.h`, `esp_random.h`, `esp_sntp.h` | The few IDF types and functions the firmware calls |
| `WiFi.h`, `WebServer.h`, `Update.h`, `HTTPUpdateServer.h` | Enough of each class for `webui.cpp` and the page preview to compile |
| `ESP32-HUB75-MatrixPanel-I2S-DMA.h` | Config struct and panel class with the methods `display.cpp` uses |
| `soc/gpio_reg.h`, `soc/soc.h` | `GPIO_IN_REG` and `REG_READ` for the pulse ISR |

Keep mocks minimal: add a declaration only when the compiler asks for it. Match the real signatures closely enough that a call that compiles against the mock also compiles against the core.

Guard hardware-only includes in the firmware with `__has_include(<esp_task_wdt.h>)` where a mock is not worth writing, and expose test hooks with a define passed only by the test build:

```cpp
#ifdef PRODUCT_HOST_TEST
void pulsesTestPulse(int ch, bool good) { if (good) sCh[ch].good++; else sCh[ch].bad++; }
#endif
```

## 4. What to simulate

**Time.** A global `gNow` returned by `millis()`, with `micros()` derived from it. A `run(ms)` helper advances time in the same steps as the real tasks: the reference design runs ten 1 ms power samples per 10 ms control step.

```cpp
static uint32_t gNow = 1000;
unsigned long millis() { return gNow; }
unsigned long micros() { return gNow * 1000UL; }

static void run(uint32_t ms) {
  for (uint32_t t = 0; t < ms; t += 10) {
    for (int k = 0; k < 10; k++) { gNow++; powerStep(gNow, analogReadMilliVolts(PIN_SUPPLY_SENSE)); }
    ctrlStep(gNow);
  }
}
```

Jump the clock to test wraps: `gNow += 0x80000000UL + 5000;` for 24.9 days, `gNow = 0xFFFFFFF0UL;` for the 49.7-day wrap.

**Pins.** `digitalWrite()` stores levels in a `std::map<int,int>`; `digitalRead()` returns them (default high). Assert on the stored level of the output enable and the buzzer pins.

**Supply voltage.** A global millivolt value returned by `analogReadMilliVolts()`, set through a helper that applies the divider (`setV(8.0f)`).

**I2C devices.** Model each device behind `TwoWire` by address: an array for the FRAM with an address pointer, register files for the expanders, and the input register returning the test's input bits (inverted, as the optocouplers do). A set of addresses that NACK simulates a dead bus or a missing chip.

```cpp
static uint8_t fram[32768];
static long gFramBudget = -1;            // bytes that may still be written (-1 = unlimited): a cut write
static std::set<int> gFail;              // addresses that NACK

uint8_t TwoWire::endTransmission(bool) {
  if (gFail.count(txAddr)) return 2;
  if (txAddr == ADDR_FRAM) {
    if (tx.empty()) return 0;            // address probe
    framPtr = (uint16_t)((tx[0] << 8) | tx[1]);
    for (size_t i = 2; i < tx.size(); i++) {
      if (gFramBudget == 0) break;       // power gone: the rest of the record is never written
      if (gFramBudget > 0) gFramBudget--;
      fram[framPtr++ & 0x7FFF] = tx[i];
    }
    return 0;
  }
  // expanders: register pointer, auto-increment within the register pair ...
  return 2;
}
```

**Model the direction register.** Before 1.2.1 the reference design's expander model checked only the output register, and the tests passed while the firmware configured an output pin as an input (`io-patterns.md`, section 7); the 1.2.1 model checks both. Compute "really driven" from both registers:

```cpp
static uint8_t driven0() { return (uint8_t)(~expReg[0][TCA_OUT0] & ~expReg[0][TCA_CFG0]); }   // low and an output
static uint8_t relays()  { return outEnabled() ? (driven0() & 0x3F) : 0; }
```

Against the 1.2.0 expander code this model fails two card-inhibit checks, as it should; 1.2.1 passes all 63. Also start the model from the chip's power-up state (all pins inputs, latches high), not from zeros.

**Boot.** A `boot(wipe, heldInputs)` helper that repeats `setup()`'s order with fresh RAM state and keeps or wipes the FRAM array. It is how tests simulate a reset, a power cycle and inputs held during power-up.

**Inputs and pulses.** A global input mask with `press(bit, holdMs)` that sets the bit, runs, clears it and runs again; `coins(n)` injects pulses through the test hook.

**Checks.** A `CHECK(cond, msg)` macro that counts checks and failures, prints failing lines, and makes `main()` return non-zero on any failure, so a script or CI can use the exit code. Print record sizes against their slots at the end, and add a compile-time guard in the firmware too:

```cpp
static_assert(sizeof(Settings) <= SLOT_SETTINGS, "settings record outgrew its storage slot");
```

## 5. Test catalogue

Write at least these for any controller, adapted to its domain:

1. Happy path: idle, payment or start, run, end, outputs off, counters updated.
2. Timers across 24.9 days without activity and across the 49.7-day wrap.
3. Supply drop while running: outputs off within the trip samples and before the next control step; state saved.
4. Supply back: hold state, nothing on after ten simulated minutes, value unchanged; a button press resumes.
5. Reset (boot without wipe) with value owed: hold state, nothing switches on.
6. A write cut by a power failure: the last complete copy loads, never zero or defaults.
7. An older, shorter record: old fields load, new fields take defaults, the record is re-saved.
8. Events in every state are kept (a payment during the menu, during service, during a fault).
9. Bus fault: fault state, outputs cut by the enable pin, payments refused; recovery into the hold state with no false presses.
10. Counter reset: since-collection counters cleared, lifetime totals kept.
11. Update guard: refused while busy or owed, allowed when idle, outputs off during the update, back to idle after a failure.
12. Key handling: hold to enter, short press, hold to exit, no re-entry while still held, key held at power-up ignored.
13. Polarity settings and fail-safe defaults of every output to other equipment, in every state.
14. Output direction and enable: what is really driven, not only what was written.
15. Display: font coverage of every string, formatting, fixed-position numbers, no out-of-bounds pixels.

Name each test after the behaviour (`"T3 no restart after a power cut"`) and keep the list in `tests/README.md` with the check counts.

## 6. Build and run

The commands, from the firmware's `tests/` folder (one test file for the control logic, one for the display):

```sh
g++ -std=gnu++17 -DHOST_TEST -Imock -I.. test_control.cpp ../shared.cpp ../storage.cpp ../expander.cpp \
    ../power.cpp ../buzzer.cpp ../control.cpp -o test_control && ./test_control
g++ -std=gnu++17 -Imock -I.. test_display.cpp -o test_display && ./test_display
```

`-Imock` comes first so the mock headers shadow any real ones; `-I..` finds the firmware headers. The display test includes `shared.cpp` and `display.cpp` directly to reach their `static` functions, so it compiles alone.

Add warnings and sanitizers to the host build; they catch out-of-bounds buffers and undefined arithmetic that the ESP32 would silently tolerate. The reference design passes cleanly with them:

```sh
g++ -std=gnu++17 -Wall -Wextra -g -fsanitize=address,undefined -DHOST_TEST -Imock -I.. test_control.cpp ...
```

Wrap the commands in a small script or Makefile in `tests/` and run it before every commit. Write build output outside the sketch folder (`-o /tmp/test_control`) if the user does not want binaries next to the sources.

## 7. Hardware bring-up and test plan

Copy this template into the project and fill in the pass criteria from the schematic and the specification. Record measured values, not just ticks.

| # | Step | How | Pass criterion |
| --- | --- | --- | --- |
| 1 | Rails before firmware | Current-limited supply, measure every rail | Rails within tolerance, idle current as expected |
| 2 | Flash safely | Flash over USB with the field supply off | Upload completes; nothing switches |
| 3 | Boot banner | Serial monitor at 115200 | Version printed, every part "ok", hotspot name and password shown |
| 4 | Outputs dead during reset | Hold RESET, power-cycle, flash, with the field supply on | No output activates at any point |
| 5 | Each output | Bring-up sketch or service mode, one output at a time | The right load, the right indicator, nothing else |
| 6 | Interlock | Change between two interlocked outputs | Dead time visible on a scope, never both on |
| 7 | Each input | Activate each field input and key | Right bit, debounced, held-at-boot ignored |
| 8 | Pulse inputs | Signal generator: widths below, inside and above the window; then the real device | Accepted and rejected counts match |
| 9 | Supply sense | Adjustable supply across the range | Reading within 2 % of a meter; trip and return at the set thresholds |
| 10 | Power-fail save | Scope on the sense pin and a marker GPIO around the save; cut the supply | Save ends well before the logic rail drops; data intact after restart |
| 11 | Power cycling | Relay-driven cuts at random points, 100 times or more | Counters equal what was paid in; no unexpected output activation |
| 12 | Bus fault | Hold SDA low briefly, or unplug an I2C part | Fault state, outputs off, automatic recovery into the hold state |
| 13 | Storage | Blank memory, then a previous release's data | Defaults on blank; old data migrates |
| 14 | Clock | Power off with and without the backup cell; NTP sync | Time kept with the cell; `--:--` without; NTP corrects the RTC |
| 15 | WiFi | Hotspot from the menu, inside the closed cabinet | Page loads at the installation distance; idle switch-off works; first-login flow forced |
| 16 | OTA | Busy, idle, aborted upload, power cut during upload | Refused, accepted, back to idle, old firmware still boots |
| 17 | Display | Every state's screen; full white at the brightness cap | Texts readable; converter current inside its rating |
| 18 | Soak | 24 to 72 hours of simulated use | No unexpected resets in the event log; heap stable |

Add environmental and EMC steps when the product needs them (temperature range of the module, contactor switching noise next to input lines).

## 8. Arduino IDE board settings for ESP32-S3

Install "esp32 by Espressif Systems" 3.0 or newer through Boards Manager (index URL `https://espressif.github.io/arduino-esp32/package_esp32_index.json`). The reference design's settings for an ESP32-S3-WROOM-1U-N8R2 soldered on the board and flashed through the S3's own USB:

| Setting | Value |
| --- | --- |
| Board | ESP32S3 Dev Module |
| USB CDC On Boot | Enabled (serial over the native USB port) |
| Flash Size | 8MB (64Mb) |
| Partition Scheme | 8M with spiffs (3MB APP/1.5MB SPIFFS): two app slots for OTA |
| PSRAM | QSPI PSRAM (the firmware does not need it) |
| Upload Mode | UART0 / Hardware CDC |
| Upload Speed | 921600 |

Adjust for the module and board:

- **DevKitC-1 with a USB-UART bridge** (the smaller variant): USB CDC On Boot **Disabled**, because the log goes to UART0 and the bridge; Upload Speed 460800 is a safe choice.
- **N16R8 modules:** Flash Size 16MB, a 16 MB partition scheme with two app slots, PSRAM **OPI PSRAM**. Octal PSRAM occupies GPIO35 to 37.
- **Modules ending in V** (1.8 V flash): check that no 3.3 V signal uses GPIO47 or 48.
- Always choose a partition scheme with two app slots if the product updates over the air.
- If the port does not appear or the upload does not start: hold BOOT, tap RESET, release BOOT, upload, then tap RESET.

Print the physical flash size at boot and warn when it does not match the expected module; the smaller variant's firmware does this with `esp_flash_get_physical_size(NULL, &size)` to catch a wrong DevKitC-1 variant. Do not rely on `ESP.getFlashChipSize()` for this: it can report the size configured at build time (the Tools menu value in the image header) rather than the chip that is fitted. Flash size alone cannot tell an N8R8 from an N8R2, so the README still tells the installer to check the module marking.

## 9. arduino-cli

Use arduino-cli for repeatable builds and CI. Pin the core version used for a release.

```sh
URL=https://espressif.github.io/arduino-esp32/package_esp32_index.json
arduino-cli core update-index --additional-urls $URL
arduino-cli core install esp32:esp32@<version> --additional-urls $URL
arduino-cli lib install "ESP32 HUB75 LED MATRIX PANEL DMA Display" "Adafruit GFX Library"

arduino-cli board details -b esp32:esp32:esp32s3        # lists every Tools menu and its option IDs

FQBN="esp32:esp32:esp32s3:CDCOnBoot=cdc,FlashSize=8M,PartitionScheme=default_8MB,PSRAM=enabled"
arduino-cli compile --fqbn "$FQBN" --export-binaries Product/
arduino-cli board list                                   # find the port
arduino-cli upload -p /dev/ttyACM0 --fqbn "$FQBN" Product/
arduino-cli monitor -p /dev/ttyACM0 -c baudrate=115200
```

The option IDs in `FQBN` are the usual ones for the ESP32-S3 Dev Module; confirm them with `board details` for the installed core before relying on them. `--export-binaries` writes the binaries into a `build/` folder inside the sketch. The application image (`Product.ino.bin`) is what an OTA upload takes; recent cores also write a merged image (bootloader, partition table and application) for flashing a blank chip at offset 0.

Code that was checked with a PC compiler and the host tests has not been built with the real toolchain yet. Close that gap with an arduino-cli build before release, and say in the README which of the three levels (host tests, toolchain build, hardware) a version has passed.

## 10. Release checklist

1. `FW_VERSION` bumped in `config.h`; record versions bumped only for records whose layout changed; `static_assert`s on slot sizes pass.
2. README changelog: version, date, what an operator notices, compatibility of stored data, board revisions supported.
3. Host tests pass, including the sanitizer build; new behaviour has new checks; `tests/README.md` updated with the counts.
4. Clean build with the real toolchain at the pinned core and library versions; versions recorded in the README.
5. Code review against the production rules in `SKILL.md` (`/engineering:code-review` if available).
6. Bench unit running the previous release with real data: OTA to the new image, check that settings, counters and live state migrate, then check the boot banner version.
7. Smoke subset of the hardware plan: outputs dead during reset, each output, power-fail save, bus fault recovery, OTA refusal while busy.
8. Binaries exported and named with the version (`product-1.2.0.bin` for OTA, the merged image for production flashing), with SHA-256 checksums.
9. README sections current: install, board settings, flashing, first start, web page, update procedure, site checklist, known limits, what was tested.
10. Source archived with the same version (a tagged commit or a zip named with the version), so any field unit's firmware can be rebuilt.
11. Deploy plan for units in the field: which units, in what order, how to verify each (`/engineering:deploy-checklist` if available), and how to roll back (re-upload the previous `.bin`).
