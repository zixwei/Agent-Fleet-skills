# Changelog

All notable changes to `paper-seminar-deck` will be documented in this file.

## [v0.1.0] - 2026-11-30

Initial public release of `paper-seminar-deck`.

### Added
- **Agent Skill Workflow (`SKILL.md`)**: 4-step end-to-end academic paper deep-dive slide workflow covering fact-auditing, zero-forward-reference slide specification, deterministic PPTX generation + automated linting, and subagent visual QA.
- **Narrative & Academic Writing Guide (`references/narrative-and-writing.md`)**:
  - Four-part 24–34 slide blueprint (background & motivation, framework derivation bridge, progressive architecture callouts, top-down formula breakdown, mechanism disambiguation with 1-line algebraic counterfactuals, concrete toy-number examples, zoomed training walkthrough, hypothesis-driven experiment verification, practical boundaries, predecessor lineage, experiment-to-story analysis, top-venue retrospective, critical reflection, and lab takeaways).
  - Spoken-ready natural Chinese guidelines and main-text vs. appendix fact-audit standards.
- **Standalone Cross-Platform PPTX Engine (`scripts/deck_engine.py`)**:
  - Dual template modes configured via `config/deck_config.example.yaml`: `builtin` (5 academic theme presets + custom hex overrides + optional university/lab logo placement) and `custom_pptx` (bring-your-own institutional `.pptx` template + `--inspect-template` slot discovery CLI).
  - Cross-platform CJK/math width measurement, orphan-character (`[孤字]`) detection, label collision checks, academic three-line tables, horizontal bar charts, 100% stacked ratio bars, and automatic removal of PowerPoint/LibreOffice default theme `effectRef` drop shadows.
- **Cross-Viewer Equation & Figure Toolkit (`scripts/eq_assets.py`)**: 300 DPI figure/table cropping, 450 DPI word-bounded transparent theme-tinted original equation cropping, 400 DPI `matplotlib` Computer Modern derived formula rendering, and stitched preview sheets.
- **Automated Quality & Render Gates (`scripts/lint_deck.py`, `scripts/render.sh`, `resources/ai_flavor_patterns.txt`, `resources/fonts.conf`)**:
  - Declarative title checks, layout/overflow heuristics, acronym first-appearance audit table, combining-diacritic / raw-LaTeX leak detection, natural Chinese anti-AI-flavor checks, and cross-platform macOS/Linux LibreOffice → PDF → `1600×900` PNG rendering.
- **Local Claude Code (Claude Opus) Workflow Guide (`references/claude-code-opus-workflow.md`)**: Recommended Opus coordinator + parallel read-only subagent visual QA workflow, lab `CLAUDE.md` defaults, and runnable 4-slide starter (`scripts/demo_deck.py`).
