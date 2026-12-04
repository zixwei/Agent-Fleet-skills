# AGENTS.md — 计算机硕博毕业论文写作助手

本仓库为面向计算机相关专业硕士/博士学位论文的模块化 Skill 仓库。当用户提出毕业论文规划、定题、目录重设计、框架优化、或研究总图绘制需求时，请先加载入口技能并按阶段路由执行。

## 技能清单

| 技能 | 路径 | 用途 |
|------|------|------|
| `using-cs-thesis` | `skills/using-cs-thesis/SKILL.md` | 入口路由、阶段检查与约束门禁 |
| `thesis-brainstorming` | `skills/thesis-brainstorming/SKILL.md` | 头脑风暴：主线凝练、递进逻辑、关键科学问题与盲审防御 |
| `thesis-title` | `skills/thesis-title/SKILL.md` | 论文标题确定：字数控制、单核统摄、术语排雷与多方案评审 |
| `thesis-outline` | `skills/thesis-outline/SKILL.md` | 毕业论文框架确定：硕博差异化结构、纯三级目录、设计依据文档 |
| `thesis-overview-figure` | `skills/thesis-overview-figure/SKILL.md` | 毕业论文总图生成：三层纵轴对齐、强递进视觉、原生可编辑 `.pptx`/`.drawio` |
| `thesis-chapter-problem-figure` | `skills/thesis-chapter-problem-figure/SKILL.md` | 各章“关键问题”配图：图+词组极简表达、原论文图汉化复用、双轨可编辑 `.pptx` + `mid_results.pptx` 与哑光精准换肤 |
| `thesis-chapter-method-figure` | `skills/thesis-chapter-method-figure/SKILL.md` | 各章“方法框架”配图：三轨分型构建、中英衬线质感统一、图文并茂贡献放大、STIX 高清公式、ECMA-376 `rPr` 修复与原子保存防损坏质检 |
| `thesis-related-work` | `skills/thesis-related-work/SKILL.md` | 第2章《相关工作》与第1章任务—方法同构 `✓/✗` 双表：去“方法演进”误区、正式客观博士语体、100% 多 API 真实文献核验（`verify_bib_references.py`）与每改必编译质检 |

## 执行规则

1. **未完成前序确认不跳步**：未对齐研究主线和子工作盘点前，不直接生成最终目录或研究总图。
2. **严格口径一致**：生成或更新总图前，必须读取最新的 `论文标题.md` / `毕业论文框架.md`（或 `plan/thesis-overview.md`），逐字核对标题与模块名称。
3. **可编辑优先**：毕业论文总图默认使用 `scripts/generate_thesis_overview.py` 生成原生可编辑 `.pptx` 与 `.drawio`，严禁只输出带文字的静态位图。
4. **维护校验**：新增或修改任何 skill 后，运行 `python3 scripts/check_skill_integrity.py` 验证结构与引用完整性。
