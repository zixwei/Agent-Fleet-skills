---
name: natural-writing-no-ai-slop
description: Use when drafting or editing documentation, comments, PR descriptions, or prose. Removes AI writing patterns, buzzwords, decorative dividers, and filler so text reads naturally.
---

# Natural Writing, No AI Slop

AI-generated docs and comments are easy to spot and hard to read when they inflate importance, repeat buzzwords, use decorative dividers, or pad simple facts with filler.

## Rules

- Cut AI buzzwords and inflation: avoid words like `delve`, `pivotal`, `testament`, `tapestry`, `seamless`, `robust`, `vibrant`, `groundbreaking`, `underscore`, and `evolving landscape`.
- Use direct verbs (`is`, `are`, `has`) instead of copula avoidance (`serves as`, `stands as`, `boasts`, `features`).
- Skip filler phrases ("In order to" -> "To", "Due to the fact that" -> "Because", "It is important to note that" -> delete) and generic positive endings ("The future looks bright").
- Avoid style tells: no excessive em dashes (`—`), no bolding every term, no forced rule-of-three lists, and never use emojis in docs, comments, or responses unless asked.
- Never use decorative comment dividers or ASCII boxes (`────`, `=====`, `*****`) in code comments or docs.
- Remove chatbot artifacts ("Great question!", "I hope this helps!", "Certainly!") and vary sentence length so writing sounds human and direct.

## Example

Bad:
"Great question! This module serves as a pivotal, seamless cornerstone of the evolving API landscape—ensuring robust performance. I hope this helps!"

Good:
"This module validates incoming API tokens and rejects expired requests before they reach the route handler."

