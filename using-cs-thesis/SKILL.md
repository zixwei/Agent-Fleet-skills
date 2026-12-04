---
name: using-cs-thesis
description: Use when starting or resuming any Computer Science Master's or PhD thesis planning task — detects current thesis stage, enforces quality gates, and routes to thesis-brainstorming, thesis-title, thesis-outline, thesis-overview-figure, thesis-chapter-problem-figure, thesis-chapter-method-figure, or thesis-related-work.
---

# 计算机硕博毕业论文协作总入口 (`using-cs-thesis`)

当用户提出任何与**计算机相关专业硕士/博士毕业论文**相关的规划、选题、重设计架构、定题、目录编制或总图绘制需求时，先加载本技能，判断当前所处阶段并路由至对应核心技能。

## 核心工作流与阶段门禁

计算机学位论文最常见的返工原因，不是“文笔不够好”，而是**主线割裂 → 题目歧义 → 目录失衡 → 总图与正文口径脱节**。因此必须严格按以下四阶门禁推进：

```text
Stage 1: 头脑风暴 (thesis-brainstorming)
   门禁产物：子工作盘点 + 统一主线 + 递进逻辑/双侧必要性论证 + 关键科学问题
        │
        ▼
Stage 2: 论文标题确定 (thesis-title)
   门禁产物：候选标题6维评审 + 定稿中文/英文主标题 + 分章平行标题校验
        │
        ▼
Stage 3: 毕业论文框架确定 (thesis-outline)
   门禁产物：纯三级目录《毕业论文框架.md》+《框架设计与材料依据.md》+ LaTeX 目录同步清单
        │
        ▼
Stage 4: 毕业论文总图生成 (thesis-overview-figure)
   门禁产物：结构化总图 JSON 配置 + 原生可编辑 .pptx / .drawio + 导出图视觉自检
        │
        ▼
Stage 5: 各章“关键问题”配图生成 (thesis-chapter-problem-figure)
   门禁产物：原论文图高精汉化 / 极简视觉隐喻 + 主图 .pptx + 可编辑 mid_results.pptx + 哑光配色核验
        │
        ▼
Stage 6: 各章“方法框架”配图生成 (thesis-chapter-method-figure)
   门禁产物：三轨分型多页 method .pptx + 衬线学术排版统一 + 图解化贡献放大 + STIX 高清公式 + 原子保存与 CRC/rPr 全量体检
        │
        ▼
Stage 7: 第2章《相关工作》撰写与双表/文献核验 (thesis-related-work)
   门禁产物：第1章纯关键词同构 ✓/✗ 双表 + 第2章正式客观博士语体正文 + 100% 真实多源核验 main.bib + 编译渲染质检闭环
```

## 阶段识别与技能路由表

| 用户诉求 / 触发信号 | 路由技能 | 前置检查 |
|---|---|---|
| “我有几篇小论文/实验想串成毕业论文”、“觉得各章很割裂”、“导师说主题太散/太应用”、“怎么把几个工作排成递进关系”、“凝练关键科学问题” | `thesis-brainstorming` | 若尚无 `plan/thesis-overview.md`，先初始化或收集学位级别与已有工作 |
| “帮我定毕业论文题目”、“题目太长超过23字”、“导师说某某词太大/容易误解”、“中英文标题对齐”、“检查总标题和各章标题是否匹配” | `thesis-title` | 必须已明确核心主线与各章工作内核（若未明确，先回退 `thesis-brainstorming`） |
| “帮我设计毕业论文目录/框架”、“按纯三级目录重构大纲”、“把框架同步到 LaTeX 工程”、“写框架设计与材料依据” | `thesis-outline` | 必须已锁定总标题与各章递进顺序（若总题未定，先走 `thesis-title`） |
| “帮我画毕业论文研究总图/技术路线图”、“把旧模板总图重绘得更有质感”、“把图片总图改成可编辑的 PPTX/Draw.io”、“检查研究计划图与目录是否一致” | `thesis-overview-figure` | 必须读取最新的 `论文标题.md` 或 `毕业论文框架.md` 锁定逐字口径 |
| “帮我画各研究内容的‘关键问题’配图”、“把原论文英文 intro 图汉化复用”、“生成 X.1 关键问题可编辑 PPTX 和中间图”、“把紫色/塑料感方框换成深藏青哑光风格” | `thesis-chapter-problem-figure` | 必须读取定稿目录 `X.1 关键问题` 与 `X.2 核心机制`，盘点已有原论文图源；逐页打样防覆盖 |
| “帮我画各章中文 method 方法架构图”、“把英文顶会方法图翻译成中文但质感变差了”、“统一全册方法图字体/线宽/箭头风格”、“把文字太多的方法图改成图文并茂 + LaTeX 公式”、“打开 PPTX 部分图片/公式显示不出来” | `thesis-chapter-method-figure` | 必须先分三轨（原图精译/风格继承/跨范式重构）并核对 `X.2.x` 模块名；强制衬线体、ECMA-376 `rPr` 顺序、原子写入与 CRC 体检 |
| “帮我写第2章相关工作”、“设计第1章任务与方法对比双表（对勾叉叉）”、“把相关工作改成正式博士论文语体（去我们/去口语）”、“核验 main.bib 文献是否真实存在以及作者/年份/会议是否准确”、“编译 PDF 并同步到 Overleaf” | `thesis-related-work` | 严禁将“任务演进”等同于“方法演进”；必须以任务特点驱动方法匹配，100% 实查 DBLP/arXiv/OpenAlex 真实文献，每改必编译并视觉核验 |

## 指令优先级

1. **用户的明确约束与导师反馈**（如学校模板规定、导师明确否决的术语、目标字数上限）——最高优先级。
2. **本技能库阶段门禁与盲审防御规则**——覆盖模型默认自由发挥习惯。
3. **通用写作偏好**——最低优先级。

## Red Flags（必须立即刹车的危险想法）

| 常见偷懒/错误倾向 | 正确做法 |
|---|---|
| “用户给了3篇论文名字，直接生成完整目录吧” | 先走 `thesis-brainstorming`，核查它们是否存在抽象维度错位、逻辑断层或“硬拼盘”风险 |
| “用『A与B方法研究』把两类工作并列写进总标题省事” | 立即触发 `thesis-title` 单核统摄检查，避免暴露论文割裂 |
| “直接让生图模型画一张总图 PNG 交差” | 严禁！论文总图必须走 `thesis-overview-figure`，输出原生可编辑 `.pptx` / `.drawio`，并保证与目录逐字对齐 |
| “把已有总图的文字略微润色改写一下更顺口” | 严禁擅自改动总图中的研究内容名称！必须与最新定稿目录严格一致 |
| “直接套用通用本科/社科论文模板” | 必须按计算机硕士（5–6章）或博士（6–7章）体例定制，并覆盖算法形式化、消融、效率、案例等 CS 硬核实验节 |

## 快速初始化建议

若用户尚未建立论文规划记录目录，可提示运行或执行：
```bash
bash scripts/init_thesis_plan.sh <你的论文项目路径>
```
在论文项目中生成 `plan/thesis-overview.md`、`plan/progress.md` 与 `plan/stage-gates.md`，确保跨会话上下文可恢复、导师意见可追踪。
