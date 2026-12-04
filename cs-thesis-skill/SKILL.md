---
name: cs-thesis-skill
description: Use when planning, structuring, titling, or diagramming a Computer Science Master's or PhD thesis (计算机相关专业硕士/博士毕业论文) — routes to thesis brainstorming, title formulation, outline architecture, and editable overview figure generation.
---

# 计算机硕博毕业论文写作助手 (CS Thesis Skill)

面向**计算机科学与技术、软件工程、人工智能、网络空间安全等计算机相关专业硕士/博士学位论文**的模块化 Agent Skill 体系。

本仓库不是泛化的句子润色提示词集合，而是围绕中文计算机学位论文**盲审防御、架构统一性、术语严谨性与可编辑学术制图**沉淀出的工程化协作流程。

## 核心原则

1. **主线先于成文**：先打通 2–4 项子工作之间的递进逻辑与第一性原理必要性，绝不做“几篇小论文生硬拼接”。
2. **盲审视角前置**：从大同行与小同行双重视角提前排雷（标题歧义、概念越界、维度错位、缺乏方法论深度）。
3. **口径全仓唯一**：论文总题目、研究内容小节标题、框架依据文档、研究总图文字四处严格锁定、零偏差同步。
4. **图表原生可编辑**：毕业论文总图与机理图优先生成原生可编辑的 `.pptx` / `.drawio` 矢量源文件，拒绝无法修改文字的纯位图和卡通化风格。

## 当前已实现技能（v0.4.0）

| 序号 | 技能名称 | 路径 | 适用阶段与核心产出 |
|------|----------|------|--------------------|
| 0 | `using-cs-thesis` | `skills/using-cs-thesis/SKILL.md` | 入口路由、阶段门禁与 Red Flags 约束 |
| 1 | `thesis-brainstorming` | `skills/thesis-brainstorming/SKILL.md` | 零散论文盘点、统一主线凝练、递增难度阶梯、双侧必要性论证、关键科学问题提炼 |
| 2 | `thesis-title` | `skills/thesis-title/SKILL.md` | 总题字数控制（≤20–23字）、单核统摄、术语排雷、大小同行审查、总分咬合测试、英文定题 |
| 3 | `thesis-outline` | `skills/thesis-outline/SKILL.md` | 硕博差异化章节结构、纯三级目录体例、全篇镜像对称、方法章紧凑四节规范、《框架设计与材料依据.md》与 LaTeX 同步 |
| 4 | `thesis-overview-figure` | `skills/thesis-overview-figure/SKILL.md` | 论文研究总图设计规范与自动化脚本（生成原生可编辑 `.pptx` + `.drawio` + 渲染自检闭环） |
| 5 | `thesis-chapter-problem-figure` | `skills/thesis-chapter-problem-figure/SKILL.md` | 各章“关键问题（X.1）”配图：图+词组极简表达、原论文图忠实汉化、双轨可编辑 `.pptx` + `mid_results.pptx`、哑光深调方框与局部精准换肤 |
| 6 | `thesis-chapter-method-figure` | `skills/thesis-chapter-method-figure/SKILL.md` | 各章“方法框架（X.2）”配图：三轨构建法、衬线学术排版统一、图文并茂贡献放大、600 DPI STIX 公式嵌图、ECMA-376 `rPr` 排序修复与原子防损坏质检 |
| 7 | `thesis-related-work` | `skills/thesis-related-work/SKILL.md` | 第2章《相关工作》撰写与第1章任务—方法同构 `✓/✗` 双表设计、正式博士语体与克制局限衔接、四源多 API 100% 真实文献核验（`verify_bib_references.py`）与编译质检闭环 |

## 推荐协作顺序

```text
[1] thesis-brainstorming ──▶ [2] thesis-title ──▶ [3] thesis-outline ──▶ [4] thesis-overview-figure ──▶ [5] thesis-chapter-problem-figure ──▶ [6] thesis-chapter-method-figure ──▶ [7] thesis-related-work
```

每完成一个阶段，都应回写到论文项目的 `plan/` 目录（或根目录核心文档）并由用户确认后再进入下一阶段。
