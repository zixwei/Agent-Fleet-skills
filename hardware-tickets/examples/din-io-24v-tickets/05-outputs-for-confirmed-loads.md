# 05: Four outputs sized for the confirmed valves

Kind: agent
Status: todo
Blocked by: 01, 02
Skill: engineering-calculators
Rev: A

## Outcome

Each output switches a 24 V, 0.21 A solenoid valve with margin, survives a short circuit and clamps the turn-off
spike.

## Check

- [ ] `mosfet_calc.py` and `thermal_calc.py`: junction below 100 °C at 0.5 A and 60 °C ambient
- [ ] turn-off clamp checked in `circuit-simulation` with the valve's inductance, peak below the switch rating
- [ ] build: ERC 0, DRC 0, parity 0

## Notes

Load data: result of ticket 02.

## Result
