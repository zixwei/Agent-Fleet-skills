# Circuit blocks: mouse

The circuit blocks for the PixArt PMW3360 optical sensor and the mouse buttons and scroll wheel. How a project creates, wires and places a block, the quick rules and the index of all blocks: `kicad-generator/references/circuit-blocks.md`. Sections keep their numbers from that index. Code: `kicad-generator/generator/blocks/`; part numbers: `kicad-generator/generator/blocks/parts_catalog.json`.

## 23. MouseSensorPMW3360

PixArt PMW3360DM-T2QU optical mouse sensor (datasheet v1.30) on a 16-pin DIP footprint with the lens cutout. Worked example: `templates/nrf52840-mouse`.

| Role | Part | Notes |
|---|---|---|
| U | PMW3360DM-T2QU with the LM19-LSI lens, LCSC C20612443 (out of stock when checked) | in `HAND_FIT`: bought elsewhere with its lens and fitted by hand; footprint `PixArt_PMW3360DM-T2QU` (custom_fp.py) |
| CPX1, CPX2 | 4.7 µF 0805 + 100 nF at VDDPIX (pin 3) | internal LDO output: no load (PixArt wireless reference) |
| CVDD, CVIO | 100 nF at VDD (pin 4) and VDDIO (pin 5) | common practice |
| RMISO | 10 kΩ MISO to VDDIO | PixArt wireless reference |
| RLED | 39 Ω, LCSC C23154, VDD to LED_P (pin 15) | PixArt wireless reference |

- Pins: 1, 2, 6, 14, 16 NC; 3 VDDPIX; 4 VDD 1.8–2.1 V; 5 VDDIO 1.8–3.6 V, never below VDD; 7 NRESET; 8 GND; 9 MOTION (active low); 10 SCLK; 11 MOSI; 12 MISO; 13 NCS.
- VDD: give it its own LDO, the `Ldo` block with `part='TLV75519'` (1.9 V); PixArt allows 100 mVp-p of supply noise from 10 kHz to 75 MHz. VDDIO is the MCU rail.
- Footprint (datasheet Figures 3 and 4): origin at the optical centre; holes 0.70 mm at 1.78 mm pitch, rows 10.70 mm apart and staggered by 0.89 mm; the cutout (x −14.48 to +2.78, y 1.05 to 9.65 from pin 1) is drawn on Edge.Cuts inside the footprint; the lens outline (21.15 × 18.85 mm) is on B.Fab with a B.CrtYd around it, so nothing is placed under the lens. The front of the mouse is −x in the block frame: place it at rot 270 on a board whose front is the top edge.
- Board 1.60 mm: the stack is drawn for it (top of PCB 7.40 mm above the surface, lens reference plane 2.2–2.6 mm).
- Firmware: SPI up to 2 MHz (MOSI sampled on rising SCLK, MISO driven on falling: mode 3 in common drivers), NCS as a GPIO, the SROM file from PixArt downloaded at every power-up (`peripherals/references/mouse-and-hid-input.md` section 1).
- Not verified: the footprint against a real sensor (print it 1:1); the PMW3360 is the gaming part with 16–37 mA run current; office or low-power sensors need their own footprint and block.

## 24. MouseControls

Mouse buttons and scroll wheel: left, right and middle micro switches, a quadrature wheel encoder, an optional DPI key and an optional side-button connector. Worked example: `templates/nrf52840-mouse`.

| Role | Part | Notes |
|---|---|---|
| SWL, SWR, SWM | Omron D2F-01F (or any D2F-format switch), footprint `Omron_D2F_PCB_P5.08mm` | in `HAND_FIT`; terminals 1 COM, 2 NO, 3 NC at 5.08 mm, 1.2 mm holes (Omron D2F datasheet) |
| CL, CR, CM | 100 nF from each button line to GND | RC debounce with the MCU's internal pull-up |
| ENC | Bourns PEC09-2215F-N0012 side-shaft encoder, KiCad footprint `RotaryEncoder_Bourns_Horizontal_PEC09-2xxxF-Nxxxx` | in `HAND_FIT`; 24 detents / 12 pulses = 2 edges per detent; A, B to the MCU, C to GND |
| RA, RB | 1 MΩ pull-ups on A and B, LCSC C22935 | PixArt wireless reference: 3.3 µA per closed contact (computed) |
| SWD, CD | XKB TS-1187A-B-A-B (C318884) + 100 nF | DPI key; `dpi=None` leaves both out |
| JS | JST SM04B-SRSS-TB (C160404) | side board: 1 SIDE1, 2 SIDE2, 3 GND, 4 VIO, MP to GND; `side=None` leaves it out |
| RPL, RPR, RPM, RPS1, RPS2 | `pullups='3k3'`: 3.3 kΩ UNI-ROYAL 0603WAF3301T5E (C22978) from VIO to each switch line (left, right, middle, both side lines); `pullups='10k'`: 10 kΩ (C98220) | default `None`: no resistors, the MCU's internal pull-ups; created after every other part, so the other references do not move |

- Buttons as PixArt's corded reference: COM and NC on the button line, NO to GND, so the line reads low while pressed; enable the MCU pull-ups. For the SR-latch debounce, rewire NO and NC to two inputs with COM to GND in a project copy of the block.
- Minimum load: Omron gives D2F-01 1 mA at 5 V DC (table layout ambiguous); an internal pull-up passes about 0.25 mA at 3.3 V (computed). The 100 nF per line discharges through the contact on every press (common practice). `pullups='3k3'` meets the 1 mA on a corded mouse (3.3 V / 3.3 kΩ = 1 mA while pressed, computed); on a battery each pressed button then draws 1 mA, so keep the default there. `'10k'` matches PixArt's corded reference (0.33 mA).
- Wheel slot: the block has no cutout of its own. Add the board-only footprint `Mouse_WheelSlot_8x22mm` (custom_fp.wheel_slot) to `config.HOLES` at the block origin and the same rectangle plus 0.3 mm to `config.PLACE_KEEPOUTS`.
- Local frame (front of the mouse towards −y): origin at the wheel centre, axle along x; encoder left of the slot with its shaft through the wheel, middle switch right of the slot under the axle's far end, left and right switches ahead to the sides, DPI key behind the slot, side connector to the left. Move single parts with PLACE.
- Not verified: the D2F body offset along the terminal row (the footprint centres it on pin 2), and the PEC09 as a mouse wheel: real mouse encoders (Alps EC10E family, TTC, Kailh) are hollow-shaft parts whose drawings were not available; draw their footprint from the maker's drawing.

## Sources

- PixArt PMW3360DM-T2QU Product Datasheet v1.30 (copy saved by the user, read 2026-10-12: Table 1 pins, Figures 3, 4 and 6, reference schematics) and https://www.lcsc.com/product-detail/C20612443.html
- https://omronfs.omron.com/en_US/ecb/products/pdf/en-d2f.pdf (Omron D2F)
- https://www.bourns.com/docs/Product-Datasheets/PEC09.pdf (Bourns PEC09)
- https://www.ti.com/lit/ds/symlink/tlv755p.pdf (TI TLV755P)
- https://www.lcsc.com/product-detail/C2865381.html, C318884, C160404, C221841, C23154, C25803, C22978 (same URL pattern)
