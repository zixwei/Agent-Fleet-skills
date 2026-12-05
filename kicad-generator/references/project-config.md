# Project files and every config field

A project is one folder with four files (plus an optional fifth). The generator imports them through `hwproj.py`; nothing in `generator/` knows a particular board. Units are mm, board coordinates from the board's top-left corner, y down.

| File | Required | Holds |
|---|---|---|
| `config.py` | yes | board settings, footprints, net classes, rules, silkscreen labels, JLCPCB options, guide text |
| `netlist.py` | yes | every part, pin and net, and the schematic sheets (`references/netlist-dsl.md`) |
| `parts.json` | yes | value, package, manufacturer part, LCSC number, flags per reference |
| `placement.py` | yes | `outline(api)`, `fixed(api)`, `PLACE`, `copper(api)` (`references/placement-and-copper.md`) |
| `extra.py` | no | custom footprints and procedural 3D models for this project |

Start from `templates/esp32-s3/config.py` (or the template for your MCU): every field there carries a comment. Only `NAME`, `BOARD` and `FOOTPRINTS` are required.

## Identity

| Field | Default | Meaning |
|---|---|---|
| `NAME` | required | KiCad project, library and file name. Letters, digits, `-` and `_` only. |
| `TITLE` | `NAME` | Title block and guide title. |
| `REV` | `'1.0'` | Revision in the title block and file prefix. Bump it for every board sent to a fab. |
| `DATE` | `''` | Title block date (ISO `YYYY-MM-DD`). |
| `PREFIX` | `NAME_REV` | Prefix of production files (`<PREFIX>_BOM.csv`). |
| `DESCRIPTION` | `''` | One line on the root sheet and guide cover. |
| `THICKNESS_TEXT` | `'1.6 mm FR-4'` | Board line on the guide cover. |

## Board

| Field | Default | Meaning |
|---|---|---|
| `LAYERS` | `2` | 1, 2, 4 or 6. A 1-layer board is a KiCad 2-layer board with a rule area keeping all copper off F.Cu; Gerbers then export B.Cu only. Template trick: `LAYERS = int(os.environ.get('HW_LAYERS', 2))` to try 4 layers with `HW_LAYERS=4 ./build.sh ...`. |
| `SMD` | `True` | SMD rules: 0.15 mm minimum track (autorouter neck-down at fine-pitch pads), one thermal spoke enough. |
| `BOARD` | required | `dict(w, h, r=1.0, slots=[(x, y, w, h)], cutouts=[(x, y, w, h)])`: rounded rectangle. `cutouts` and `slots` inside the board are milled as closed internal openings with round ends; parts keep 0.5 mm away. A slot that opens at the board edge needs `outline(api)` in `placement.py` (the build stops otherwise); with an `outline()` hook, `slots` only keep parts away from what the hook draws. |
| `HOLES` | `[]` | `[(x, y[, 'Lib:Footprint' or custom name])]`, default `MountingHole:MountingHole_3.2mm_M3`. Holes are board-only footprints `H1..Hn`. |
| `HOLE_KEEPOUT` | 3.5 | Half-size of the square round each hole kept free of parts (screw head, washer), mm. |
| `HOLE_REFS` | `False` | Show the hole references (H1..Hn) on the silkscreen. Off by default: next to the board edge they only cause silkscreen warnings. |
| `EDGE_MARGIN` | 0.5 | Courtyard to board edge for placement, mm. |
| `PLACE_KEEPOUTS` | `[]` | `[(x1, y1, x2, y2)]` rectangles no part may touch (enclosure ribs, labels, cable exits). |
| `OVERHANG` | `[]` | References allowed past the outline (`'J10-J15'` ranges allowed): USB-C mouths, terminal faces, module antennas. |
| `COURTYARD_POLYGONS` | `True` | Collide by real courtyard polygon for non-rectangular courtyards. `False` = bounding boxes only (for a board whose delivered placement was made that way); a list = only these references. |
| `PAGE_OFFSET` | `(40, 40)` | Board corner on the KiCad page; also grid, drill and place origin. |
| `PCB_COMMENTS` | two lines | Up to four title-block comment lines on the PCB. |
| `PCB_PAPER`, `SHEET_PAPER` | auto | Force a paper size (`'A3'`); `SHEET_PAPER` is `{sheet file: size}`. Auto picks the smallest that fits with a free title block. |

### Pours, planes and layers

`POURS = None` gives a GND pour on every copper layer (not F.Cu on a 1-layer board). Otherwise a list of dicts:

| Key | Default | Meaning |
|---|---|---|
| `layer` | required | `F.Cu`, `B.Cu`, `In1.Cu`, ... |
| `net` | required | Net name. |
| `poly` | board outline inset | Outline points `[(x, y), ...]`. |
| `name` | `<net>_<layer>` | Zone name. |
| `clearance` | 0.3 | Zone clearance, mm. |
| `min_width` | 0.25 | Minimum fill width, mm. |
| `connection` | thermal | `'solid'` for full pad connection. |
| `priority` | 0 | Zone priority. |

A pour on an inner layer makes that layer a plane (KiCad layer type power) unless it is listed in `SIGNAL_LAYERS` (6-layer boards that route on an inner layer). The router keeps inner planes as planes and drops only outer-layer pours from its input (`references/routing-and-checks.md`). Template 4-layer default: In1 and In2 both GND (SIG / GND / GND / SIG on JLC04161H-7628), power routed on the outer layers.

### Mains area (`HV`)

For boards that carry mains voltage on relay contacts or terminals:

```python
HV = dict(area=(13.5, 72.6, 98.0, 95.0),   # only parts placed with allow_hv=True may sit here
          nets='AC_*',                     # required: fnmatch pattern of the mains nets (only those)
          netclass='Mains_230V',           # required: class that gets the custom DRC rule
          gap=8.0,                         # required: mm from mains copper to any other net
          label='230 VAC',
          fence_margin=(1.0, 0.1, 0.8, 0.1))   # box margins round the HV pads (left, top, right, bottom)
NET_CLASSES += [('Mains_230V', 2.0, 2.5)]       # the class must exist ...
NET_CLASS_PATTERNS += [('Mains_230V', 'AC_*')]  # ... and hold the mains nets, or the rule matches nothing
```

Choose the pattern so it matches only mains nets: a low-voltage relay coil net named `RELAY1_COIL` must not match (`REL*` fits a board whose contact nets are `REL1_NO`, `REL1_COM` and whose coil nets have other names). The build stops if `nets`, `netclass` or `gap` is missing or the class is not defined.

The generator adds pour keep-outs `gap` mm round every HV pad, a fence (`KEEP_HV`: no tracks, vias or pour within `gap` of the box round the HV pads, extended past the board edge where the box is closer than `gap`), checks that no other net's pad sits inside, and writes the DRC rule `A.NetClass == '<netclass>' && B.NetClass != '<netclass>'` → clearance `gap`. Optional keys `pour_keepout=False`, `fence=False`, `rule=False` (no custom DRC rule). Pick `gap` from `pcb-design/references/protection-and-mains-safety.md` (pollution degree, reinforced vs basic).

## Footprints and schematic

| Field | Meaning |
|---|---|
| `FOOTPRINTS` | `[(refs, library or None, footprint)]`, e.g. `('R1-R11', 'Resistor_SMD', 'R_0805_2012Metric')`. `None` = custom footprint from `custom_fp.py` or the project's `extra.FOOTPRINTS`. The build fails for a part without a footprint or a library footprint that does not exist. |
| `FOOTPRINT_PATCHES` | `[(footprint, regex, replacement)]` applied to the footprint text, in which every element of the footprint is on one line (`kicadlib.read`, also for KiCad 10's multi-line library files); each must change something (asserted). Example: enlarge the WROOM thermal-pad vias from 0.2 to 0.3 mm drill for JLCPCB. |
| `FIELD_NOTES` | `{ref: text}`: a `Note` field on the symbol (shows in BOM and guide). |
| `SHEET_FILES`, `SHEET_NAMES` | Sheet file names (default: slugs of the `SHEETS` titles, `1_power`) and sheet names (default: the titles without their leading number, `Power`). |
| `ROOT_NOTES` | Extra lines on the root sheet. |

## Net classes and rules

```python
# (name, track width, clearance[, via diameter, via drill])
NET_CLASSES = [('Default', 0.25, 0.2), ('Power', 0.8, 0.2, 0.8, 0.4), ('Supply', 0.5, 0.2, 0.6, 0.3),
               ('GND_tracks', 0.4, 0.2, 0.6, 0.3), ('USB', 0.2, 0.2, 0.6, 0.3)]
NET_CLASS_PATTERNS = [('Power', '+VIN'), ('Power', '+5V'), ('Supply', 'VBUS'), ('GND_tracks', 'GND'), ...]   # fnmatch
RULES = {'min_clearance': 0.2}      # overrides of the board design rules
CUSTOM_RULES = ''                   # text for <NAME>.kicad_dru, (version 1) added
SHOW_NET_CLASS = ['+5V', 'GND']     # nets whose class check_pcb prints
```

Default rules: clearance 0.2, copper to edge 0.3, hole clearance 0.25, hole to hole 0.5, minimum hole 0.3, minimum track 0.2 (0.15 with `SMD`), via annular 0.13, via 0.5. Net class vias must meet them (the default 0.6 / 0.3 mm does); for JLCPCB's smallest free via, 0.45 / 0.3 mm, set `RULES = {'min_via_diameter': 0.45, 'min_via_annular_width': 0.075}`. Size class widths from `pcb-design/references/power-and-thermal.md`; never wider than the pads or gaps the net must pass (Freerouting narrows a track only where it enters a pin).

## Silkscreen, JLCPCB, guide, routing

```python
SILK = dict(conn={'J1': ('7-15V IN', {'1': '+', '2': 'GND'}), 'SW1': ('RESET', {})},   # function title, pin names
            visible={'J1'},     # connectors whose labels go outside the body (readable with plugs in)
            free=[('BOARD 1.0', 'B.SilkS', 1.5, 0.2, (32, 30), 30.0)],   # text, layer, size, thickness, target, search radius
            min_size=(1.0, 0.15))   # smallest label height / stroke the placer may use (JLCPCB minimum by default)
JLC = dict(rot={'Footprint_Name': 90},            # added to KiCad's rotation where JLCPCB's model is turned
           split={'XU3': [('XU3A', 1, 22), ('XU3B', 23, 44)]},          # one footprint = several bought parts
           split_part={'XU3': ('1x22 female 2.54', 'PinSocket_1x22', 'C7499337', 'ZX-PM2.54-1-22PY')},
           loose=[('Plug 2P 5.08', 'P10-P15', 'bought per board', 'C440880', 'KF2EDGK-5.08-2P', 6, '')],
           hand_fit={'HS1': 'screw to U2'},
           tht='assemble',      # or 'hand': parts with "mt": "t" stay out of BOM / CPL (SMD-only order)
           bottom_rotation='mirror')   # bottom parts: 180 - KiCad's angle (JLCPCB); 'kicad' = KiCad's angle unchanged
ROUTE = dict(critical=['USB_DP', 'USB_DN'],      # report length / vias, warn if the maze router had to join them;
                                                 # their vias get a ground via next to them
             pairs=[('USB_DP', 'USB_DN')],       # pairs to compare (default: DP / DN, _P / _N, + / - among critical)
             pair_skew_mm=1.27,                  # length difference that prints a warning
             stitch=dict(pitch=5.0),             # stitching vias for the outer pour nets; False = none
             return_via_nets=['*SCK', '*CLK'],   # nets (besides critical) whose vias get a ground via beside them
             widen=True)                         # autorouted pieces back to their net class width where the DRC allows
GUIDE = dict(subtitle=..., facts=[(label, text)], groups=[(key, title, colour)], group_of={ref: key},
             short={ref: text}, pins={'J1.1': text}, parts={ref: (part, LCSC, [(mate, LCSC)], wire)},
             notes={ref: text}, pinouts=['U1'], testfit=['J2'], map_notes=[(ref, text)], bottom_notes=[...],
             footprint_checks=[...], power_up=[...], hv_label='230 VAC', steps=[(title, regex)], pcb_rows=[...])
```

All `GUIDE` keys are optional; the guide is built from the netlist, board and silkscreen labels and only uses these for wording.

## Firmware pins, enclosure, custom rules

```python
FIRMWARE = dict(mcu='U1', chip='rp2350')   # optional: the MCU and its chip (esp32, esp32s2, esp32s3, esp32c3, esp32c6, esp32h2,
                                           # rp2040, rp2350, nrf52832 / 33 / 40, stm32, ch32v, atmega328p); from the value if left out
ENCLOSURE = dict(command='case', lid_hole=['LED1', 'SW1:4'], screw='M3')   # optional, or True for the defaults
CUSTOM_RULES = '''(version 1)
(rule "U2 SOT-563 pad gap" (condition "A.insideCourtyard('U2') && B.insideCourtyard('U2')")
  (constraint clearance (min 0.15mm)))'''   # text for <NAME>.kicad_dru; keep each rule as narrow as the footprint needs
```

`firmware_pins.py` writes `firmware/` from the intended netlist on every build (pins.json, board_pins.h, Kconfig for the
ESP32 family, a Zephyr overlay, pins.py; the ESP32 pin check). `ENCLOSURE` keys are `enclosure-design/scripts/enclosure.py`
options with underscores; `enclosure_hook.py` writes `enclosure/` only when it is set. Examples of `CUSTOM_RULES`:
`templates/li-ion-power` (SOT-563 pad gaps) and `templates/usb-pd-sink` (a receptacle's shell pads near its own holes).

## parts.json

One entry per reference:

```json
"U2": {"val": "AP63205WU-7", "pkg": "TSOT-23-6", "mpn": "Diodes AP63205WU-7", "lcsc": "C2071056",
       "dnp": false, "opt": false, "mt": "s", "g": "Power"}
```

| Key | Meaning |
|---|---|
| `val` | Informational: the value on the schematic and in the BOM comes from the `netlist.py` call; keep them equal. |
| `pkg` | Informational package text for reviews. |
| `mpn` | Manufacturer and part number (MPN field, BOM). |
| `lcsc` | LCSC number, verified on the LCSC page (LCSC field). Required for every part JLCPCB fits (`make_bom.py` stops otherwise). |
| `dnp` | Not fitted: stays in schematic and PCB, listed as DNP. |
| `opt` | Option: adds `Note = Option`. |
| `mt` | Mount: `s` SMD, `t` through-hole (left to the user when `JLC['tht'] = 'hand'`), `h` bought elsewhere and fitted by hand (not in the JLCPCB BOM / CPL, listed in Parts_not_assembled with its MPN: a part LCSC does not stock), `x` nothing to buy (solder jumper, wire pads, test point: not in the BOM). |
| `g` | Informational group name for reviews. |
| `off_board` | Optional `true`: in schematic and BOM only, no footprint on this PCB. |
| `no_bom` | Optional `true`: same as `mt: x`. |

## extra.py

```python
FOOTPRINTS = {'My_Part_Footprint': '(footprint "My_Part_Footprint" ... )'}   # full .kicad_mod text
MODELS = {'My_Part.wrl': lambda: vrml_text}                                  # procedural VRML
ASSIGN = {'My_Part_Footprint': [('My_Part.wrl', 0)]}                         # footprint -> [(model, z offset)]
```

Draw custom footprints from the datasheet's land pattern, with F.Fab outline (the CPL centre uses it), F.CrtYd courtyard, pin 1 marking, and print them 1:1 before ordering. Paths in `ASSIGN` starting with `$` (e.g. `${KICAD6_3DMODEL_DIR}/...`) point at KiCad's library; others at the project's `.3dshapes` folder. `generator/custom_fp.py` and `generator/models3d.py` hold the shared ones (DevKitC-1 socket, SRA relay, BS-1220 holder, TMPC1265 inductor, WROOM-1U, HRO USB-C, FNR5040 ...).
