# placement.py: floor plan, placement table, generator-drawn copper

`placement.py` holds four optional pieces, run in this order by `gen_pcb.py`:

1. `outline(api)`: a board outline other than the rounded rectangle of `config.BOARD` (L-shapes, notches, slots in the contour).
2. `fixed(api)`: parts whose position is given by the product (connectors at edges, modules, keys, LEDs behind light pipes, holes for mounting a display).
3. `PLACE`: the placement table for everything else.
4. `copper(api)`: copper an autorouter must not decide.

Then the generator copies footprint keep-outs (antenna zones) to every copper layer, adds the mains fence (`config.HV`), places silkscreen labels and saves the board. Every part must end up placed: the build stops and writes `placed_debug.json` (every courtyard box and the part that failed) when one has no room.

Design the floor plan with `pcb-design/references/stackups-and-routing.md` (placement order, zones, return paths) before writing coordinates.

## The api

| Call | Does |
|---|---|
| `api.put(ref, x, y, rots=(0, 90), bottom=False, exact=False, radius=45, allow_hv=False, ignore=())` | Puts the courtyard centre on (x, y) or the nearest free spot (rings of 0.635 mm up to `radius`), trying the rotations in order; snaps to 0.127 mm. `exact=True` places without the collision check (edge connectors placed by their mouth). Returns `(x, y, rot)` or `None`. |
| `api.put_pad1(ref, x, y, rot=0, bottom=False)` | Puts pad 1 exactly on (x, y): modules and connectors whose pin 1 position is the specification. |
| `api.rel_bbox(ref, rot, bottom=False)` | Courtyard box `(l, t, r, b)` of the part at the origin, to compute edge-flush positions. |
| `api.box(x, y, w, h)` | Centre of a box: `api.put('J1', *api.box(0.6, 15.5, 11, 9))`. |
| `api.place_table(entries)` | Runs a table like `PLACE`. |
| `api.pads(ref)` → `{number: pad}`; `api.xy(pad)` → `(x, y)`; `api.pbox(pad)` → `(l, t, r, b)` | Pad geometry for `copper()`. |
| `api.copper_area(net, pts, name, keep='same', layer='F.Cu', priority=1, clearance=0.3, min_width=0.25, solid=True)` | Filled copper area of one net (priority over pours, pads joined solid) plus a track / via keep-out of the same outline (`keep=None`: no keep-out; `keep=[pts]`: another outline). |
| `api.keepout(pts, name, layers=('F.Cu', 'B.Cu'), tracks=True, vias=True, pour=True)` | Rule area. |
| `api.track(net, pts, w=0.2, layer='F.Cu', locked=True)` | Locked track along the points; the router keeps it. |
| `api.via(net, x, y, d=None, drill=None)` | Locked through via, net class size by default. |
| `api.FP`, `api.board`, `api.W`, `api.H`, `api.pcbnew`, `api.net(name)`, `api.layer(name)`, `api.mm(v)` | Raw access. |

Collisions use courtyards with a 0.3 mm gap, the board edge (`EDGE_MARGIN`), slots, holes (`HOLE_KEEPOUT`), `PLACE_KEEPOUTS`, the mains area (unless `allow_hv=True`) and footprint keep-out zones that forbid footprints. With `COURTYARD_POLYGONS` (default) a part with a non-rectangular courtyard (ESP32 module plus antenna band) collides by its real outline.

## fixed(api)

Place what the product fixes, edge by edge:

```python
def fixed(api):
    W, H = api.W, api.H
    # module: pad 1 at its datasheet position so the antenna end is flush with the top edge
    api.put_pad1('U1', W / 2 - 8.75, 12.9 - 5.26, rot=0)
    # USB-C mouth flush with the bottom edge (0.9 mm of the shell past the edge)
    rb = api.rel_bbox('J2', 0)
    api.put('J2', W / 2, H - ((rb[3] - rb[1]) / 2 - 0.9), rots=(0,), exact=True)
    # screw terminal, wire entry to the left edge
    api.put('J1', *api.box(0.6, 15.5, 11, 9), rots=(90,), radius=3)
```

- Put every connector at an edge, its mating direction facing out, and list it in `OVERHANG` if its face crosses the outline.
- Put antennas at an edge with the keep-out outside or over a cutout; never surround a PCB antenna with copper.
- Fix keys, LEDs and displays where the enclosure needs them; ask the user for enclosure drawings.
- Small search radius (2–3 mm) for fixed parts: if a fixed part moves far, the floor plan is wrong.

## PLACE: the placement table

```python
PLACE = [
    # (ref, x, y, rotation, search radius[, 'B'])   x, y = courtyard centre; 'B' = bottom side
    ('U2', 10.0, 30.86, 0, 1), ('C4', 10.0, 34.1, 0, 1), ('C6', 14.1, 30.86, 270, 1), ('L1', 15.9, 36.0, 0, 2),
    ('R1', 18.0, 9.0, 90, 3), ('C1', 15.5, 9.0, 90, 3), ('C2', 20.7, 9.4, 90, 2), ('C3', 20.7, 14.0, 90, 2),
]
```

- Write it block by block in signal-flow order, a comment line per block, from the most constrained part outwards: regulator, then its input capacitor, switch-node parts, output capacitors; module, then its decoupling and EN / BOOT parts; connector, then its ESD and series parts.
- Place each part near the pin it serves, rotated so its pad faces that pin (a decoupling capacitor's pads in line with the supply and ground pins, an inductor's switch pad towards the switch pin).
- Use a small radius (1–2 mm) where position matters electrically (hot loop, decoupling, crystal, ESD at the connector) and 3–4 mm elsewhere.
- Read `placement: ... nudged: C2 5.2 mm, ...` after every build. A nudge above about 1 mm means the target is occupied; move the target, not the radius.
- "no room for X near (x, y), trying both rotations wider" is a warning; the build stops only if the wider try fails too.
- Bottom-side parts: a sixth field `'B'` in `PLACE` (or `api.put(..., bottom=True)` in `fixed()`). Coordinates and rotation are given as seen from the top; the part is mirrored. Collisions are checked per side: SMD parts on opposite sides may overlap, through-hole parts and mounting holes block both sides (a USB-C receptacle with plated shell legs counts as through-hole). JLCPCB assembles two-sided boards only as Standard PCBA, so keep SMD on one side when cost matters. The `atmega328p-nano-dropin` template places 19 parts on the bottom.
- The placer snaps to a 0.127 mm grid and keeps courtyards 0.3 mm apart: when a target lands exactly 0.3 mm from a neighbour, rounding can push it one ring (0.635 mm) away. Aim a few hundredths further out.

Look at the result after every change: export an SVG of F.Cu, F.Fab, F.CrtYd, Edge.Cuts with `kicad-cli pcb export svg` and render it, or open the KiCad project.

## copper(api): what the generator draws

Draw copper here when the routing decides whether the circuit works:

- Switching regulator hot loops and switch nodes (short, wide, no other net crossing).
- High-current paths (copper areas sized from `pcb-design/references/power-and-thermal.md`).
- Differential pairs (USB D+/D−) with matched length and no vias.
- Ties between adjacent pins of the same net (an address pin to VCC past SDA / SCL).
- Mains contact tracks and fences (or let `config.HV` do the fence).

Every block asserts the pad geometry it relies on, so a placement change fails the build:

```python
def copper(api):
    import copperlib
    PADS, pbox, xy = api.pads, api.pbox, api.xy
    u2, c6, l1 = PADS('U2'), PADS('C6'), PADS('L1')
    assert u2['5'].GetNetname() == 'U2_SW' and c6['2'].GetNetname() == 'U2_SW' and l1['1'].GetNetname() == 'U2_SW'
    p5, s2, la = pbox(u2['5']), pbox(c6['2']), pbox(l1['1'])
    assert p5[2] < la[0] - 0.8 and la[1] > s2[3], 'C6 / L1 are expected right of U2, L1 below C6'
    xl, xr = la[0] - 0.2, max(s2[2], la[2]) + 0.2
    api.copper_area('U2_SW', [(p5[2] - 0.4, p5[1]), (xr, p5[1]), (xr, la[1] + 1.0), (xl, la[1] + 1.0),
                              (xl, p5[3]), (p5[2] - 0.4, p5[3])], 'U2_SW')   # + same-shape keep-out
    api.track('U2_BST', [xy(u2['6']), xy(c6['1'])], w=0.3)
```

Why the keep-out: an autorouter treats a copper area as a plane it may cross, and the zone fill then cuts the area around the crossing track. The keep-out keeps every other net out. Use `keep=None` for an island a supply track should end on.

### Pin order of a pair, decided before placement

Seen from outside a part mounted on the top side, pin numbers increase to your right on every side of the package
(counter-clockwise numbering seen from above). A USB-C receptacle (16-pin, mouth at the board edge) presents D- on your
left and D+ on your right when you look from the receptacle into the board. So a pair runs into a chip without crossing
only when the chip's D+ has the higher pin number of the two: STM32 PA12 (33) / PA11 (32), RP2040 47 / 46, ESP32-S3 and
ESP32-C3 module pads 14 / 13, nRF52840 module pads 35 / 34. The CH340C has UD+ on pin 5 and UD- on pin 6: one line needs
a via when it sits on the same side as the receptacle (the `atmega328p-nano` template); on the bottom side, turned
180°, its D- / D+ order matches the receptacle (the `atmega328p-nano-dropin` template). Check this for every pair (USB,
CAN, RS-485, LVDS) before fixing the placement; with a bottom-side part the order reverses.

### copperlib.py helpers

| Helper | Draws |
|---|---|
| `copperlib.usbc_fanout(api, 'J2', w=0.2)` | USB-C receptacle (16-pin, A6/B6 and A7/B7 interleaved): D+ pads joined behind the pad row (receptacle side), D− in front (board side), no via. Asserts the pad order. |
| `copperlib.pad_tie(api, ref, a, b, w=0.3, gap=0.65)` | Joins two pads of one net round the outer side of the pin row. |
| `copperlib.pair(api, right_net, left_net, centre, pitch=0.5, w=0.2, layer='F.Cu')` | A pair along a centre line with mitred corners: `right_net` on the right of the travel direction. Prints both lengths and the gap. Returns both point lists for the end stubs. |
| `copperlib.offset_line(pts, d)` | A polyline moved `d` mm to the right of its travel direction. |
| `copperlib.usbc_esd(api, 'J1', 'U3', w=0.2)` | USB-C receptacle with a USBLC6-2SC6-type ESD array centred just inside it (receptacle at 0°, mouth on the bottom edge: array above it at 270°, pins 1-3 on top): fan-out, both lines straight through the array (flow-through), a via each for its VBUS and GND pins. Works for any 90° receptacle rotation in the receptacle's own frame (`copperlib.Frame`): turn the array with it (mouth on the top edge: receptacle 180°, array 90°). Asserts orientation, centring and a 2 mm gap. Returns a dict for `pair_up` (coordinates in that frame, `frame` included). Used by the `stm32f072`, `rp2040` and `nrf52840-mouse` templates. |
| `copperlib.Frame(api, ref)` | The api seen in a part's own frame turned back to 0°: `xy`, `pbox`, `track`, `via` take and give coordinates in that frame, `local(p)` / `board(p)` convert. Lets a helper drawn for one orientation draw any 90° rotation. |
| `copperlib.pair_up(api, start, dp_pad, dn_pad, pitch=0.5, w=None, ye=None)` | Continues a pair from `usbc_esd`'s result (or any dict with `dp`, `dn`, `dp_xy`, `dn_xy`, `top`, `w`) upwards into two pads: 45° stubs into the pair, one 45° jog, a straight run, stubs into the pad centres. Asserts there is room. `pitch=0.4` lands straight on 0.4 mm-pitch QFN pins (`rp2040` template, through its 27 Ω resistors). |

The template's `copper()` routes USB from the receptacle straight through the ESD array (turned so D+ and D− pass under it, flow-through), then as one 0.5 mm-pitch pair with 45° corners round the module's corner into IO20 / IO19, with a via for the ESD array's VBUS and GND pins that the pair boxes in. Use it as the pattern for any pair: compute stubs from pad centres, start and end every track on a pad centre or another track's end (Freerouting ignores T-junctions mid-segment), check clearances by hand once (distance from a via centre to a segment minus via radius minus half the track width ≥ the class clearance).

## Footprint keep-outs and the antenna

KiCad's RF module footprints carry a rule area for the antenna. The generator copies such zones to every copper layer and, if they forbid footprints, adds them to the placement keep-outs. Put the module so that band lies over the board edge or a cutout; on the template the band covers the top 6 mm across 48 mm, which stays free of copper on all layers.

## Mains fence

With `config.HV` set, parts outside the mains area stay out of it, a track / via / pour keep-out surrounds the HV pads at `gap`, and a custom DRC rule enforces the same gap for later hand routing. Place relays so their contacts sit straight above their terminals and the coil pins face away from the mains side; let the generator or router run the contact tracks inside the fence. Use a slot (`BOARD['slots']`) under the gap between mains and low-voltage copper when creepage needs it.

## Silkscreen labels

`silk.py` places reference and value of every part next to its own part without overlaps, connector function titles and pin names from `config.SILK['conn']` (outside the body for `visible` connectors, readable with plugs in) and free texts. It reports what it could not place: give those parts room or accept a hidden reference on dense boards (the assembly guide still shows every reference).
