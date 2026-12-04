# 内容阅读与文档 `editorial-content`

长文、杂志式栏目与知识型内容；行高、栏宽和标题层级是主要参数。

整组对比图：[assets/sheets/editorial-content.jpg](../../assets/sheets/editorial-content.jpg)——本组 9 条风格的封面拼图；部分封面内自带关键数值，可先看图再决定读哪条。

先按下面的表筛出 1-2 条候选，再打开对应 `styles/slug.md` 读完整约束。列的含义：

- 圆角：该条 `registry/slug.json` 的 `radius`，从 `0`（直角）到全圆。
- 基底：`light.background` 的明度，>=45% 记为浅；该条 light 与 dark 变量相同时只算一套底色。
- 主色：源站目录的 `colors.primary`。
- 关键词：源站目录 `keywords` 的前 4 个，完整列表见下方每条。
- 规格：`styles/slug.md` 体积 / 规则条目数（`Do's`、`Don'ts`、`AI Rules` 与全部约束区块的条目合计；数值越高约束越细，越要逐条照做）。

| slug | 名称 | 源站分类 | 类型 | 圆角 | 基底 | 主色 | 关键词 | 规格 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [`editorial`](../styles/editorial.md) | 编辑杂志风 / Editorial | 极简 | 视觉风格 | 直角 | 浅 | `#0a0a0a` | 杂志排版、衬线字体、优雅留白、网格系统 | 14 KB · 31 条 |
| [`magazine-grid`](../styles/magazine-grid.md) | 杂志网格布局 / Magazine Grid | 现代 | 布局结构 | 8px | 浅 | `#1a1a1a` | 杂志、多栏、新闻、博客 | 13 KB · 33 条 |
| [`mobile-editorial`](../styles/mobile-editorial.md) | 移动编辑风 / Mobile Editorial | 极简 | 视觉风格 | 6px | 浅 | `#24211f` | 移动编辑、手机应用、杂志排版、内容社区 | 5 KB · 28 条 |
| [`parallax-editorial`](../styles/parallax-editorial.md) | 视差杂志 / Parallax Editorial | 表现 | 布局结构 | 直角 | 浅 | `#1A1712` | 视差、杂志、编辑排版、景深 | 13 KB · 24 条 |
| [`notion-style`](../styles/notion-style.md) | Notion 风格 / Notion Style | 极简 | 视觉风格 | 6px | 浅 | `#37352f` | Notion、文档、极简、清爽 | 11 KB · 33 条 |
| [`distill-style`](../styles/distill-style.md) | 学术科普风 / Distill Style | 极简 | 视觉风格 | 6px | 浅 | `#1F2933` | 学术、科普、边注、引用 | 13 KB · 32 条 |
| [`latex-paper`](../styles/latex-paper.md) | 论文排版风 / LaTeX Paper | 极简 | 视觉风格 | 直角 | 浅 | `#111111` | 学术、论文、LaTeX、排版 | 15 KB · 22 条 |
| [`timeline-vertical`](../styles/timeline-vertical.md) | 垂直时间线布局 / Vertical Timeline | 极简 | 布局结构 | 12px | 浅 | `#1e293b` | 时间线、历程、里程碑、流程 | 12 KB · 32 条 |
| [`card-stack`](../styles/card-stack.md) | 卡片堆叠布局 / Card Stack | 表现 | 布局结构 | 16px | 深 | `#1a1a2e` | 卡片、堆叠、立体、层叠 | 13 KB · 31 条 |

## 本组逐条明细

下文每条：源站摘要与元数据来自 StyleKit 目录；完整设计 tokens、Do/Don't、AI 规则、组件示例与提示词在上表「规格」列所指的 `styles/slug.md`，本组共 9 条。

## `editorial` 编辑杂志风 / Editorial

- 类型：视觉风格｜源站分类：极简
- 配色：primary `#0a0a0a`｜secondary `#fafafa`｜accent `#e63946` `#6b7280` `#e5e5e5`
- 摘要：优雅的杂志排版风格，衬线标题、无衬线正文、精致的留白和网格系统。灵感来自高端时尚杂志和报纸排版。
- English: Elegant magazine typography style with serif headings, sans-serif body text, refined whitespace and grid systems. Inspired by high-end fashion magazines and newspaper layouts. Warm cream background, soft black text, fine opacity hierarchy and animated underline interactions.
- 关键词：杂志排版、衬线字体、优雅留白、网格系统、极简主义
- 素材：[规格](../styles/editorial.md)｜[CSS 变量](../registry/editorial.json)｜[封面](../../assets/covers/editorial.svg)
- 源页面：https://www.stylekit.top/zh/styles/editorial

## `magazine-grid` 杂志网格布局 / Magazine Grid

- 类型：布局结构｜源站分类：现代
- 标签：responsive
- 配色：primary `#1a1a1a`｜secondary `#fafafa`｜accent `#e63946` `#2a9d8f` `#e9c46a` `#264653`
- 摘要：灵感来自印刷杂志的多栏网格布局，通过不同大小的内容块创造丰富的视觉层次，适合新闻、博客、内容聚合。
- English: Multi-column grid layout inspired by print magazines, creating rich visual hierarchy through varied content block sizes. Ideal for news, blogs, and content aggregation.
- 关键词：杂志、多栏、新闻、博客、内容、网格
- 可搭配：`editorial`、`minimalist-flat`、`corporate-clean`、`retro-vintage`、`dark-mode`
- 素材：[规格](../styles/magazine-grid.md)｜[CSS 变量](../registry/magazine-grid.json)｜[封面](../../assets/covers/magazine-grid.svg)
- 源页面：https://www.stylekit.top/zh/styles/magazine-grid

## `mobile-editorial` 移动编辑风 / Mobile Editorial

- 类型：视觉风格｜源站分类：极简
- 标签：responsive、high-contrast
- 配色：primary `#24211f`｜secondary `#fffdf8`｜accent `#e97b61` `#c5d8c1` `#e9d7a9` `#d7c4e8`
- 摘要：把杂志排版的节奏压缩进手机屏幕，用衬线标题、暖纸张背景和模块化内容卡片打造有内容感的 App。
- English: A mobile editorial style that compresses magazine rhythm into a phone screen with serif headlines, warm paper surfaces, and modular content cards.
- 关键词：移动编辑、手机应用、杂志排版、内容社区、衬线标题、暖纸张
- 素材：[规格](../styles/mobile-editorial.md)｜[CSS 变量](../registry/mobile-editorial.json)｜[封面](../../assets/covers/mobile-editorial.svg)
- 源页面：https://www.stylekit.top/zh/styles/mobile-editorial

## `parallax-editorial` 视差杂志 / Parallax Editorial

- 类型：布局结构｜源站分类：表现
- 配色：primary `#1A1712`｜secondary `#F5F0E6`｜accent `#B3401F` `#2E2A22` `#C9BBA0`
- 摘要：有物理纵深的杂志排版。暖纸底色上，前景与背景层以不同速率滚动制造景深；sticky 图文交错、章节编号、首字下沉，把长内容读成一场有节奏的翻页。
- English: Editorial layout with physical depth. On warm paper, foreground and background scroll at different rates to build parallax; sticky interlock, chapter numbers and drop caps pace long-form like a magazine.
- 关键词：视差、杂志、编辑排版、景深、滚动、首字下沉
- 素材：[规格](../styles/parallax-editorial.md)｜[CSS 变量](../registry/parallax-editorial.json)｜[封面](../../assets/covers/parallax-editorial.svg)
- 源页面：https://www.stylekit.top/zh/styles/parallax-editorial

## `notion-style` Notion 风格 / Notion Style

- 类型：视觉风格｜源站分类：极简
- 标签：brand-inspired
- 配色：primary `#37352f`｜secondary `#ffffff`｜accent `#2eaadc` `#eb5757` `#0f7b6c`
- 摘要：极简清爽的文档工具风格，强调内容可读性和功能性，使用微妙的边框、柔和的悬停效果和清晰的文字层级。
- English: A minimalist and clean document tool style emphasizing content readability and functionality, using subtle borders, gentle hover effects, and clear typographic hierarchy.
- 关键词：Notion、文档、极简、清爽、工具、协作、笔记
- 素材：[规格](../styles/notion-style.md)｜[CSS 变量](../registry/notion-style.json)｜[封面](../../assets/covers/notion-style.svg)
- 源页面：https://www.stylekit.top/zh/styles/notion-style

## `distill-style` 学术科普风 / Distill Style

- 类型：视觉风格｜源站分类：极简
- 标签：brand-inspired
- 配色：primary `#1F2933`｜secondary `#FFFFFF`｜accent `#2A7AE2` `#E4572E` `#6B7280` `#F3F4F6`
- 摘要：以 Distill.pub 为原型的学术科普设计语言：窄列 serif 正文承载论证，边注承载旁白，图表突破版心承载证据。适合科普博客、研究者主页与学术型作品集。
- English: An academic explainer aesthetic modeled on Distill.pub: a narrow serif column carries the argument, sidenotes carry the asides, and figures break the measure to carry the evidence. Built for science blogs, researcher homepages, and scholarly portfolios.
- 关键词：学术、科普、边注、引用、图表、衬线正文、研究者主页、Distill
- 素材：[规格](../styles/distill-style.md)｜[CSS 变量](../registry/distill-style.json)｜[封面](../../assets/covers/distill-style.svg)
- 源页面：https://www.stylekit.top/zh/styles/distill-style

## `latex-paper` 论文排版风 / LaTeX Paper

- 类型：视觉风格｜源站分类：极简
- 标签：retro、high-contrast
- 配色：primary `#111111`｜secondary `#FFFFFF`｜accent `#0B5394` `#F5F5F0` `#6B6B66` `#D4D4D0`
- 摘要：把 LaTeX 学术论文的排版语言搬到网页：Computer Modern 字感、居中标题与 Abstract、层级编号小节、定理环境、编号公式、booktabs 表格与悬挂缩进参考文献。适合研究主页、课程讲义与学术型作品集。
- English: The typographic language of LaTeX academic papers, brought to the web: Computer Modern feel, centered title and abstract, hierarchically numbered sections, theorem environments, numbered equations, booktabs tables, and hanging-indent references. Built for research homepages, lecture notes, and scholarly portfolios.
- 关键词：学术、论文、LaTeX、排版、定理环境、编号公式、booktabs、参考文献
- 素材：[规格](../styles/latex-paper.md)｜[CSS 变量](../registry/latex-paper.json)｜[封面](../../assets/covers/latex-paper.svg)
- 源页面：https://www.stylekit.top/zh/styles/latex-paper

## `timeline-vertical` 垂直时间线布局 / Vertical Timeline

- 类型：布局结构｜源站分类：极简
- 配色：primary `#1e293b`｜secondary `#f8fafc`｜accent `#3b82f6` `#10b981` `#f59e0b` `#ef4444`
- 摘要：垂直时间轴布局，通过连接线串联时间节点，适合展示历史进程、项目里程碑、工作经历、流程步骤。
- English: Vertical timeline layout connecting time nodes through a connecting line. Ideal for displaying historical progress, project milestones, work experience, and process steps.
- 关键词：时间线、历程、里程碑、流程、步骤、进度
- 可搭配：`editorial`、`corporate-clean`、`minimalist-flat`、`soft-ui`、`natural-organic`
- 素材：[规格](../styles/timeline-vertical.md)｜[CSS 变量](../registry/timeline-vertical.json)｜[封面](../../assets/covers/timeline-vertical.svg)
- 源页面：https://www.stylekit.top/zh/styles/timeline-vertical

## `card-stack` 卡片堆叠布局 / Card Stack

- 类型：布局结构｜源站分类：表现
- 配色：primary `#1a1a2e`｜secondary `#f0f0f5`｜accent `#6c5ce7` `#00cec9` `#fd79a8` `#ffeaa7`
- 摘要：卡片前后重叠的立体布局，通过 Z 轴层叠和偏移创造深度感，适合轮播、步骤展示、卡组选择。
- English: 3D layout with overlapping cards, creating depth through Z-axis stacking and offsets. Ideal for carousels, step-by-step displays, and card deck selection.
- 关键词：卡片、堆叠、立体、层叠、轮播、3D
- 可搭配：`glassmorphism`、`neumorphism`、`soft-ui`、`modern-gradient`、`neo-brutalist`
- 素材：[规格](../styles/card-stack.md)｜[CSS 变量](../registry/card-stack.json)｜[封面](../../assets/covers/card-stack.svg)
- 源页面：https://www.stylekit.top/zh/styles/card-stack
