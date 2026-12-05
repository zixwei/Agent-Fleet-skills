# Bus debugging tools

Use this file to debug a serial bus on a real board: pick the instrument, set up a logic analyser and its decoders, and work through I2C, SPI, UART, CAN and CAN FD, RS-485 with Modbus RTU, 1-Wire and USB faults with concrete commands and pass criteria. Elsewhere: electrical rules for each bus (pull-up sizing, transceivers, termination, cable lengths) in `electronics-fundamentals/references/digital-interfaces.md`; probing technique and logic analyser basics in `electronics-fundamentals/references/measurement-and-debug.md` sections 1.4 and 1.5; I2C bus recovery in firmware in `embedded-firmware/references/io-patterns.md` section 7; RS-485 and CAN module choice in `peripherals/references/communication-modules.md` sections 10 and 11; bus captures inside automated tests in `embedded-firmware/references/testing-hil-ci.md` section 7; the CAN command-line tool `embedded-firmware/scripts/can_tool.py`.

## Quick rules

- Measure before you change code: a logic analyser shows what was sent, an oscilloscope shows whether levels and edges allow it to be received.
- Sample at least 4 times the fastest signal frequency to decode, 10 times or more to measure timing. Connect ground first; capture a firmware marker GPIO with the bus.
- I2C: confirm 7-bit addresses (a datasheet "0x90/0x91" is 7-bit 0x48), measure rise time between 30 % and 70 % of VDD, and recover a stuck SDA with up to nine SCL pulses and a STOP.
- SPI: read the mode (CPOL, CPHA), bit order, maximum clock and chip-select timing from each device's datasheet; never infer them from another device on the same bus.
- UART: compute the baud-rate error of both ends; keep each side within ±1 % and the total within ±2 % on links with slow edges.
- CAN: never guess the bitrate. Measure the shortest bit on the bus, and probe an unknown bus only in listen-only mode; a node at the wrong bitrate destroys traffic with error frames.
- CAN: expect about 60 Ω between CANH and CANL with the bus unpowered (two 120 Ω terminators); 120 Ω means one is missing, 40 Ω means one too many.
- CAN: use one sample point on all nodes (section 6.1 lists the CiA values).
- A single CAN node on a bench bus sees only ACK errors: connect a second node (or an adapter that acknowledges) before debugging anything else.
- RS-485: bias the idle bus (failsafe transceiver or one pair of resistors), terminate only the two ends, and release the driver only after the last stop bit has left the shift register.
- Modbus RTU defaults to 19200 baud, 8 data bits, even parity, 1 stop bit; without parity use 2 stop bits. Python libraries default to no parity: set it explicitly.
- USB: read the descriptors with `lsusb -v`, watch `dmesg -w` while plugging in, and capture transfers with usbmon and Wireshark; enumeration failures before an address is assigned need a hardware USB analyser.

## 1. Choosing the instrument

| Instrument | Shows | Use for | Cannot show |
| --- | --- | --- | --- |
| Logic analyser with decoders | Logic levels against a threshold, decoded frames, timing between events | Protocol content, sequence, timing at the bit level, long captures | Analog levels, slow edges, ringing, contention |
| Oscilloscope | Voltage against time | Rise time, levels, ringing, crosstalk, ground bounce, two drivers fighting | Long protocol sequences (unless it has serial decode and deep memory) |
| Protocol adapter (USB-CAN, USB-RS-485, USB-I2C) | Frames as a node sees them | Sending and receiving on the bus, bus load, error counters | Electrical problems; frames the adapter itself rejects |
| Host sniffer (usbmon, candump) | What the host stack received | USB transfers, SocketCAN traffic, error frames | What happened on the wire before the controller |
| Multimeter, ohm range | DC resistance and levels | Termination, pull-ups, shorts, idle bias | Anything dynamic |

Order of work (common practice): idle levels with a meter, edges with a scope, then the protocol with an analyser or adapter.

## 2. Logic analysers

### 2.1 Hardware and software

- sigrok: libsigrok drivers, stackable protocol decoders (I2C, SPI, UART, CAN, 1-Wire, Modbus on UART, USB signalling and more), the PulseView GUI and `sigrok-cli`. Cheap FX2-based analysers run its open `fx2lafw` firmware; many have no input protection (`measurement-and-debug.md` section 1.5).
- Saleae: Logic 2 software with built-in analysers and a Python automation API (`logic2-automation`, version 1.0.11 on PyPI).
- Oscilloscopes with serial decode and triggers show levels and decode on one screen.

### 2.2 Sample rate

Saleae's rule of thumb: sample digital signals at least 4 times faster than their bandwidth, analog signals at least 10 times. Its own examples: 100 kHz I2C needs 1 MS/s or more, 1 MHz SPI 4 MS/s or more.

Apply it to the fastest toggling line:

| Bus | Fastest signal | Decode (4× or more) | Timing checks (10× or more) |
| --- | --- | --- | --- |
| I2C 400 kHz | SCL 400 kHz | 1.6 MS/s; use 4 MS/s | 4 to 10 MS/s; rise times need a scope |
| SPI 8 MHz | SCK 8 MHz | 32 MS/s | 80 MS/s or more |
| UART 115200 baud | 115.2 kbit/s | 0.5 MS/s; use 1 to 2 MS/s | 2 MS/s or more |
| CAN 500 kbit/s | 500 kbit/s | 2 MS/s | 5 to 10 MS/s (sample point, SJW checks) |
| WS2812 800 kbit/s | 800 kbit/s pulses of 0.4 µs | 8 MS/s (pulse widths matter) | 24 MS/s |

Worked example (computed): an FX2 analyser at 24 MS/s resolves 41.7 ns per sample. It decodes 400 kHz I2C with ample margin, but SPI at 8 MHz needs 32 MS/s: lower SCK for the capture (if the firmware allows) or use a faster analyser. A 4 MS/s capture has 250 ns resolution, so it cannot check the 100 ns I2C fast-mode data setup time; use a scope for that.

### 2.3 sigrok-cli recipes

```sh
sigrok-cli --scan                                                     # find the analyser
sigrok-cli -d fx2lafw --config samplerate=4m --time 2s -o cap.sr      # capture to a file
sigrok-cli -d fx2lafw --config samplerate=4m --time 2s \
    --triggers D1=f --wait-trigger \
    -P i2c:scl=D0:sda=D1 -A i2c=address-write:address-read:data-write:data-read
sigrok-cli -i cap.sr -P uart:rx=D2:baudrate=115200                    # decode a saved file
sigrok-cli -i cap.sr -P spi:clk=D0:mosi=D1:miso=D2:cs=D3              # SPI
sigrok-cli -i cap.sr -P uart:rx=D2:baudrate=19200:parity=even,modbus  # stacked decoder
```

- `--channels 0=SCL,1=SDA` names channels; `-A` filters annotation classes; `--continuous` streams when the device supports it.
- Trigger on the line that starts the event (SDA falling for an I2C START, CS falling for SPI, the marker GPIO for firmware events).
- Keep the `.sr` file: it reopens in PulseView with the same decoders.

## 3. I2C

### 3.1 Scan the bus

Firmware scan (Arduino style): `Wire.beginTransmission(addr); err = Wire.endTransmission();` for `addr` from 0x08 to 0x77; `err == 0` means an ACK. Print the list at boot as part of the bring-up banner.

On a Linux host or SBC with i2c-tools:

```sh
i2cdetect -l              # list buses
i2cdetect -y 1            # scan bus 1: "--" no answer, "UU" a kernel driver owns it, "48" a device
i2cget -y 1 0x48 0x00 w   # read a 16-bit register
```

The i2cdetect manual warns that the scan "can confuse your I2C bus, cause data loss and worse": its quick-write probe (`-q`) is known to corrupt some EEPROMs and its receive-byte probe (`-r`) to lock some write-only chips. On a product bus, prefer a firmware scan restricted to the addresses in the BOM.

Address pitfalls:

- 7-bit versus 8-bit: datasheets that list "0x90 write, 0x91 read" mean 7-bit address 0x48. Arduino, Linux and most HALs take the 7-bit form; some vendor HALs (STM32 HAL) take the address already shifted left by one (common practice).
- Reserved addresses 0x00 to 0x07 and 0x78 to 0x7F (UM10204).
- Two parts at one address, or one part answering at several addresses (EEPROMs that decode the upper address bits as several I2C addresses): see `digital-interfaces.md` section 3.3 for the clash table and fixes.

### 3.2 Rise time, pull-ups and bus capacitance

Calculator: `interfaces-and-protocols/scripts/i2c_pullup.py`; bus design in depth: `interfaces-and-protocols/references/spi-i2c-1wire-i2s.md` section 3.

Inputs switch at 30 % and 70 % of VDD. Modelling the line as R and C gives a 30 %-to-70 % rise time of 0.8473 × Rp × Cb (TI SLVA689), so:

Rp(max) = tr(max) / (0.8473 × Cb)  and  Rp(min) = (VDD − VOL(max)) / IOL

with tr(max) = 1000 ns at 100 kHz, 300 ns at 400 kHz, 120 ns at 1 MHz, Cb up to 400 pF (550 pF for Fast-mode Plus), VOL(max) = 0.4 V at IOL = 3 mA for VDD above 2 V.

Measure, then size (computed example): on a 3.3 V bus with 4.7 kΩ pull-ups, the scope shows tr = 450 ns from 30 % to 70 %.

- Bus capacitance: Cb = tr / (0.8473 × Rp) = 450 ns / (0.8473 × 4.7 kΩ) = 113 pF.
- 450 ns is fine for 100 kHz (limit 1000 ns) but too slow for 400 kHz (limit 300 ns).
- For 400 kHz: Rp(max) = 300 ns / (0.8473 × 113 pF) = 3.13 kΩ; Rp(min) = (3.3 − 0.4) V / 3 mA = 967 Ω.
- Choose 2.2 kΩ: tr = 0.8473 × 2.2 kΩ × 113 pF = 211 ns, with margin for temperature and added cable.

How to measure: 10× probe with the short ground spring at the receiving device, trigger on SCL rising, cursors at 30 % and 70 % of VDD. A logic analyser cannot measure rise time. Count every pull-up on the bus, including those on breakout modules; several in parallel can fall below Rp(min), and VOL then rises above 0.4 V.

### 3.3 Clock stretching

A target holds SCL low to pause a transfer; UM10204 calls this optional, and most targets do not do it. On a capture it appears as a low SCL phase much longer than the others, usually after the ACK of a read command (sensors that convert on request) or after an address byte (MCU-based targets).

Faults: a controller without stretching support samples data while SCL is still held low (corrupted bytes after the stretch, common practice); a controller timeout shorter than the target's worst-case stretch aborts the transfer and can hang the bus (compare the driver's timeout setting with the target's conversion time); an MCU target stretches by a load-dependent amount.

### 3.4 Stuck bus and recovery

| Symptom on the scope | Cause | Fix |
| --- | --- | --- |
| SDA low, SCL high, no traffic | A target was reset or interrupted mid-byte and still drives a 0 | Bus clear: clock SCL up to nine times until SDA reads high, then generate a STOP (UM10204 section 3.1.16) |
| SCL low permanently | A target holds SCL (crashed MCU target, latched device), or a short | Reset the target through its reset pin or power; UM10204 recommends a hardware reset input or a power cycle |
| Both lines low | Missing pull-ups or unpowered device clamping through its ESD diodes | Check pull-up supply and every device's VDD |
| Lines at an intermediate level | Two pull-up voltages, or a 5 V device on a 3.3 V bus | Level translator, one pull-up domain per segment |

Firmware bus clear: switch SDA and SCL to GPIO (open drain), toggle SCL up to 9 times at 100 kHz or slower while reading SDA, stop as soon as SDA is high, generate a STOP (SDA low to high while SCL is high), then re-initialise the I2C peripheral. Run it at boot and before every retry after a timeout (`io-patterns.md` section 7).

### 3.5 Reading an I2C capture

| What you see | Meaning |
| --- | --- |
| Address byte followed by NACK | No device at that address, wrong address form (8-bit vs 7-bit), device unpowered or in reset |
| ACK on address, NACK on the register byte | Register address out of range, or the device is busy (EEPROM write cycle; poll until it ACKs) |
| Repeated START missing between write and read | The driver sent STOP then START; some devices lose the register pointer |
| Glitches on SCL edges | Ringing or crosstalk; check with a scope; series resistors (22 to 100 Ω, common practice) |

## 4. SPI

### 4.1 Modes

| Mode | CPOL | CPHA | SCK idle | Data sampled on | Data changes on |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | Low | Rising edge | Falling edge |
| 1 | 0 | 1 | Low | Falling edge | Rising edge |
| 2 | 1 | 0 | High | Falling edge | Rising edge |
| 3 | 1 | 1 | High | Rising edge | Falling edge |

(After the ADI SPI introduction.) Find the mode on a capture: the SCK level while CS is high gives CPOL; if MOSI already holds the first bit when CS falls and is sampled on the first edge, CPHA = 0; if it changes on the first edge and is sampled on the second, CPHA = 1. Most devices state one mode or the pair 0 and 3, which share the sampling edge.

### 4.2 Chip-select timing

Every SPI device specifies a CS setup time (CS active to first SCK edge), a CS hold time (last SCK edge to CS inactive) and a minimum CS high time between transfers; the names vary (tCSS, tCSH, tCSD, tCSW). Check on a capture:

- CS goes high before the last clock edge: the device drops the last bit. Typical with a software CS and an asynchronous DMA transfer that has not finished (common practice).
- CS toggles between every byte when the device needs one CS-low frame for the whole command: hardware CS of some SPI peripherals does this; use a GPIO for CS.
- CS high time too short between commands: devices that start an internal operation on CS rising (flash writes, ADC conversions) miss the next command.
- Two CS lines low at once: MISO contention, visible on a scope as an intermediate level.

### 4.3 Common SPI faults

| Symptom | Likely cause |
| --- | --- |
| All 0xFF or all 0x00 read back | Device not selected, MISO not connected, device in reset or unpowered, wrong CS pin |
| Data shifted by one bit | Wrong CPHA, or SCK ringing that double-clocks the device |
| Works at 1 MHz, fails at 10 MHz | Edge ringing, long wires, MISO round-trip delay (`digital-interfaces.md` section 4), or the device's maximum clock |
| First transfer after boot wrong | CS floating during reset (add a pull-up), or SCK idle level set after CS went low |

## 5. UART

### 5.1 Baud-rate error

error = (actual baud − nominal baud) / nominal baud

The receiver resynchronises on each start bit and samples in the middle of each bit. By the middle of the stop bit (9.5 bit times after the start edge for 8N1), the accumulated mismatch must stay below half a bit: total mismatch below 0.5 / 9.5 = 5.3 % in theory; with parity (11-bit frames) 0.5 / 10.5 = 4.8 % (computed). Sampling granularity and slow edges eat into this: ADI's analysis for 8N1 with 16× oversampling allows about ±3.3 % total on a clean link and ±2 % on a link with slow edges (`digital-interfaces.md` section 5). Budget ±1 % per side.

Worked example (computed): ATmega328P at 16 MHz, 115200 baud, normal speed mode: UBRR = 16 MHz / (16 × 115200) − 1 = 7.68, rounded to 8; actual baud = 16 MHz / (16 × 9) = 111 111, error −3.5 %. Against a USB bridge with near 0 % error the total is −3.5 %: it fails on most links. Use the double-speed mode (U2X, +2.1 %) or 57600 baud (−0.8 % with U2X).

### 5.2 Measuring an unknown baud rate

The shortest pulse in a capture of busy traffic is one bit: 8.68 µs at 115200 baud, 104.2 µs at 9600 baud, 52.1 µs at 19200 baud (computed). Measure it with the analyser cursors, then confirm by decoding at that rate. This is measurement, not guessing; scripts that need a baud rate still take it as a parameter.

### 5.3 Framing faults

| Symptom | Cause |
| --- | --- |
| Garbage characters, framing errors | Wrong baud rate, wrong parity or stop bits, or a clock error on one side |
| Idle line low, every byte a framing error | Inverted signal: an RS-232 level line (idle negative) read as TTL, or an inverting level shifter |
| Nothing received | TX and RX not crossed, missing ground, RX pin used for another function |
| A long low pulse decoded as 0x00 with a framing error | A break condition (line held low longer than a frame), sent on purpose by some protocols (LIN, DMX) or by a reset |

USB-UART bridges collect received bytes into USB packets, so timing seen on the PC (gaps between bytes) is not the timing on the wire. Measure inter-character gaps, Modbus silent intervals and DE timing on the wire.

## 6. CAN and CAN FD

Transceivers, termination and bit-timing design: `interfaces-and-protocols/references/can-and-lin.md`; register values for a clock and bitrate: `interfaces-and-protocols/scripts/can_bittiming.py`.

### 6.1 Bit timing

A bit is divided into time quanta (tq): a synchronisation segment of 1 tq, then the propagation and phase segment 1 (often merged as TSEG1), then phase segment 2 (TSEG2). The receiver samples at the end of TSEG1.

bit time = (1 + PROP + PS1 + PS2) × tq,  tq = BRP / f_CAN,  sample point = (1 + PROP + PS1) / (1 + PROP + PS1 + PS2)

Worked examples (computed) with an 80 MHz CAN clock:

| Target | BRP | tq | Segments (sync + PROP + PS1 + PS2) | Bit time | Sample point |
| --- | --- | --- | --- | --- | --- |
| 500 kbit/s, Espressif TWAI example | 8 | 100 ns | 1 + 10 + 4 + 5 = 20 tq | 2.0 µs | 15/20 = 75 % |
| 500 kbit/s, CANopen-style | 10 | 125 ns | 1 + 13 + 2 = 16 tq (PROP + PS1 = 13) | 2.0 µs | 14/16 = 87.5 % |

The synchronisation jump width (SJW) can be at most the smaller phase segment; the CiA bit-timing recommendation for CAN FD says to choose SJW as large as possible.

Sample-point recommendations:

| Source | Recommendation |
| --- | --- |
| CANopen (CiA 301), as quoted by CiA | Nominal 87.5 %, range 85 % to 90 % |
| Linux `can_calc_bittiming` ("CiA recommended sample points") | 75.0 % above 800 kbit/s, 80.0 % above 500 kbit/s, 87.5 % otherwise |
| CiA 601-3 (CAN FD), per CiA's 2018 article | Arbitration phase: no later than 80 % in automotive applications; all nodes use the same arbitration and data sample points; enable transmitter delay compensation above 1 Mbit/s data rate; data-phase sample point from the bit asymmetry budget (CiA spreadsheet) |
| CiA 601-2 | CAN clock of 20, 40 or 80 MHz; use the highest available |
| Higher-layer protocols (J1939, DeviceNet, vehicle OEM specs) | Their own fixed value; follow the network's specification (common practice) |

A later sample point tolerates longer buses (more propagation delay); an earlier one tolerates more oscillator error and edge distortion. What matters most is that every node uses the same value.

### 6.2 Physical checks

- Termination: 120 Ω at both ends of the trunk, not on a removable node. With every node unpowered, measure CANH to CANL: about 60 Ω is correct (120 Ω in parallel with 120 Ω); 120 Ω means one terminator is missing; about 40 Ω means three terminators (computed).
- Levels (TI SLOA101): recessive, both lines near 2.5 V; dominant, CANH near 3.5 V and CANL near 1.5 V (about 2 V differential). Probe CANH and CANL to ground on two channels and display CANH − CANL.
- Stubs under 0.3 m at 1 Mbit/s (SLOA101); daisy-chain, no stars.
- Ground: nodes need a common ground reference within the transceiver's common-mode range; run a ground wire with the pair.

### 6.3 SocketCAN on Linux

```sh
sudo ip link set can0 down
sudo ip link set can0 up type can bitrate 500000 sample-point 0.875 restart-ms 100
sudo ip link set can0 up type can bitrate 500000 sample-point 0.75 dbitrate 4000000 dsample-point 0.8 fd on
sudo ip link set can0 type can listen-only on       # passive: no ACKs, no error frames
sudo ip link set can0 type can berr-reporting on    # report bus errors as error frames
ip -details -statistics link show can0              # state, bit timing, error counters
sudo ip link set can0 type can restart              # manual restart after bus-off
sudo ip link add dev vcan0 type vcan && sudo ip link set vcan0 up   # virtual bus, no hardware
```

- Without `sample-point` the kernel computes CiA-recommended timing (`CONFIG_CAN_CALC_BITTIMING`), which can fail for unusual rates or clocks; manual timing takes `tq`, `prop-seg`, `phase-seg1`, `phase-seg2`, `sjw`. `restart-ms` (off by default) restarts after bus-off. `fd on` sets the MTU to 72; the data bitrate must be at least the arbitration bitrate.
- `ip -details` shows the state (ERROR-ACTIVE, ERROR-WARNING, ERROR-PASSIVE, BUS-OFF, STOPPED), the programmed timing and the error counters; compare its sample point with the other nodes.

### 6.4 can-utils

| Command | Does |
| --- | --- |
| `candump -ta can0` | Print frames with absolute timestamps (`-td` delta, `-tz` from zero) |
| `candump -l can0` | Log to a file in the `(timestamp) can0 123#DEADBEEF` format |
| `candump -L can0` | Same format on stdout |
| `candump can0,100:700` | Filter: accept when `id & 0x700 == 0x100 & 0x700`; `~` inverts; several filters OR, `j` joins them with AND |
| `candump -e any,0~0,#FFFFFFFF` | Error frames only, decoded in readable form |
| `cansend can0 123#DEADBEEF` | Send one frame; 3 hex digits = 11-bit ID, 8 = 29-bit; `123#R` remote frame; `123##1DEADBEEF` CAN FD with flags nibble (1 = bit rate switch) |
| `cangen can0 -g 10` | Random traffic every 10 ms for load tests |
| `canplayer -I run.log` | Replay a candump log |
| `canbusload can0@500000 -b` | Bus load per interface with a bar graph; worst-case stuffing by default, `-e` exact stuffing, `-i` without stuffing |

As of October 2026 the latest can-utils release is v2025.01.

### 6.5 python-can and can_tool.py

python-can (4.6.1, Python 3.9 or newer) opens any supported adapter with one API: `can.Bus(interface="socketcan", channel="can0")`, `"slcan"` with a serial port, `"pcan"`, `"kvaser"`, `"gs_usb"`, and `"virtual"` for an in-process bus in tests. Filters are `[{"can_id": 0x100, "can_mask": 0x700, "extended": False}]`; a frame matches when `id & can_mask == can_id & can_mask`.

`scripts/can_tool.py` wraps the common bench jobs and refuses to guess the bus parameters:

```sh
python3 can_tool.py monitor -i socketcan -c can0 -b 500000 --filter 0x100:0x700
python3 can_tool.py monitor -i slcan -c /dev/ttyACM0 -b 250000 --jsonl --log run.log
python3 can_tool.py send -i socketcan -c can0 -b 500000 --frame 123#DEADBEEF            # asks first
python3 can_tool.py send -i socketcan -c can0 -b 500000 --id 0x18FF50E5 --data 01.02 --period 0.1 --count 100 --yes
python3 can_tool.py replay -i socketcan -c can0 -b 500000 run.log --speed 1 --yes
python3 can_tool.py stats -i socketcan -c can0 -b 500000 --duration 10 --max-load 50 --json
python3 can_tool.py stats -b 500000 --log run.log
```

Missing interface, channel or bitrate stops it with `MISSING_PARAMETER`; on SocketCAN a `--bitrate` that differs from the `ip link` setting stops it with `BITRATE_MISMATCH`; `send` and `replay` ask before transmitting unless `--yes` is given.

### 6.6 Errors, error frames and bus-off

Five error types (ST TN1367): bit error (a transmitter reads back a different level outside arbitration and the ACK slot), stuff error (six equal bits in a stuffed field), CRC error, form error (an illegal level in a fixed field) and ACK error (a transmitter sees recessive in the ACK slot). A node that detects one sends an error frame and the transmitter retries.

Fault confinement (Espressif TWAI documentation):

| State | Condition | Behaviour |
| --- | --- | --- |
| Error active | TEC and REC below 96 | Normal; sends active error frames |
| Error warning | TEC or REC at 96 or more, both below 128 | Normal, flag set for the application |
| Error passive | TEC or REC at 128 or more | Sends passive error frames, waits longer before retransmitting |
| Bus-off | TEC at 256 or more | Does not take part in bus activity |

Recovery from bus-off takes 128 occurrences of 11 consecutive recessive bits (ST TN1367), after the software or `restart-ms` restarts the controller.

| Symptom | Likely cause | Check |
| --- | --- | --- |
| Lone node retransmits forever, error passive | No other node acknowledges | Connect a second node or an adapter in normal (not listen-only) mode |
| Error frames as soon as a node joins | Its bitrate or sample point differs | `ip -details`; measure one bit on the scope (2 µs at 500 kbit/s) |
| Stuff and form errors at random | Reflections (termination), long stubs, noise, oscillator tolerance | Termination resistance; scope the differential signal at the far end |
| Node goes bus-off under load | Transmit failures accumulating: wiring fault at that node, or a transceiver in standby or silent mode | Transceiver STB/S pin level, TXD and RXD on the scope |
| A transceiver's dominant timeout triggers | TXD held low (firmware stuck, pin misconfigured at boot) | TXD level during reset |

To identify an unknown bus, put the adapter in listen-only mode and measure the shortest bit on the bus with a scope before choosing a bitrate. A node in normal mode at the wrong bitrate sends error frames that disturb everyone else.

### 6.7 Bus load

Frame length in bits, from the field lengths in the Linux header `include/linux/can/length.h` (n data bytes, including the 3-bit intermission):

| Frame | Without stuff bits | Worst-case stuff bits |
| --- | --- | --- |
| Classical, 11-bit ID | 19 + 8n + 16 + 9 + 3 = 47 + 8n | stuffed(35 + 8n) + 12 |
| Classical, 29-bit ID | 67 + 8n | stuffed(55 + 8n) + 12 |

where stuffed(L) = L + floor((L − 1) / 4): after the first bit, the worst case adds one stuff bit every four bits. For 8 data bytes this gives 111 to 135 bits with an 11-bit ID and 131 to 160 bits with a 29-bit ID.

bus load = Σ (bits per frame × frames per second) / bitrate

Worked example (computed): ten 11-bit IDs, each with 8 data bytes every 10 ms, at 500 kbit/s: 1000 frames/s × 111 to 135 bits = 111 000 to 135 000 bit/s, a load of 22.2 % to 27.0 %. The same traffic at 125 kbit/s would need 89 % to 108 %: not schedulable. Keep design load well below 100 % so that low-priority frames still get through with acceptable latency (common practice: plan for 50 % or less). `can_tool.py stats` reports both bounds and per-ID periods; `canbusload` gives a live view.

CAN FD frames add a stuff-count field, a 17- or 21-bit CRC with fixed stuff bits, and send the data phase at the data bitrate when the bit rate switch is set; `can_tool.py` uses the kernel header's FD field lengths and needs `--data-bitrate` for such frames.

## 7. RS-485 and Modbus RTU

Transceiver wiring, bias and termination design, direction control: `interfaces-and-protocols/references/uart-rs232-rs485.md`; calculators `interfaces-and-protocols/scripts/rs485_bus.py` and `interfaces-and-protocols/scripts/uart_baud.py`.

### 7.1 Line checks

| Item | Rule | Source |
| --- | --- | --- |
| Termination | 120 Ω at each end only; Modbus allows 150 Ω (0.5 W), or 120 Ω in series with 1 nF when the line is polarised | Modbus serial line guide 1.02; `digital-interfaces.md` section 6.2 |
| Polarisation (bias) | One pair for the whole bus: pull-up from D1 (B) to 5 V, pull-down from D0 (A) to common, 450 to 650 Ω each; or failsafe transceivers | Modbus serial line guide 1.02 |
| Line names | Modbus D1 = EIA/TIA-485 B (more positive for a binary 1, the idle state); D0 = A. Transceiver vendors label A and B inconsistently: if nothing decodes, swap the pair | Modbus serial line guide 1.02 (common practice for the swap) |
| Devices | 32 devices without a repeater | Modbus serial line guide 1.02 |

Measure the idle differential voltage (D1 − D0) with all drivers off: with bias it should be a clear positive value above the receiver threshold (200 mV; `digital-interfaces.md` section 6.1); near 0 V means the bus floats and noise becomes start bits.

### 7.2 Driver enable and turnaround

Half-duplex RS-485 needs the driver enabled (DE high, /RE high) only while transmitting:

- Assert DE before the start bit; release it after the last stop bit has left the shift register ("transmit complete"), not when the transmit buffer is empty. Too early truncates the last byte (CRC errors at the slave); too late collides with the first byte of the reply.
- Use hardware RS-485 mode where it exists (ESP32 UART RS-485 mode; Linux serial drivers with `TIOCSRS485`, flags `SER_RS485_ENABLED`, `SER_RS485_RTS_ON_SEND`, `SER_RS485_RTS_AFTER_SEND` and RTS delays in milliseconds). pyserial's `ser.rs485_mode = serial.rs485.RS485Settings(...)` uses the OS support where available; its software fallback (`serial.rs485.RS485`) toggles RTS from Python, and the pyserial documentation warns that the delays may be unreliable.
- Check on a scope: DE on one channel, the UART TX pin on another, the bus differential on a third.

### 7.3 Modbus RTU framing and timing

- Frame: slave address (1 to 247; 0 = broadcast), function code, data, CRC-16 with the low byte first. Example request "read 2 holding registers from address 0 of slave 1": `01 03 00 00 00 02 C4 0B` (CRC computed with polynomial 0xA001, reflected, initial 0xFFFF).
- Character format: 1 start, 8 data, even parity (the required default), 1 stop; no parity requires 2 stop bits. Every character is 11 bits.
- Timing: frames are separated by at least 3.5 character times of silence; a gap of more than 1.5 character times inside a frame makes it incomplete. Above 19200 baud the guide fixes t1.5 = 750 µs and t3.5 = 1.750 ms.

| Baud | Character (11 bits) | t1.5 | t3.5 |
| --- | --- | --- | --- |
| 9600 | 1.146 ms | 1.719 ms | 4.010 ms |
| 19200 | 0.573 ms | 0.859 ms | 2.005 ms |
| 38400 and above | below 0.29 ms | 750 µs (fixed) | 1.750 ms (fixed) |

(Computed from the 11-bit character.) Required baud rates are 9600 and 19200, with 19200 as the default. Response timeouts are application-defined; the guide mentions 1 s to several seconds at 9600 baud, and a turnaround delay of typically 100 to 200 ms after a broadcast.

### 7.4 Python tools

| Library | Version (October 2026) | Default serial settings | Note |
| --- | --- | --- | --- |
| pymodbus | 3.15.0 (13 August 2026), Python 3.10 or newer, `pip install pymodbus[serial]` | 19200, 8N1, timeout 3 s, 3 retries | Device address keyword is `device_id=` in current 3.x |
| minimalmodbus | 2.1.1 (July 2023), Python 3.8 or newer | 19200, 8N1, timeout 0.05 s | Simple synchronous API on pyserial |

Both default to no parity, while the Modbus default is even parity: always pass the parity and stop bits.

```python
from pymodbus.client import ModbusSerialClient

client = ModbusSerialClient("/dev/ttyUSB0", baudrate=19200, bytesize=8, parity="E", stopbits=1, timeout=0.5)
client.connect()
rr = client.read_holding_registers(0, count=2, device_id=1)
print("error" if rr.isError() else rr.registers)
client.close()
```

```python
import minimalmodbus, serial

inst = minimalmodbus.Instrument("/dev/ttyUSB0", 1)          # port, slave address
inst.serial.baudrate = 19200
inst.serial.parity = serial.PARITY_EVEN
inst.serial.timeout = 0.5
print(inst.read_register(0, number_of_decimals=0, functioncode=3))
```

To sniff a bus, connect a second USB-RS-485 adapter with its driver disabled and decode with the sigrok `uart` plus `modbus` decoders, or log raw bytes with timestamps and split frames on gaps longer than t3.5 (remember that USB adapters blur gaps; section 5.3).

| Symptom | Cause |
| --- | --- |
| No answer at all | Wrong slave address, baud or parity; A/B swapped; no bias; DE never released; termination missing on a long line |
| CRC errors at the slave | DE released early; baud error; reflections |
| Reply first byte missing | Master's DE released late, or master enables its receiver late |
| Works on the bench, fails in the field | Missing common conductor, ground offset beyond the common-mode range, missing bias with all nodes idle |
| Exception response (function code + 0x80) | The slave understood the frame but rejects the request: illegal function, illegal data address, illegal data value |

## 8. 1-Wire

DS18B20 timing (Analog Devices datasheet):

| Step | Time |
| --- | --- |
| Reset pulse (master holds low) | 480 µs minimum |
| Device waits, then presence pulse | 15 to 60 µs, then low for 60 to 240 µs |
| Time slot | 60 to 120 µs, with at least 1 µs recovery between slots |
| Write 0 | Low for 60 to 120 µs |
| Write 1 | Low for 1 to 15 µs, then released |
| Read | Master releases and samples within 15 µs of the slot start |

The bus needs an external pull-up of about 5 kΩ (4.7 kΩ in the datasheet circuits); the ROM and scratchpad CRC uses X^8 + X^5 + X^4 + 1. Decode captures with sigrok's `onewire_link` and `onewire_network` decoders.

| Symptom | Cause |
| --- | --- |
| No presence pulse | Missing pull-up, wrong pin, device unpowered, parasite-power wiring error |
| Reading 85.0 °C | The power-on reset value of the temperature register: the conversion did not run or did not finish (parasite power without a strong pull-up, read too early) |
| Random CRC errors | Long lines or star topology, slow edges; timing disturbed by interrupts during the slot (disable interrupts per bit, not per byte) |
| Works with one sensor, fails with several | Total cable capacitance, weak pull-up; see `digital-interfaces.md` section 8 |

## 9. USB

### 9.1 Enumeration and descriptors

```sh
dmesg -w                         # watch kernel messages while plugging in
lsusb                            # bus, device number, VID:PID
lsusb -t                         # tree with speeds and the driver bound to each interface
lsusb -v -d 303a:1001            # all descriptors of one device (sudo for some fields)
udevadm monitor --udev --property # events and the properties udev rules can match
ls -l /dev/serial/by-id/          # stable names for USB serial devices
```

Check VID and PID, the interface classes (CDC ACM, HID, MSC, vendor), `bMaxPacketSize0`, `MaxPower`, the endpoints, and a serial number string that is unique per unit when several boards share a bench.

### 9.2 Capturing transfers: usbmon and Wireshark

```sh
sudo modprobe usbmon                          # if /dev/usbmon* does not exist
lsusb                                         # note the bus number of the device, e.g. Bus 003
sudo setfacl -m u:$USER:r /dev/usbmon*        # or add the user to a usbmon group where the distribution has one
wireshark -k -i usbmon3                       # usbmon0 captures all buses
```

usbmon records USB request blocks (URBs) as the host stack sees them, not individual packets on the wire; the binary interface is `/dev/usbmonN` per bus. On Windows, USBPcap does the same for Wireshark. Hardware faults (signal integrity, chirp failures, a device that never gets an address) do not show up in usbmon; look for enumeration errors in `dmesg` and use a hardware USB protocol analyser when needed.

### 9.3 Common USB faults

| Symptom | Likely cause |
| --- | --- |
| Nothing in `dmesg` | No VBUS, D+/D- not connected, missing or wrong USB-C CC resistors (5.1 kΩ each for a sink), charge-only cable |
| Enumeration errors in `dmesg` | D+/D- swapped, a second pull-up on D+, poor routing or ESD part with high capacitance, crystal-less clock out of tolerance |
| Device appears, then disconnects in a loop | Firmware resets (brown-out on plug-in current, watchdog), USB stack restarted |
| Serial port opens but no output | Native-USB boards: firmware waits for or ignores the host's DTR; ESP32-S3: USB CDC On Boot setting (`arduino-and-platformio.md` section 7) |

## 10. Oscilloscope triggers per bus

| Bus | Trigger | Look for |
| --- | --- | --- |
| I2C | Falling edge on SDA while SCL is high (START), or the scope's I2C address trigger | Rise times, low levels (VOL), glitches on SCL, SDA changing while SCL is high outside START/STOP |
| SPI | Falling edge on CS; scope SPI trigger on a data pattern | CS setup and hold to SCK, SCK ringing (double clocking), MISO levels during contention |
| UART | Falling edge (start bit) with holdoff of one frame, or the scope's UART data trigger | Bit width, idle level, noise at the receiver, slow edges from long cables or optocouplers |
| CAN | Differential channel (CANH − CANL), falling edge; scope CAN ID trigger; error frame trigger where available | Dominant amplitude, ringing at edges (termination), recessive bias, edges at the sample point |
| RS-485 | DE rising edge; differential channel | DE timing around the first and last character, idle bias, reflections |
| 1-Wire | Falling edge with pulse-width trigger above 400 µs (reset pulse) | Presence pulse, rise time through the pull-up, strong pull-up timing |
| USB full speed | Edge on D+ with differential probe, or eye pattern on scopes that offer it | Signal levels only; leave protocol work to usbmon or an analyser |
| Any | Pulse-width trigger narrower than the shortest legal pulse; runt trigger | Glitches, marginal levels, contention |

Use a 10× probe with a short ground spring at the receiver, and the scope's bandwidth limit off for edge work (`measurement-and-debug.md` section 1.4).

## 11. Corrections to common advice

- "CAN sample point 75 % to 87.5 % per CiA 301 and CiA 601." CANopen (CiA 301) gives 87.5 % nominal within 85 % to 90 %; the 75 % and 80 % figures for higher bitrates come from the CiA table the Linux kernel implements; CiA 601-3 (CAN FD) advises no later than 80 % for the arbitration phase in automotive networks and the same sample point on every node. Follow the network's own specification when it has one.
- "Try bitrates until the frames decode." In normal mode a wrong bitrate makes the adapter send error frames into a working network. Measure a bit time with a scope, or try rates in listen-only mode only.
- "Put 120 Ω on every CAN node" or "on the removable diagnostic node." Exactly two terminators, at the trunk ends; check for about 60 Ω.
- "A logic analyser can check I2C rise time." It only reports when a threshold was crossed. Measure rise time with a scope between 30 % and 70 % of VDD.
- "Modbus RTU is 9600 8N1." The required default is 19200 baud with even parity; 8N1 is non-compliant (no parity requires 2 stop bits). pymodbus and minimalmodbus both default to 8N1, so set parity explicitly.

## Sources

- Saleae, "What sample rate is required": https://www.saleae.com/support/logic-software/capturing-data/what-sample-rate-is-required (4× digital, 10× analog rule and examples)
- sigrok-cli wiki: https://sigrok.org/wiki/Sigrok-cli (capture, trigger, decoder and file options)
- logic2-automation on PyPI: https://pypi.org/project/logic2-automation/ (Saleae automation API version)
- NXP UM10204 I2C-bus specification Rev. 7.0 (1 October 2021): https://www.nxp.com/docs/en/user-guide/UM10204.pdf (bus clear, clock stretching, reserved addresses)
- TI SLVA689, I2C bus pull-up resistor calculation: https://www.ti.com/lit/an/slva689/slva689.pdf (Rp formulas, rise time and capacitance limits)
- i2cdetect manual (Debian i2c-tools): https://manpages.debian.org/bookworm/i2c-tools/i2cdetect.8.en.html (warning, probe options, output symbols)
- Analog Devices, Introduction to SPI Interface (as cited in `digital-interfaces.md`): https://www.analog.com/en/resources/analog-dialogue/articles/introduction-to-spi-interface.html (SPI modes)
- Analog Devices, Determining clock accuracy requirements for UART communications: https://www.analog.com/en/resources/technical-articles/determining-clock-accuracy-requirements-for-uart-communications.html (±3.3 % and ±2 % total mismatch, resonator budget per side)
- Espressif ESP-IDF TWAI driver (v5.5): https://docs.espressif.com/projects/esp-idf/en/v5.5/esp32/api-reference/peripherals/twai.html (bit timing formulas, 500 kbit/s example, error state thresholds)
- CiA, "Recommendation for the CAN FD bit-timing" (CAN Newsletter, March 2018): https://old.can-cia.org/fileadmin/resources/documents/publications/cnlm_issues/march_2018/18-1_p28_recommendation_for_the_canfd_bit-timing_holger_zeltwanger_cia.pdf (CiA 601-3 and 601-2 recommendations, CANopen 87.5 %)
- Linux kernel `drivers/net/can/dev/calc_bittiming.c`: https://github.com/torvalds/linux/blob/master/drivers/net/can/dev/calc_bittiming.c (CiA sample-point table used by the kernel)
- Linux kernel `include/linux/can/length.h`: https://github.com/torvalds/linux/blob/master/include/linux/can/length.h (frame field lengths, stuffing formula, CAN FD CRC fields)
- Linux kernel SocketCAN documentation: https://docs.kernel.org/networking/can.html (ip link options, CAN FD setup, restart, device statistics, vcan)
- can-utils: https://github.com/linux-can/can-utils, cansend.c, candump.c, canbusload.c (tool list, frame syntax, candump options and filters, canbusload modes, release v2025.01)
- python-can on PyPI: https://pypi.org/project/python-can/ (version 4.6.1, Python requirement); filter semantics from the installed package's `BusABC.set_filters` documentation
- ST TN1367, SPC5x CAN errors management and bus-off recovery: https://www.st.com.cn/resource/en/technical_note/tn1367-spc5x-can-errors-management-and-bus-off-recovery-stmicroelectronics.pdf (error types, bus-off recovery sequence)
- TI SLOA101, Introduction to the Controller Area Network: https://www.ti.com/lit/an/sloa101b/sloa101b.pdf (levels, termination, stub length)
- Modbus Serial Line Protocol and Implementation Guide V1.02: https://www.modbus.org/file/secure/modbusoverserial.pdf (character format, t1.5/t3.5, polarisation, termination, D0/D1 names, addresses, CRC byte order, device count)
- Modbus specifications index: https://modbus.org/modbus-specifications (which serial document is current)
- pymodbus on PyPI: https://pypi.org/project/pymodbus/ and client documentation https://pymodbus.readthedocs.io/en/latest/source/client.html (version, `device_id`, error checks); defaults read from the installed 3.15.0 `ModbusSerialClient` signature
- minimalmodbus on PyPI: https://pypi.org/project/minimalmodbus/ (version); defaults read from the installed 2.1.1 source
- pySerial API, RS485 support: https://pyserial.readthedocs.io/en/latest/pyserial_api.html (RS485Settings, rs485_mode, software fallback warning)
- Linux kernel serial RS485 documentation: https://docs.kernel.org/driver-api/serial/serial-rs485.html (TIOCSRS485, flags, delays)
- Analog Devices DS18B20 datasheet: https://www.analog.com/media/en/technical-documentation/data-sheets/DS18B20.pdf (1-Wire timing, pull-up, CRC polynomial, 85 °C power-on value)
- Linux kernel usbmon documentation: https://docs.kernel.org/usb/usbmon.html (enabling usbmon, bus numbers, binary interface)
- Wireshark USB capture setup: https://wiki.wireshark.org/CaptureSetup/USB (usbmon interfaces and permissions, USBPcap, URB-level limitation)
