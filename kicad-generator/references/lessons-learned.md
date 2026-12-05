# Lessons learned on real boards

Each line is a mistake found on real controller boards built with this generator (a through-hole board, its SMD version and a larger mixed-voltage board; KiCad 7/10, JLCPCB, ESP32-S3), how it was found, and the rule it produced. Apply the rules on every new board; most are already enforced by the generator.

## Autorouting

| What happened | Rule |
|---|---|
| KiCad exports a net with pours as a plane; Freerouting then treats every GND pin as connected. After the fill, traces cut the pour into islands: 18 GND connections missing, 17 starved thermals. | Route GND as a net on 1–2 layer boards: drop outer-layer pours from the DSN, fill after routing (`route.py` does this). Keep inner planes as planes. |
| +3V3 in a 1 mm class could not pass between dev-board socket pins with 0.84 mm gaps; VBUS at 0.8 mm could not enter 0.6 mm USB-C pads. | A class width never exceeds the narrowest pad or gap the net must pass. Use 0.5 mm for VBUS, 0.25–0.3 mm for 3.3 V branches, wide copper areas for the trunk. |
| Pour-only keep-outs (mains spacing) went into the DSN as wire keep-outs and shut the router out of every relay coil pin: 22 connections left. | Leave pour-only rule areas out of the DSN; keep them on the board for the fill. |
| STM32 (0.5 mm LQFP) and RP2040 (0.4 mm QFN) templates: Freerouting left power nets open because 0.4–0.5 mm classes could not enter the pins. | Half the class width plus the clearance must fit the gap between neighbouring pads: 0.3 mm into 0.5 mm-pitch pins, 0.25 mm with 0.15 mm clearance into 0.4 mm-pitch pins. |
| ESP32-S3 motion template (TMC2209 QFN28, October 2026): 29, then 11, then 4 connections left open. The driver's pin rows were walled in by the router's own tracks and vias (ENN, VREF, STEP, VCP), the PCA9685 VDD pin by its SDA / SCL tracks, the LM74700's +VIN_F / +VM pins by a Power class wider than its 0.65 mm-pitch pads. | Draw the escapes of crowded fine-pitch parts in `copper()` (block copper does this for its parts): every pin that has to leave the package gets a fixed track to its part or to a via, power pins of small ICs get thin sense tracks. An escape via the router did not need is removed after routing. |
| The placer could not fit a block's transceiver at its spot (output capacitors nudged into it), turned it 90° and moved it 2.6 mm: the block's decoupling and drawn copper no longer matched. | After `place()`, read the placer's nudge list (the `placement:` line `gen_pcb.py` prints); a nudged or turned block part means the placement above it needs room, not that the block is wrong. The placer centres parts on their courtyard (the whole module outline for a socket footprint). |
| With 0.15 mm clearance Freerouting put two 0.6 mm vias 0.46 mm hole-to-hole (fab minimum 0.5 mm): KiCad DRC `hole_near_hole`. | Freerouting knows copper clearance only; `route.py` enlarges the via shapes in the DSN so copper clearance implies the hole spacing. |
| Freerouting necked USB tracks down to 0.12 mm where they entered a USB-C pad, below the board's 0.15 mm minimum. | `route.py` widens necked pieces to the minimum where DRC stays clean; report `necked_down_widened`. |
| Autorouted USB on the STM32 template: D- 48 mm, D+ 19 mm. | Draw the USB path in `copper()`: `copperlib.usbc_esd` (receptacle, ESD flow-through) and `copperlib.pair_up` into the MCU pins or series resistors; line the parts up in one column in `fixed()`. |
| RP2040 template: Freerouting joined VREG_VOUT (pin 45) to DVDD (pins 50, 23) in one run and not in the next; the USB pair and the QSPI escape wall the pins in. | When a supply must reach pins on several sides of a QFN, draw it in `copper()`: a ring in the gap between the exposed pad and the pin ends (0.5 mm or more from both), and give the exposed pad vias, because the ring closes it in on the top layer (the first 4-layer run left the RP2040's ground pad unconnected). Re-run routing after placement changes; one clean run is not proof. |
| The router crossed non-GND copper areas as if they were planes; the fill then cut the areas apart. | Every generator-drawn copper area gets a track / via keep-out of the same outline (`copper_area(keep='same')`). |
| Freerouting reported a hand-drawn USB D− as unrouted: the track started in the middle of another segment. | Start and end locked tracks on pad centres or segment ends. |
| On 4 layers the finisher joined GND pieces with 10–27 mm tracks instead of a via to the plane. | Count inner planes as copper of their net; give each GND piece a fan-out via next to its pad. |
| Freerouting gives the same result for the same input; re-running it never fixed a failed net. | Change the input (placement, class widths, locked copper) or draw the net in `copper()`. |
| The ESP32-S3-Motion template routed clean in one build and ended with one open GND pin in the next, from the same DSN: Freerouting's result is not always the same on a large board (three different sessions in four runs, November 2026), and in one of them a PWM line's via and track took every way out of a GND pin that needed its plane via. | Do not rely on one lucky session. The finisher places every plane stub before any maze join, necks a stub or a join down to the minimum track width where the class width cannot leave a fine-pitch pin, and as a last resort takes up the other nets' copper at the pin, places the stub and routes those nets again (`finish_routes.py`, 0.13.0). Both sessions then finish with DRC 0 and 0 unconnected. |
| Gateway template: the same project routed clean in one build and left a crystal line open in the next. KiCad saves footprints in UUID order and the UUIDs were random, so every build gave Freerouting a differently ordered board. | `gen_pcb.py` and `route.py` seed KiCad's UUID generator from the project name: the same project files now give the same footprint order and the same routing on every run (Freerouting on one thread). |
| With the repeatable footprint order, the motion template's Freerouting run ended with "122 violations": a STEP line laid across a 5VOUT line came through to the board as a short. | `route.py` reads KiCad's DRC before finishing and rips up every autorouted (unlocked) track piece in a clearance violation; the maze router then rejoins those nets with clearance. |
| Seeded builds changed routes for the worse: a buck switch node taken round the chip (Nano drop-in, its inductor's SW pad on the far side once the part sat on the bottom), an LM74700 gate left open (motion), a USB pair joined by the maze router with a detour (nRF52840). | A route that works by luck is not a design: draw switch nodes, gate drives and any connection that must cross another in `copper()`, and check the inductor's pad order after mirroring a part to the bottom side. |
| Buck block (LMR51430, October 2026): the SW pin sits between GND and VIN, whose tracks go to the input capacitors on the same side, and the inductor was on the other side: the autorouter and the finisher joined SW with 24 mm detours on two templates. | Put the inductor and the bootstrap capacitor where the SW node can reach them on one layer and draw it in the block's `copper()`; here it runs under the package between the pin rows to the far side. |
| nRF52840 template: the USB pair came from a receptacle in the middle of the bottom edge to module pads on the right column, past the VBUS and IO header nets: crossings were unavoidable and the pair went through vias. | Lay the USB path out as one column on the side of the MCU's USB pads (receptacle, ESD flow-through, pair straight up, turn into the pads) and keep every net that crosses it on the other side of the board (here the IO header moved to the left edge); tie the receptacle's VBUS pad groups under its body (`copperlib.usbc_vbus_tie`). |
| The autorouted USB pair had 2–3 vias and uneven lengths. | Draw differential pairs in `copper()` (`copperlib.pair`) and list them in `ROUTE['critical']`. |
| NFC reader template (October 2026): Freerouting ran a track straight across the printed loop antenna. The coil turns are footprint copper, which the DSN does not carry, and the footprint's two pads numbered 2 (terminal and inner end, joined by footprint copper) went out as two pins of one net. | Footprint copper art is invisible to the autorouter: fence it with a track / via keep-out, and draw any connection that has to exist (the coil's B.Cu crossover) as a track in `copper()` so connectivity and the router both see it. |
| Mouse template (October 2026): tracks ran 0.17–0.29 mm from the sensor window and the wheel slot, under the 0.3 mm copper-to-edge rule. KiCad exports cutouts inside the outline as keep-outs with the cutout's exact shape, and Freerouting keeps only its track clearance from them. | `route.py` grows every cutout keep-out (layer "signal" in the DSN) by the board's copper-to-edge clearance before routing. |
| W5500 gateway template: three AGND pins between the Ethernet pins stayed unconnected run after run; the LQFP has no exposed pad, so a ground pin between signal pins has no room for a via. | Join the ground pins of a pad-less QFP under its body: a stub from each pad inwards to a GND track ring with vias to the planes (`EthernetW5500.copper()`). |
| NFC reader template: one SPI line from the ESP32-C3 module's top right pads failed in run after run: first a resistor and a capacitor sat right above the reader's SPI pins, then the module pins were in the opposite order to the reader's pins, then a pull-up resistor and its tracks sat in the bus's path next to the module. | Keep the escape side of a fine-pitch bus and the bus's path clear of parts; assign MCU pins in the order of the peripheral's pins so the bus needs no crossings; put pull-ups beside the bus, not in it. |
| RP2350 template (October 2026): the core regulator's pins sit next to the USB pins; the autorouter wandered VREG_LX 7 mm with two vias and left VREG_PGND, a 3.3 V island and a QSPI line open. | Draw a switching regulator's copper from the IC's pads (`copper()`) and place its parts from the same pads (`fixed()`, `exact=True`); arrange a fine-pitch bus so it needs no crossing (the flash turned 180° took the last QSPI line); move decoupling that blocks a bus's escape. |
| Li-ion and PD templates: Freerouting cannot leave pads that sit closer than its clearance (SOT-563 0.15 mm gaps allowed by a custom rule), nor reach the hidden row of a 24-pin USB-C receptacle. | Draw the escape from such pads (stubs ending on a pad, never dangling) and join a receptacle's hidden row through vias between its pad rows. |

## Placement

| What happened | Rule |
|---|---|
| A buck converter's input capacitor sat 33 mm from the regulator. | Place the hot loop first in the table (regulator, input capacitor, switch-node parts) with a 1 mm search radius; read the nudge list. |
| ESP32-C6 template: `put()` centred the module's courtyard, which includes the antenna band, so the pads landed 4 mm off. | `put()` centres the courtyard; place modules with a big antenna courtyard by pad 1 (`put_pad1`). |
| PD sink template: copper drawn from planned coordinates missed pads by up to 0.06 mm, because every placement (also `exact=True`) snaps to the 0.127 mm grid. | Derive drawn copper from the placed pads (`api.xy`, `api.pbox`), never from the numbers given to `put()`; allow the grid in alignment checks. |
| DIN-rail template: eight 3.81 mm pluggable headers at 9 mm pitch overlapped; KiCad's Phoenix MC 2-pin footprint has a 10.1 mm courtyard (the header body is narrower). | Take a connector's pitch from its footprint's courtyard (`rel_bbox`), not from the catalogue drawing. |
| The placer put a resistor on a track that `copper()` draws later (it does not see that copper). | Parts next to drawn copper go in `fixed()` with `exact=True`, positioned from the pads the copper runs between. |
| The switch node was long because the inductor faced the wrong way. | Rotate the inductor so its switch pad faces the switch pin; draw the switch node as a small copper area with a keep-out. |
| An ESP32 module's courtyard includes its antenna band (48 mm wide); bounding-box collisions blocked the board around the module. | Collide by courtyard polygon for non-rectangular courtyards (`COURTYARD_POLYGONS`, default on). |
| A coin-cell holder loaded from the side, and that side faced the relays. | Check insertion and access direction of holders, connectors, keys and SD slots against neighbours and the enclosure. |
| A footprint was drawn from the lead pitch; the real PTC body was 17.8 × 22.9 mm, not about 10 mm. | Take body size from the datasheet dimension table, draw the fab outline at that size, and print the footprint 1:1 against a real part. |
| The mains pour came 4.4 mm from relay contacts while the documentation promised 8 mm. | Enforce mains spacing three ways: pour keep-outs, a track / via fence, a custom DRC rule; measure after the fill and quote the measured value. |
| Mouse template: the USB pair was left to the autorouter (94 / 80 mm, 3 / 2 vias) because `copperlib.usbc_esd` only drew a receptacle with its mouth on the bottom edge. | Copper helpers work in the part's own frame (`copperlib.Frame`), so one helper serves every 90° rotation and the board's orientation never forces a USB pair back to the autorouter. |

## Production files

| What happened | Rule |
|---|---|
| JLCPCB put through-hole parts off their pads: Mid X/Y were KiCad anchors (pin 1). | CPL Mid X/Y = centre of the part body (fab outline). |
| JLCPCB reported designators missing from the CPL: the BOM held loose plugs, DNP parts and a heatsink. | The BOM is the upload file: exactly the CPL designators. Everything else goes to `Parts_not_assembled.csv`. |
| Terminal headers carried the LCSC numbers of their plugs. | Header (on the board) and plug (loose) are two parts with two LCSC numbers; check both pages. |
| A part's LCSC page disappeared (404) between design and order. | Re-check every LCSC page before ordering; name an alternate with the same footprint and pinout. |
| A relay chosen for 230 V was rated 10 A at 125 VAC only, with 2.65 mm from coil pads to contacts. | Read the rating at the real voltage and the coil-contact spacing; treat the low-voltage side as not isolated if the spacing is short; fuse each contact. |
| JLCPCB's assembly stock covered 50 boards, LCSC's 7,900. | Check stock in the JLCPCB parts library for the order quantity, not only LCSC's. |
| A module footprint used 0.2 mm thermal vias. | Patch footprints to the fab's standard drill (`FOOTPRINT_PATCHES`, 0.3 mm for JLCPCB). |

## KiCad versions, 3D, files

| What happened | Rule |
|---|---|
| KiCad 10 ships library 3D models as STEP only; `.wrl` references showed nothing. | Use KiCad 10's footprint library (its footprints point at the STEP files) and `.step` paths in `models3d.py` and `extra.py: ASSIGN`; check `models.missing` in `kicad_report.json`. |
| KiCad's library has no 3D model for some footprints (ESP32-C3-WROOM-02 in KiCad 7, Raytac MDBT50Q, some QFN variants): `models.missing` stopped the KiCad 10 check. | Generate a simple model (`models3d.py` registry) or point the footprint at the nearest library model in `extra.py: ASSIGN`. |
| Project VRML models rendered black in KiCad: faces wound inwards after a mirror. | Wind every generated face outward; check in KiCad's own renderer (the guide's renders come from it). |
| Parts looked missing in the 3D view. | KiCad hides DNP parts in 3D until "Models marked DNP" is on; solder jumpers have no model by design. |
| KiCad wrote old net classes back into the project. | Close the project in KiCad before files are replaced. |
| A symbol drawn without a footprint link made EasyEDA's "Convert to PCB" fail. | Generate KiCad projects with footprints assigned in the generator; do not round-trip through other tools. |
| Mouse template: the model check failed on the PEC09 encoder and the JST SH side-entry header, whose footprints point at models the 3D library did not ship. | Give such footprints a generated model in `models3d.py`: the build has to pass with the library it is checked against. |
| Port to KiCad 10: `pcbnew.WriteDRCReport` crashed a plain python script (it needs KiCad's GUI program object). | Run KiCad's DRC through `kicad-cli pcb drc --format json` (`drc.py`) and find the tracks and vias it names by UUID. |
| Port to KiCad 10: the drop-in Nano placement ran out of room. KiCad 10's `SHAPE_POLY_SET.BBox()` is 0.05 mm larger on every side, so every courtyard box grew. | Take courtyard boxes from the polygon vertices (`kicad10.poly_bbox`); compare a port's placement with the old one part by part. |
| Port to KiCad 10: the library changed footprints the templates use. The 208 mil SOIC-8 was renamed, the USB-C and microSD shield pads became `SH`, and TQFP-32 pads got shorter, which moved the drop-in Nano's hand-drawn vias 0.025 mm into a DRC error. | Run the generator tests against the library that builds (they compare symbol pins with pads); keep hand-drawn copper 0.02 mm or more inside the limits. |
| Port to KiCad 10: Ubuntu 26.10's KiCad 10 bindings (SWIG 4.5) broke every `GetTracks()` and `GraphicalItems()` loop (`'SwigPyIterator' object has no attribute 'next'`). | Import `pcbnew` through `kicad10.py`, which adds the missing method. |

## Firmware and hardware together

| What happened | Rule |
|---|---|
| An I2C expander pin that became an output on the new board kept the old board's direction value: the output never drove, and the host tests passed because the mock ignored the direction register. | Derive expander direction values from the pin map; make test models honour direction registers and power-up states. |
| Relay timing used `millis()` comparisons that failed after 24.9 days. | Wrap-safe timing only (`now - start >= duration` in `uint32_t`), tests at the wrap points. |
| A dev-board variant drove an RGB LED on a GPIO the board used; octal-PSRAM modules use GPIO35–37. | Check the exact module / dev-board variant's reserved pins before assigning GPIOs; print the detected flash / PSRAM size at boot. |
| GPIO numbers drifted between schematic and firmware. | One pin map: `netlist.py` docstring = firmware `config.h`; review them side by side before ordering. |

## Documentation and process

| What happened | Rule |
|---|---|
| A hold-up time on the reference page said 18 ms; the arithmetic gave 14 ms. | Compute numbers in documents from the same data the design uses; re-check every number after a change. |
| A cleanup command `pkill -f <pattern>` killed its own shell. | Stop processes by PID. |
| The user edits delivered KiCad files between deliveries. | Compare checksums with the last delivery and look for lock files before replacing anything; ask when a file changed. |
