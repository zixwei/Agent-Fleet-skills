# Circuit blocks

Use this file, and the block file it points to, when a board needs a standard sub-circuit that the generator already has as a block: RS-485, CAN, a TMC2209 stepper axis, PCA9685 servo outputs, an nRF24L01+ socket, a USB-C 5 V input, a Li-ion charger, a 3.3 V LDO, a 3.3 V / 5 V buck, reverse-polarity protection, opto-isolated inputs, relay and MOSFET outputs, 4–20 mA inputs, an 8-bit level shifter, a GNSS receiver, an SPI flash, an NFC reader, wired Ethernet, a microSD socket, a LoRa radio, single-cell protection, a PMW3360 mouse sensor, mouse buttons and wheel, or test points for bring-up and the test jig. A block brings its parts, footprints, parts.json entries (LCSC numbers), schematic group and a default placement; the project wires it to its own nets. The blocks live in the `generator/blocks/` package (one module per family, the part catalogue as data in `generator/blocks/parts_catalog.json`); the worked examples are `templates/esp32-s3-motion` (motion and buses), `templates/esp32-s3-io` (industrial I/O), `templates/esp32-c3-gnss` (battery power, cell protection and GNSS), `templates/esp32-c3-rfid` (NFC reader), `templates/esp32-s3-gateway` (Ethernet, LoRa, microSD), `templates/nrf52840-mouse` (mouse sensor, buttons and wheel), `templates/li-ion-power` (charger, protection, LDO with a drawn boost) and `templates/din-io-24v` (24 V opto inputs, RS-485 with hardware DE, USB-C data). Background for each circuit: `interfaces-and-protocols/references/uart-rs232-rs485.md`, `interfaces-and-protocols/references/can-and-lin.md`, `motion-control/references/steppers-and-drivers.md`, `motion-control/references/servos.md`, `peripherals/references/nrf-radio-modules.md`, `electronics-fundamentals` (power, protection) and `engineering-calculators` (sizing).

## Quick rules

- Create every block once, in `config.py`, from one shared `blocks.Refs(...)` counter; create them in a fixed order so references never move between builds. Start the counter above the project's own references (for example R50, C50, U10, J10).
- Give each block a unique name: its internal nets are prefixed with it (`M1_VCP`, `RS485_A`).
- Wire blocks to board nets through the constructor arguments (`vcc='+3V3'`, `step='M1_STEP'`); never edit the blocks package for one board. Copy a block into the project (`extra.py` or a project module) when a board needs a different circuit.
- Add `blocks.footprints(BLOCKS)` to `FOOTPRINTS`, `blocks.parts(BLOCKS)` as `PARTS_EXTRA`, `blocks.FOOTPRINT_PATCHES` to `FOOTPRINT_PATCHES` and `blocks.loose(BLOCKS)` to `JLC['loose']`. An entry for the same reference in parts.json overrides the block's.
- Place a block with `B['name'].place(x, y, rot, radius, skip)` (top side; a whole block on the bottom is not supported yet); list single parts after it in `PLACE` to move them (a later entry replaces the earlier position) or leave them out with `skip`. Call `blocks.copper(BLOCKS, api)` from `placement.copper()` (exposed-pad vias, optocoupler keep-outs and the other block copper). Read the nudge list after every build.
- A block part whose LCSC number is not checked yet is marked `"opt": true` in its parts.json entry and has an empty LCSC field: check it on lcsc.com before ordering (the list is `blocks.UNCHECKED`).

## 1. Using blocks

```python
# config.py
import blocks
REFS = blocks.Refs(R=50, C=50, U=10, D=10, J=10, JP=1, Q=10)      # a start number for every prefix the blocks use
BLOCKS = dict(
    m1=blocks.TMC2209('M1', REFS, addr=0, vs='+VM', vio='+3V3', step='M1_STEP', dir='M1_DIR', en='DRV_EN',
                      diag='M1_DIAG', uart='TMC_UART'),
    rs485=blocks.RS485('RS485', REFS, vcc='+3V3', ro='RS485_RX', di='RS485_TX', dir='RS485_DIR'),
)
FOOTPRINTS = [...] + blocks.footprints(BLOCKS)
FOOTPRINT_PATCHES = [...] + blocks.FOOTPRINT_PATCHES
PARTS_EXTRA = blocks.parts(BLOCKS)
JLC = dict(loose=[...] + blocks.loose(BLOCKS), tht='assemble')

# netlist.py
import hwproj
B = hwproj.C.BLOCKS
SHEETS.append(('3 Steppers and bus', row(B['m1'].sheet(), B['rs485'].sheet(), gap=30)))

# placement.py
import hwproj
B = hwproj.C.BLOCKS
PLACE = [...] + B['m1'].place(40.0, 16.0) + B['rs485'].place(25.0, 72.5, rot=180)

def copper(api):
    import blocks
    blocks.copper(B, api)
```

- `place()` turns the block's own layout by `rot` (counter-clockwise, as KiCad shows rotations) around `(x, y)`, adds `rot` to every part's rotation, and returns ordinary PLACE entries with a search radius (default 2 mm), all on the top side. `skip=('ROLE', ...)` leaves parts out so the project can place them itself.
- `blocks.Refs` raises an error for a reference prefix it was not given a start number for (for example `Q` for the servo bank's level shifter), so block references never clash with the project's own.
- `block.r` maps role → reference (`B['m1'].r['J']` is the motor connector), useful in `SILK`, `GUIDE` and `copper()`.
- `sheet()` returns a framed schematic group with notes; call it only from netlist.py (it imports the schematic DSL).
- Blocks use KiCad library footprints only, so they need no `extra.py`.

## Block index

| Section | Block | File |
|---|---|---|
| 2 | `RS485` | `kicad-generator/references/circuit-blocks-buses-motion.md` |
| 3 | `CAN` | `kicad-generator/references/circuit-blocks-buses-motion.md` |
| 4 | `TMC2209` | `kicad-generator/references/circuit-blocks-buses-motion.md` |
| 5 | `ServoBank` | `kicad-generator/references/circuit-blocks-buses-motion.md` |
| 6 | `NRF24Socket` | `kicad-generator/references/circuit-blocks-buses-motion.md` |
| 7 | `UsbCPower` | `kicad-generator/references/circuit-blocks-power.md` |
| 8 | `Charger` | `kicad-generator/references/circuit-blocks-power.md` |
| 9 | `Ldo` | `kicad-generator/references/circuit-blocks-power.md` |
| 10 | `Buck` | `kicad-generator/references/circuit-blocks-power.md` |
| 11 | `ReversePmos` | `kicad-generator/references/circuit-blocks-power.md` |
| 12 | `OptoInput` | `kicad-generator/references/circuit-blocks-io.md` |
| 13 | `LowSideOut` | `kicad-generator/references/circuit-blocks-io.md` |
| 14 | `CurrentLoop` | `kicad-generator/references/circuit-blocks-io.md` |
| 15 | `LevelShifter8` | `kicad-generator/references/circuit-blocks-io.md` |
| 15a | `TestPoints` | `kicad-generator/references/circuit-blocks-io.md` |
| 16 | `GnssMaxM10` | `kicad-generator/references/circuit-blocks-data-radio.md` |
| 17 | `SpiFlash` | `kicad-generator/references/circuit-blocks-data-radio.md` |
| 18 | `NfcReader` | `kicad-generator/references/circuit-blocks-data-radio.md` |
| 19 | `EthernetW5500` | `kicad-generator/references/circuit-blocks-data-radio.md` |
| 20 | `MicroSD` | `kicad-generator/references/circuit-blocks-data-radio.md` |
| 21 | `LoRaRa01S` | `kicad-generator/references/circuit-blocks-data-radio.md` |
| 22 | `CellProtection` | `kicad-generator/references/circuit-blocks-power.md` |
| 23 | `MouseSensorPMW3360` | `kicad-generator/references/circuit-blocks-mouse.md` |
| 24 | `MouseControls` | `kicad-generator/references/circuit-blocks-mouse.md` |

## 25. Not in the library yet

| Circuit | Why not |
|---|---|
| Cellular modem (Quectel EG915U LTE Cat 1, BG95-M3 LTE-M / NB-IoT) | the electrical design is researched (`peripherals/references/cellular-modems.md`), but the LGA land pattern is only in Quectel's login-gated footprint file: no footprint, so no block yet |

## 26. Checks

- `templates/esp32-s3-motion` builds RS485, CAN, TMC2209, ServoBank and NRF24Socket; `templates/esp32-s3-io` builds UsbCPower, ReversePmos, Buck (3.3 V and 5 V), OptoInput, CurrentLoop, LowSideOut (both kinds), RS485, LevelShifter8 and SpiFlash; `templates/esp32-c3-gnss` builds UsbCPower with the drawn data pair, Charger, Ldo, GnssMaxM10 and CellProtection; `templates/esp32-c3-rfid` builds NfcReader; `templates/esp32-s3-gateway` builds EthernetW5500, LoRaRa01S and MicroSD with ReversePmos, Buck and UsbCPower; `templates/nrf52840-mouse` builds MouseSensorPMW3360 and MouseControls with UsbCPower, Charger, CellProtection and Ldo (3.3 V and 1.9 V). `templates/li-ion-power` builds UsbCPower (power only), Charger, CellProtection and Ldo; `templates/din-io-24v` builds OptoInput (eight channels at 10.5 mm, turned 270°), RS485 and UsbCPower with data. Each goes through the whole flow (schematic check, PCB, KiCad 10 ERC / DRC / parity, autorouting); the READMEs list the results.
- Parts checked on lcsc.com: the notes in `generator/blocks/parts_catalog.json` give the dates; `blocks.UNCHECKED` lists the entries still to check. `python3 -m blocks.catalog --bom-csv <file>` (in `generator/`) writes the whole catalogue as a BOM for `parts-sourcing/scripts/bom_check.py`, which checks live stock and lifecycle for every part.
- `generator/tests/` checks the catalogue, every block (parts, footprints, schematic group, internal nets), the placement and copper geometry, the drawn footprints and 3D models, and every template and variant through `gen_kicad.py` (pin-to-net map, footprints, pads), without KiCad's python module or kicad-cli. Run it after changing a block or a template. Parts LCSC does not stock (the Cetus jack) are in `blocks.HAND_FIT` and appear in the BOM as bought elsewhere and fitted by hand.

## Sources

Each block file lists the data sheets behind its blocks. Catalogue-wide LCSC checks:

- https://www.lcsc.com/product-detail/C961490.html, C32843, C70593, C114218, C2764087, C724871, C351410, C22775, C29975, C89029, C14709, C9196 (same URL pattern; the passives' numbers are in `generator/blocks/parts_catalog.json`, each checked on its lcsc.com page)
- https://www.lcsc.com/product-detail/C165948.html, C4310, C17661, C148216, C6851462, C20812, C57369, C88373, C83329, C315893, C15464, C51118, C485517, C167965, C15127, C2103, C109227, C148227, C20917, C225714, C48746, C17206, C4153167, C116352, C1710, C46653 (same URL pattern)
