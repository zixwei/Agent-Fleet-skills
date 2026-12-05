# Question bank by recipient

Questions to choose from, already in the words to use with that reader, each with what the answer decides. Take the ones whose decision is still open, put the most important first, and translate into the recipient's language. Never send a whole set.

## A. The owner of the machine or product (not technical)

| Ask | Decides |
|---|---|
| What should the device do? Please describe one normal working cycle from start to end. | the functions and the states of the firmware |
| What does it replace or connect to? Please send photos of the existing controller, its wiring and every label. | the I/O list, the supply, the connectors |
| What must it switch on and off? For each item: what it is (valve, motor, lamp, heater) and a photo of its nameplate. | output type, current, protection |
| What must it watch? For each button or sensor: what it is and a photo of its label. | input type, isolation |
| What power is available where it will be installed: a wall socket, a 12 or 24 volt supply, a battery, a vehicle? | the power input and its protection |
| Where will it live: indoors or outdoors, dry or wet, clean or dusty, hot or cold, on something that shakes? | part grades, sealing, coating |
| Where is it mounted, and how much room is there (width, height, depth)? Is there a box already? | board outline, enclosure |
| How do people operate it: keys, a display, a phone, from a distance? | user interface, radio |
| Does it need the internet or a phone connection? Is there Wi-Fi at the place? | connectivity, running costs |
| What must never happen? Who signs off the safety of the machine? | fail-safe states, what stays outside the firmware |
| How many do you need now, and how many per year later? | assembly route, part choices, test jig |
| What may one unit cost, and when do you need the first ones? What fixes that date? | options that are ruled out, the plan |
| In which countries will it be sold or installed? | the marking route, certified radio module |
| Who installs it, who repairs it, and how will you hear about a fault? | service port, diagnostics, documents |
| What do you expect to receive: boards, software, drawings, a manual, training? | the scope |

## B. The installer or electrician

| Ask | Decides |
|---|---|
| Supply at the installation point: voltage, breaker rating, earthing arrangement, residual-current device or not? | input protection, earthing concept |
| Cable type and length to each sensor and each load. Do any run beside motor or inverter cables? | filtering and protection at each port, shielding |
| Terminals preferred (screw or spring), wire sizes, ferrules or bare wire? | connector choice and pitch |
| Mounting: 35 mm DIN rail, panel or wall? Free width in the cabinet? | enclosure and outline |
| Cabinet temperature in summer, ventilation? | derating, heat path |
| Existing bus: type, speed, addresses in use, where the termination sits? | bus settings, switchable termination |
| Labelling and wire colours used on site? | silkscreen and documentation |
| Tools at commissioning: laptop, phone, multimeter only? | how the device is configured and diagnosed |

## C. The mechanical designer

| Ask | Decides |
|---|---|
| The enclosure as a STEP file or drawing, with the mounting points for the board. | outline, holes |
| Largest board outline, keep-out areas, tallest part allowed on each side. | placement, part choice |
| Position and tolerance of every opening: connectors, display, keys, light pipes. | fixed parts |
| Wall material and thickness; metal or plastic near the antenna. | antenna position, earthing |
| Sealing concept: gasket, cable glands, vent. | connector types, battery choice |
| Where the heat can go: metal contact, airflow, none. | regulator topology, copper area |
| How the board goes in (slides, drops in), screw size. | edge clearances, hole size |
| File format wanted back for the board model. | the export (`kicad-projects`) |

## D. The assembler or fab

| Ask | Decides |
|---|---|
| Smallest pitch and smallest passive placed; parts on both sides; through-hole by wave, selective or hand? | packages, side of each part |
| Panel rules: rails, fiducials, tooling holes, largest and smallest board. | the panel (`kicad-projects`) |
| File formats: Gerber or ODB++, BOM columns, placement file format and the rotation convention. | the production export |
| Parts: supplied by you or by us? Extra parts per line, minimum quantities? | BOM quantities, cost |
| Surface finishes and solder offered; stencil included? | the order options |
| Inspection and test included: optical, X-ray, flying probe, functional test with our fixture? | test points, the production test |
| Lead time and price at our quantities; one-off charges. | the plan and the quote |
| Extra services: programming, coating, press-fit, labelling. | what stays in-house |

## E. A supplier or the maker's application engineer

| Ask | Decides |
|---|---|
| Lifecycle status and how long the part is planned to stay in production. | keep or replace the part |
| Lead time, minimum order quantity, packaging. | the order, the alternates |
| Pin-compatible or recommended replacement parts. | the second source |
| Reference design, layout guide and application notes for our use. | the circuit and layout |
| Known errata, and behaviour at the edge of our conditions (state them). | margins, workarounds |
| Compliance documents; for a radio module, the conditions for reusing its certificates (antenna, label). | the compliance file |
| Samples: available, how many, when? | the prototype plan |

## F. The test lab

| Ask | Decides |
|---|---|
| Which standards apply to this product in these markets, in your view? | the test plan |
| Samples needed, operating modes during the test, support equipment and cable lengths. | test firmware modes, sample count |
| Is a special software mode needed (for example continuous transmit)? | a firmware ticket |
| Pre-compliance session: possible, price, next free slot? | the plan (`Wait:` on that ticket) |
| Documents you need: schematics, BOM, manual, label drawings. | the documentation tickets |
| On a failure: retest price, may our engineer attend and rework on site? | budget, who travels |
| For a certified radio module: what must be shown to reuse its certificate? | antenna and layout constraints |

## After the answers

Each answer goes into the decision log with the date and the person. A reply that contradicts an earlier one, or the physics, goes back as one follow-up question with the number that shows the conflict.
