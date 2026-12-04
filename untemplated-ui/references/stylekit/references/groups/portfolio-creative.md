# 作品集与创意展示 `portfolio-creative`

作品本身是主角，强调排版、白盒展示与作品数量对应的网格。

整组对比图：[assets/sheets/portfolio-creative.jpg](../../assets/sheets/portfolio-creative.jpg)——本组 10 条风格的封面拼图；部分封面内自带关键数值，可先看图再决定读哪条。

先按下面的表筛出 1-2 条候选，再打开对应 `styles/slug.md` 读完整约束。列的含义：

- 圆角：该条 `registry/slug.json` 的 `radius`，从 `0`（直角）到全圆。
- 基底：`light.background` 的明度，>=45% 记为浅；该条 light 与 dark 变量相同时只算一套底色。
- 主色：源站目录的 `colors.primary`。
- 关键词：源站目录 `keywords` 的前 4 个，完整列表见下方每条。
- 规格：`styles/slug.md` 体积 / 规则条目数（`Do's`、`Don'ts`、`AI Rules` 与全部约束区块的条目合计；数值越高约束越细，越要逐条照做）。

| slug | 名称 | 源站分类 | 类型 | 圆角 | 基底 | 主色 | 关键词 | 规格 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [`asymmetric-grid`](../styles/asymmetric-grid.md) | 非对称网格 / Asymmetric Grid | 现代 | 布局结构 | 直角 | 浅 | `#0f0f0f` | 非对称、网格、不规则、动态 | 9 KB · 28 条 |
| [`horizontal-gallery`](../styles/horizontal-gallery.md) | 横滚画廊 / Horizontal Gallery | 极简 | 布局结构 | 直角 | 浅 | `#1A1A1A` | 横滚、画廊、策展、白盒 | 13 KB · 28 条 |
| [`studio-bold`](../styles/studio-bold.md) | 创意工作室风 / Creative Studio | 现代 | 视觉风格 | 直角 | 深 | `#1A1A1A` | 工作室、创意、作品集、代理 | 16 KB · 32 条 |
| [`gallery-dark`](../styles/gallery-dark.md) | 暗色画廊风 / Dark Gallery | 极简 | 视觉风格 | 2px | 深 | `#0A0A0A` | 摄影、画廊、暗色、作品集 | 14 KB · 31 条 |
| [`masonry-flow`](../styles/masonry-flow.md) | 瀑布流布局 / Masonry Flow | 现代 | 布局结构 | 12px | 浅 | `#1a1a2e` | 瀑布流、Pinterest、不等高、图片墙 | 12 KB · 34 条 |
| [`geometric-bold`](../styles/geometric-bold.md) | 几何大胆风 / Geometric Bold | 表现 | 视觉风格 | 直角 | 浅 | `#000000` | 几何、大胆、色块、艺术 | 10 KB · 36 条 |
| [`op-art`](../styles/op-art.md) | 欧普艺术 / Op Art | 表现 | 视觉风格 | 直角 | 浅 | `#000000` | 光学、幻觉、视觉、运动感 | 13 KB · 40 条 |
| [`generative-art`](../styles/generative-art.md) | 生成艺术 / Generative Art | 表现 | 视觉风格 | 12px | 深 | `#7c3aed` | generative、algorithmic、procedural、noise | 11 KB · 35 条 |
| [`blueprint`](../styles/blueprint.md) | 工程蓝图 / Blueprint | 极简 | 视觉风格 | 直角 | 深 | `#ffffff` | 蓝图、工程、技术、图纸 | 13 KB · 43 条 |
| [`swiss-poster`](../styles/swiss-poster.md) | 瑞士海报风 / Swiss Poster | 现代 | 视觉风格 | 直角 | 浅 | `#000000` | 海报、大字体、网格、实验排版 | 13 KB · 45 条 |

## 本组逐条明细

下文每条：源站摘要与元数据来自 StyleKit 目录；完整设计 tokens、Do/Don't、AI 规则、组件示例与提示词在上表「规格」列所指的 `styles/slug.md`，本组共 10 条。

## `asymmetric-grid` 非对称网格 / Asymmetric Grid

- 类型：布局结构｜源站分类：现代
- 标签：high-contrast
- 配色：primary `#0f0f0f`｜secondary `#ffffff`｜accent `#ff3366` `#00d4ff` `#ffcc00`
- 摘要：打破传统对称网格的布局方式，通过不规则的列宽、重叠元素和视觉张力创造动态有趣的页面结构。
- English: A layout approach that breaks traditional symmetric grids, creating dynamic and engaging page structures through irregular column widths, overlapping elements, and visual tension. Ideal for creative portfolios, art exhibitions, and brand showcases.
- 关键词：非对称、网格、不规则、动态、张力、重叠、创意
- 可搭配：`editorial`、`neo-brutalist`、`geometric-bold`、`swiss-style`
- 素材：[规格](../styles/asymmetric-grid.md)｜[CSS 变量](../registry/asymmetric-grid.json)｜[封面](../../assets/covers/asymmetric-grid.svg)
- 源页面：https://www.stylekit.top/zh/styles/asymmetric-grid

## `horizontal-gallery` 横滚画廊 / Horizontal Gallery

- 类型：布局结构｜源站分类：极简
- 标签：responsive
- 配色：primary `#1A1A1A`｜secondary `#FCFCFA`｜accent `#A85A3A` `#8A8A85` `#E8E6E1` `#2E2E2C`
- 摘要：白盒美术馆式的横向滚动作品集布局，无边框大图沿水平展线依次排开，留白即展墙，编号与极细图注还原策展语言，观看是一场步行。
- English: A white-cube, curator-style portfolio layout. Borderless large images line up along a horizontal snap-scroll rail; whitespace acts as the gallery wall, numbered hairline captions echo museum labels, and viewing becomes a walk.
- 关键词：横滚、画廊、策展、白盒、作品集、留白
- 素材：[规格](../styles/horizontal-gallery.md)｜[CSS 变量](../registry/horizontal-gallery.json)｜[封面](../../assets/covers/horizontal-gallery.svg)
- 源页面：https://www.stylekit.top/zh/styles/horizontal-gallery

## `studio-bold` 创意工作室风 / Creative Studio

- 类型：视觉风格｜源站分类：现代
- 标签：responsive、high-contrast、brand-inspired
- 配色：primary `#1A1A1A`｜secondary `#FFFFFF`｜accent `#FF6B6B` `#F5F5F0` `#333333` `#0D0D0D`
- 摘要：自信大胆的设计工作室风格：超大字重排版自成声明，珊瑚色醒目强调，项目卡片配合丰富的悬停效果。适合设计工作室、创意机构和自由职业者的作品集及官网。
- English: A bold, confident portfolio style for design studios, agencies, and freelancers. Oversized typography, bold color blocking, rich hover states, client logo walls, and team grids — professional but never corporate, with personality built in.
- 关键词：工作室、创意、作品集、代理、品牌、项目展示、大胆、现代
- 素材：[规格](../styles/studio-bold.md)｜[CSS 变量](../registry/studio-bold.json)｜[封面](../../assets/covers/studio-bold.svg)
- 源页面：https://www.stylekit.top/zh/styles/studio-bold

## `gallery-dark` 暗色画廊风 / Dark Gallery

- 类型：视觉风格｜源站分类：极简
- 标签：dark-theme、responsive
- 配色：primary `#0A0A0A`｜secondary `#FFFFFF`｜accent `#C4956A` `#FFFFFF` `#2A2A2A` `#1A1A1A`
- 摘要：暗调画廊感的设计风格：近黑底色让影像成为绝对主角，full-bleed 大图铺满视口，暖琥珀色细节点缀元信息。适合摄影师、电影人、视觉艺术家的个人作品集。
- English: A dark photography gallery portfolio: near-black canvases let full-bleed images command absolute attention; warm amber accents highlight metadata and captions while ultra-light typography retreats into the background. For photographers, filmmakers, and visual artists whose work speaks louder than chrome.
- 关键词：摄影、画廊、暗色、作品集、全出血、大图、极简、视觉艺术家
- 素材：[规格](../styles/gallery-dark.md)｜[CSS 变量](../registry/gallery-dark.json)｜[封面](../../assets/covers/gallery-dark.svg)
- 源页面：https://www.stylekit.top/zh/styles/gallery-dark

## `masonry-flow` 瀑布流布局 / Masonry Flow

- 类型：布局结构｜源站分类：现代
- 标签：responsive
- 配色：primary `#1a1a2e`｜secondary `#f5f5f5`｜accent `#e94560` `#16c79a` `#ffd460` `#7579e7`
- 摘要：Pinterest 风格的不等高卡片瀑布流布局，通过 CSS columns 或 masonry grid 实现自然流动的视觉效果，适合图片展示、作品集、社交媒体。
- English: Pinterest-style masonry layout with variable-height cards, achieved through CSS columns or masonry grid for a naturally flowing visual effect. Ideal for image galleries, portfolios, and social media.
- 关键词：瀑布流、Pinterest、不等高、图片墙、作品集、gallery
- 可搭配：`glassmorphism`、`minimalist-flat`、`soft-ui`、`natural-organic`、`editorial`
- 素材：[规格](../styles/masonry-flow.md)｜[CSS 变量](../registry/masonry-flow.json)｜[封面](../../assets/covers/masonry-flow.svg)
- 源页面：https://www.stylekit.top/zh/styles/masonry-flow

## `geometric-bold` 几何大胆风 / Geometric Bold

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、colorful、geometric
- 配色：primary `#000000`｜secondary `#ffffff`｜accent `#ff0000` `#0000ff` `#ffff00`
- 摘要：大胆的几何图形设计，强烈的形状对比、鲜明的色块、动态的构图。适合艺术展览、设计机构、创意品牌。
- English: Bold geometric design with strong shape contrasts, vivid color blocks, and dynamic compositions. Ideal for art exhibitions, design agencies, and creative brands.
- 关键词：几何、大胆、色块、艺术、创意、设计、先锋
- 素材：[规格](../styles/geometric-bold.md)｜[CSS 变量](../registry/geometric-bold.json)｜[封面](../../assets/covers/geometric-bold.svg)
- 源页面：https://www.stylekit.top/zh/styles/geometric-bold

## `op-art` 欧普艺术 / Op Art

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、geometric
- 配色：primary `#000000`｜secondary `#ffffff`｜accent `#ff3300` `#0066ff` `#ffcc00`
- 摘要：光学艺术运动风格，利用几何图案制造视觉幻象和运动感。黑白对比为核心，辅以振动色彩对。
- English: Op Art movement style that uses geometric patterns to create optical illusions and a sense of motion. Black-and-white contrast at its core, supplemented by vibrating color pairs.
- 关键词：光学、幻觉、视觉、运动感、几何、黑白、振动
- 素材：[规格](../styles/op-art.md)｜[CSS 变量](../registry/op-art.json)｜[封面](../../assets/covers/op-art.svg)
- 源页面：https://www.stylekit.top/zh/styles/op-art

## `generative-art` 生成艺术 / Generative Art

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast
- 配色：primary `#7c3aed`｜secondary `#0a0a0a`｜accent `#3b82f6` `#14b8a6` `#f43f5e` `#f59e0b`
- 摘要：算法驱动的程序化视觉美学，以数学函数、噪声纹理和参数化图形创造独特动态界面。适合创意编程、数据可视化、艺术项目。
- English: Algorithm-driven procedural visual aesthetics using mathematical functions, noise textures, and parametric graphics to create unique dynamic interfaces. Ideal for creative coding, data visualization, and art projects.
- 关键词：generative、algorithmic、procedural、noise、particles、fractal、code art、creative coding、生成艺术、算法、程序化
- 素材：[规格](../styles/generative-art.md)｜[CSS 变量](../registry/generative-art.json)｜[封面](../../assets/covers/generative-art.svg)
- 源页面：https://www.stylekit.top/zh/styles/generative-art

## `blueprint` 工程蓝图 / Blueprint

- 类型：视觉风格｜源站分类：极简
- 配色：primary `#ffffff`｜secondary `#1e3a5f`｜accent `#4a90d9` `#ff6b35` `#a0c4e8`
- 摘要：工程蓝图与技术图纸风格，蓝底白线、网格坐标、标注线和尺寸标记。适合建筑、工程、科技和教育领域。
- English: Engineering blueprint and technical drawing style with white lines on blue, grid coordinates, annotation lines, and dimension markers. Ideal for architecture, engineering, tech, and education.
- 关键词：蓝图、工程、技术、图纸、网格、标注、坐标
- 素材：[规格](../styles/blueprint.md)｜[CSS 变量](../registry/blueprint.json)｜[封面](../../assets/covers/blueprint.svg)
- 源页面：https://www.stylekit.top/zh/styles/blueprint

## `swiss-poster` 瑞士海报风 / Swiss Poster

- 类型：视觉风格｜源站分类：现代
- 标签：high-contrast、geometric
- 配色：primary `#000000`｜secondary `#ffffff`｜accent `#ff0000` `#0057b8` `#ffcc00`
- 摘要：大胆排版、网格对齐、原色色块和实验性布局。源于瑞士国际主义海报设计传统，以超大字体和强烈的视觉层次构建信息传达。
- English: Bold typography, grid alignment, primary color blocks, and experimental layouts. Rooted in the Swiss International Style poster design tradition, building information delivery through oversized type and strong visual hierarchy. Differs from swiss-style by focusing more on poster-level experimental large-scale typography.
- 关键词：海报、大字体、网格、实验排版、国际主义、平面设计
- 素材：[规格](../styles/swiss-poster.md)｜[CSS 变量](../registry/swiss-poster.json)｜[封面](../../assets/covers/swiss-poster.svg)
- 源页面：https://www.stylekit.top/zh/styles/swiss-poster
