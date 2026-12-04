# CLAUDE.md

This file guides AI coding agents working on or extending the `cs-thesis-skill` repository.

## Project Purpose

`cs-thesis-skill` is a modular, multi-platform Agent Skill repository tailored for **Computer Science Master's and PhD theses (计算机相关专业硕士/博士毕业论文)** in Chinese universities.

Current v0.4.0 scope covers seven high-leverage architecture, diagramming, and related-work writing stages:
1. `skills/thesis-brainstorming/` — Storyline synthesis, progressive ladder design, first-principles method necessity, key scientific problems.
2. `skills/thesis-title/` — Title formulation, character budget, single-core unification, terminology hazard check, sub-chapter binding.
3. `skills/thesis-outline/` — Master's vs. PhD chapter architecture, strict 3-level TOC symmetry, design rationale documentation, LaTeX sync.
4. `skills/thesis-overview-figure/` — Editable master overview figure generation (`.pptx` + `.drawio`), visual quality rules, render verification loop.
5. `skills/thesis-chapter-problem-figure/` — Per-chapter `X.1` key-problem figure generation (main `.pptx` + editable `mid_results.pptx`), faithful source-paper figure localization, visual metaphors, and matte structural-box restyling.
6. `skills/thesis-chapter-method-figure/` — Per-chapter `X.2` core method architecture figure workflow: three-track construction, serif academic typography (`Songti SC` + `Times New Roman`), pictorial-first contribution layout, 600 DPI STIX LaTeX rendering, ECMA-376 `<a:rPr>` ordering, atomic CRC-safe saving, and lossless multi-slide merge (`scripts/method_pptx_toolkit.py`).
7. `skills/thesis-related-work/` — Chapter 2 Related Work drafting & Chapter 1 paired pure-keyword `✓/✗` task–method tables, formal impersonal doctoral prose with gentle 1–2 sentence per-subsection limitations, 100% live multi-API citation verification (`scripts/verify_bib_references.py`), and compile-after-every-edit PDF/Overleaf QA.

Entry router: `skills/using-cs-thesis/SKILL.md`.

## How to Add a New Skill (持续维护指南)

The repository is designed to grow iteratively as thesis writing progresses (e.g., adding `thesis-intro-writing`, `thesis-method-chapter`, `thesis-experiment-analysis`, `thesis-polish`, `thesis-defense-ppt`).

When adding a new skill `<skill-name>`:
1. Create `skills/<skill-name>/SKILL.md` with valid YAML frontmatter (`name` matching folder name, concise `description` explaining trigger conditions).
2. Place deep checklists, domain rubrics, or templates under `skills/<skill-name>/references/` to keep `SKILL.md` focused and readable.
3. Register the new skill in:
   - `skills/using-cs-thesis/SKILL.md` (routing table)
   - `SKILL.md`, `AGENTS.md`, and `README.md`
4. Run validation:
   ```bash
   python3 scripts/check_skill_integrity.py
   ```
5. Update `CHANGELOG.md` and commit cleanly.

## Privacy & Generality Rule

This is a **public** repository. Never commit private unpublished thesis drafts, real advisor/peer personal names, local absolute home paths, or unpublished dataset/paper details into `skills/`, `references/`, or `templates/`. Always use anonymized, general Computer Science examples.
