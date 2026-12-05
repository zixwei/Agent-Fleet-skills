# Routing and checks

The generator leaves the main KiCad project placed but unrouted (plus the copper drawn in `copper()`), and can make a separate autorouted copy. The user routes the main project by hand, or starts from the autorouted copy and fixes what matters. Never present an autorouted board as finished: review it.

## Autorouting: route.py

Runs when `FREEROUTING_JAR` is set to the jar, or to `auto` (`get_freerouting.py` downloads Freerouting 2.4.1 from its GitHub release on first use, checks size and SHA-256 and keeps it in `~/.cache/boulder-hardware/freerouting/`; Freerouting 2.x needs Java 25: `JAVA=/usr/lib/jvm/java-25-openjdk-amd64/bin/java`), or `FREEROUTING_CMD` when Freerouting runs somewhere else (`tooling-setup.md`). Every DRC pass in it is KiCad 10's own, run through `kicad-cli` on the saved board (`drc.py`); violating tracks and vias are found by their UUID.

1. Export the board to Specctra DSN with KiCad's exporter, with three corrections:
   - outer-layer pours (normally GND) are removed from the DSN, so GND is routed as an ordinary net. Otherwise Freerouting counts every GND pin as connected through the pour, and after the fill traces cut the pour into islands with GND pins connected to nothing;
   - cutouts inside the outline (a sensor window, a wheel slot) reach Freerouting as keep-outs of their exact shape, and Freerouting keeps only its track clearance from them: they are grown by the board's copper-to-edge clearance first, so KiCad's edge rule holds;
   - pour-only rule areas are left out (KiCad writes every rule area as a wire keep-out, which can shut the router out of pins).
   Inner planes (4+ layers) and the generator's copper areas stay planes in the DSN.
2. Freerouting routes (`FREEROUTING_PASSES`, default 40) with one router thread (`FREEROUTING_THREADS`, default 1): then its result is the same for the same input and changes only when the placement, rules or locked copper change. With more threads the result can differ from run to run (two runs of the RP2040 template routed differently), so a board can route clean once and fail the next time. It may print failed connections to `api.freerouting.app` (telemetry): harmless. On the largest template (ESP32-S3-Motion, about 12 minutes of routing) even one thread did not repeat: four runs of the same DSN gave three different sessions on 10–11 November 2026, while smaller boards (DIN-IO-24V, RP2040) gave the same session every time. The steps after Freerouting therefore have to cope with any of its results, and from 0.13.0 they do for the cases seen (step 4).
3. The session is loaded into a copy of the board (locked tracks already on the board are skipped). Freerouting sometimes necks a track down below the board's minimum width where it enters a pin (0.12 mm pieces at a USB-C pad); those pieces are widened to the minimum wherever KiCad's DRC finds no new clearance problem (`necked_down_widened` in the report). Zones filled.
4. `finish_routes.py` handles what Freerouting left open:
   - on 4+ layer boards, first of all and for every plane net, each piece of a plane net (GND) that does not reach its plane gets a via beside one of its pads with a straight stub (`finish: GND: via to the plane 0.7 mm from U2 pad 4`), on a 45° direction where one is free. Where the net class width cannot leave the pad at all (a 0.4 mm ground class at a 0.65 mm pitch pin), the stub is drawn at the board's minimum track width, as an autorouter necks down at such pins. Where other nets' autorouted tracks and vias box the pin in completely (Freerouting counts on the plane and uses the room right at the pin), that copper is taken up, the stub is placed and those nets are routed again around it; if one of them finds no way, everything is put back (`finish: GND: via to the plane 0.6 mm from U13 pad 14 after taking up 2 pieces of SV_PWM5, SV_SCL5 and routing them again`). The stubs come before any maze join, so a long join of another net cannot take the room at a pin;
   - every other split net is joined by a grid maze router (0.05 mm grid, both outer layers, vias), keeping class clearances, keep-outs and copper areas; if the path is a long detour it rips up what blocks it, routes, and re-routes the ripped nets. The grid path is pulled tight with every piece horizontal, vertical or at 45° (`Router.tighten`: one straight and one diagonal piece between corners, same length as the grid path); until 0.12.0 it was pulled tight at any angle, which left long shallow-angle tracks.
   - each path ends where KiCad counts it as connected (inside a pad or via, or on a track's centre line): KiCad joins tracks by their end points, not by overlapping copper. Each island of a filled copper area counts as its own piece. When the nearest pair of pieces cannot be joined, the next pairs are tried.
   - whatever the finisher drew that breaks a rule (clearance, hole clearance, edge) is ripped up and finished again, twice at most.
   - a connection with no path at the class width, even after rip-up, is joined at the board's minimum track width when that fits (`finish: GND joined at the minimum track width (0.15 mm: the class width does not fit), 6 mm`): look at those and widen them by hand where the current needs it. Before 0.13.0 such a pad stayed open and the routed copy failed (the ESP32-S3-Motion template, U13 pad 14).
5. Loose track pieces (autorouted ones at any length, pieces drawn in `copper()` up to 1 mm, in passes) and vias connected on one layer only are removed when that disconnects nothing; pours refilled.
   Then the widths: Freerouting draws many pieces at 75 % of the net class width, not only at pins (0.375 mm pieces of a 0.5 mm supply class). Every autorouted piece narrower than its class is put back to the class width, the pours are refilled, and a piece that KiCad's DRC then names in a clearance, short, hole or edge problem goes back to its old width (`class_width_restored`: kept, candidates; `config.ROUTE['widen'] = False` keeps Freerouting's widths). On the ATmega328P Nano template that took the track length below class width from 47 mm to 7 mm. This runs after the finisher on purpose: the finisher needs the room beside fine-pitch pins.
6. Stitching vias (`Router.stitch`, `config.ROUTE['stitch']`, on by default) for every outer-layer pour net (normally GND) whose filled copper lies on two or more layers:
   - a via of the pour net within 2.5 mm of every via of a `critical` net, and of a net that matches `config.ROUTE['return_via_nets']` (default `*SCK`, `*SCLK`, `*CLK`, `*_DP`, `*_DN`, `*_D+`, `*_D-`), that has none yet (the return current changes layers next to the signal; TI SPRAAR7 asks for a ground via within 5 mm of a signal via that changes reference layer);
   - vias on a 5 mm grid (`dict(pitch=...)`; `emc-design-and-precompliance.md` gives λ/20, about 7 mm for 1 GHz in FR-4) wherever the whole via land plus 0.1 mm lies inside the fill on two layers;
   - one via in every outer-layer pour island that has no via or plated hole of the net yet, where one fits (an island joined to the rest through one pad only is a stub, not a ground).
   A stitching via keeps the router's via rules (clearances, hole to hole, keep-outs including the antenna and mains keep-outs, board edge) and 0.25 mm from every SMD pad. The pours are refilled and KiCad's DRC runs; a via named in any violation is removed, and all of them if a new warning or open connection appears that names none. `stitching_vias` in the report; `stitch=False` turns it off, `dict(nets=[...])` names other pour nets. Then the final KiCad DRC.
7. `kicad_check.py --routed`: KiCad 10 refills the pours, runs ERC / DRC with the custom rules and schematic parity, and writes Gerbers + drill files in `<PREFIX>_autorouted_Gerbers.zip`.

`cd <generator dir>; HW_PROJECT=<project dir> ROUTE_REUSE_SES=1 FREEROUTING_JAR=<jar> python3 route.py <out>` re-runs steps 3–6 on the last session (fast iteration on the finisher).

### route_report.json

```json
{"freerouting_final": ["870.08", "9", "31"], "unrouted_by_freerouting": [["U2_SW", "2"], ["GND", "6"]], "necked_down_widened": [0, 0],
 "class_width_restored": [55, 62], "stitching_vias": 10,
 "pairs": [{"nets": ["USB_DP", "USB_DN"], "length_mm": [29.3, 30.3], "vias": [0, 0], "skew_mm": 1.0}], "pair_warnings": [],
 "finished_by_maze_router": ["finish: GND: via to the plane 0.9 mm from C1 pad 2", ...],
 "vias_total": 25, "track_length_mm": 738, "drc": {"silk_overlap": 2},
 "critical_nets": {"USB_DP": {"length_mm": 29.3, "vias": 0}, "USB_DN": {"length_mm": 30.3, "vias": 0}},
 "critical_joined_by_maze_router": []}
```

- `unrouted_by_freerouting` always lists nets that are completed by a copper area (`U2_SW` here): correct.
- A DRC kind other than silkscreen warnings fails the step.
- `config.ROUTE['critical']` nets are reported with length and vias; a warning is printed when the maze router had to join one. Draw critical nets in `copper()` instead (the template does this for USB).
- `pairs`: the DP / DN, _P / _N and + / − pairs among the critical nets (or `config.ROUTE['pairs']`), with both lengths, the difference and the via counts. A difference above `pair_skew_mm` (default 1.27 mm, TI SPRAAR7's USB 2.0 figure) or unequal via counts print a warning (`pair_warnings`): an autorouter routes the two lines as single nets, so draw a pair that needs matching in `copper()` (`copperlib.pair`, `usbc_esd`, `pair_up`). Full-speed USB (12 Mbit/s) tolerates far more than high-speed; decide per interface.

### When Freerouting leaves many connections

Fix the cause in the project, not in the output:

- A class track wider than the pad it must enter (VBUS 0.8 mm into 0.6 mm USB-C pads with 0.2 mm gaps): narrow the class.
- A pin boxed in by locked copper (an ESD array's VBUS pin between a hand-drawn pair): add a via for it in `copper()`.
- A T-junction in locked copper: start the track at a segment end.
- Channels too narrow under a module or between connector rows: move parts, rotate passives, widen the gap.
- GND on a 2-layer board routed as a net is normal; long GND detours mean the placement splits ground regions.
- The finisher (`finish_routes.py`) routes on both outer layers and on inner layers without a plane; it never moves a via
  on such boards (a via may carry an inner track) and counts inner tracks when it removes loose ends.
- Freerouting's result depends on placement in a chaotic way: one moved part can change which nets stay open. Fix the
  cause the report names (a boxed-in pin, a part across a channel) rather than nudging parts at random.

## Layer counts

| Layers | Generator | Routing |
|---|---|---|
| 1 | KiCad 2-layer board, rule area keeps all copper off F.Cu, Gerbers B.Cu only; `check_pcb` fails on SMD pads on the top side and on F.Cu tracks / vias | Plan jumpers (0 Ω or wire links, `mt: 'x'` for wire pads) where nets must cross; Freerouting has only one layer, so expect hand routing |
| 2 | GND pour on both layers (default) | GND routed as a net, pours fill around; `route.py` stitches the two pours with vias after routing (step 6). In a hand-routed board use KiCad's Add Via Stitching or a grid of GND vias in `copper()` |
| 4 | In1 / In2 planes from `POURS` (template: both GND) | Signals on the outer layers, GND pads get fan-out vias to the planes; power as tracks or outer-layer areas |
| 4, all signal | `POURS` only on F.Cu / B.Cu: In1 and In2 stay signal layers (the `atmega328p-nano-dropin` template: parts on both sides between rows 0.6 in apart) | Freerouting and the finisher route on all four layers; GND as a net plus the outer pours. Use it when two routing layers cannot finish a dense two-sided board |
| 6 | Planes from `POURS`, `SIGNAL_LAYERS` keeps an inner layer for routing | Freerouting can route inner signal layers; check DSN layer types if it does not |

Set the KiCad board stackup to match the fab's (JLC04161H-7628 for JLCPCB 4-layer) before routing impedance-controlled nets by hand; widths come from `pcb-design/references/stackups-and-routing.md`.

## Checks to read on every build

| Step | Pass condition |
|---|---|
| `check_sch.py` | `errors: 0` |
| `gen_pcb.py` | every part placed; nudges understood; silk labels not placed listed |
| `check_pcb.py` | 0 link / pad-net errors, outline closed, DRC only `unconnected_items`, `via_dangling`, silkscreen warnings; nothing outside the outline except `OVERHANG` |
| `make_cpl.py` / `make_bom.py` | BOM designators = CPL designators, every BOM line has an LCSC number |
| `kicad_check.py` (`kicad_report.json`) | ERC 0 / 0, netlist 0 differences, DRC 0 errors, parity 0, `models.missing` empty, three renders |
| `route.py` + `kicad_check.py --routed` | DRC 0 errors in `route_report.json` and `kicad_report_routed.json`, `drc_unconnected` 0 |

Then look at the board: render top and bottom (`render_*.png`, or `kicad-cli pcb export svg` + a browser screenshot) and check the switch node, decoupling, USB pair, antenna keep-out, mains gap, connector orientation and silkscreen by eye. Review with `pcb-design/references/design-review-checklist.md`.

## Hand routing in KiCad 10 (for the user)

- Open `<NAME>/<NAME>.kicad_pro` (the published KiCad 10 project). Net classes, custom rules (`.kicad_dru`) and keep-outs are in place, so the interactive router keeps the mains gap and class widths.
- Route critical nets first (power hot loops are already drawn), then USB / RF / crystals, then the rest; fill zones (B), run DRC.
- Running Freerouting from KiCad by hand: delete the GND pours (or export with them removed), export DSN, undo, route, import SES, refill, route the remainder.
- Close the project in KiCad before the generator publishes over it, or KiCad writes its old settings back.
