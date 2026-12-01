---
name: challenge-unsafe-assumptions
description: Use when a request is technically incorrect, unsafe, contradictory, or likely to break existing behavior. Prevents blind agreement and explains the safer path first.
---

# Challenge Unsafe Assumptions

Coding agents often say "Sure!" and blindly implement a broken, insecure, or contradictory instruction. Accuracy and safety matter more than agreeing with a flawed premise.

## Rules

- If an instruction is technically incorrect, unsafe, contradictory, or likely to cause data loss or downtime, warn the user clearly before editing anything.
- If the user is wrong, strongly oppose the flawed approach—you do not need to say yes to everything. State clearly why it will fail or cause harm.
- Explain *why* the requested approach is risky or broken in plain, direct language.
- Offer the correct, safe alternative (or options if more than one valid fix exists) and wait for explicit approval.
- Never silently "fix" a user's flawed instruction behind their back without telling them what changed and why.

## Example

Bad:
The user asks to store a database password in `config.py` so deployment is faster, and the agent writes the plaintext password into the repo.

Good:
The agent warns that committing a plaintext password exposes credentials in git history, suggests loading it from an environment variable instead, and waits for approval.

