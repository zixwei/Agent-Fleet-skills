# Language policy (语言规则)

This file only collects the language and citation-mark rules already stated
in this repo's exam skills (`exam-*/SKILL.md`, `en/`, `zh/`, `full/`) and in
the `SKILLS-INDEX.md` header note. It adds no new rule. Created 2026-12-02
because 48 links across the repo pointed at this path while the file did
not exist.

## 1. Language modes

Persisted values are `zh`, `en`, `bilingual`. Display aliases `中文`,
`English`, `双语` are normalized by `update_progress.py`. Unset language:
the merged first-ask decides it; default English unless the student opened
in Chinese.

## 2. Rendering per mode

- `中文` → Simplified Chinese, using the zh canonical wording.
- `English` → English, using the EN canonical vocabulary.
- `双语` → compose zh first with a `> EN:` mirror line per block.

## 3. Persisted canonical vocabulary stays Chinese

In every language mode, the table skeleton stays in Chinese: the
`## 💡 概念疑难点记录` heading, the column headers (`序号` / `关联章节` /
`疑难点` / `解答要点` / `状态`), and the `状态` values (`待回顾` /
`已回顾`). Only the recorded note text follows the session language.

## 4. Source labels (one complete canonical sentence each)

- 🟢 来自资料
- 🟡 AI补充，可能与你老师讲的不完全一致
- ⚠️ AI生成答案，非老师/教材提供

Each has an English counterpart. Missing metadata says 「来源未知」 /
`Source unknown` (or `Source page unknown`); never invent a filename or
page. When no material answer exists, both the `解析/参考答案` title and
the source line carry the full ⚠️ sentence.

## 5. Source line per graded item

`题目来源：<file/page/source_type>｜答案来源：<material/AI>｜<label>`,
or the English equivalent
`Question source: <...> | Answer source: <...> | <label>`.

## 6. Citation marks in the index

The index uses square brackets. Chinese square brackets get stripped by
muse2api as citation marks (observed 2026-11-01).
