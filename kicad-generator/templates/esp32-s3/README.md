# ESP32-S3 template

ESP32-S3-WROOM-1-N8 (PCB antenna at the top edge), USB-C (flashing, serial, 5 V) with USBLC6 ESD,
7-15 V input with SS34 reverse block, SMBJ16A TVS and an AP63205 5 V / 2 A buck, AP2112K 3.3 V LDO (600 mA),
RESET / BOOT keys, status LED, I2C port (Molex KK 4P), sensor port (JST XH 3P), low-side AO3400A output (JST XH 2P).
64 × 48 mm, 4 × M3, SMD on top for JLCPCB, 2 or 4 layers (`HW_LAYERS=4`).

Built and checked (October 2026, again after the switch to AP2112K and AO3400A): check_sch 0 errors, KiCad 10 ERC / DRC /
parity clean, autorouted 2-layer and 4-layer copies with KiCad 10 DRC 0 errors and 0 unconnected; the buck switch node and the USB pair (0.5 mm pitch, no vias, 15.4 / 15.8 mm)
are drawn in `placement.py: copper()`.

Copy this folder, rename it, then edit `config.py` (NAME, size, layers), `netlist.py`, `parts.json` (verify every
LCSC number on its page) and `placement.py`. Build with `<plugin>/skills/kicad-generator/generator/build.sh <folder> <out dir>`
(`${CLAUDE_PLUGIN_ROOT}` is the plugin folder).

Not fitted on purpose: series resistors on USB D+ / D- (`pcb-design/references/esp32-hardware.md` section 6 lists them for
Espressif's reference design; add 22-33 ohm parts near the module when you follow it exactly) and a UART header (USB
does flashing and logging).
The AP2112K (SOT-23-5) drops 1.7 V from the 5 V rail: about 0.2 W at the module's average Wi-Fi current; recompute the
dissipation (`electronics-fundamentals/references/power-and-batteries.md`) before hanging more load on 3.3 V.
Template pin map (keep identical in the firmware's config.h): IO2 LED, IO4 SENSOR, IO5 OUT, IO8 I2C_SDA, IO9 I2C_SCL,
IO19 / IO20 USB D- / D+, EN with 10k / 1 uF, IO0 BOOT key with 10k pull-up.

`preview_2layer_routed.png`: KiCad 10 render of the autorouted 2-layer build (October 2026).

## Rebuilt with 0.13.0 (11 November 2026)

- KiCad 10.0.6, one Freerouting thread, the 0.13.0 routing steps (net class widths restored, 45° finisher, ground stitching): ERC 0, DRC 0 errors (5 silk edge clearance warnings), 0 unconnected, schematic parity 0.
- 68 vias in total, 34 of them ground stitching vias (5 mm grid, pour islands, next to the vias of critical nets); about 0.91 m of track; 26 of 26 autorouted pieces that were narrower than their net class are back at the class width.
- USB_DP / USB_DN: 29.3 / 30.3 mm, vias 0 / 0.
- Via counts and track lengths further up are from the October 2026 builds, before the stitching step existed.
