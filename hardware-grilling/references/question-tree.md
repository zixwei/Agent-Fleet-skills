# Question tree for a hardware project

The branches an interview must visit, the questions that matter in each, and what every answer changes on the board. Ask only what is open; look up what a file or a datasheet answers. "Changes" names the design consequence, so a question can be dropped when its consequence cannot occur.

## Round one: deal breakers

Ask these first; any of them can end or reshape the project.

| Question | Why first |
|---|---|
| What must the device do, in one sentence, and for whom? | Everything else hangs off it. |
| What happens when it fails or loses power? Can someone be hurt, can a machine be damaged? | Decides fail-safe outputs, watchdog, and whether a safety function must stay outside the firmware. |
| Is mains or another hazardous voltage on the board or in the same enclosure? | Isolation distances, enclosure and test effort change the whole design (`pcb-design/references/protection-and-mains-safety.md`). |
| How many units now, and per year later? | Decides hand assembly or a fab, part choices, and whether a test jig pays off. |
| Budget per unit and for the one-off work? | Rules out options before they are designed. |
| When is it needed, and what fixes that date? | Lead times of boards and parts are calendar time nothing shortens. |
| In which countries will it be sold or installed? | Decides the marking route and whether a radio must be a certified module (`pcb-design/references/compliance-ce-fcc.md`). |

## 1. Purpose and users

- Who installs it, who operates it, who repairs it? Changes: connector types, labels, how it is configured.
- Does it replace an existing device? Ask for photos, the wiring diagram and nameplates: they answer a dozen questions at once.
- What is the one thing it must never do? Changes: interlocks and the state of every output at power-up and at fault.

## 2. Inputs and outputs

Build the I/O list as a table; it becomes the pin map and the connector list.

- Each input: signal type (dry contact, PNP or NPN sensor, 0–10 V, 4–20 mA, thermocouple, encoder, bus), voltage range, cable length, how fast it changes, isolation needed or not.
- Each output: load type (resistive, inductive, motor, lamp, LED), voltage, steady and inrush current, switching rate, state at power-up and at fault.
- Spare inputs and outputs wanted.
- Changes: protection parts per channel, isolation, relay or solid-state switch, connector count, board area.

## 3. Power

- Source and its real range, not its label: a vehicle rail sags when cranking and surges at load dump, a bench supply does neither.
- Peak and average current of everything the board feeds, external sensors and actuators included.
- Battery: target runtime, chemistry, how it is charged, whether the product is shipped by air.
- Power loss: what must be saved, how long it must keep running, how it must restart.
- Changes: regulator topology and heat, input protection, hold-up capacitor, charger.

## 4. Environment

- Temperature at the board, not in the room; humidity and condensation; dust, water (the IP rating wanted), vibration, chemicals, sunlight.
- Electrical neighbours: motors, frequency converters, contactors, welders, long cables, transmitters.
- Changes: part temperature grades, coating, connector sealing, filtering and protection at every cable, clearances.

## 5. Mechanics

- Enclosure: bought (which one) or custom; largest board and tallest part; mounting; DIN rail or panel cut-out.
- Which side every connector, cable, display, key and LED must face; antenna position; where the heat goes.
- Changes: outline, holes, placement of everything fixed, layer count when the area is tight.

## 6. Connectivity and data

- Wired: which bus, cable length, number of nodes, who defines the protocol and the addresses.
- Wireless: range and what stands in between, data volume, who pays for a SIM, how a unit is paired or provisioned.
- Backend: existing or new, who owns the data, what the device does while offline.
- Changes: transceivers and termination, antenna and keep-out, memory, power budget.

## 7. Firmware and behaviour

- States and timing: what must happen within how many milliseconds.
- Configuration: by whom and how (keys, app, web page, file, fixed at build).
- Updates in the field: over the air, by cable, or never; what happens when an update fails.
- Time and logs: real-time clock, what is logged, how long it is kept.
- Security: who may connect, and what is the damage when someone else does.
- Changes: MCU and memory size, storage part, debug and programming connector, secure boot.

## 8. Safety and compliance

- Emergency stop and other safety functions: wired so they work with the firmware stopped?
- Markets and their marks; radio as a certified module or a chip design.
- Sector rules (medical, automotive, food, explosive atmospheres): name them early; they need their own standards and a test house, which no design aid replaces.

## 9. Production and test

- Assembled by whom: a fab's assembly service, a local assembler, by hand.
- Parts policy: in-stock parts only, second sources, parts the client already holds.
- How each unit is programmed, tested and numbered; who does it; whether a jig is in the budget.
- Changes: package sizes, test points, panel, programming connector, the production test (`bringup-and-test`).

## 10. Service and life

- Expected life, spare units, repair or replace.
- Field diagnosis: LEDs, a log, a service port.
- Who supports it after delivery, and for how long.

## 11. Delivery

- Deliverables: KiCad project, production files, firmware source, documents, test procedure.
- Review points and who signs off.
- What is out of scope, said out loud.

## Contradictions worth a number

Run the calculator before asking which side gives way.

| Claimed together | Check with |
|---|---|
| Long battery life and a radio that is always on | `engineering-calculators/scripts/battery_life.py` |
| Small sealed enclosure and several watts of loss | `engineering-calculators/scripts/thermal_calc.py` |
| Wide input range and a linear regulator | `engineering-calculators/scripts/power_stage.py` |
| Two layers and a controlled-impedance pair | `engineering-calculators/scripts/impedance_calc.py` |
| High current and a narrow board | `engineering-calculators/scripts/trace_calc.py` |
| Long bus, many nodes and a high bit rate | `interfaces-and-protocols/scripts/rs485_bus.py`, `interfaces-and-protocols/scripts/can_bittiming.py` |
| A sealed enclosure and open connectors or a vent-free battery | the connector and cell datasheets |
| Lowest cost and isolated channels | a price check with `parts-sourcing` |
