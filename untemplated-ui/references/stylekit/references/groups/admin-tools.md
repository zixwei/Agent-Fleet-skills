# 后台与管理工具 `admin-tools`

数据密集、长时间使用、对比度克制的应用界面；先保证信息层级与可读性，再考虑装饰。

整组对比图：[assets/sheets/admin-tools.jpg](../../assets/sheets/admin-tools.jpg)——本组 10 条风格的封面拼图；部分封面内自带关键数值，可先看图再决定读哪条。

先按下面的表筛出 1-2 条候选，再打开对应 `styles/slug.md` 读完整约束。列的含义：

- 圆角：该条 `registry/slug.json` 的 `radius`，从 `0`（直角）到全圆。
- 基底：`light.background` 的明度，>=45% 记为浅；该条 light 与 dark 变量相同时只算一套底色。
- 主色：源站目录的 `colors.primary`。
- 关键词：源站目录 `keywords` 的前 4 个，完整列表见下方每条。
- 规格：`styles/slug.md` 体积 / 规则条目数（`Do's`、`Don'ts`、`AI Rules` 与全部约束区块的条目合计；数值越高约束越细，越要逐条照做）。

| slug | 名称 | 源站分类 | 类型 | 圆角 | 基底 | 主色 | 关键词 | 规格 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [`dashboard-layout`](../styles/dashboard-layout.md) | 仪表盘布局 / Dashboard Layout | 现代 | 布局结构 | 12px | 浅 | `#111827` | 仪表盘、数据、面板、图表 | 11 KB · 15 条 |
| [`sidebar-fixed`](../styles/sidebar-fixed.md) | 固定侧边栏布局 / Fixed Sidebar | 现代 | 布局结构 | 8px | 浅 | `#1e293b` | 侧边栏、后台、管理、导航 | 11 KB · 31 条 |
| [`holy-grail-layout`](../styles/holy-grail-layout.md) | 圣杯布局 / Holy Grail Layout | 现代 | 布局结构 | 12px | 浅 | `#1e293b` | 三栏、圣杯、经典、页头 | 11 KB · 37 条 |
| [`data-dense`](../styles/data-dense.md) | 数据密集 / Data Dense | 现代 | 视觉风格 | 4px | 浅 | `#ffffff` | 后台管理、数据表格、高密度、管理面板 | 8 KB · 26 条 |
| [`dark-mode`](../styles/dark-mode.md) | 暗黑模式 / Dark Mode | 现代 | 视觉风格 | 8px | 深 | `#3b82f6` | 暗黑、深色、夜间、开发 | 14 KB · 49 条 |
| [`linear-style`](../styles/linear-style.md) | Linear 风格 / Linear Style | 极简 | 视觉风格 | 8px | 深 | `#5e6ad2` | Linear、极简、暗色、开发者 | 9 KB · 26 条 |
| [`macos-vibrancy`](../styles/macos-vibrancy.md) | macOS 毛玻璃 / macOS Vibrancy | 现代 | 视觉风格 | 12px | 深 | `#3a3a3c` | macOS、原生、暗色、毛玻璃 | 9 KB · 21 条 |
| [`github-style`](../styles/github-style.md) | GitHub 风格 / GitHub Style | 现代 | 视觉风格 | 6px | 浅 | `#0969da` | GitHub、开发者、代码、简洁 | 11 KB · 32 条 |
| [`developer-terminal`](../styles/developer-terminal.md) | 终端风 / Developer Terminal | 现代 | 视觉风格 | 2px | 深 | `#4AF626` | 终端、命令行、CLI、开发者 | 12 KB · 32 条 |
| [`warm-dashboard`](../styles/warm-dashboard.md) | 暖色仪表盘 / Warm Dashboard | 现代 | 视觉风格 | 16px | 浅 | `#d4a088` | 暖色、仪表盘、珊瑚色、赤陶 | 12 KB · 24 条 |

## 本组逐条明细

下文每条：源站摘要与元数据来自 StyleKit 目录；完整设计 tokens、Do/Don't、AI 规则、组件示例与提示词在上表「规格」列所指的 `styles/slug.md`，本组共 10 条。

## `dashboard-layout` 仪表盘布局 / Dashboard Layout

- 类型：布局结构｜源站分类：现代
- 标签：responsive
- 配色：primary `#111827`｜secondary `#f9fafb`｜accent `#6366f1` `#10b981` `#f59e0b` `#ef4444`
- 摘要：数据驱动的仪表盘布局，包含侧边导航、顶部工具栏、多模块数据面板和图表区域，适合后台管理系统、数据分析平台和监控面板。
- English: A data-driven dashboard layout featuring side navigation, top toolbar, multi-module data panels, and chart areas -- ideal for admin systems, data analytics platforms, and monitoring dashboards.
- 关键词：仪表盘、数据、面板、图表、监控、后台、分析
- 可搭配：`corporate-clean`、`dark-mode`、`minimalist-flat`、`fluent-design`、`material-design`
- 素材：[规格](../styles/dashboard-layout.md)｜[CSS 变量](../registry/dashboard-layout.json)｜[封面](../../assets/covers/dashboard-layout.svg)
- 源页面：https://www.stylekit.top/zh/styles/dashboard-layout

## `sidebar-fixed` 固定侧边栏布局 / Fixed Sidebar

- 类型：布局结构｜源站分类：现代
- 标签：responsive
- 配色：primary `#1e293b`｜secondary `#f8fafc`｜accent `#3b82f6` `#10b981` `#f59e0b` `#ef4444`
- 摘要：固定位置的侧边导航栏与可滚动主内容区的应用布局，适合后台管理、文档站点、仪表盘、SaaS 应用。
- English: Application layout with a fixed sidebar navigation and scrollable main content area. Ideal for admin dashboards, documentation sites, dashboards, and SaaS applications.
- 关键词：侧边栏、后台、管理、导航、仪表盘、应用
- 可搭配：`corporate-clean`、`soft-ui`、`dark-mode`、`minimalist-flat`、`neumorphism`
- 素材：[规格](../styles/sidebar-fixed.md)｜[CSS 变量](../registry/sidebar-fixed.json)｜[封面](../../assets/covers/sidebar-fixed.svg)
- 源页面：https://www.stylekit.top/zh/styles/sidebar-fixed

## `holy-grail-layout` 圣杯布局 / Holy Grail Layout

- 类型：布局结构｜源站分类：现代
- 标签：responsive
- 配色：primary `#1e293b`｜secondary `#f1f5f9`｜accent `#3b82f6` `#10b981` `#f59e0b` `#ef4444`
- 摘要：经典的三栏式网页布局，由固定页头、三列中间区域（左侧导航、主内容、右侧边栏）和固定页脚组成，是Web设计的基础布局范式。
- English: The classic three-column web layout consisting of a fixed header, a three-column middle section (left navigation, main content, right sidebar), and a fixed footer -- a foundational layout paradigm in web design.
- 关键词：三栏、圣杯、经典、页头、页脚、侧边栏、导航
- 可搭配：`corporate-clean`、`editorial`、`notion-style`、`minimalist-flat`、`dark-mode`
- 素材：[规格](../styles/holy-grail-layout.md)｜[CSS 变量](../registry/holy-grail-layout.json)｜[封面](../../assets/covers/holy-grail-layout.svg)
- 源页面：https://www.stylekit.top/zh/styles/holy-grail-layout

## `data-dense` 数据密集 / Data Dense

- 类型：视觉风格｜源站分类：现代
- 标签：dark-theme、responsive
- 配色：primary `#ffffff`｜secondary `#f8fafc`｜accent `#3b82f6` `#ef4444` `#22c55e` `#64748b`
- 摘要：高密度后台管理面板风格，紧凑间距与小尺寸组件，优先展示数据表格与操作效率。
- English: High-density admin panel style with compact spacing and small components. Prioritizes data tables and operational efficiency.
- 关键词：后台管理、数据表格、高密度、管理面板、运营、admin
- 素材：[规格](../styles/data-dense.md)｜[CSS 变量](../registry/data-dense.json)｜[封面](../../assets/covers/data-dense.svg)
- 源页面：https://www.stylekit.top/zh/styles/data-dense

## `dark-mode` 暗黑模式 / Dark Mode

- 类型：视觉风格｜源站分类：现代
- 标签：dark-theme
- 配色：primary `#3b82f6`｜secondary `#0f172a`｜accent `#22c55e` `#f59e0b` `#ef4444`
- 摘要：优雅的深色界面设计，低对比度层次、微妙的边框和高亮。适合开发工具、专业应用、深夜阅读模式。
- English: Elegant dark interface design with low-contrast layering, subtle borders and highlights. Ideal for developer tools, professional applications, and night reading mode.
- 关键词：暗黑、深色、夜间、开发、专业、护眼
- 素材：[规格](../styles/dark-mode.md)｜[CSS 变量](../registry/dark-mode.json)｜[封面](../../assets/covers/dark-mode.svg)
- 源页面：https://www.stylekit.top/zh/styles/dark-mode

## `linear-style` Linear 风格 / Linear Style

- 类型：视觉风格｜源站分类：极简
- 标签：dark-theme
- 配色：primary `#5e6ad2`｜secondary `#0a0a0b`｜accent `#f2c94c` `#27ae60` `#eb5757` `#2d9cdb`
- 摘要：受 Linear 应用启发的极简暗色设计风格。精确的排版、克制的动效、开发者审美的极致表达。
- English: A restrained dark interface inspired by Linear, combining precise typography, subtle motion, fine borders, and a polished developer-tool aesthetic.
- 关键词：Linear、极简、暗色、开发者、精确、工具
- 素材：[规格](../styles/linear-style.md)｜[CSS 变量](../registry/linear-style.json)｜[封面](../../assets/covers/linear-style.svg)
- 源页面：https://www.stylekit.top/zh/styles/linear-style

## `macos-vibrancy` macOS 毛玻璃 / macOS Vibrancy

- 类型：视觉风格｜源站分类：现代
- 标签：dark-theme、glassmorphic
- 配色：primary `#3a3a3c`｜secondary `#1c1c1e`｜accent `#0a84ff` `#30d158` `#ff9f0a` `#ff453a`
- 摘要：macOS 原生暗色毛玻璃风格。通过多层深灰面板、系统级 backdrop-blur 和极度克制的装饰，还原桌面应用的沉稳质感。
- English: Native macOS dark vibrancy style. Multi-layer dark gray panels, system-level backdrop-blur, and extreme restraint create the calm, professional feel of a desktop application.
- 关键词：macOS、原生、暗色、毛玻璃、桌面、vibrancy、侧边栏
- 素材：[规格](../styles/macos-vibrancy.md)｜[CSS 变量](../registry/macos-vibrancy.json)｜[封面](../../assets/covers/macos-vibrancy.svg)
- 源页面：https://www.stylekit.top/zh/styles/macos-vibrancy

## `github-style` GitHub 风格 / GitHub Style

- 类型：视觉风格｜源站分类：现代
- 标签：brand-inspired
- 配色：primary `#0969da`｜secondary `#ffffff`｜accent `#1f883d` `#9a6700` `#cf222e`
- 摘要：GitHub设计语言风格，简洁的界面层次、柔和的灰度系统、蓝色交互色、等宽代码字体与开发者友好的信息架构。
- English: GitHub design language style with clean interface hierarchy, a refined grayscale system, blue interactive color, monospace code fonts, and developer-friendly information architecture.
- 关键词：GitHub、开发者、代码、简洁、灰度、蓝色、设计系统
- 素材：[规格](../styles/github-style.md)｜[CSS 变量](../registry/github-style.json)｜[封面](../../assets/covers/github-style.svg)
- 源页面：https://www.stylekit.top/zh/styles/github-style

## `developer-terminal` 终端风 / Developer Terminal

- 类型：视觉风格｜源站分类：现代
- 标签：high-contrast、dark-theme
- 配色：primary `#4AF626`｜secondary `#0A0E12`｜accent `#8BE9FD` `#FF79C6` `#FFB86C` `#6272A4`
- 摘要：把网站做成一场终端会话：荧光绿 mono 文字、prompt 前缀、命令与输出的成对结构、tmux 状态栏，用工具的真实感表达开发者身份。
- English: Turn a website into a terminal session: phosphor-green mono text, prompt prefixes, paired command-and-output blocks, and a tmux status bar. Tool authenticity as developer identity.
- 关键词：终端、命令行、CLI、开发者、等宽字体、terminal
- 素材：[规格](../styles/developer-terminal.md)｜[CSS 变量](../registry/developer-terminal.json)｜[封面](../../assets/covers/developer-terminal.svg)
- 源页面：https://www.stylekit.top/zh/styles/developer-terminal

## `warm-dashboard` 暖色仪表盘 / Warm Dashboard

- 类型：视觉风格｜源站分类：现代
- 配色：primary `#d4a088`｜secondary `#faf8f5`｜accent `#4a9d9a` `#e8b86d` `#c17767` `#6b8e8e`
- 摘要：温暖柔和的仪表盘设计风格，采用珊瑚/赤陶色背景、奶油白卡片、柔和阴影，营造舒适专业的数据展示体验。
- English: A warm and soft dashboard design style with coral/terracotta backgrounds, cream-white cards, and gentle shadows, creating a comfortable and professional data display experience.
- 关键词：暖色、仪表盘、珊瑚色、赤陶、奶油白、数据可视化、舒适
- 素材：[规格](../styles/warm-dashboard.md)｜[CSS 变量](../registry/warm-dashboard.json)｜[封面](../../assets/covers/warm-dashboard.svg)
- 源页面：https://www.stylekit.top/zh/styles/warm-dashboard
