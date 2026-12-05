# Spec template

Copy the headings; replace every line in angle brackets. The rows marked "example" show the level of detail and are deleted. One to three pages is the right size for one board; a section with nothing to say keeps its heading and the word "none" with the reason.

```markdown
# <Name>: requirements

Revision <0.1> · <date> · <author> · Status: draft | agreed <date> by <who>
Sources: <conversation of date, client e-mail of date, drawing number, existing project path>

## 1. Purpose

<What the device does, for whom, and what happens when it fails. Three lines.>

## 2. Scope

In: <what this project delivers: board, firmware, documents, test procedure, quantity>
Out: <what it does not deliver, said plainly>

## 3. Interfaces

| ID | Name | Direction | Signal and range | Current | Connector | Protection / isolation | State at power-up and at fault |
|---|---|---|---|---|---|---|---|
| IF1 | Valve 1 (example) | out | 24 V high side | 0.21 A steady, inductive | 2-pin terminal | clamp, short-circuit limit | off / off |
| IF2 | Start key (example) | in | dry contact, 24 V wetting | 5 mA | 2-pin terminal | opto-isolated | – |

## 4. Power

Source: <type, nominal, real range with the reason for each end>
Behaviour on power loss: <what is saved, how long it runs on, how it restarts>

| Consumer | Rail | Average | Peak | Source of the figure |
|---|---|---|---|---|
| MCU module (example) | 3.3 V | 80 mA | 350 mA | maker's datasheet, table "current consumption" |

## 5. Requirements

| ID | Requirement | Value and limit | Verify by | Origin |
|---|---|---|---|---|
| R1 | Supply range (example) | 18 to 32 V DC, no damage at −32 V | bench: supply swept, current recorded | client, 7 Nov 2026 |
| R2 | Output temperature rise (example) | junction below 100 °C at 0.5 A, 60 °C ambient | `mosfet_calc.py`, `thermal_calc.py` | assumed, to confirm |
| R3 | Bus (example) | Modbus RTU, 115200 baud, 32 nodes, 100 m | `rs485_bus.py`; host test of the parser | decided, 3 Nov 2026 |

## 6. Environment and mechanics

<Temperature at the board, humidity, ingress rating, vibration, electrical neighbours.>
<Enclosure, largest board and height, mounting, which side each connector faces, antenna position.>

## 7. Firmware behaviour

<States and timing limits; configuration (who, how); update path and what happens when an update fails;
logging and clock; who may connect and how that is enforced.>

## 8. Safety and compliance

<Hazardous voltages and how they are separated; safety functions that work with the firmware stopped;
markets and marks; standards named by the client. Say what needs a test house.>

## 9. Production and test

<Quantity now and later; who assembles; parts policy; how each unit is programmed, tested and numbered.>

## 10. Design decisions that bind the design

| Decision | Reason | Where recorded |
|---|---|---|
| Template `din-io-24v` as the start (example) | same MCU, supply and I/O type | decision log, 3 Nov 2026 |

## 11. Open points

| ID | Question | Who answers | Needed by | Blocks |
|---|---|---|---|---|
| O1 | Markets for the CE route (example) | client | before the review | section 8, the enclosure choice |

## 12. Acceptance

<The short list of checks that make the delivery accepted: which requirement IDs are measured on the bench,
on how many units, by whom.>

## Change history

| Revision | Date | Change | Agreed by |
|---|---|---|---|
```

## Notes on the tables

- **Interfaces** become the pin map, the connector list and the protection parts; an interface with an empty "state at fault" cell is an open point.
- **Verify by** names something that can be run or measured. "Review" alone is not enough: name the rule or the checklist line.
- **Origin** separates what the user decided from what was assumed. Assumptions are the first thing to reread when a requirement turns out wrong.
- Scripts named in a "verify" cell live in `engineering-calculators` and `interfaces-and-protocols`; a circuit behaviour that no formula covers goes to `circuit-simulation`.
