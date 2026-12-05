# nRF52840 wireless mouse template

A 60 × 85 mm, 2-layer main board for a wireless mouse: Ebyte E73-2G4M08S1C (nRF52840) for Bluetooth LE HID and, over
the same USB-C cable that charges it, USB HID; a PixArt PMW3360 optical sensor with its LM19-LSI lens over a board
cutout; left, right and middle micro switches; a scroll wheel in an 8 × 22 mm board slot on a side-shaft encoder; a DPI
key; a 4-pin connector for a two-button side board; one Li-ion / Li-Po cell with a power-path charger and protection. It
is the worked example of the `MouseSensorPMW3360` and `MouseControls` blocks (`kicad-generator/references/circuit-blocks-mouse.md`
sections 23–24); the design background, the alternatives (other MCUs, sensors, AA cells, corded only) and the battery
estimate are in `peripherals/references/mouse-and-hid-input.md` section 14.

## Blocks and parts

| Function | Block / parts | Notes |
|---|---|---|
| USB-C | `UsbCPower` block with data (5.1 k Rd, SMAJ5.0A, USBLC6-2SC6) | mouth on the front edge; charges the cell and carries USB HID; D+ / D− drawn as a pair |
| Charger | `Charger` block (BQ24075, 405 mA charge, power path, CHG / PWR LEDs) | EN1 pulled up to VSYS: the 500 mA input limit holds with the board switched off |
| Cell | J1 JST PH 2-pin, `CellProtection` block (DW01A, 2 × AO3400A) | for a bare cell; a cell with its own protection board can skip the block |
| 3.3 V | `Ldo` block (AP2112K) with SW1 PCM12 slide switch on EN, R4 100 k pull-down | OFF still charges |
| 1.9 V | `Ldo` block with `part='TLV75519'` | sensor VDD and its IR LED only (PixArt: 1.8–2.1 V, 100 mVp-p noise) |
| MCU | U1 E73-2G4M08S1C, C1 / C2 at VDD, C3 at VDDH, C4 4.7 µF at VBUS, LED1 on P1.10, J2 TC2030 SWD pads | antenna end on the rear edge, keep-out on every layer |
| Sensor | `MouseSensorPMW3360` block (PMW3360 + LM19-LSI, 4.7 µF + 100 nF VDDPIX, 100 nF VDD / VDDIO, MISO 10 k, LED_P 39 Ω) | optical centre on the centre line at y = 51 mm; **bought elsewhere and fitted by hand** |
| Controls | `MouseControls` block (3 × D2F-format switches with 100 nF, PEC09 encoder with 1 M pull-ups, TS-1187A DPI key, JST SH 4-pin side connector) | switches and encoder **bought elsewhere and fitted by hand**; `BUTTON_PULLUPS` (or `HW_BUTTON_PULLUPS`) `'3k3'` adds 3.3 k pull-ups on the five switch lines for a corded build |
| Battery sense | R1 / R2 1 M / 1 M divider, C5 100 nF to AIN4 | 2 µA from the cell |

GPIO map: netlist.py header (keep firmware config.h or the devicetree identical). Sensor SPI on P0.30 / P0.31 / P0.29
with NCS on P0.02, MOTION on P0.05 (wake source), NRESET on P1.09; buttons on P0.13, P0.24, P0.00, P0.01, P0.09,
P0.10 with the internal pull-ups on; wheel on P1.13 / P0.03. P0.00 / P0.01 are the 32.768 kHz crystal pins and P0.09 /
P0.10 the NFC pins, so firmware uses the internal RC oscillator and sets the NFC pins as GPIOs.

## Design notes

- Mechanics: the PMW3360 stack assumes a 1.60 mm board (top of PCB 7.40 mm above the desk, lens reference plane
  2.2–2.6 mm). The sensor cutout is drawn in the footprint; the lens outline is on B.Fab with a courtyard, so nothing
  sits under it. The front of the mouse is the top edge; keep the base-plate opening and feet as PixArt's Figure 4.
- Wheel: the PEC09 shaft runs along +x through the 8 × 22 mm slot; the wheel sits on it, and the middle switch (SW12)
  sits under the axle's far end so a press on the wheel closes it. The PEC09 is a panel encoder standing in for a
  mouse encoder: a product uses a hollow-shaft mouse encoder (Alps EC10E family, TTC, Kailh) on a footprint drawn from
  its own drawing.
- Buttons: D2F-format switches with COM and NC on the line and NO to GND (PixArt's reference), 100 nF per line and the
  MCU's pull-ups (about 1.3 ms with 13 kΩ, computed). Debounce eagerly in firmware, or rewire NO and NC to two inputs
  for the SR latch (mouse reference section 4). The D2F-01's minimum load (1 mA at 5 V DC) is above what an internal
  pull-up passes (about 0.25 mA): on battery the 100 nF discharge through the contact at each press is the usual
  compromise; a corded build sets `BUTTON_PULLUPS = '3k3'` (1 mA per pressed switch, RPL / RPR / RPM next to the
  switch capacitors, RPS1 / RPS2 beside the side connector). Leave the MCU pull-ups on either way.
- USB: drawn in `placement.copper()`, 0.2 mm lines at 0.5 mm pitch: receptacle fan-out and flow-through ESD array
  (`copperlib.usbc_esd` in the receptacle's frame, mouth on the top edge), west on F.Cu between the array and the
  wheel slot, two vias, south on B.Cu between the encoder pins and the sensor's pin row, two vias beside the module and
  straight F.Cu stubs into pads 29 (D−) and 31 (D+).
- Power: VSYS follows USB while plugged in and the cell otherwise, so the mouse works on the cable with a flat cell.
  Asleep, the two LDOs' quiescent currents (55 + 25 µA) dominate; SW1 cuts both. Estimate (computed, assumptions in the
  mouse reference): about 25 h of continuous motion and about 6 months asleep per 500 mAh.
- Radio: the antenna end is on the rear edge because the USB-C and the wheel take the front; under a palm the range
  drops, so test with a hand on the mouse, or move the module to a front corner for a product.
- Firmware: the nRF Connect SDK's nRF Desktop application supports the PMW3360 as a BLE or USB mouse; the
  `peripheral_hids_mouse` sample is the smaller start. The sensor needs PixArt's SROM file at every power-up. Keep the
  nRF52840's DC/DC regulators off until the E73's REG1 inductor is confirmed (the nrf52840 template README).

## Checked (October 2026)

Built with `build.sh` (2 layers, Freerouting 2.4.1):

- Schematic: 65 parts, 243 pins, 50 nets; KiCad netlist identical to the generator's (0 differences); KiCad 10 ERC 0.
- Placed PCB: 70 footprints (with the four holes and the wheel slot), no part nudged by the placer; KiCad 10 DRC 0
  errors (5 silk-to-edge warnings, and 6 unconnected-via warnings before routing for the
  charger's exposed-pad vias and the ESD array's VBUS / GND vias), footprint / schematic parity 0, all 19 3D models
  found (the E73, the PMW3360 with its lens, the D2F switches, the PEC09, the JST SH header and the TS-1187A come from
  `models3d.py` as generic bodies).
- USB pair drawn: 9.6 mm on F.Cu plus 55.8 mm on B.Cu per line at 0.5 mm pitch, 2 vias per line; KiCad counts
  81.6 / 79.1 mm per net with the receptacle's A / B pad ties and the module end, where the D+ pad sits 1.27 mm below
  D− (2.5 mm, about 15 ps at 6 ps/mm, computed: nothing against full speed's 83 ns bit time).
- Autorouted in one pass (about 3 minutes): 0 unconnected, KiCad 10 DRC 0 errors (the same 5 silk warnings), 75 vias,
  about 2.0 m of track. The sensor window and the wheel slot go to Freerouting as keep-outs grown by the 0.3 mm
  copper-to-edge clearance. Freerouting counts 18 violations from its first pass on (in its own model of the
  footprints and the drawn copper); KiCad's DRC of the routed board finds none.
- Pull-up variant (`HW_BUTTON_PULLUPS=3k3`): 70 parts, KiCad netlist identical, ERC 0, no part nudged; routed in one
  pass: 0 unconnected, KiCad 10 DRC 0 errors (5 silk warnings), 81 vias, about 2.2 m; BOM 31 lines, 63 parts.
- BOM: 30 lines, 58 parts assembled by JLCPCB, every one with a checked LCSC number; the PMW3360, the three switches and
  the encoder are listed under "bought elsewhere, fitted by hand", the DW01A TD link (0 Ω) as not fitted.
- `preview_routed.png`: KiCad 10 render of the autorouted copy.

## Not verified

- Not built or tested on hardware.
- PMW3360 footprint and cutout: drawn from the v1.30 datasheet figures (holes, cutout and optical centre relative to
  pin 1); print it 1:1 and fit a sensor and lens before ordering. The datasheet copy read ends at the register table:
  the SROM download procedure and file come from PixArt.
- D2F switches: terminal order (COM, NO, NC) and hole pattern from Omron's drawing labels; the body outline is centred
  on the middle terminal because its offset could not be read. Lay a switch on a 1:1 print.
- PEC09 encoder: KiCad's library footprint; its height above the board, and so the wheel axle height, was not read
  from Bourns' drawing (the 3D model is a generic body).
- E73 module: whether the REG1 DC/DC inductor and the DEC capacitors are on the module (the manual has no reference
  schematic); the antenna performance near a hand.
- Stock: the PMW3360 (C20612443) was out of stock at LCSC when checked; the D2F switches and the PEC09 are not LCSC
  parts.

Copy the folder, rename it, edit the four project files, build with `<plugin>/skills/kicad-generator/generator/build.sh`
(2 layers by default). Blocks: `kicad-generator/references/circuit-blocks.md`.

## Rebuilt with 0.13.0 (11 November 2026)

- KiCad 10.0.6, one Freerouting thread, the 0.13.0 routing steps (net class widths restored, 45° finisher, ground stitching): ERC 0, DRC 0 errors (5 silk edge clearance warnings), 0 unconnected, schematic parity 0.
- 181 vias in total, 106 of them ground stitching vias (5 mm grid, pour islands, next to the vias of critical nets); about 2.02 m of track; 38 of 40 autorouted pieces that were narrower than their net class are back at the class width.
- USB_DP / USB_DN: 81.6 / 79.1 mm, vias 2 / 2 (the build prints a warning: an autorouter does not match pairs).
- Via counts and track lengths further up are from the October 2026 builds, before the stitching step existed.
