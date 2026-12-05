# Mice and HID input devices

Use this file when you design a computer mouse, trackball or other pointing device: how the optical sensor works and which PixArt chip to pick, the lens and mechanical stack, buttons and debouncing, the scroll wheel, the MCU and radio, the battery budget, wiring and PCB layout. Related files: BLE connection parameters, pairing and throughput in `iot-systems/references/ble.md` with the checker `iot-systems/scripts/ble_conn_check.py`; the descriptor parser and generator `peripherals/scripts/hid_descriptor.py`; generic debouncing in `embedded-firmware/references/io-patterns.md`; quadrature counting and magnetic encoders in `peripherals/references/imu-and-motion.md`; slotted optical sensors in `peripherals/references/optical-and-light-sensors.md`; USB pull-ups, ESD and logic levels in `electronics-fundamentals/references/digital-interfaces.md`; chargers and battery life in `electronics-fundamentals/references/power-and-batteries.md`; 90 Ω pairs in `pcb-design/references/stackups-and-routing.md`; MCU details in `microcontrollers/references/rp2040-rp2350.md`, `microcontrollers/references/stm32.md`, `microcontrollers/references/nrf52-nrf54.md`, `microcontrollers/references/samd-ch32-and-others.md` and `microcontrollers/references/esp-family.md`; Zephyr setup in `embedded-firmware/references/rtos-and-zephyr.md`. USB HID descriptors, BLE HID over GATT and the PS/2 protocol are in `peripherals/references/hid-usb-and-ble.md`.

Markers: **(computed)** arithmetic from cited values; **(common practice)** widely used, not from a specification; **(unverified: reason)** could not be checked in a primary source.

## Quick rules

- Pick the sensor class first: gaming sensors (PMW3360, PMW3389, PAW3395, PAW3399, PAW3311) track 250–650 ips; office wireless sensors (PMW3610, PAW3212, PAW3220) track 30 ips at about 1 mA or less (section 2).
- PixArt's product pages carry no datasheets. Get datasheets, lens drawings and SROM files from PixArt or its distributors; LCSC links the PMW3360 datasheet.
- Use the lens PixArt names for the sensor (LM19-LSI for the PMW33xx/PAW339x 16-pin parts) and hold the lens-to-surface distance inside its window: 2.2–2.6 mm for PMW3360 with LM19-LSI.
- PMW3360-class sensors need the full power-up sequence and an SROM upload at every power-on; check SROM_ID before trusting motion data.
- Read motion with the burst register and use the active-low MOTION pin as interrupt and wake source.
- Use 16-bit X/Y fields on fast sensors: an 8-bit field holds ±127 counts per report, while 650 ips × 26,000 CPI is 16,900 counts per 1 ms report (computed).
- A BLE mouse sends in connection events, at most 133 per second at the 7.5 ms minimum interval unless both sides support Core 6.2 Shorter Connection Intervals. "1000 Hz wireless" needs a proprietary 2.4 GHz dongle.
- Debounce buttons eagerly (act on the first edge, then lock out) or use SPDT switches with a set/reset latch; never add a 20 ms delay to every click.
- Decode wheel encoders with a 16-entry state table; edges per detent = 4 × pulses / detents (computed from the quadrature definition).
- On battery, the sensor's run current dominates: let it fall into rest modes and use BLE peripheral latency so an idle mouse wakes the radio rarely but still reports at once.
- Feed the sensor from its own quiet LDO: PMW3360 allows 100 mVp-p of supply noise from 10 kHz to 75 MHz.
- Keep the lens opening free of parts, put the feet close to the opening, and keep button forces from flexing the PCB near the sensor.
- Put the USB ESD array at the connector and the antenna at the front edge, away from the palm and from copper.
- USB HID, BLE HID over GATT and PS/2 (descriptors, boot protocol, polling, report IDs, HOGP services): `peripherals/references/hid-usb-and-ble.md`.

## 1. How an optical mouse sensor works

A mouse sensor is a small camera with a DSP. It lights the desk at a low angle, images a tiny patch through a lens, compares each frame with the previous one, and reports how far the pattern moved as signed X and Y counts.

| Concept | Meaning | PMW3360 datasheet values |
|---|---|---|
| Illumination | Integrated 850 nm IR LED (PMW33xx, PAW339x), discrete red or IR LED with a light pipe (PAW3212, PAW3220, PAW3311), or an integrated laser (PMW3610) | IR LED in the package, LED_P on pin 15 |
| Image array | A few hundred to a few thousand pixels | 1296 raw values per frame (36 × 36 if square, computed) |
| Frame rate | Images per second; many sensors adapt it to save power | Up to 12,000 fps, variable |
| Correlation | The DSP finds the shift between frames and adds it to the Delta_X/Delta_Y counters until the MCU reads them | 16-bit two's complement deltas |
| CPI | Counts per inch of travel, the scale factor of the deltas | 100–12,000 in steps of 100; resolution error 1 % typical |
| Max speed | Fastest travel the sensor still tracks, in inches per second | 250 ips typical, 300 ips on four named mouse pads |
| Max acceleration | Fastest change of speed it tracks | 50 g |
| Lift-off distance | Height above the surface at which tracking stops | Nominal + 2 mm (default) or + 3 mm |
| SQUAL | Surface quality: features in view = SQUAL × 8, maximum 0x80; valid only in Run mode with rest disabled | Byte 6 of the motion burst |

Illumination angle: LED sensors light the surface at a grazing angle so that small bumps cast shadows the camera can correlate (common practice). Laser sensors use coherent light, which also shows detail on smooth and glossy surfaces (common practice).

"DPI" is a misnomer: the sensor reports counts, not dots. CPI is only a gain. The cursor speed the user feels is CPI × the operating system's pointer setting, so 800 CPI with a high OS setting and 3200 CPI with a low one move the cursor alike.

Speed and frame rate: at 250 ips and 12,000 fps the surface moves 6350 mm/s / 12,000 = 0.53 mm between frames (computed). The tracking limit is reached when consecutive images no longer overlap enough to correlate. A self-adjusting frame rate saves power when motion is slow; the PMW3360 datasheet says only that the rate varies automatically to optimise power.

Rest modes (PMW3360, defaults; timing tolerance +40 % / −20 %):

| Mode | Entered after | Frame period | Current (25 °C, 1.9 V) |
|---|---|---|---|
| Run | Motion | Variable, up to 12,000 fps | 16.3–37.0 mA (four values listed; the product page says 23.4 mA) |
| Rest1 | 500 ms without motion (Run_Downshift 0x14, 10 ms steps) | 1 ms | 2.8 mA |
| Rest2 | 9.92 s more | 100 ms | 61 µA |
| Rest3 | about 10 minutes more (601.6 s) | 500 ms | 32 µA |
| Shutdown | Firmware command | — | 10 µA |

Rest is enabled by Rest_En (bit 5 of Config2, 0x10). A wired mouse writes 0x00 there after the SROM upload, a wireless one 0x20. Rest rates above 0x09B0 trip the sensor's watchdog. In Rest3 the first motion can take up to one 500 ms frame to notice: shorten the downshift times, or wake the sensor from a button press.

MOTION pin (active low): goes low when Delta_X or Delta_Y is non-zero and returns high after the deltas are read. Wire it to an interrupt pin; in a wireless mouse it is the wake source.

Burst read (Motion_Burst, 0x50): write any value to 0x50, lower NCS, send 0x50, wait tSRAD_MOTBR = 35 µs, then clock out up to 12 bytes: Motion, Observation, Delta_X_L, Delta_X_H, Delta_Y_L, Delta_Y_H, SQUAL, Raw_Data_Sum, Maximum_Raw_Data, Minimum_Raw_Data, Shutter_Upper, Shutter_Lower. Raise NCS for at least tBEXIT = 500 ns to end the burst. Motion register bits: 7 MOT, 3 Lift_Stat (1 = lifted), 2–1 OP_Mode (00 Run, 01 Rest1, 10 Rest2, 11 Rest3).

SROM upload (PMW3360): the sensor runs firmware loaded into RAM over SPI at every power-up.

1. Apply VDD and VDDIO within 100 ms of each other; pulse NCS high then low to reset the SPI port.
2. Write 0x5A to Power_Up_Reset (0x3A) or pulse NRESET; wait 50 ms; read registers 0x02–0x06 once.
3. Clear Rest_En (Config2 bit 5); write 0x1D to SROM_Enable (0x13); wait 10 ms; write 0x18 to SROM_Enable.
4. Burst-write the SROM file to SROM_Load_Burst (0x62), starting with that address byte, with the inter-byte timing of the datasheet.
5. Read SROM_ID (0x2A) before any other register and compare it with the file version; optionally run the self-test (0x15 to SROM_Enable, wait 10 ms, read 0x26/0x25, expect 0xBE/0xEF; it resets the registers).
6. Write Config2 (0x00 wired, 0x20 wireless) and the rest of the configuration (CPI in Config1 0x0F: value = CPI / 100 − 1, so 0x31 = 5000 CPI).

Licensing caveat: the datasheet calls the SROM a "supplied firmware file" and states no licence; PixArt does not publish it. Get it with the parts from PixArt or your distributor and check the terms before putting it in a public repository (unverified: licence terms are not public).

## 2. Sensor chips

Values from PixArt's product pages (checked October 2026) and, for PMW3360, its datasheet. PixArt publishes no datasheets on these pages; the PMW3360 datasheet used here is the copy linked from its LCSC listing.

| Part | Class | Max CPI | Speed, accel | Frame rate | Supply | Run current | Interface | Light source | Lens | Package | LCSC |
|---|---|---|---|---|---|---|---|---|---|---|---|
| PMW3360DM-T2QU | Gaming, corded or wireless | 12,000 | 250 ips, 50 g | 12,000 fps | VDD 1.8–2.1 V, VDDIO 1.8–3.6 V (≥ VDD) | 23.4 mA (page) | 4-wire SPI, 2 MHz | IR LED, integrated | LM19-LSI | 16-pin DIP | C20612443 (check stock) |
| PMW3389DM-T3QU | Gaming, corded | 16,000 | 400 ips, 50 g | Self-adjusting | 1.8–2.1 V | about 21 mA | 4-wire SPI | IR LED 850 nm, integrated | LM19-LSI | 16-pin DIP | — |
| PAW3395DM-T6QU | Gaming, low power | 26,000 (0.4 % error) | 650 ips, 50 g | Self-adjusting | 1.8–2.1 V | 1.7 mA (high performance), 1.3 mA (low power) | 4-wire SPI | IR LED 850 nm, integrated | LM19-LSI or L0AE-LSI1 | 16-pin DIP | — |
| PAW3399DM-T4QU | Gaming, low power | 20,000 (0.4 % error) | 650 ips, 50 g | Self-adjusting | 1.8–2.1 V | 2.4 mA / 1.7 mA | 4-wire SPI | IR LED 850 nm, integrated | LM19-LSI or L0AE-LSI1 | 16-pin DIP | — |
| PAW3311DB-T2MU | Gaming, compact, low power | 12,000 | 300 ips, 35 g | Self-adjusting | 1.8–2.1 V | 2.3 mA | 3-wire SPI | Discrete IR LED | L0AJ-LSG1 (SMT IR source); LM31-LNG, LM33-LSG, L0AL-LSG1 (5 mm IR source) | 8-pin DIP | — |
| PMW3610DM-SUDU | Office, low power | 3,200 | 30 ips, 10 g | Self-adjusting | 1.7–2.1 V | 0.6 mA | 3-wire SPI | Laser, integrated | not listed | 16-pin DIP | — |
| PAW3212DB-TJDT | Office, wireless | 2,400 | 30 ips, 10 g | 4,000 fps | 1.7–1.9 V (VDD tied to VDDA) or 2.1–3.6 V (VDD only) | 1 mA | 3-wire SPI (2-wire option) | Discrete red LED | not listed | 8-pin DIP | — |
| PAW3220LU-TJDU | Office, wireless | 1,800 | 30 ips, 10 g | 4,000 fps | 1.7–1.9 V or 2.1–3.6 V | below 1 mA | 3-wire SPI | Discrete IR LED | PNSR-015-RB3 | 8-ball SMD | — |

PAW3204 has no row: no PixArt product page was found (QMK has a driver for it). LCSC numbers for the other sensors could not be checked because the LCSC search page needs JavaScript; search lcsc.com by part number and check the listing yourself.

Firmware support (which sensors the projects' drivers cover, not their quality):

| Project | Sensors with drivers |
|---|---|
| QMK | ADNS-5050, ADNS-9800, PAW3204, PAW3222, PMW3320, PMW3325, PMW3360, PMW3389; Cirque Pinnacle (I2C, SPI), Azoteq IQS5xx, Pimoroni trackball, analog joystick |
| Zephyr (upstream input drivers) | PMW3610 (`pixart,pmw3610`, 200–3200 CPI), PAW32xx family (`pixart,paw32xx`) |
| ZMK | Uses Zephyr input drivers; its pointing guide shows Cirque Pinnacle; other sensors come from external modules |

Selection:

- Corded gaming mouse: PMW3389 or PAW3395/PAW3399 (the PAW parts draw far less run current, which matters for wireless gaming).
- Wireless gaming at 1 kHz: PAW3395 or PAW3311 with a proprietary 2.4 GHz link.
- Office wireless or BLE mouse: PAW3212 or PAW3220 (run directly from 2.1–3.6 V without an extra LDO), or PMW3610 (needs 1.7–2.1 V).
- Trackball: the same sensors looking at the ball (common practice).

## 3. Optics and mechanics

The sensor, lens, PCB and base plate form one optical system. PMW3360 with LM19-LSI (datasheet v1.30, Figure 4 assembly drawing and Figure 6 lens drawing):

| Dimension | Value |
|---|---|
| Optical ratio | 1:1 |
| Bottom of lens flange (lens reference plane, Z) to tracking surface | 2.2 mm min, 2.40 mm typ, 2.6 mm max |
| Top of PCB to surface | 7.40 mm |
| Sensor die to surface | 8.84 mm |
| Top of sensor package to surface | 9.81 mm (the package stands 2.41 mm above the PCB, computed) |
| Gap between PCB and base plate | 2.90 mm |
| PCB thickness assumed by the drawings | 1.60 mm |
| Lead frame to top of sensor (Z_LF) | 0.70 ± 0.05 mm |
| Lens outline | 21.15 × 18.85 mm, 6.71 mm high including the guide posts; optical centre 10.87 mm from one end |

Assembly as drawn: the lens sits in the customer's base plate opening; the PCB, with the sensor cutout (Figure 3 of the datasheet gives it relative to pin 1), goes over the lens with the sensor package on the top side; guide posts align the package to the lens; the lens may be heat-staked to the package. The 16-pin DIP is soldered by hand or in a fixture; flux must not reach the chip body. The generator footprint `PixArt_PMW3360DM-T2QU` (origin at the optical centre, cutout on Edge.Cuts, lens outline on B.Fab) is drawn from these figures (`kicad-generator/references/circuit-blocks-mouse.md`, MouseSensorPMW3360).

Why the stack matters:

- A Z error moves the image out of focus: SQUAL falls, tracking breaks on dark or glossy pads, and lift-off height changes. The datasheet asks for the feet close to the lens opening, which keeps the surface under the lens at the feet's height on soft pads and when the mouse rocks (common practice reasoning). Feet wear lowers Z directly: aim for the middle of the window.
- Button presses must not flex the PCB near the sensor (the datasheet asks to minimise PCB motion). Support the board under the switches; put screws or ribs between switches and sensor (common practice).
- Discrete-LED sensors (PAW3212, PAW3220, PAW3311) also need the LED in the position the lens drawing gives, because the lens includes the light pipe that sets the grazing angle (common practice: follow PixArt's reference design exactly).
- The base plate opening and the sensor rotation must match: register 0x0D rotates by 90° steps but the datasheet recommends 0°; Angle_Tune (0x11) trims −30° to +30° in firmware.
- Keep dust out of the lens path; a dirty lens shows as low SQUAL (common practice).

## 4. Buttons

Switch types:

| Type | Contacts | Notes |
|---|---|---|
| Mechanical micro switch, SPST-NO | COM, NO | Cheapest; needs a time-based debounce |
| Mechanical micro switch, SPDT | COM, NO, NC | Allows the latch debounce below |
| Optical switch | LED + phototransistor, shutter on the plunger | No contact bounce; the LED draws current, so a wireless mouse strobes it (common practice) |

Rated life: Omron's mouse switch line, now sold under the Aratas name, lists D2FC-F-7N(20M), D2FC-F-7N(60M) and D2FC-F-7N(100M); the suffix appears to be the rated life in millions of operations (unverified: the datasheet asset did not load). Read the datasheet's rated load: micro switches are rated for a minimum current, and logic-level currents can be below it. Omron's D2F datasheet (the subminiature PCB switch whose 12.8 × 5.8 mm body and three terminals at 5.08 mm, labelled COM, NO, NC, most mouse switches copy): D2F-01 rated 0.1 A at 30 V DC with a minimum load of 1 mA at 5 V DC (the table layout is ambiguous), operating force 1.47 N maximum (D2F-01F 0.74 N maximum), operating position 5.5 ± 0.3 mm above the board. An MCU's internal pull-up (about 13 kΩ, 0.25 mA at 3.3 V, computed) is below that 1 mA: the 100 nF across the line dumps a short discharge through the contact on each press (common practice), or fit a 3.3 kΩ pull-up (1 mA, computed) on a corded mouse: the generator's `MouseControls` block does that with `pullups='3k3'`.

Why mice start double clicking: as the contacts wear and oxidise, bounce on release or press lasts longer than the debounce window, and the firmware sees two presses (common practice). Longer debounce hides it at the cost of latency; an SPDT latch removes it.

Debounce strategies:

| Strategy | Press latency | How |
|---|---|---|
| Deferred | Equal to the window (5–20 ms is typical, common practice) | Report after N ms of stable level |
| Eager | None | Report the first edge, then ignore the pin for a lockout time (about 5 ms, common practice) |
| SR latch (SPDT) | None, and immune to bounce | Set on NO closing, reset on NC closing |

The latch works because a bouncing contact only touches the side it is moving to; the other side stays open, so the latch holds its state. Wire COM to ground and NO and NC to two inputs with pull-ups (common practice).

```c
// Eager debounce with lockout, one bit per button. Call every 1 ms.
#define LOCKOUT_MS 5
static uint8_t state, lock[8];

uint8_t buttons_update(uint8_t raw)            // raw: 1 = pressed
{
    for (int i = 0; i < 8; i++) {
        uint8_t bit = 1u << i;
        if (lock[i]) { lock[i]--; continue; }
        if ((raw ^ state) & bit) {             // first edge counts at once
            state ^= bit;
            lock[i] = LOCKOUT_MS;
        }
    }
    return state;
}

// SPDT latch: no_low / nc_low are the two contact inputs (true = contact closed).
static bool latched;
bool spdt_update(bool no_low, bool nc_low)
{
    if (no_low && !nc_low) latched = true;     // reached NO: pressed
    else if (nc_low && !no_low) latched = false; // back on NC: released
    return latched;                             // both open: in flight or bouncing, hold
}
```

More debouncing patterns (held-at-boot, auto-repeat): `embedded-firmware/references/io-patterns.md` section 3.

## 5. Scroll wheel

Mechanical quadrature encoder: two contacts A and B close in a Gray-code sequence, so exactly one changes per step. One direction runs 00 → 01 → 11 → 10 → 00, the other the reverse.

| prev AB → new AB | Step |
|---|---|
| 00→01, 01→11, 11→10, 10→00 | +1 |
| 00→10, 10→11, 11→01, 01→00 | −1 |
| no change | 0 |
| 00↔11, 01↔10 (both changed) | invalid: missed edge or bounce, ignore |

Detents and pulses: a pulse is one full A/B cycle (4 edges). ALPS EC11E parts have 18 detents with 9 pulses, 30/15 or 36/18, so each detent is half a cycle, 2 edges (computed: 4 × 9 / 18). Count edges with the table, then emit one wheel step per edges-per-detent. Rating: 10 mA at 5 V DC, 15,000 cycles (EC11E, a panel encoder; mouse-wheel encoders are specialised parts with their own datasheets). Bourns PEC09-2215F-N0012, the side-shaft encoder the plugin's mouse template uses as a stand-in: 24 detents / 12 pulses (2 edges per detent), 10 mA at 5 V DC, 30,000 cycles, contact bounce 5 ms maximum at 15 RPM, 6 mm flatted shaft in an M7 bushing. Real mouse wheels use hollow-shaft mouse encoders (Alps EC10E family, TTC, Kailh) whose drawings were not available for this plugin: draw their footprint from the maker's drawing before replacing the PEC09.

```c
// Quadrature decode: index = (prev << 2) | now, values per the table above.
static const int8_t qdec[16] = { 0, +1, -1, 0,  -1, 0, 0, +1,  +1, 0, 0, -1,  0, -1, +1, 0 };
static uint8_t prev_ab;
static int8_t edges;

int8_t wheel_poll(uint8_t ab, uint8_t edges_per_detent)   // ab = (A << 1) | B
{
    edges += qdec[(prev_ab << 2) | ab];
    prev_ab = ab;
    if (edges >= edges_per_detent)  { edges -= edges_per_detent; return +1; }
    if (edges <= -edges_per_detent) { edges += edges_per_detent; return -1; }
    return 0;
}
```

Poll the encoder at 1 kHz or decode on pin-change interrupts; a hardware quadrature counter (STM32 timer encoder mode, ESP32 PCNT) also works (`peripherals/references/imu-and-motion.md` section 9). Bounce on one contact produces +1/−1 pairs that cancel, so the table absorbs most of it.

Optical wheel encoders: an IR LED shines through a slotted wheel onto a dual phototransistor, giving A/B without contact bounce or wear; the LED current must be strobed in a wireless mouse (common practice). Slotted-sensor circuits: `peripherals/references/optical-and-light-sensors.md`.

Tilt: a wheel that tilts left and right presses two side switches; send them as AC Pan steps or as extra buttons (common practice).

High-resolution scrolling: `peripherals/references/hid-usb-and-ble.md` section 7.6.

## 6. MCU and radio choices

| MCU | USB | Radio | Notes | LCSC |
|---|---|---|---|---|
| ATmega32U4 | USB 2.0 device (full speed) | — | 5 V AVR; the sensor's VDDIO is at most 3.6 V, so add level shifting or run the AVR at 3.3 V | C44854 (ATMEGA32U4-AU) |
| STM32F042 / STM32F072 | Full speed, crystal-less: HSI48 trimmed by the clock recovery system from USB SOF | — | SPI1 on PA5/PA6/PA7, USB on PA11/PA12 | — |
| RP2040 | USB 1.1 controller and PHY, device full speed | — | 12 MHz crystal for the USB boot loader; PIO for extra SPI or encoders | C2040 |
| CH32V203 | Two full-speed USB interfaces | — | RISC-V up to 144 MHz | — |
| CH32V208 | Full-speed USB | BLE 5.3 | Wired plus BLE in one part | — |
| CH582 / CH583 | Two full-speed USB host/device | BLE 5.3 | CH583: 512 KB flash, 32 KB SRAM, +6 dBm | — |
| CH592 | Full-speed USB | BLE 5.4, 2M PHY | 26 KB SRAM | — |
| CH585 | USB 2.0 high speed (480 Mbit/s, PHY inside) plus full speed | BLE 5.4, 2M PHY | Fits a high-polling dongle; CH584 drops the HS port | — |
| CH32V307 | USB 2.0 high speed with built-in PHY, plus full-speed OTG | — | 144 MHz RISC-V | — |
| STM32F7x3 | OTG high speed with on-chip HS PHY, plus OTG FS | — | Cortex-M7 | — |
| nRF52840 | Full-speed USB device | BLE, 802.15.4, 2.4 GHz proprietary | 1.7–5.5 V supply | C190794 (NRF52840-QIAA-R) |
| nRF52833 | Full-speed USB (12 Mbit/s) | BLE 5.4, proprietary | −40 to 105 °C | — |
| nRF54L15 | none | BLE, proprietary up to 4 Mbit/s | RX 3.4 mA, TX 4.8 mA at 0 dBm, 3 V; sleep 0.7–2.9 µA | — |
| nRF54LM20A | High-speed USB | BLE, proprietary up to 4 Mbit/s | CSP98 in production, QFN52 sampling | — |
| ESP32-S3 | Full-speed USB OTG (shares the PHY with USB-Serial-JTAG) | Wi-Fi, BLE | Radio current far above the Nordic parts (`microcontrollers/references/mcu-selection.md` section 2); fine for corded devices | — |

Polling rate is set by the USB speed:

| USB speed | Scheduling unit | bInterval → period | Max reports/s per interrupt endpoint |
|---|---|---|---|
| Full speed | 1 ms frame | 1 → 1 ms (Windows rounds 2–3 to 2, 4–7 to 4, 8–15 to 8 ms ...) | 1000 |
| High speed | 125 µs microframe | period = 2^(bInterval − 1) microframes: 1 → 125 µs, 2 → 250 µs, 3 → 500 µs, 4 → 1 ms | 8000 (computed) |

The USB 2.0 specification limits high-speed interrupt bInterval to 1–16 (unverified: USB-IF publishes the USB 2.0 text only inside a ZIP archive; Microsoft's table caps the period at 32 microframes).

Wireless links:

| Link | Report latency | Notes |
|---|---|---|
| Proprietary 2.4 GHz with a USB dongle (Nordic Enhanced ShockBurst or vendor protocols) | Set by firmware: 1 ms or less is possible because a short packet takes well under 100 µs on air at 2 Mbit/s (computed: 20 bytes × 8 / 2 Mbit/s = 80 µs plus acknowledgement and ramp-up) | Needs a dongle and your own pairing; Nordic's ESB driver offers 1 and 2 Mbit/s, plus 250 kbit/s or 4 Mbit/s on radios that support them (`esb.h` in the nRF Connect SDK repository) |
| BLE HID (HOGP) | At least one connection interval: 7.5 ms minimum (133 events/s); hosts often choose longer | No dongle; works with phones and PCs; Core 6.2 Shorter Connection Intervals reach 375 µs only when both controllers and hosts support them |

Peripheral latency lets an idle BLE mouse skip events while still sending at the next event when it moves (computed with `ble_conn_check.py`):

```sh
python3 iot-systems/scripts/ble_conn_check.py --interval-min 7.5 --interval-max 7.5 --latency 30 --timeout 2000
# worst-case wait central->peripheral 232.5 ms, peripheral->central 7.5 ms
python3 iot-systems/scripts/ble_conn_check.py --interval-min 15 --interval-max 15 --latency 30 --timeout 6000 --apple
# Apple's rules: 15 ms minimum; peripheral->central 15 ms, central->peripheral 465 ms
```

## 9. Power budget for a wireless mouse

| Block | Moving | Idle on the desk | Asleep |
|---|---|---|---|
| Sensor | Run current (table in section 2) | Rest1/Rest2 | Rest3 or shutdown, wake on MOTION or a button |
| Radio | One packet per report | BLE: peripheral latency; dongle: nothing to send | Disconnected, or long latency |
| MCU | Wakes per report and per sensor read | Sleeps between rare events | Deepest sleep with GPIO wake |

Worked example (computed; assumptions marked): usage 2 h moving, 6 h idle, 16 h asleep per day; 3.0 V rail.

- BLE event (assumption: 0.5 ms radio on per event): TX of an 8-byte report notification is (1 + 4 + 2 + 15 + 4 + 3) × 8 = 232 µs on 1M PHY with encryption (packet format as in `iot-systems/references/ble.md` section 5), at 4.8 mA; 268 µs RX/ramp at 3.4 mA (nRF54L15); plus 0.1 ms CPU at 3 mA (assumption) = 2.33 µC per event.
- Office mouse, PMW3610 + nRF54L15, 7.5 ms interval, latency 30 when idle: moving 0.6 mA + 2.33 µC × 133/s = 0.91 mA → 1.82 mAh; idle 20 µA sensor rest (assumption; check your sensor's datasheet) + 10 µA radio + 3 µA MCU → 0.20 mAh; asleep 5 µA sensor (assumption) + 3 µA → 0.13 mAh. Total 2.15 mAh per day.
- Gaming mouse, PMW3360 + 1 kHz proprietary link (assumption: 0.3 ms radio at 4.2 mA + 0.1 ms CPU per report = 1.56 µC): moving 16.3 + 1.56 = 17.9 mA → 35.7 mAh; idle in Rest2 64 µA → 0.38 mAh; asleep in Rest3 35 µA → 0.56 mAh. Total 36.7 mAh per day.

| Battery | Equivalent capacity at 3.0 V | Office mouse | Gaming mouse |
|---|---|---|---|
| 1 × AA alkaline (assumption: 2000 mAh usable at 1.2 V average; Energizer E91 gives capacity only as a chart to 0.8 V) + boost at 85 % average (assumption) | 2000 × 1.2 × 0.85 / 3.0 = 680 mAh | 317 days | 18.5 days |
| 500 mAh Li-Po (example cell), LDO to 3.0 V, 90 % usable (assumption) | 450 mAh | 210 days | 12.3 days |
| Same Li-Po with a 90 % buck at 3.7 V average (assumption) | 500 mAh | 233 days | 13.6 days |

Lessons: a gaming sensor's run current sets the battery life, not the radio; the PAW3395 (1.3–1.7 mA) makes 1 kHz wireless practical where a PMW3360 (16–37 mA) does not. The boost converter must start from a tired AA: TPS61099 runs from 0.7 V input with about 1 µA quiescent current, but TI gives only up to 75 % efficiency at a 10 µA load, which is where an idle mouse spends most hours. Li-Po charging and power path: `electronics-fundamentals/references/power-and-batteries.md` (TP4056-class for simple builds, a power-path charger when the mouse must work on the cable with a flat cell).

## 11. Trackpads and trackballs

- Capacitive trackpad modules: Cirque Pinnacle (I2C or SPI) and Azoteq IQS5xx have QMK drivers; ZMK's pointing guide shows Cirque Pinnacle over SPI. They report relative motion and gestures; firmware maps them to the same HID report.
- Trackballs: a PixArt sensor looking at the ball through the lens (QMK keyboards often use PMW3360/PMW3389), or a Pimoroni trackball module (QMK driver). Keep the ball-to-lens distance in the lens window, exactly as for a desk.

## 12. Wiring

PMW3360 pins: 1, 2, 6, 14, 16 NC; 3 VDDPIX (internal LDO output: 4.7 µF + 100 nF to GND, no load); 4 VDD; 5 VDDIO; 7 NRESET; 8 GND; 9 MOTION; 10 SCLK; 11 MOSI; 12 MISO (10 kΩ pull-up to the MCU supply); 13 NCS; 15 LED_P (LED anode, 39 Ω from the 1.9 V VDD rail). Values from the v1.30 wireless-mouse reference schematic. SPI: up to 2 MHz; the sensor samples MOSI on SCLK rising edges and drives MISO on falling edges (no mode number given; mode 3 is common in drivers, common practice); write = address | 0x80 then data, read = address with bit 7 clear. Delays: tSRAD 160 µs after a read address, tSWW/tSWR 180 µs after a write, tSRR 20 µs after a read.

Drive NCS as a plain GPIO on every MCU (common practice: a burst holds NCS low across many bytes). VDDIO = the MCU's 3.3 V; VDD = 1.9 V from a separate LDO.

| Sensor pin | RP2040 (SPI0) | STM32F042 / F072 (SPI1, AF0) | nRF52840 (SPIM, any GPIO) | ESP32-S3 (SPI2 IO_MUX) |
|---|---|---|---|---|
| SCLK (10) | GPIO18 SPI0 SCK | PA5 SPI1_SCK | example P0.xx of your choice | GPIO12 |
| MOSI (11) | GPIO19 SPI0 TX | PA7 SPI1_MOSI | any GPIO | GPIO11 |
| MISO (12) | GPIO16 SPI0 RX | PA6 SPI1_MISO | any GPIO | GPIO13 |
| NCS (13) | GPIO17 as GPIO | PA4 as GPIO | any GPIO | GPIO10 as GPIO |
| MOTION (9) | any GPIO, falling-edge IRQ | any pin with EXTI | any GPIO with sense, for wake from System OFF (check the product specification) | an RTC-capable GPIO for deep-sleep wake |
| NRESET (7) | any GPIO, or tie high | any GPIO | any GPIO | any GPIO |
| USB D−/D+ | dedicated USB pins | PA11 / PA12 | dedicated D−/D+ | GPIO19 / GPIO20 |

Notes per MCU:

- RP2040: USB device is full speed only; a 12 MHz crystal is needed for the USB boot loader (`microcontrollers/references/rp2040-rp2350.md`).
- STM32F042/F072: enable HSI48 with the clock recovery system synchronised to USB SOF for crystal-less USB; on the STM32F042's 20- and 28-pin packages PA11/PA12 share pins with PA9/PA10 and are selected through SYSCFG_CFGR1.
- nRF52840: pins are routed through PSEL registers; avoid P0.09/P0.10 (NFC antenna pins by default) and the pins the product specification reserves for low-frequency I/O near the radio (`microcontrollers/references/nrf52-nrf54.md`).
- ESP32-S3: the USB OTG and USB-Serial-JTAG share one PHY; with the HID device running, flash and debug over UART or JTAG. ESP-IDF's `SPI_DEVICE_3WIRE` flag drives 3-wire sensors.

3-wire SPI sensors (PMW3610, PAW3212, PAW3220, PAW3311) share one bidirectional SDIO line. Use the MCU's half-duplex mode (ESP-IDF `SPI_DEVICE_3WIRE`), or join MOSI to SDIO through a series resistor and read on MISO (common practice), or bit-bang.

PMW3360 burst read (own code; `spi_xfer`, `cs_low/high`, `delay_us` are your HAL):

```c
#define PMW_MOTION_BURST 0x50
typedef struct { int16_t dx, dy; uint8_t squal; bool lifted; } pmw_motion_t;

static void pmw_write(uint8_t reg, uint8_t val)
{
    cs_low(); spi_xfer(reg | 0x80); spi_xfer(val); cs_high();
    delay_us(180);                                  // tSWW / tSWR
}

bool pmw3360_read_motion(pmw_motion_t *m)          // call when MOTION is low
{
    uint8_t b[12];
    pmw_write(PMW_MOTION_BURST, 0x00);              // any value arms the burst
    cs_low();
    spi_xfer(PMW_MOTION_BURST);
    delay_us(35);                                   // tSRAD_MOTBR
    for (int i = 0; i < 12; i++) b[i] = spi_xfer(0x00);
    cs_high();
    delay_us(1);                                    // tBEXIT >= 500 ns
    m->lifted = b[0] & 0x08;
    m->dx = (int16_t)(b[2] | (b[3] << 8));
    m->dy = (int16_t)(b[4] | (b[5] << 8));
    m->squal = b[6];
    return (b[0] & 0x80) && !m->lifted;             // MOT set and on the surface
}
```

## 13. PCB layout

- Sensor supplies: the PMW3360 v1.30 wireless reference schematic fits 4.7 µF + 100 nF at VDDPIX (pin 3) and 39 Ω from the 1.9 V rail to LED_P; supply noise must stay below 100 mVp-p from 10 kHz to 75 MHz. Use a dedicated LDO for VDD (1.8–2.1 V; the absolute maximum is 2.1 V, so a 2.5 V LDO is out), with a supply rise time of 0.15–20 ms.
- Lens area: cut the sensor and chip holes exactly per the assembly drawing; keep parts, tall components and stray light (status LEDs) away from the lens and base-plate opening (common practice).
- Board thickness: PMW3360's drawings assume 1.6 mm; another thickness changes Z.
- Switch footprints: copy the switch datasheet's PCB hole pattern; put the switches on stiff board areas, away from the sensor.
- Wheel encoder: mount it on the main PCB or a daughterboard with its datasheet hole pattern; keep the wheel axle grounded or isolated against ESD from the finger (common practice).
- USB: 90 Ω differential pair, short, over unbroken ground (`pcb-design/references/stackups-and-routing.md`); USBLC6-2SC6 (SOT-23-6L, LCSC C7519) at the connector; MCU-specific series resistors per the vendor's hardware design guide; no external D+ pull-up on MCUs that have one inside (`electronics-fundamentals/references/digital-interfaces.md` section 9).
- Antenna: chip antenna or PCB antenna at the front edge, no copper on any layer under it, no ground fill near it, away from the palm, the battery and the sensor cable (common practice; module rules in `peripherals/references/communication-modules.md`). Test range with a hand on the mouse.
- ESD: the sensor is rated 2 kV HBM; route button and wheel lines away from the shell seams, and give the USB shield a defined path to ground (`pcb-design/references/protection-and-mains-safety.md`).

## 14. Reference board in this plugin, and the other ways to build it

`kicad-generator/templates/nrf52840-mouse` is a complete, routed 60 × 85 mm 2-layer main board built from the generator's blocks (`MouseSensorPMW3360`, `MouseControls`, `UsbCPower`, `Charger`, `CellProtection`, two `Ldo`): Ebyte E73 nRF52840 module (BLE HID and USB HID), PMW3360 with the LM19-LSI lens over a board cutout, left / right / middle D2F-format switches, a scroll wheel in an 8 × 22 mm slot on a PEC09 stand-in encoder, a DPI key and a JST SH connector for a two-button side board, USB-C charging of one Li-ion / Li-Po cell. Its README has the GPIO map, the power tree, the checks and what is not verified. Firmware: the nRF Connect SDK's nRF Desktop application has a motion module that supports the PMW3360 (`CONFIG_DESKTOP_MOTION_SENSOR_PMW3360_ENABLE`) and runs as a BLE or USB mouse; the SDK's `peripheral_hids_mouse` sample is the smaller starting point (`peripherals/references/hid-usb-and-ble.md` section 8).

Choices the template makes, and the alternatives a project can switch to (each is a block argument or a few lines in the project files):

| Choice | Template | Alternatives |
|---|---|---|
| MCU / radio | nRF52840 module (BLE + full-speed USB in one part) | ESP32-S3 module (USB OTG + BLE, much higher radio current: corded or large battery); RP2040 or STM32F072 for a corded mouse (section 6); a proprietary 2.4 GHz dongle link for 1 kHz wireless (nRF52840 with ESB on both ends) |
| Sensor | PMW3360, 1.9 V from a TLV75519 LDO (`Ldo` block `part='TLV75519'`) | PAW3395 / PAW3399 (same lens family, far lower run current, needs its own datasheet and footprint); office sensors PMW3610 / PAW3212 for long battery life (section 2) |
| Power | One Li-ion / Li-Po cell, BQ24075 power-path charger from USB-C (the mouse works on the cable with a flat cell), DW01A protection, AP2112K 3.3 V with a slide switch on its EN | Cell with its own protection board (drop `CellProtection`); AA cells with a boost converter (PixArt's v1.30 wireless reference boosts the battery straight to the sensor's 1.9 V with a TI TPS61220, 4.7 µH, 1 MΩ / 208 kΩ feedback; see section 9 for the tired-cell start-up and light-load efficiency limits); corded only: drop charger, protection and cell and feed the 3.3 V LDO from VBUS |
| Buttons | D2F-format SPDT switches wired COM + NC to the line, NO to GND, 100 nF per line, internal pull-ups | 3.3 kΩ pull-ups for a corded build (`HW_BUTTON_PULLUPS=3k3`, 1 mA per pressed switch, the D2F-01 minimum load); NO and NC on two inputs with COM to GND for the SR-latch debounce (section 4); optical switches (strobe the LED on battery) |
| Wheel | 3-pin quadrature encoder, 1 MΩ pull-ups (PixArt wireless reference: 3.3 µA per closed contact instead of about 250 µA with an internal pull-up, computed) | Mouse hollow-shaft encoder on its own footprint; optical wheel (section 5) |
| Side buttons | JST SH 4-pin to a side board (S1, S2, GND, switched 3.3 V) | Switches on the main board where the shell allows |
| Antenna | Module antenna end on the rear edge (the USB-C and wheel take the front) | Antenna at a front corner for range (Quick rules); test with a hand on the mouse either way |

Battery estimate for the template (computed; assumptions marked): moving, the sensor draws 16.3 mA (IDD_RUN1) through the linear LDO chain, so about the same from the cell, plus about 3 mA for the radio and MCU (assumption): about 25 h of continuous motion per 500 mAh. Asleep, the AP2112K (55 µA) and TLV75519 (25 µA) quiescent currents dominate: about 0.12 mA with the sensor in Rest3 (32 µA), DW01A (3 µA) and the battery divider (2 µA), or about 6 months per 500 mAh (the nRF52840's own sleep current comes on top). Switch the 1.9 V LDO from a GPIO or choose lower-IQ regulators when standby time matters.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| Sensor ID reads 0x00 or 0xFF | NCS not pulsed after power-up, VDDIO missing or below VDD, SPI too fast | Pulse NCS high-low, check VDDIO ≥ VDD, SPI ≤ 2 MHz, wiring of MOSI/MISO |
| No motion after power-up (PMW3360) | SROM not loaded, rest left enabled during the upload, SROM_ID read wrong | Follow section 1 step by step; read SROM_ID first; run the CRC self-test |
| Jitter or jumps on some pads | Lens Z outside 2.2–2.6 mm, lens not seated, dust | Check the stack against the drawing; log SQUAL on the problem surface |
| Cursor moves while lifted | Lift-off at + 3 mm, or Z too short | Set Lift_Config to + 2 mm; run the lift cut-off calibration (needs the calibration SROM) |
| First movement after idle lags | Sensor in Rest3 (500 ms frames) | Shorten the downshift registers or wake the sensor on a button press |
| Axes swapped or inverted | Sensor rotated in the shell | Swap or negate in firmware, or use register 0x0D |
| Double clicks | Contact bounce longer than the debounce window as the switch wears | SPDT latch, eager debounce with lockout, better switch |
| Wheel skips or scrolls backwards | Wrong edges per detent, bounce, polling too slow | State-table decode, edges per detent = 4 × pulses / detents, poll at 1 kHz |
| Battery lasts days | Gaming sensor, rest disabled (Config2 0x00), latency 0 while idle | Office sensor or PAW339x, Config2 0x20, peripheral latency |

## Corrections to common advice

- **"Higher DPI is better."** CPI is a gain; the OS pointer setting multiplies it again. What matters is resolution error (0.4 % on PAW3395, 1 % on PMW3360), maximum speed and acceleration, lift-off and surface tolerance. Very high CPI also needs 16-bit report fields (computed in Quick rules).
- **"Debounce every button for 20 ms."** A deferred 20 ms debounce adds 20 ms to every click. Eager debounce adds nothing, and an SPDT latch ignores bounce entirely (common practice).
- **"The SROM file is free to share."** The PMW3360 datasheet calls it a supplied firmware file and gives no licence; PixArt does not publish it (unverified: licence terms not public).

## Sources

- https://www.pixart.com/products-detail/10/PMW3360DM-T2QU
- https://www.pixart.com/products-detail/4/PMW3389DM-T3QU
- https://www.pixart.com/products-detail/129/PAW3395DM-T6QU
- https://www.pixart.com/products-detail/130/PAW3399DM-T4QU
- https://www.pixart.com/products-detail/131/PAW3311DB-T2MU
- https://www.pixart.com/products-detail/21/PMW3610DM-SUDU
- https://www.pixart.com/products-detail/20/PAW3212DB-TJDT
- https://www.pixart.com/products-detail/19/PAW3220LU-TJDU
- https://www.lcsc.com/product-detail/C20612443.html — PMW3360DM-T2QU listing; PixArt publishes no datasheet, so the datasheet linked there was used: https://datasheet.lcsc.com/datasheet/pdf/c018c3e1d470821feefadd37e2f785d5.pdf
- PMW3360DM-T2QU Product Datasheet Version 1.30 (6 April 2016), copy saved by the user (read 2026-10-12): Figures 3, 4 and 6 (package, assembly and lens drawings), Table 5 (supply currents), the wireless and corded reference schematics. The copy ends at the register table, so the SROM download procedure in section 1 comes from the LCSC copy above.
- https://omronfs.omron.com/en_US/ecb/products/pdf/en-d2f.pdf — Omron D2F subminiature basic switch (dimensions, terminal order, ratings, minimum load, operating force)
- https://www.bourns.com/docs/Product-Datasheets/PEC09.pdf — Bourns PEC09 encoder (detents / pulses, rating, life, bounce, shaft)
- https://www.ti.com/lit/ds/symlink/tlv755p.pdf — TI TLV755P LDO (the 1.9 V sensor supply in the template)
- https://developer.nordicsemi.com/nRF_Connect_SDK/doc/2.4.0/nrf/applications/nrf_desktop/doc/motion.html — nRF Desktop motion module (PMW3360 and PAW3212 support)
- https://docs.qmk.fm/features/pointing_device
- https://docs.zephyrproject.org/latest/build/dts/api/bindings/input/pixart%2Cpmw3610.html
- https://docs.zephyrproject.org/latest/build/dts/api/bindings/input/pixart%2Cpaw32xx.html
- https://zmk.dev/docs/features/pointing
- https://zmk.dev/docs/development/hardware-integration/pointing
- https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/usbspec/ns-usbspec-_usb_endpoint_descriptor
- https://www.bluetooth.com/bluetooth-core-6-2-feature-overview
- https://raw.githubusercontent.com/nrfconnect/sdk-nrf/main/include/esb.h — ESB bit rates
- https://www.nordicsemi.com/Products/nRF52840
- https://www.nordicsemi.com/Products/nRF52833
- https://www.nordicsemi.com/Products/nRF54L15
- https://www.nordicsemi.com/Products/nRF54LM20A
- https://github.com/openwch/ch32v307
- https://github.com/openwch/ch32v20x
- https://github.com/openwch/ch583
- https://github.com/openwch/ch585
- https://github.com/openwch/ch592
- https://www.st.com/en/microcontrollers-microprocessors/stm32f7x3.html
- https://www.st.com/en/microcontrollers-microprocessors/stm32f0x2.html
- https://www.st.com/resource/en/datasheet/stm32f072c8.pdf
- https://www.st.com/resource/en/datasheet/stm32f042f6.pdf
- https://pip-assets.raspberrypi.com/categories/814-rp2040/documents/RP-008371-DS-1-rp2040-datasheet.pdf
- https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/spi_master.html
- https://docs.espressif.com/projects/esp-usb/en/latest/esp32s3/usb_device.html
- https://www.aratas.com/us-en/products/switches/D2FC
- https://tech.alpsalpine.com/e/products/category/encorders/sub/01/series/ec11e/
- https://data.energizer.com/pdfs/e91.pdf
- https://www.ti.com/product/TPS61099
- https://www.lcsc.com/product-detail/C2040.html
- https://www.lcsc.com/product-detail/C7519.html
- https://www.lcsc.com/product-detail/C44854.html
- https://www.lcsc.com/product-detail/C190794.html
- Battery-life, latency, counts-per-report and packet-time figures computed from the values above and with `iot-systems/scripts/ble_conn_check.py`.
