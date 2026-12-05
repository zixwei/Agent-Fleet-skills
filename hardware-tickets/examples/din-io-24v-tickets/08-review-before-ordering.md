# 08: Review before ordering

Kind: agent
Status: todo
Blocked by: 05, 06, 07
Skill: board-review
Rev: A

## Outcome

Nothing that needs copper to change is left open: after this ticket the board files are frozen as revision A.

## Check

- [ ] `kicad_review.py`: 0 blockers, 0 majors, every other finding answered
- [ ] firmware pin map equal to the netlist
- [ ] production files rebuilt from the frozen board

## Notes

A finding that changes copper goes back into the ticket that owns the circuit, not into this one.

## Result
