# netlist.py: the schematic DSL

`netlist.py` describes every part, pin and net, and how the schematic sheets look. It starts with `from sch import *` and defines `SHEETS = []`. The layout engine stacks items so nothing overlaps; the generator writes real KiCad sheets with symbols, global labels on every pin, ground symbols, no-connect marks and notes. Wires are never drawn: nets connect by name (global labels) across all sheets.

## Parts

| Call | Pins | Use |
|---|---|---|
| `R(ref, val, a, b)` | 1, 2 | resistor |
| `C(ref, val, a, b)` | 1, 2 | capacitor |
| `CP(ref, val, plus, minus)` | 1 = +, 2 = − | electrolytic / polymer |
| `DI(ref, val, anode, cathode, kind)` | 1 = K, 2 = A | diode; `kind` `'D'`, `'DS'` (Schottky), `'TVS'` |
| `LED(ref, val, anode, cathode)` | 1 = K, 2 = A | LED |
| `IND(ref, val, a, b)` | 1, 2 | inductor, ferrite bead |
| `PTC(ref, val, a, b)` | 1, 2 | resettable fuse (prefix F) |
| `BAT(ref, val, plus, minus)` | 1 = +, 2 = − | cell holder |
| `BZ(ref, val, plus, minus)` | 1 = +, 2 = − | buzzer |
| `JP(ref, val, a, b)` | 1, 2 | solder jumper (nothing to buy) |
| `NMOS_SOT23(ref, val, g, s, d)` | 1 G, 2 S, 3 D | 2N7002, AO3400 |
| `PMOS_SOT23(ref, val, g, s, d)` | 1 G, 2 S, 3 D | AO3401A |
| `NPN_SOT23(ref, val, b, e, c)` | 1 B, 2 E, 3 C | MMBT3904, S8050 J3Y |
| `HEADER(ref, val, nets)` | 1..N | 1×N connector, `nets` in pin order (`None` = not connected) |
| `Box(ref, value, left_pins, right_pins, symbol_name, title=..., prefix=...)` | as given | any IC, module, connector, switch, multi-pin transistor; the library symbol is named after the value (boxes with the same value and pins share one symbol), `symbol_name` is descriptive only |
| `P(num, name, net)` | | one pin of a `Box`; `net=None` draws a no-connect mark |

Pin numbers must be the footprint's pad numbers (`'A4'`, `'S1'` and numbers both work). `check_sch.py` compares every symbol pin with the footprint pads and fails on a mismatch, so a wrong pinout surfaces at build time, not on the assembled board.

Diode pin order follows KiCad's footprints (pad 1 = cathode). SOT-23 transistor pinouts differ between manufacturers: check the datasheet of the exact part (the S8050 J3Y is 1 B, 2 E, 3 C; some TO-92 parts are E-B-C).

## Layout

```python
col(*items, gap=10)            # stack vertically (units of 10 mil)
row(*items, gap=30)            # side by side
Block('TITLE', content)        # framed group with a title
Note(['line 1', 'line 2'])     # text under a block: design intent, values, warnings
SHEETS.append(('1 Power', row(Block('INPUT', vin), Block('USB-C AND 3.3 V', usb), gap=30)))
```

One `SHEETS` entry per schematic sheet. Paper size is picked automatically (A4 to A0, title block kept free); override with `config.SHEET_PAPER`.

## Example (from the template)

```python
from sch import *
SHEETS = []
J1 = Box('J1', 'KF301-5.0-2P', [], [P(1, 'VIN', 'VIN_RAW'), P(2, 'GND', 'GND')], 'Screw terminal 2P', title='7-15 V DC in')
U2 = Box('U2', 'AP63205WU', [P(3, 'IN', '+VIN'), P(2, 'EN', 'U2_EN'), P(4, 'GND', 'GND')],
         [P(5, 'SW', 'U2_SW'), P(6, 'BST', 'U2_BST'), P(1, 'FB', '+5V')], 'Buck regulator', title='TSOT-23-6, fixed 5 V, 2 A')
vin = col(row(col(J1, U2, gap=30),
              col(DI('D1', 'SS34', 'VIN_RAW', '+VIN', 'DS'), DI('D4', 'SMBJ16A', 'GND', '+VIN', 'TVS'),
                  C('C4', '10uF 25V', '+VIN', 'GND'), IND('L1', '4.7uH 3.8A', 'U2_SW', '+5V'),
                  C('C7', '22uF 10V', '+5V', 'GND')), gap=40),
          Note(['D1 blocks a reversed supply; D4 clamps surges (16 V standoff).',
                'Keep C4 at U2 IN / GND and the SW node short.']))
SHEETS.append(('1 Power', Block('INPUT AND 5 V BUCK', vin)))
```

## Rules

- One call per part. Every reference must appear in `config.FOOTPRINTS` and `parts.json`.
- Name nets for what they are: `+3V3`, `+5V`, `VIN_RAW`, `USB_DP`, `I2C_SDA`, `K1_COIL`, `AC_L`. Power nets start with `+`; mains nets share a prefix that nothing else uses (`config.HV['nets']` matches them by pattern). Ground is `GND`; a second ground (isolated side, chassis) gets its own name (`GND_ISO`, `PE`).
- Use the same net names in `config.NET_CLASS_PATTERNS` (fnmatch patterns), `copper()` asserts and the firmware's `config.h` comments.
- Write unused MCU pins as `P(n, 'IO7', None)`: they show as no-connect, and the GPIO table in the guide lists them as spare.
- Keep strapping pins free or at their boot level (ESP32-S3: GPIO0, GPIO3, GPIO45, GPIO46; see `pcb-design/references/esp32-hardware.md`).
- Put the design intent in `Note` lines next to the circuit (why a value, what to keep short). They are the reviewer's first reading.
- After changing pins, rebuild before anything else: `check_sch` shows missing pads, swapped numbers and nets with one pin.
- Keep the GPIO assignment in the docstring of `netlist.py` (module pin → GPIO → net) and identical to the firmware.

## What the checks catch

`check_sch.py` prints components, nets, connected pins and NC pins, then fails on:

- a pin whose net in KiCad's export differs from the intended one (missing or extra node);
- a net with only one pin (usually a typo in a net name);
- a symbol pin with no pad of the same number on its footprint, or a pad with no symbol pin (unless it is a mechanical pad without a number);
- a footprint that is missing from the project library or does not load.

It does not catch a wrong circuit. Review the schematic PDF (`out/sch.pdf`) and use `board-review` before layout.
