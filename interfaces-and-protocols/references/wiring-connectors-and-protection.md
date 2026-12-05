# Wiring, connectors and protection

Use this file when a signal or supply leaves the board: choosing an interface for the distance, speed, node count and noise, picking wire-to-board connectors and wire gauge, crimping, deciding where cable shields connect, translating levels, adding galvanic isolation, and sizing ESD and surge protection per interface. Related plugin files: the bus summaries, cable-length table and per-interface ESD table in `electronics-fundamentals/references/digital-interfaces.md` sections 15 and 16; DC input protection, TVS selection, isolation spacing and optocoupler inputs in `pcb-design/references/protection-and-mains-safety.md`; cable radiation, shield termination, filters and the IEC 61000-4-2/-4-4/-4-5 level tables in `pcb-design/references/emc-design-and-precompliance.md`; on-board bus details in `interfaces-and-protocols/references/spi-i2c-1wire-i2s.md`; USB and Ethernet ports in `interfaces-and-protocols/references/usb-and-ethernet.md`; I2C pull-ups with cable capacitance in `interfaces-and-protocols/scripts/i2c_pullup.py`.

## Quick rules

- Choose the interface from distance, speed, node count and noise first (section 1); the connector follows from it.
- I2C, SPI, I2S and TTL UART are board buses. Beyond about 1 m use a differential interface (RS-485, CAN, Ethernet, USB) or a dedicated extender.
- Run every signal with its return in the same cable; use twisted pairs for differential and fast lines.
- Rate a connector from its maker's datasheet at the wire gauge you use: JST PH 2 A with AWG24 at 100 V, XH 3 A with AWG22 at 250 V, SH 1 A with AWG28 at 50 V, GH 1 A with AWG26 at 50 V.
- Use the crimp contact made for the wire gauge and insulation diameter, crimped with the maker's tooling. Never solder a crimp contact (common practice).
- Ship only keyed, polarised connectors; use locking ones where vibration or cable pull is possible (GH rather than SH, for example), and different connectors for different supplies (common practice).
- Size wire for voltage drop as well as current: the loop resistance is twice the cable length (section 3).
- Cable shields: below about 1 MHz grounding one end is acceptable; above about 1 MHz ground both ends with 360° bonds; for remote sensors ground one end directly and the other through 10–100 nF (ADI MT-095).
- Bond the shield to chassis or I/O ground where the cable enters, never to logic ground in the middle of the board (`emc-design-and-precompliance.md` section 5).
- Protect every pin that leaves the enclosure at the connector: working voltage above the normal signal, clamp below the absolute maximum of what it protects, shortest path to the ground the surge current must reach.
- Design ESD for at least ±4 kV contact and ±8 kV air (EN 55035, residential); industrial products usually need 6 kV contact (`protection-and-mains-safety.md` section 3).
- Count protection capacitance in the signal budget: it adds to I2C Cb and loads USB and Ethernet pairs.
- Between separately powered boxes, across buildings, or near motors and contactors, isolate: digital isolator plus isolated DC/DC, or isolated transceivers.
- A digital isolator without an isolated supply on the far side isolates nothing; route nothing else across the barrier.
- Qwiic and STEMMA QT share one pinout on a 4-pin JST SH connector; STEMMA (JST PH) uses another. Check each board's supply voltage before connecting.

## 1. Choosing an interface

| Interface | Practical length | Rate | Nodes | Noise immunity | Needs common ground | Isolation option |
|---|---|---|---|---|---|---|
| I2C | under about 1 m at 100 kHz | 0.1–1 Mbit/s | limited by Cb: 400 pF (550 pF Fm+) | low | yes | ISO1540 |
| I2C over PCA9615 | at least 3 m at 1 MHz, longer when slower | to 1 MHz | multipoint | differential, ground offset to about 0.5 × VDD(B) | partly | — |
| I2C over P82B715 | about 30 m at 100 kHz (quick design) | 100 kHz | several modules | medium | yes | — |
| SPI | on board; under about 30 cm off board | 1–80 MHz on board | one CS per device | low | yes | ISO7721-class isolators |
| TTL UART | under 1–2 m | to about 1 Mbit/s | 2 | low | yes | ISO7721-class |
| RS-232 | about 15 m | to 250 kbit/s (MAX3232) | 2 | medium | yes | isolators |
| RS-485 | 1200 m at low rates; length × rate below 10^7 m·bit/s | to 50 Mbit/s (THVD1450) | 32 unit loads, 256 with 1/8-UL parts | high; −7 to +12 V common mode | reference conductor | isolated transceivers |
| CAN | 40 m at 1 Mbit/s; about 500 m at 125 kbit/s | to 1 Mbit/s classic, more with FD | up to 30 per ISO 11898 | high | reference | isolated transceivers |
| 1-Wire | about 200 m cable weight (resistor), 500 m (active pull-up) | about 14 kbit/s | many | low to medium | yes | — |
| USB 2.0 | 5 m | 12 / 480 Mbit/s | one host, hubs | medium | yes (shield) | USB isolators |
| Ethernet | 100 m | 10/100 Mbit/s and up | switched star | high; transformer isolated | no | built in (magnetics) |

Sources: `digital-interfaces.md` section 16 (RS-232, UART, USB, Ethernet lengths are common practice there), the PCA9615 and P82B715 datasheets, ADI AN148, TI SLLA272 and SLOA101 via `digital-interfaces.md` sections 6 and 7. The UART, RS-485 and CAN physical layers are summarised in `digital-interfaces.md` sections 5–7 and covered in depth in `interfaces-and-protocols/references/uart-rs232-rs485.md` and `interfaces-and-protocols/references/can-and-lin.md`.

Decision rules (common practice):

- Inside one enclosure, on one ground: I2C or SPI.
- To a sensor 1–3 m away on its own cable: I2C with PCA9615, RS-485 to a small remote MCU, or 1-Wire for temperature only.
- Several nodes over tens to hundreds of metres: RS-485 (Modbus) or CAN.
- Between buildings, near VFDs, contactors or long outdoor runs: isolated RS-485 or CAN, or Ethernet.
- Strong local noise sources: prefer differential signalling, twisted pairs, shielding and isolation over slower clocks alone.

## 2. Connector families

### 2.1 Wire-to-board connectors (maker datasheets)

| Family | Pitch | Rating | Wire | Temperature | Contacts / housings | Notes |
|---|---|---|---|---|---|---|
| JST PH | 2.0 mm | 2 A AC/DC (AWG24), 100 V | AWG32–24, insulation 0.5–1.5 mm | −40 to +105 °C | SPH-002T-P0.5S (AWG30–24), SPH-004T-P0.5S (AWG32–28); housing PHR-n | Friction lock; batteries, small sensors |
| JST XH | 2.5 mm | 3 A AC/DC (AWG22), 250 V | AWG30–22, insulation 0.9–1.9 mm | −25 to +85 °C | SXH-001T-P0.6 (AWG28–22), SXH-002T-P0.6 (AWG30–26); housing XHP-n | Common on balance leads and hobby boards |
| JST SH | 1.0 mm | 1 A AC/DC (AWG28), 50 V | AWG32–28, insulation 0.4–0.8 mm | −25 to +85 °C | SSH-003T-P0.2-H; housing SHR-nnV-S | Qwiic / STEMMA QT; fragile, no positive lock |
| JST GH | 1.25 mm | 1 A AC/DC (AWG26), 50 V | AWG30–26, insulation 0.76–1.0 mm | −40 to +105 °C | SSHL-002T-P0.2; housing GHR-nnV-S | Positive latch; drones, robotics |
| Molex Micro-Fit 3.0 | 3.0 mm | (unverified: Molex pages could not be read) | — | — | — | Dual-row power and signal; take ratings per circuit count from the Molex product specification |
| PCB terminal blocks (Phoenix Contact and others) | 3.5–5.08 mm typical (common practice) | per maker and per approval; IEC and UL ratings of one part differ (common practice) | per maker | per maker | — | Field wiring; use ferrules on stranded wire (common practice); Phoenix Contact product pages could not be read for this file |

Headers checked on lcsc.com (check stock before ordering):

| Header | Family | Mounting | LCSC |
|---|---|---|---|
| JST B2B-PH-K-S(LF)(SN) | PH, 2 pins | through-hole, top entry | C131337 |
| JST S2B-PH-K-S(LF)(SN) | PH, 2 pins | through-hole, side entry | C173752 |
| JST B4B-XH-A(LF)(SN) | XH, 4 pins | through-hole, top entry | C144395 |
| JST SM04B-SRSS-TB(LF)(SN) | SH, 4 pins (Qwiic) | SMD, side entry | C160404 |
| JST BM04B-SRSS-TB(LF)(SN) | SH, 4 pins | SMD, top entry | C160390 |

- Connector ratings assume the stated wire gauge and include temperature rise from the current. A thinner wire lowers the usable current (common practice: derate in proportion and check the wire's own rating).
- Mating counts are low on small crimp connectors; for connectors unplugged often, choose a family rated for it (common practice: check the durability line in the datasheet).
- Hobby boards say "JST" for several incompatible families; measure the pitch (1.0, 1.25, 2.0 or 2.5 mm) before ordering housings.

### 2.2 Qwiic and STEMMA QT

| Position | Qwiic / STEMMA QT (JST SH, 4 pins) | STEMMA (JST PH 2 mm, 4 pins), as listed by Adafruit |
|---|---|---|
| 1 | GND (black) | SCL (green) |
| 2 | V+ (red) | SDA (white) |
| 3 | SDA (blue) | V+ (red) |
| 4 | SCL (yellow) | GND (black) |

The two orders differ, so an adapter cable must map the wires by signal name, not by position.

- SparkFun Qwiic uses a polarised 4-pin JST connector at 1 mm pitch, two or more per board for daisy chaining, with 50–500 mm cables (SparkFun Qwiic pages). Adafruit's STEMMA QT follows the same pin order; its V+ may be 3–5 V, so every device must accept that range and shift levels to its own logic (Adafruit STEMMA QT technical specs).
- Every board usually carries its own pull-ups: count them (`spi-i2c-1wire-i2s.md` section 3.2). A chain of four cables of 100 mm adds about 24 pF at 60 pF/m (computed; cable value common practice).
- Keep Qwiic chains short and indoors; for metres, use the PCA9615-based differential extenders (section 1).

### 2.3 Pinout conventions for your own field connectors (common practice)

- Put ground next to every fast or sensitive signal; in a cable, pair each signal with a ground or its complement.
- Keep supply pins away from signal pins that cannot survive the supply voltage, so a half-inserted or offset plug cannot short them.
- Label pin 1 and every signal on the silkscreen and in the enclosure; use the same pin order on both ends.
- Use a different connector, keying or colour for each supply voltage.

## 3. Wire gauge, resistance and voltage drop

AWG conductor sizes follow d = 0.127 mm × 92^((36 − n) / 39) (the AWG definition; computed); resistance from annealed copper at 20 °C, 0.017241 Ω·mm²/m (computed):

| AWG | Diameter | Area | Resistance per metre | Loop drop per metre of cable at 1 A |
|---|---|---|---|---|
| 30 | 0.255 mm | 0.051 mm² | 339 mΩ | 0.68 V |
| 28 | 0.321 mm | 0.081 mm² | 213 mΩ | 0.43 V |
| 26 | 0.405 mm | 0.129 mm² | 134 mΩ | 0.27 V |
| 24 | 0.511 mm | 0.205 mm² | 84 mΩ | 0.17 V |
| 22 | 0.644 mm | 0.326 mm² | 53 mΩ | 0.11 V |
| 20 | 0.812 mm | 0.518 mm² | 33 mΩ | 0.067 V |
| 18 | 1.024 mm | 0.823 mm² | 21 mΩ | 0.042 V |
| 16 | 1.291 mm | 1.309 mm² | 13 mΩ | 0.026 V |

Stranded wire of the same gauge has slightly higher resistance, and copper resistance rises about 0.4 % per °C (common practice).

Worked example (computed): a 24 V, 2 A load at the end of 10 m of two-core cable. AWG22: loop 2 × 10 m × 53 mΩ = 1.06 Ω, drop 2.1 V (8.8 %). AWG18: 0.42 Ω, 0.84 V (3.5 %). Choose AWG18 if the load needs 23 V.

Current capacity: take it from the wire maker's table for the insulation temperature rating, bundling and ambient, and from the connector's rating at that gauge; a connector rating never exceeds what its crimp range allows (common practice). For sensor buses, voltage drop and supply droop at turn-on usually decide the gauge long before heating does.

## 4. Crimping and cable assembly

- Match the contact to the wire: JST lists separate contacts per gauge range and insulation diameter (tables above). A wire outside the range pulls out or cuts strands.
- Use the maker's tooling: JST names the AP-K2N press with MKS-L applicators and an APLMK die per contact (for example APLMK SPH002-05S for SPH-002T-P0.5S). Hand tools made for that contact are acceptable for prototypes (common practice).
- Inspect each crimp (common practice): conductor crimp on bare strands, insulation crimp on the jacket, no strands outside the barrel, small bell-mouth, contact not bent; then a pull test on samples.
- Do not tin stranded wire for crimps; use ferrules on stranded wire in screw terminals (common practice).
- Seat each contact until its lance clicks into the housing; tug it gently (common practice).
- Add strain relief: a cable tie point, clamp or overmould so the cable's weight never hangs on the contacts (common practice).
- Label both ends of field cables and keep a pin-to-pin wiring table with the design files.

## 5. Shielding and grounding

From ADI tutorial MT-095:

| Situation | Shield connection |
|---|---|
| Cable electrically short (under λ/20 of the highest interfering frequency), interference below about 1 MHz | One end is acceptable; avoids a low-frequency ground loop |
| Above about 1 MHz | Both ends, 360° bonds to the connector shells, metal-to-metal to the enclosure; required from about 10 MHz |
| Remote sensor where the far end must also be grounded | Hybrid: one end direct, other end through a 10–100 nF low-inductance ceramic capacitor (RF ground, no 50 Hz loop) |
| Coaxial cable carrying the signal return | Ground at the driving end; a single-ended receiver forces both ends |
| Twisted pair | Twisting shrinks the loop and cancels magnetic pickup; balanced receivers reject the remaining common-mode current |

- A pigtail loses most of the shield's effect at hundreds of megahertz; terminate the shield 360° at the connector shell, and the shell to chassis or I/O ground at the entry (`emc-design-and-precompliance.md` section 5).
- A cable shield is not a signal return. Run a separate return conductor (RS-485 reference, CAN ground) inside the shield (common practice; TI SLLA272 via `digital-interfaces.md` section 6.3).
- Ethernet: shield to chassis through 1 MΩ in parallel with 1–10 nF high-voltage capacitor (common practice, `digital-interfaces.md` section 12).
- Filter unshielded cables where they enter the enclosure (MT-095).

## 6. Ground loops and ground offsets

- A single-ended link (I2C, SPI, UART, 1-Wire) measures its signal against the local ground. Any voltage between the two grounds adds directly to the signal and noise current flows in the cable's return.
- Differential receivers tolerate a common-mode window: RS-485 −7 to +12 V (`digital-interfaces.md` section 6.1); PCA9615 ground offset up to about 0.5 × VDD(B) (NXP datasheet). Beyond the window, isolate.
- Break 50/60 Hz loops with isolation or hybrid shield grounding (section 5), not by lifting protective earth: the protective-earth connection is a safety function (common practice).
- Measure before deciding: the AC and DC voltage between the two grounds with everything running, motors and relays included (common practice; `electronics-fundamentals/references/measurement-and-debug.md`).

## 7. Level translation summary

| Signal | Use | Avoid | LCSC |
|---|---|---|---|
| I2C, SMBus, 1-Wire (open-drain) | PCA9306, BSS138 pass FET, LSF010x, TCA9548A channels | TXB-type auto-direction buffers | BSS138 (onsemi) C52895; TCA9548APWR C130026 |
| Open-drain or mixed, short, lightly loaded | TXS0102 / TXS0104E (under 70 pF, short traces) | long cables | TXS0102DCUR C53434 |
| Push-pull, direction known | 74LVC1T45 / 2T45 / 8T245 (direction pin) | — | — |
| Push-pull, direction unknown, very short | TXB0102 / TXB0104 | pull-ups under about 50 kΩ, long lines | — |
| 3.3 V into 5 V inputs, one way | 74AHCT125 or 74HCT245 at 5 V | 74HC parts (VIH 3.5 V at 5 V) | — |

Details and pitfalls: `digital-interfaces.md` section 14 and `spi-i2c-1wire-i2s.md` section 3.7. Translators do not protect against cable faults; keep the ESD and series-resistor network at the connector side of the translator (common practice).

## 8. Galvanic isolation

| Part | Function | Key data | Package |
|---|---|---|---|
| TI ISO7721 (ISO7720) | Two-channel digital isolator, 1 forward + 1 reverse (ISO7720: 2 forward) | 100 Mbit/s; 2.25–5.5 V each side; 5000 Vrms (DW, DWV) or 3000 Vrms (D); CMTI 100 kV/µs typical, 85 kV/µs minimum; outputs default high (F variant: low) | SOIC-8 or SOIC-16 wide |
| TI ISO1540 (ISO1541) | Bidirectional I2C isolator (ISO1541: unidirectional clock) | 1 MHz; 3–5.5 V each side; 2500 Vrms, VIOTM 4242 Vpk; side 1 low level 0.57–0.8 V at up to 3.5 mA; side 2 sinks up to 35 mA | SOIC-8 |
| TI UCC12050 | Isolated DC/DC with integrated transformer | 4.5–5.5 V in; 3.3, 3.7, 5.0 or 5.4 V out by SEL pin; 500 mW typical; 5 kVrms reinforced; 50–60 % efficiency | SOIC-16 wide |

- An isolated link needs an isolated supply on the far side: a UCC12050-class converter, a transformer driver, or the remote end's own supply (common practice).
- ISO1540 side 1 drives low only to 0.57–0.8 V: put it on a bus segment whose devices accept that as low (VIL 0.3 × VDD is 0.99 V at 3.3 V), and do not join it to another static-offset buffer (`spi-i2c-1wire-i2s.md` section 3.7).
- For RS-485 and CAN, use isolated transceivers with integrated or separate isolated power; `digital-interfaces.md` section 6.3 says when (between buildings, near motors and contactors).
- Slow field inputs (24 V signals): optocouplers, sized in `protection-and-mains-safety.md` section 11.
- Layout: a clear gap under the isolator on every layer, no copper, vias or pours crossing it; creepage and clearance per the insulation the product needs (`protection-and-mains-safety.md` sections 5–7). The UCC12050 datasheet claims CISPR 32 Class B on two layers but recommends four layers for low EMI; plan for four.

## 9. ESD and surge per interface

### 9.1 Levels and selection

- IEC 61000-4-2 (ESD) levels, IEC 61000-4-4 (burst) and IEC 61000-4-5 (surge) levels and waveforms are tabulated in `emc-design-and-precompliance.md` section 9.1; EN 55035 residential requirements in its section 9.2; industrial levels in `protection-and-mains-safety.md` section 3.
- TVS selection (`protection-and-mains-safety.md` section 2.3): working voltage (VRWM) at or above the highest normal signal or supply voltage; clamping voltage at the expected peak current below the absolute maximum of the protected pin; peak power rated on the surge waveform you expect (8/20 µs or 10/1000 µs).
- Fast lines need low capacitance: USB full speed tolerates a few pF (USBLC6-2SC6: 3.5 pF max), USB high speed and Ethernet less; slow lines can take large TVS diodes plus RC filters.
- Placement beats part choice: ST shows about 6 nH of extra track adding over 100 V to the USBLC6-2 clamp. Put the protection at the connector with a short, wide path to the ground the current returns through.

### 9.2 Per interface

| Interface | Protection at the connector | Notes |
|---|---|---|
| USB 2.0 | USBLC6-2SC6 (LCSC C7519) or TPD2E2U06 | On PD sinks the USBLC6 VBUS pin cannot sit on 9–20 V (`usb-and-ethernet.md` section 1.3) |
| I2C, SPI off board | 2-line array such as TPD2E2U06 (5.5 V VRWM, 1.9 pF max, ±25 kV contact, 5.5 A 8/20 µs) plus 33–100 Ω series resistors (common practice) | Recheck I2C rise time: a few pF per line is small against 100–400 pF, the series resistor raises VOL slightly (common practice) |
| 1-Wire, slow GPIO, terminals | TVS, 100 Ω–1 kΩ series resistor, RC filter (common practice, `digital-interfaces.md` section 15) | On 1-Wire keep added capacitance small: the pull-up must bring DQ high before the master samples 15 µs into the slot (A + E in AN126; computed) |
| RS-485 | SM712-class asymmetric TVS (−7 / +12 V); GDT or PTC for outdoor surge (common practice) | `digital-interfaces.md` section 15 |
| CAN, 12/24 V systems | NUP2105L-class TVS (24 V working) | `digital-interfaces.md` section 15 |
| Ethernet | Magnetics provide isolation; ESD array on the PHY side if needed (common practice) | PoE input: SMAJ58A after the bridge (TPS2378) |
| 12/24 V DC input | Fuse, TVS, reverse-polarity stage, damping capacitor | `protection-and-mains-safety.md` section 2 |
| Relay and contactor wiring | Coil suppression at the coil, snubbers at contacts | `protection-and-mains-safety.md` sections 9 and 10 |

### 9.3 Input network for a field signal into an MCU pin (common practice)

| Element | ESP32 / ESP32-S3 | STM32 | ATmega328P | RP2040 |
|---|---|---|---|---|
| TVS at the connector | 3.3 V-rated, to chassis or I/O ground | same (5 V-rated only on FT pins used at 5 V) | 5 V-rated | 3.3 V-rated |
| Series resistor | 1 kΩ (limits injection into the clamp diodes) | 1 kΩ | 1 kΩ | 1 kΩ |
| Capacitor to ground | 1–10 nF after the resistor for slow inputs | same | same | same |
| Pin | any input GPIO, not a strapping pin (`pcb-design/references/esp32-hardware.md` section 4) | any GPIO; 5 V only on FT pins | any I/O | any GPIO; not 5 V tolerant |
| Pull | external pull to the safe state | same | same | same |

## 10. Cable types

| Cable | Properties | Use for |
|---|---|---|
| Cat5e unshielded twisted pair | four 100 Ω pairs (PCA9615 suggests about 100 Ω termination for it); about 52 pF/m (AN148) | Ethernet; RS-485 and CAN at short to medium lengths; 1-Wire (one pair for data and return, AN148); PCA9615 dI2C; P82B715 runs |
| Shielded twisted pair (120 Ω class) | pair impedance matched to RS-485 and CAN terminations (common practice) | RS-485 and CAN in noisy plants, long runs |
| Unshielded multicore | no defined impedance; 50–100 pF/m between cores (common practice) | power, slow GPIO, relays; short I2C or UART runs only |
| Ribbon cable | alternate signal and ground conductors for anything fast (common practice) | board-to-board inside one enclosure |
| Coax | defined impedance, shield carries the return | RF, single-ended clocks between boards |

- Pair the two lines of a differential signal in one twisted pair; never split them across pairs (common practice).
- Do not run signal cables in the same bundle as mains or motor cables; cross them at right angles where they must meet (common practice).

## 11. Hot-plugging

- For live plugging choose connectors whose ground and supply contacts mate before the signals (USB connectors are built this way; Ethernet is protected by its transformer isolation instead); small crimp headers have neither (common practice).
- A hot-plugged DC input overshoots: with only ceramics, a 24 V hot-plug peaks at 40.8–57.2 V through 1–10 µH of cable; a 47 µF electrolytic with about 0.44 Ω ESR damps it to about 25 V (ADI AN88 via `protection-and-mains-safety.md` section 2.4).
- Plugging a device onto a live I2C bus can corrupt a transfer in progress or hang the bus; use a hot-swap buffer or plug only with the bus idle and power off (`digital-interfaces.md` section 3.5). PCA9615 has built-in hot-swap handling: it connects only after about 11 ms and an idle bus (NXP datasheet).
- Limit inrush into a plugged-in remote unit (NTC, eFuse, or a switched supply) so the supply at the other end does not brown out (common practice; `protection-and-mains-safety.md` section 2.5).

## 12. Long-cable rules

- Use a differential interface for anything beyond a few metres; terminate it at both physical ends and bias it as its standard requires (RS-485 and CAN in `digital-interfaces.md` sections 6–7).
- Wire a linear daisy chain with short stubs, not a star: CAN stubs under 0.3 m at 1 Mbit/s, RS-485 stubs per edge rate, 1-Wire stubs under 3 m (`digital-interfaces.md`; ADI AN148).
- Budget cable capacitance: 50–100 pF/m for general multicore (common practice), about 52 pF/m for Cat5e (AN148). Feed it into the I2C calculator: `i2c_pullup.py --cable-pf`.
- Slow the edges to what the bit rate needs (slope-control pins, lower drive strength, RC on slow signals); fast edges on long cables ring and radiate.
- Protect both ends; a long cable picks up surge from nearby lightning and switching (common practice).
- Carry a reference conductor with the pair, or isolate.
- Power over the same cable: size the conductors for the drop at the far end (section 3) and add reverse-polarity and surge protection at the remote end.

## 13. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| I2C over a cable works on the bench, fails installed | Extra cable capacitance, noise, ground offset | Recompute pull-ups with cable pF; use PCA9615 or RS-485 |
| Device resets when a cable is touched | ESD return through logic ground, no protection at the connector | TVS at the connector to chassis or I/O ground; shield bond at entry |
| 50 Hz hum or errors only when the far end is mains-powered | Ground loop through the shield or signal return | Hybrid shield ground, isolation |
| Contacts get warm, intermittent power | Connector over its rating for the wire, poor crimp, wrong contact for the gauge | Larger family (XH instead of PH), correct contact, proper tool |
| Wire pulls out of a crimp | Gauge outside the contact's range, insulation crimp on strands | Matching contact; inspect crimps |
| Qwiic device not found after adding another board | Address clash, too many pull-ups, 5 V on a 3.3 V-only board | Address pins, remove pull-ups, check V+ |
| Isolated I2C stuck low | Two static-offset sides joined, or a device whose VIL is below the isolator's low level | One offset side per segment; check VIL |
| Remote 24 V device works with short cable, not long | Voltage drop at load current | Thicker conductors, higher supply, local regulation |
| RS-485 or CAN errors near a motor drive | No isolation, common-mode beyond the transceiver window, unshielded cable | Isolated transceiver, shielded twisted pair, separate routing |

## Corrections to common advice

- "Always ground a shield at one end only" or "always at both ends." It depends on frequency: one end is acceptable below about 1 MHz, both ends with 360° bonds above it, and a capacitor at one end gives both RF grounding and a broken 50 Hz loop (ADI MT-095).
- "A JST connector carries 3 A." Only the XH family with AWG22 is rated 3 A; PH is 2 A with AWG24, SH and GH 1 A with AWG28 and AWG26, and SH and GH are 50 V parts (JST datasheets).
- "Qwiic and STEMMA are the same plug." STEMMA QT uses the Qwiic pin order on JST SH; the original STEMMA uses a JST PH 4-pin connector with a different order (Adafruit).
- "Any TVS anywhere on the line protects it." Track inductance between connector, protector and ground adds directly to the clamp voltage: about 6 nH adds over 100 V in ST's USBLC6-2 example. Place it at the connector.
- "A digital isolator makes the link isolated." The far side also needs a supply that is itself isolated (a UCC12050-class converter or the remote unit's own supply), and the board needs a copper-free gap under the isolator with the required creepage (analysis; `protection-and-mains-safety.md` sections 5–7).
- "The bigger the TVS, the better." A large TVS adds capacitance that slows I2C and loads USB; choose VRWM just above the working voltage and the lowest capacitance that handles the expected current (`protection-and-mains-safety.md` section 2.3; TPD2E2U06 and USBLC6-2 datasheets).

## Sources

- https://www.jst-mfg.com/product/pdf/eng/ePH.pdf
- https://www.jst-mfg.com/product/pdf/eng/eXH.pdf
- https://www.jst-mfg.com/product/pdf/eng/eSH.pdf
- https://www.jst-mfg.com/product/pdf/eng/eGH.pdf
- https://www.sparkfun.com/qwiic
- https://learn.sparkfun.com/tutorials/i2c/qwiic-connect-system
- https://learn.adafruit.com/introducing-adafruit-stemma-qt/technical-specs
- https://www.analog.com/media/en/training-seminars/tutorials/MT-095.pdf
- https://www.analog.com/en/resources/technical-articles/guidelines-for-reliable-long-line-1wire-networks.html
- https://www.nxp.com/docs/en/data-sheet/PCA9615.pdf
- https://www.nxp.com/docs/en/data-sheet/P82B715.pdf
- https://www.ti.com/lit/ds/symlink/iso7721.pdf
- https://www.ti.com/lit/ds/symlink/iso1540.pdf
- https://www.ti.com/lit/ds/symlink/ucc12050.pdf
- https://www.ti.com/lit/ds/symlink/tpd2e2u06.pdf
- https://www.st.com/resource/en/datasheet/usblc6-2.pdf
- https://www.ti.com/lit/ds/symlink/tps2378.pdf
- https://www.lcsc.com/product-detail/C131337.html
- https://www.lcsc.com/product-detail/C173752.html
- https://www.lcsc.com/product-detail/C144395.html
- https://www.lcsc.com/product-detail/C160404.html
- https://www.lcsc.com/product-detail/C160390.html
- https://www.lcsc.com/product-detail/C52895.html
- https://www.lcsc.com/product-detail/C130026.html
- https://www.lcsc.com/product-detail/C53434.html
- https://www.lcsc.com/product-detail/C7519.html
