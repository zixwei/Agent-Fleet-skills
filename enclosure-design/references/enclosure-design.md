# Enclosure design notes

Starting values for `scripts/enclosure.py` and what to check before the final print or the drilling. Printers, filaments and boxes vary: print one test part and adjust.

## 1. Printing the case

| Material | Use | Note |
|---|---|---|
| PLA | indoor, room temperature | softens from about 55-60 °C: not in a car, a sunny window or next to a hot regulator |
| PETG | indoor and warm places, light outdoor use | tougher than PLA, softens around 75-80 °C; the usual default |
| ASA | outdoors (UV), warm places | needs an enclosed printer; ABS is similar without the UV resistance |
| PC, PC blends | hot places, impact | high print temperature, enclosed printer |
| TPU | gaskets, feet, bumpers | flexible; print a gasket for the lid groove you add by hand |

- Walls of 2 mm are 4-5 perimeters with a 0.4 mm nozzle: print walls and standoffs solid (more perimeters rather than infill).
- Print the tray standing on its floor and the lid upside down (as `case.scad` lays it out, posts up). No supports are needed except over wide cutouts high in a wall; a cutout bridge up to about 15 mm usually prints without them.
- Holes print 0.1-0.2 mm small on most printers: drill or ream screw holes, or raise the hole sizes in `SCREWS` at the top of `enclosure.py`.
- Lid fit: `--fit 0.25` gives 0.25 mm per side between the lip and the wall. Too loose: 0.15. Too tight: 0.35.
- Measure the printed tray against the board before printing the lid: print the tray at reduced height first if the connectors are tight.

## 2. Screws and inserts

- Self-tapping screws for plastics (thread-forming screws made for thermoplastics) go straight into the pilot holes of the standoffs or posts. The pilots in `enclosure.py` (M2 1.6, M2.5 2.0, M3 2.5, M4 3.3 mm) suit printed plastic; for a screw that is opened often, use heat-set inserts.
- Heat-set brass inserts: `--insert` makes the holes from a typical size (M2 3.2, M2.5 3.6, M3 4.2, M4 5.6 mm). Each insert maker gives its own recommended hole: use that value (edit `SCREWS`).
- `case.json` → `screws` gives the length: for `--lid-fix through` it is the floor (less the head's counterbore), the standoff, the board and at least 1.5 × the screw diameter into the lid post; for `corners` it is the lid plus 2 × the diameter into the post.
- With `through`, the pan heads sit in counterbores under the floor; when the floor is thinner than the head, the note in the output says by how much the heads stand out: add rubber feet at least that high, or raise `--floor`.
- Nylon screws and standoffs avoid shorts near copper; metal standoffs can tie the mounting holes to the case's earth when the design needs it.

## 3. Connector cutouts

- A connector gets a cutout when its courtyard reaches within `--edge-tol` (1.5 mm) of the board edge and its reference starts with J, P, CN, USB or X; add others with `--cutout REF` (an antenna socket, a display, a light pipe).
- The cutout is the courtyard plus `--cut-margin` (0.5 mm) on each side, from the board's top face to the part's height. A plug is usually bigger than its socket: the USB Type-C plug overmold is up to about 12.35 × 6.5 mm, so a receptacle set back from the outer face needs a cutout that size. Edit the cutout in `case.scad` or move the connector to the board edge.
- A connector more than `--recess` (2 mm) inside its wall raises a warning: the plug may not reach. Move the part to the edge in the layout (the best fix), or accept it for a cable that is soldered or plugged before the board goes in.
- Pin headers and terminal blocks on an edge get a cutout too; screw terminals need room above them for the screwdriver: add a lid hole or leave the lid off that side.
- LEDs and keys under the lid: `--lid-hole LED1` (3.2 mm) or `--lid-hole SW1:4` (a diameter). A key needs a cap or a printed plunger longer than the gap from the lid to the key top (`case.json`: lid height minus `pcb_z`, the board thickness and the key height).

## 4. Wet, outdoor and washing areas

A printed FDM case is not watertight: layer lines and the lid gap let water in. For a wet place, a car-wash bay above all (water jets, high-pressure lances, detergents, temperature swings):

- Use a bought box with a tested IP rating (IEC 60529): IP65 is protected against water jets, IP66 against powerful jets, IP67 against temporary immersion. High-pressure, high-temperature spray is tested as IPX9 (IEC 60529) or IPX9K (ISO 20653): choose that where a pressure lance can hit the box.
- Bring cables in through cable glands with the same rating, from below; no openings on the top face; leave a drip loop on each cable.
- A pressure-equalising membrane vent stops the box breathing in moist air as it warms and cools (condensation inside a sealed box is the usual failure).
- Coat the board (conformal coating) and keep connectors that are not sealed inside the box.
- Check the box and gasket material against the chemicals used (alkaline and acidic detergents, waxes) in the maker's chemical-resistance table.
- Use `enclosure.py box` for the drilling drawing of such a box. A printed case in a wet place is a dry-side cover only (inside a cabinet), and the user should be told it has no IP rating.

## 5. Bought boxes and DIN-rail cases

- Take the inside size from the maker's own drawing. Most moulded boxes have draft (walls lean in toward the bottom) and internal bosses or ribs: give `--box-inner` the smallest inside size where the board sits, and check that the board's outline misses the bosses (or use the box's own bosses as standoffs: then mount holes must match the drawing).
- `--box-floor` and `--box-wall` set where the cutouts are measured from (the outside bottom corner of each face). Mark the face from the drawing, drill a pilot, then file or nibble to the line; a step drill makes clean round holes in plastic.
- DIN-rail cases mount on the 35 mm top-hat rail (EN 60715) and come in module widths (one module is 17.5 mm, often 18 mm with the gap). The board size and the position of its guide slots or bosses are in the case maker's drawing: shape the board outline and connector positions to it before the layout, not after.
- Terminal blocks of a DIN-rail product usually sit at fixed heights to line up with the case's openings: put their positions from the drawing into the board layout (kicad-generator placement) and check with `enclosure.py box`.
