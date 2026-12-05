# 02: Client confirms the input and output list

Kind: decision
Status: done
Blocked by: none
Wait: 5 days
Started: 2026-11-03
Done: 2026-11-07

## Outcome

Every input and output has a voltage, a current and a load type signed off by the client, so the outputs can be
sized once.

## Check

- [x] I/O table returned with every row filled in
- [x] inductive loads marked, with the valve part number or a photo of the nameplate

## Notes

Sent as a questionnaire (`hardware-grilling`). Options offered for the outputs: 0.5 A each (template) or
2 A each (larger switches, about 30 % more board area).

## Result

- 2026-11-07 done: 4 outputs, all 24 V solenoid valves, 0.21 A each (nameplate photos in docs/client/); 0.5 A kept
