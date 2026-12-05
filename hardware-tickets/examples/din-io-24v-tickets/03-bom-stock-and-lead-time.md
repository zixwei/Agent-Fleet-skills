# 03: Stock and lead time of every BOM line

Kind: agent
Status: done
Blocked by: 01
Skill: parts-sourcing
Rev: A
Done: 2026-11-04

## Outcome

Every part of the template BOM is in stock for ten boards or has a named alternate, and the lines with a long lead
time are known before the design continues.

## Check

- [x] `bom_check.py` on the generated BOM: no line without stock or an alternate
- [x] lines with more than 2 weeks lead time listed in the result

## Notes

Prices and stock are dated; recheck at order time (ticket 09).

## Result

- 2026-11-04 done: 41 lines, 39 in stock; 2 lines with 3 weeks lead time (see ticket 04); checked 4 Nov 2026
