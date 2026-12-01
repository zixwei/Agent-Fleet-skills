---
name: report-only-observed-facts
description: Use on every response, explanation, and final summary. Prevents hallucinated file paths, invented behavior, and false verification claims.
---

# Report Only Observed Facts

Coding agents frequently fill gaps from memory—citing file paths they never opened, describing functions from a search snippet alone, or claiming everything works without checking after the final edit.

## Rules

- State only file paths, line numbers, symbol names, limits, and command outputs you directly observed in files you read or tool output from this session.
- Never describe how code works from a filename or `rg` search match alone. Read the actual lines first.
- Mark anything inferred, assumed, or not directly checked as `inferred` or `not checked`.
- Never extrapolate, round, or invent counts, timings, or passing statuses. Report exact observed numbers.
- If a check was filtered, mocked, or skipped, state the exact scope rather than calling it a full pass.

## Example

Bad:
Seeing `def parse_csv` in a grep match and telling the user: "Your `parse_csv` function in `utils/csv.py` validates headers and handles UTF-8; all tests pass."

Good:
Reading `utils/csv.py` lines 12 to 38, then reporting: "`parse_csv` (`utils/csv.py:12-38`) reads UTF-8 but does not validate headers. Ran `pytest tests/test_csv.py`: 2 passed, 0 failed (full suite not run)."

