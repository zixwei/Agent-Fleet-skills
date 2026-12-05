# I/O patterns

Patterns for the inputs and outputs of a field controller: pin planning, glitch-free boot, debouncing, pulse inputs, relay outputs, optocoupler polarity, I2C expanders with bus recovery, shift registers, ADC, buzzer and RTC. The patterns and numbers come from the reference design described at the top of `architecture.md` and from a smaller variant of it that uses shift registers for its I/O.

## 1. Plan the pins

Check every GPIO in `config.h` against the module datasheet before writing code. ESP32-S3 traps:

| Pins | Issue |
| --- | --- |
| GPIO0, 3, 45, 46 | Strapping pins. GPIO0 selects download mode (the BOOT key). GPIO3 only matters if the JTAG-select eFuse is burned. Avoid GPIO45 (flash voltage) and GPIO46 (boot mode) for anything with an external pull. |
| GPIO19, 20 | Native USB D− / D+. Leave them for USB if the board flashes through its own USB-C. |
| GPIO43, 44 | UART0 TX / RX: boot messages and, on DevKitC-1 boards, the USB-UART bridge. |
| GPIO26 to 32 | Connected to the module's flash and PSRAM; not available on WROOM modules. |
| GPIO35 to 37 | Used by octal PSRAM on R8 modules (N8R8, N16R8). Free on N8, N8R2 and other quad-PSRAM parts. |
| GPIO47, 48 | Run at 1.8 V on modules with 1.8 V flash and PSRAM (part numbers ending in V). A HUB75 clock there fails. |
| GPIO38 or 48 | The RGB LED on DevKitC-1 boards (version dependent). Leave unused if the design may take a DevKitC-1. |
| GPIO1 to 10 | ADC1. Use these for analog inputs. |
| GPIO11 to 20 | ADC2, shared with WiFi: readings fail or stall while WiFi runs. |

On the original ESP32 the traps differ: GPIO34 to 39 are input-only without pull-ups, GPIO6 to 11 belong to the flash, GPIO12 sets the flash voltage at boot, and GPIO0, 2, 5, 12 and 15 are strapping pins. Look up the variant in use rather than assuming S3 rules.

Write in `config.h` the level each output pin has during reset (floating, pulled up, pulled down) and what that level does to the hardware. If a pin floats during reset and drives something that moves, add a resistor in the schematic; firmware cannot fix the first 100 ms.

## 2. Glitch-free outputs at boot

Design the hardware and firmware together so outputs are dead from power-on until the firmware has proven the output path works.

- **One master enable.** Power all output drivers (optocoupler LEDs, a ULN2803, a relay driver) through one switch controlled by one GPIO: a P-FET with a gate pull-up in the reference design (`PIN_OUT_EN`), the `/OE` pin of a 74HC595 with a pull-up in the shift-register variant. Reset, boot and flashing then keep everything off, and the power task can kill every output with one `digitalWrite`, without bus traffic.
- **Mind the power-up glitch on the enable pin.** GPIO1–14 can glitch low and GPIO18–20 high for tens of microseconds at power-up (`pcb-design/references/esp32-hardware.md` section 5.2); a low glitch turns on a P-FET whose gate is pulled up. The reference design is safe only because a second stage starts off: its expander outputs power up as inputs, so no optocoupler LED can light during the glitch. On a new board choose one of: an active-high enable (N-MOSFET with a gate pull-down) on a pin that only glitches low, an RC on the enable line well above 60 µs, or a second gating stage that starts off. Do not put the enable on a strapping pin (GPIO0, 3, 45, 46) if its pull resistor would fight the boot level.
- **Latch before direction.** Write the level a pin should have before making it an output, so it never glitches to the wrong state for one instruction:

```cpp
void outEnableBegin() {
  digitalWrite(PIN_OUT_EN, HIGH);  // latch "off" before the pin becomes an output
  pinMode(PIN_OUT_EN, OUTPUT);
  digitalWrite(PIN_OUT_EN, HIGH);
}
void outEnable(bool on) { digitalWrite(PIN_OUT_EN, on ? LOW : HIGH); }
```

- **Same rule for external chips.** Write an I/O expander's output register to all-off before its configuration register turns pins into outputs.
- **Enable last.** Turn the master enable on at the end of `setup()`, only if the output chip answered.
- **Displays too.** Pull the HUB75 OE line to "dark" so a panel does not flash random rows before its driver starts.

## 3. Debounce inputs

For buttons where latency matters (mice, game controllers), eager debouncing and the zero-latency SPDT latch are in `peripherals/references/mouse-and-hid-input.md`.

Sample all digital inputs at a fixed period (10 ms in the reference design) and accept a new level only after N identical samples (3, so 30 ms). Work on a bit mask, one bit per input, already inverted so 1 means active.

```cpp
static uint16_t sRaw, sStable, sPrev;
static uint8_t  sCount;
static bool     sArmed = false;    // false until the first stable read: inputs held at boot are not presses
static uint32_t sPressAt[16];

void inputsStep(uint32_t now, uint16_t raw, uint16_t& pressed, uint16_t& released) {
  if (raw == sRaw) { if (sCount < 3) sCount++; }
  else { sRaw = raw; sCount = 0; }
  if (sCount >= 3) {
    sStable = sRaw;
    if (!sArmed) { sPrev = sStable; sArmed = true; }   // baseline = whatever is held at start
  }
  pressed  = sArmed ? (uint16_t)(sStable & ~sPrev) : 0;
  released = sArmed ? (uint16_t)(sPrev & ~sStable) : 0;
  for (int i = 0; i < 16; i++) if (pressed & (1 << i)) sPressAt[i] = now;
  sPrev = sStable;
}
```

Rules learned from the reference design:

- **Arm after the first stable read.** A key switch left on, or a button held during power-up, must not count as a press. Clear `sArmed` again after a power return and after a fault recovery; after a bus fault, take the current inputs as the new baseline.
- **Hold detection from timestamps:** `(sStable & bit) && now - sPressAt[k] >= HOLD_MS`.
- **Ignore until released.** After a hold opens a menu, set an ignore flag so the rest of that hold and its release do nothing; clear it only when the key is seen released. Without this, the release that follows "hold 3 s to enter" also triggers "short press = next item".
- **Auto-repeat** for value keys: first step on the press, then repeat after 500 ms, then every 120 ms while held.
- **Act on level for switches, on edges for buttons.** A service key switch acts on its edge to enter service mode and on its level to stay there; a button acts on its press edge.

## 4. Pulse inputs (coins, bills, card terminals, flow meters)

Payment devices signal value as low pulses of a defined width (typically 20 to 150 ms). Time each pulse in an interrupt and count it only if its width is inside a configurable window; count the rejects too.

```cpp
struct PulseCh {
  uint8_t pin;
  volatile uint32_t fallUs, good, bad;   // written only by the ISR
  uint32_t seenGood, seenBad;            // written only by the polling task
};

static void IRAM_ATTR pulseIsr(void* arg) {
  PulseCh* c = (PulseCh*)arg;
  uint32_t now = (uint32_t)micros();
  bool level = (REG_READ(GPIO_IN_REG) >> c->pin) & 1;   // pins below 32; GPIO_IN1_REG for 32 and up
  if (!level) {
    c->fallUs = now ? now : 1;           // pulse starts; 0 means "no pulse in progress"
  } else if (c->fallUs) {
    uint32_t w = now - c->fallUs;        // wrap-safe width
    if (w >= sMinUs && w <= sMaxUs) c->good++; else c->bad++;
    c->fallUs = 0;
  }
}

void pulsesBegin() {
  for (auto& c : sCh) { pinMode(c.pin, INPUT_PULLUP); attachInterruptArg(c.pin, pulseIsr, &c, CHANGE); }
}
```

Poll the counters from the control task by difference, which needs no interrupt masking because each counter has one writer:

```cpp
uint32_t pulsesPoll() {
  uint32_t added = 0;
  for (int i = 0; i < NUM_PULSE; i++) {
    uint32_t g = sCh[i].good, b = sCh[i].bad;
    uint32_t dg = g - sCh[i].seenGood, db = b - sCh[i].seenBad;
    sCh[i].seenGood = g; sCh[i].seenBad = b;
    if (dg) { uint32_t v = dg * gSet.pulseValue[i]; added += v; gCnt.pulses[i] += dg; gCnt.valueIn[i] += v; }
    if (db) gCnt.rejected[i] += db;
  }
  return added;
}
```

Rules:

- Mark the ISR `IRAM_ATTR` and keep it free of calls into flash-resident code. The reference design reads the GPIO input register directly instead of calling `digitalRead()`.
- Count pulses in every state. If a coin arrives during the menu or a fault, it was paid; credit it.
- Save credit and counters on every payment event.
- Make the width window and the value per pulse settings, and expose accepted and rejected counts on the status page.
- Respect the board's input circuit: a board with a 10k pull-up at the terminal and a 22k series resistor uses `INPUT` without the internal pull-up, which would lift the low level through the 22k.
- For a pulse read through a shift register scanned every millisecond, feed the scanned level to the same edge logic in software; 1 ms resolution is enough for 20 ms pulses.
- For high-rate signals (flow meters at hundreds of hertz or more), use the PCNT pulse counter peripheral (ESP-IDF `driver/pulse_cnt.h`; present on the ESP32 and ESP32-S3, absent on some smaller variants such as the C3) with its glitch filter, and compute the rate over a fixed window.
- Add a test hook compiled only for host tests (`#ifdef PRODUCT_HOST_TEST void pulsesTestPulse(int ch, bool good)`), so tests can inject pulses without an ISR.

## 5. Relay and MOSFET outputs

- Compute the wanted output mask from the state at the end of the control step, not inside the state switch. Outputs depend on the state and on `powerGood()`, nothing else.
- Write the outputs only when the mask changes, retry once on a bus error, and rewrite them on the next step if the write failed.
- Interlock outputs that must never be on together with a dead time (all off for 60 ms between two modes in the reference design); section 7 of `architecture.md` has the code.
- Keep inductive loads in mind: a contactor coil needs a suppressor at the coil, and every relay COM needs a fuse below the relay rating. Put these in the README's installation notes; firmware cannot protect contacts.
- If a load must never run unattended for long (a heater, a pump), add a maximum on-time per activation in the state machine as a second line of defence.

## 6. Optocoupler and polarity settings

Field inputs usually arrive through optocouplers that pull the pin low when active. Invert once, at the I/O boundary, so the rest of the firmware sees 1 = active:

```cpp
active = (uint16_t)(~(port0 | (port1 << 8))) & INPUT_MASK;
```

If some inputs are active-high, keep a mask in `config.h` and apply it in the same place (`(~raw & ~ACTIVE_HIGH) | (raw & ACTIVE_HIGH)`).

For outputs to other equipment (an inhibit line to a coin acceptor or card terminal), choose the polarity so the unpowered state is the safe one. In the reference design, "optocoupler on = payments accepted" is the default: a controller that is off, resetting, out of service or updating leaves the optocoupler dark and the acceptor refuses coins. Offer the opposite as a setting for equipment that cannot work that way, and explain the trade-off on the settings page. Compute the line from a single "block" decision:

```cpp
bool block = (state == State::MENU || state == State::SERVICE || state == State::POWERFAIL || state == State::UPDATING);
bool led = (gSet.inhibitMode == INH_OPTO_BLOCKS) ? block : !block;
```

## 7. I2C expanders (TCA9555) with bus recovery and fault detection

The TCA9555 has 16 pins in two ports and register pairs: input 0x00/0x01, output 0x02/0x03, polarity inversion 0x04/0x05, configuration 0x06/0x07 (1 = input). At power-on every pin is an input and the output registers read 0xFF. Writing a register address followed by two bytes writes both ports of the pair.

Initialise outputs in the glitch-free order and keep the last written value:

```cpp
static uint8_t sOut0 = 0xFF;   // all optocoupler LEDs off (active low)

void expRefresh() {            // also called every 5 s to repair a chip reset by a glitch
  i2cLock();
  bool ok = writeReg2(ADDR_EXP_OUT, TCA_OUT0, sOut0, 0xFF);    // output latch first
  ok &= writeReg2(ADDR_EXP_OUT, TCA_POL0, 0x00, 0x00);
  ok &= writeReg2(ADDR_EXP_OUT, TCA_CFG0, 0x00, 0xFF);         // then direction: P0.0-P0.7 outputs, port 1 inputs
  ok &= writeReg2(ADDR_EXP_IN,  TCA_CFG0, 0xFF, 0xFF);         // input chip: all inputs
  i2cUnlock();
  sOk = ok;
}
```

Derive the configuration value from the pin map, not from memory, and update it whenever a pin changes role. The reference design shows the risk: firmware 1.2.0 still wrote 0x80 to port 0 (P0.7 an input, as on the older board) although P0.7 had become the card-terminal inhibit output. The output register got the right bit, but the pin never drove, and the host tests passed because their expander model ignored the configuration register. Version 1.2.1 writes 0x00 and its test model honours the direction bits (`testing-and-release.md`, section 4). Write the configuration value from the pin map whenever a pin changes role.

Recover the bus at boot and before each fault retry. A slave interrupted mid-byte by an ESP32 reset can hold SDA low forever; up to nine clocks let it finish, then a STOP frees the bus:

```cpp
void i2cBusRecover() {
  i2cLock();
  Wire.end();
  pinMode(PIN_SDA, INPUT_PULLUP);
  digitalWrite(PIN_SCL, HIGH);
  pinMode(PIN_SCL, OUTPUT_OPEN_DRAIN);
  delayMicroseconds(5);
  for (int i = 0; i < 9 && digitalRead(PIN_SDA) == LOW; i++) {
    digitalWrite(PIN_SCL, LOW);  delayMicroseconds(5);
    digitalWrite(PIN_SCL, HIGH); delayMicroseconds(5);
  }
  digitalWrite(PIN_SDA, LOW);                 // STOP: SDA rises while SCL is high
  pinMode(PIN_SDA, OUTPUT_OPEN_DRAIN);
  delayMicroseconds(5);
  digitalWrite(PIN_SCL, HIGH); delayMicroseconds(5);
  digitalWrite(PIN_SDA, HIGH); delayMicroseconds(5);
  Wire.begin(PIN_SDA, PIN_SCL, I2C_FREQ);
  i2cUnlock();
}
```

Detect faults by counting consecutive failed transfers per control step (input read or output write). At the limit (3 in the reference design), enter a FAULT state: cut outputs through the GPIO master enable, refuse payments, show an out-of-service text, save the live state (it may fail, since the storage shares the bus; the last good copy stays), and log. Every second, run bus recovery, rewrite the registers and try to read the inputs. On success, take the current inputs as the debounce baseline, re-enable outputs and enter the hold state. Test this path by making the simulated devices NACK (`tests/test_wash.cpp`, test T9).

Put every device on a shared bus behind one recursive mutex. Use `Wire.endTransmission(false)` (repeated start) between writing a register address and `requestFrom()`. Wire up the expander's INT line even if the firmware polls; it costs one GPIO and allows interrupt-driven input later.

## 8. Shift registers

A 74HC595 chain (outputs) and a 74HC165 chain (inputs) give cheap I/O that cannot "stop answering". The shift-register variant shares the clock and the latch/load line between both chips, and scans them in the 1 ms power task:

```cpp
void shioTick() {
  uint16_t out = sOut, in = 0;
  for (int k = 0; k < 16; k++) {
    in = (uint16_t)((in << 1) | (digitalRead(PIN_SR_IN) ? 1 : 0));   // read the current 165 bit
    digitalWrite(PIN_SR_DATA, (out >> (15 - k)) & 1);                  // push a 595 bit
    digitalWrite(PIN_SR_CLK, HIGH);
    digitalWrite(PIN_SR_CLK, LOW);
  }
  digitalWrite(PIN_SR_LOAD, LOW);    // 165s sample their inputs
  digitalWrite(PIN_SR_LOAD, HIGH);   // rising edge latches the 595 outputs
  sRaw = in;                         // reorder to board bit order here
}
```

Use the 595's `/OE` with a pull-up as the master enable. Inputs are one scan old, which is irrelevant at 1 ms. A broken chain cannot be detected by a NACK, so make the safe state the "all bits zero" state and check the scan during bring-up with every input exercised.

## 9. ADC

- Use ADC1 pins for anything read while WiFi may be on.
- Set resolution and attenuation once in `setup()`: `analogReadResolution(12); analogSetPinAttenuation(pin, ADC_11db);` (ESP-IDF 5 calls the same level `ADC_ATTEN_DB_12`).
- Read with `analogReadMilliVolts()`, which applies the chip's factory calibration, and convert to the measured quantity with the divider ratio from `config.h`.
- Size the divider so the nominal reading sits well below the top of the calibrated range (about 3.1 V on the S3 at this attenuation). The reference design's 100k/22k puts 12 V at 2.16 V, leaving headroom for 15 V.
- Add a small capacitor at the ADC pin and filter in software for display, but trip protections on raw samples with a sample count.
- Do not read the ADC from an ISR.

## 10. Buzzer

Make the buzzer non-blocking: a table of `{frequency, duration}` steps ending with a zero duration, started by `buzzerPlay()` and advanced by `buzzerTick()` from the control task.

```cpp
struct Note { uint16_t hz; uint16_t ms; };
static const Note P_COIN[] = {{2700, 60}, {0, 30}, {3400, 60}, {0, 0}};
static const Note* sPat = nullptr; static uint8_t sIdx; static uint32_t sUntil;

void buzzerTick() {
  if (!sPat || (int32_t)(millis() - sUntil) < 0) return;   // short deadline, checked every 10 ms
  sIdx++;
  if (sPat[sIdx].ms == 0) { toneOut(0); sPat = nullptr; return; }
  toneOut(sPat[sIdx].hz);
  sUntil = millis() + sPat[sIdx].ms;
}
```

For an **active** buzzer (it makes its own tone), `toneOut(hz)` sets the GPIO high for any non-zero frequency; the patterns keep their timing. For a **passive** buzzer use the LEDC tone output (core 3.x: `ledcAttach(pin, freq, resolution)` once, then `ledcWriteTone(pin, hz)`, 0 for silence). Give each event its own pattern (key, payment, start, low balance, end, error) so a technician can diagnose by ear.

## 11. RTC with NTP

Keep UTC in the RTC and apply the local timezone through the C library:

```cpp
setenv("TZ", "<+04>-4", 1); tzset();      // POSIX TZ string: UTC+4, no DST (the sign is inverted)
```

At boot, copy the RTC to the system clock only if the RTC reports valid time. The Epson RX8025T (I2C 0x32) keeps time in BCD registers 0x00 to 0x06 (the weekday register is one-hot) and sets the VLF bit (bit 1 of the flag register 0x0E) when its backup voltage was lost. Clear VLF after writing a new time. Other common parts have equivalent flags: the DS3231 has OSF (bit 7 of status register 0x0F), the PCF8563 has VL (bit 7 of the seconds register).

Convert RTC fields to `time_t` with a civil-date algorithm (the reference design uses Howard Hinnant's `days_from_civil`) rather than `mktime()`, which applies the local timezone.

When the station WiFi is configured, start SNTP and register a sync callback:

```cpp
sntp_set_time_sync_notification_cb(onNtpSync);   // from esp_sntp.h; sets a volatile flag
configTzTime(TZ_LOCAL, "pool.ntp.org");
// in the web task: after a sync, write the RTC, at most every 6 hours
if (sNtpSynced && (sLastRtcWrite == 0 || now - sLastRtcWrite > 6UL * 3600UL * 1000UL)) {
  sNtpSynced = false;
  if (rtcWrite(time(nullptr))) sLastRtcWrite = now;
}
```

Offer a "set clock from this device" button on the web page that posts the browser's epoch, reject values before a sane minimum (the reference design uses 1700000000), and write both the system clock and the RTC. Treat any time before that minimum as "not set" and show `--:--` instead of a wrong clock. Note in the README that without a backup cell the time is lost at every power cut.

## 12. Serial devices

Reserve UART pins in `config.h` even when the protocol is not written yet (the reference design reserves UART1 on GPIO39/42 for a card terminal). Open the port with `Serial1.begin(baud, SERIAL_8N1, PIN_RX, PIN_TX)`, read it from the task that owns the protocol, and frame messages with timeouts, so a half-received frame never blocks the control loop.
