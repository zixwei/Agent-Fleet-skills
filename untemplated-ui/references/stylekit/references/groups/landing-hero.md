# 落地页与首屏展示 `landing-hero`

首屏冲击力、滚动叙事与转化引导；布局类风格多为整页结构。

整组对比图：[assets/sheets/landing-hero.jpg](../../assets/sheets/landing-hero.jpg)——本组 11 条风格的封面拼图；部分封面内自带关键数值，可先看图再决定读哪条。

先按下面的表筛出 1-2 条候选，再打开对应 `styles/slug.md` 读完整约束。列的含义：

- 圆角：该条 `registry/slug.json` 的 `radius`，从 `0`（直角）到全圆。
- 基底：`light.background` 的明度，>=45% 记为浅；该条 light 与 dark 变量相同时只算一套底色。
- 主色：源站目录的 `colors.primary`。
- 关键词：源站目录 `keywords` 的前 4 个，完整列表见下方每条。
- 规格：`styles/slug.md` 体积 / 规则条目数（`Do's`、`Don'ts`、`AI Rules` 与全部约束区块的条目合计；数值越高约束越细，越要逐条照做）。

| slug | 名称 | 源站分类 | 类型 | 圆角 | 基底 | 主色 | 关键词 | 规格 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [`hero-fullscreen`](../styles/hero-fullscreen.md) | 全屏英雄区布局 / Fullscreen Hero | 表现 | 布局结构 | 全圆 | 深 | `#ffffff` | 全屏、英雄区、大图、视频 | 13 KB · 40 条 |
| [`cinematic-video-hero`](../styles/cinematic-video-hero.md) | 电影视频首屏 / Cinematic Video Hero | 表现 | 视觉风格 | 12px | 深 | `#05060A` | 电影感、视频背景、首屏、循环 | 12 KB · 28 条 |
| [`immersive-photo`](../styles/immersive-photo.md) | 沉浸摄影 / Immersive Photo | 表现 | 视觉风格 | 16px | 深 | `#0C0D10` | 沉浸、摄影、全幅、大图 | 13 KB · 30 条 |
| [`full-page-scroll`](../styles/full-page-scroll.md) | 全屏滚动布局 / Full Page Scroll | 表现 | 布局结构 | 全圆 | 深 | `#000000` | 全屏、滚动、沉浸式、场景 | 15 KB · 35 条 |
| [`parallax-sections`](../styles/parallax-sections.md) | 视差滚动 / Parallax Sections | 现代 | 布局结构 | 16px | 深 | `#1e3a5f` | 视差、滚动、深度、层次 | 10 KB · 27 条 |
| [`scrollytelling`](../styles/scrollytelling.md) | 滚动叙事 / Scrollytelling | 表现 | 布局结构 | 6px | 深 | `#0E1116` | 滚动叙事、数据故事、步进、揭示 | 13 KB · 28 条 |
| [`split-screen`](../styles/split-screen.md) | 分屏布局 / Split Screen | 现代 | 布局结构 | 直角 | 深 | `#0f0f0f` | 分屏、对比、左右布局、对称 | 12 KB · 27 条 |
| [`oversized-typography`](../styles/oversized-typography.md) | 超大字体排版 / Oversized Typography | 表现 | 视觉风格 | 直角 | 浅 | `#0A0A0A` | 超大字体、巨字排版、作品集、fluid typography | 11 KB · 28 条 |
| [`kinetic-typography`](../styles/kinetic-typography.md) | 动力学排印 / Kinetic Typography | 表现 | 视觉风格 | 直角 | 深 | `#0B0B0C` | 动态排印、可变字体、文字动画、跑马灯 | 14 KB · 24 条 |
| [`f-pattern-layout`](../styles/f-pattern-layout.md) | F型布局 / F-Pattern Layout | 现代 | 布局结构 | 8px | 浅 | `#1a1a2e` | F型、眼动、内容优先、扫描 | 10 KB · 20 条 |
| [`z-pattern-layout`](../styles/z-pattern-layout.md) | Z型布局 / Z-Pattern Layout | 现代 | 布局结构 | 12px | 浅 | `#0f172a` | Z型、着陆页、营销、视觉引导 | 10 KB · 20 条 |

## 本组逐条明细

下文每条：源站摘要与元数据来自 StyleKit 目录；完整设计 tokens、Do/Don't、AI 规则、组件示例与提示词在上表「规格」列所指的 `styles/slug.md`，本组共 11 条。

## `hero-fullscreen` 全屏英雄区布局 / Fullscreen Hero

- 类型：布局结构｜源站分类：表现
- 配色：primary `#ffffff`｜secondary `#000000`｜accent `#ff6b6b` `#4ecdc4` `#ffe66d` `#6c5ce7`
- 摘要：以全屏大图或视频为背景的英雄区布局，通过震撼的视觉效果抓住注意力，适合品牌展示、产品发布、活动宣传。
- English: A hero section layout with fullscreen images or video backgrounds that captures attention through stunning visuals, ideal for brand showcases, product launches, and event promotions.
- 关键词：全屏、英雄区、大图、视频、品牌、震撼
- 可搭配：`glassmorphism`、`modern-gradient`、`cyberpunk-neon`、`minimalist-flat`、`dark-mode`
- 素材：[规格](../styles/hero-fullscreen.md)｜[CSS 变量](../registry/hero-fullscreen.json)｜[封面](../../assets/covers/hero-fullscreen.svg)
- 源页面：https://www.stylekit.top/zh/styles/hero-fullscreen

## `cinematic-video-hero` 电影视频首屏 / Cinematic Video Hero

- 类型：视觉风格｜源站分类：表现
- 标签：dark-theme
- 配色：primary `#05060A`｜secondary `#F3EFE8`｜accent `#E4C063` `#141821` `#9AA6B8`
- 摘要：以短循环视频开场的电影级首屏。海报帧先出作 LCP，视频进视口才静音自动播、无缝循环；文字压可读性遮罩，暗场调色营造预告片般的沉浸开场。
- English: A cinematic opener led by a short looping video. A poster frame paints first as the LCP; the muted video autoplays and loops only in view; dark grading builds a trailer-like immersive entrance.
- 关键词：电影感、视频背景、首屏、循环、海报帧、预告片
- 素材：[规格](../styles/cinematic-video-hero.md)｜[CSS 变量](../registry/cinematic-video-hero.json)｜[封面](../../assets/covers/cinematic-video-hero.svg)
- 源页面：https://www.stylekit.top/zh/styles/cinematic-video-hero

## `immersive-photo` 沉浸摄影 / Immersive Photo

- 类型：视觉风格｜源站分类：表现
- 标签：dark-theme
- 配色：primary `#0C0D10`｜secondary `#F4F1EA`｜accent `#E8B04B` `#1A1C22` `#B8BCC4`
- 摘要：摄影即界面。全幅大图铺满视口，文字压在可读性遮罩上浮起；缓慢的 Ken Burns 推拉让静照呼吸，模糊占位先行、真图渐显。图是内容不是背景。
- English: Photography is the interface. Full-bleed images fill the viewport with text over readability scrims; a slow Ken Burns drift lets stills breathe, a blur-up placeholder loads first and the real frame fades in.
- 关键词：沉浸、摄影、全幅、大图、遮罩、Ken Burns
- 素材：[规格](../styles/immersive-photo.md)｜[CSS 变量](../registry/immersive-photo.json)｜[封面](../../assets/covers/immersive-photo.svg)
- 源页面：https://www.stylekit.top/zh/styles/immersive-photo

## `full-page-scroll` 全屏滚动布局 / Full Page Scroll

- 类型：布局结构｜源站分类：表现
- 配色：primary `#000000`｜secondary `#ffffff`｜accent `#6366f1` `#ec4899` `#14b8a6` `#f59e0b`
- 摘要：每一屏占满整个视口的沉浸式滚动体验，通过滚动切换完整场景，适合品牌故事、产品介绍、作品集展示。
- English: Immersive scrolling experience where each screen fills the entire viewport, switching complete scenes on scroll. Ideal for brand stories, product introductions, and portfolio showcases.
- 关键词：全屏、滚动、沉浸式、场景、品牌、故事
- 可搭配：`glassmorphism`、`modern-gradient`、`cyberpunk-neon`、`minimalist-flat`、`geometric-bold`
- 素材：[规格](../styles/full-page-scroll.md)｜[CSS 变量](../registry/full-page-scroll.json)｜[封面](../../assets/covers/full-page-scroll.svg)
- 源页面：https://www.stylekit.top/zh/styles/full-page-scroll

## `parallax-sections` 视差滚动 / Parallax Sections

- 类型：布局结构｜源站分类：现代
- 标签：responsive
- 配色：primary `#1e3a5f`｜secondary `#f8fafc`｜accent `#3b82f6` `#93c5fd` `#0ea5e9`
- 摘要：通过固定背景和滚动内容创造深度视差效果的沉浸式布局，每个全屏区块都有独立的背景层。
- English: An immersive layout creating depth parallax effects through fixed backgrounds and scrolling content, with each full-screen section having its own background layer. Ideal for brand stories, product showcases, and immersive experience pages.
- 关键词：视差、滚动、深度、层次、沉浸、固定背景、全屏
- 可搭配：`hero-fullscreen`、`full-page-scroll`、`editorial`、`modern-gradient`
- 素材：[规格](../styles/parallax-sections.md)｜[CSS 变量](../registry/parallax-sections.json)｜[封面](../../assets/covers/parallax-sections.svg)
- 源页面：https://www.stylekit.top/zh/styles/parallax-sections

## `scrollytelling` 滚动叙事 / Scrollytelling

- 类型：布局结构｜源站分类：表现
- 标签：dark-theme
- 配色：primary `#0E1116`｜secondary `#F7F5F0`｜accent `#2F6FED` `#E8503A` `#1C2530`
- 摘要：滚动就是叙事进度条。sticky 画布钉在视口，文字步骤划过时触发画布状态切换——数字跳动、图形变形、图层点亮，信息随阅读进度一帧帧揭示，像数据长报道。
- English: Scrolling is the narrative timeline. A sticky canvas pins to the viewport while text steps trigger discrete state changes — numbers count, shapes morph, layers light up, revealing the story frame by frame like a data feature.
- 关键词：滚动叙事、数据故事、步进、揭示、长报道、sticky
- 素材：[规格](../styles/scrollytelling.md)｜[CSS 变量](../registry/scrollytelling.json)｜[封面](../../assets/covers/scrollytelling.svg)
- 源页面：https://www.stylekit.top/zh/styles/scrollytelling

## `split-screen` 分屏布局 / Split Screen

- 类型：布局结构｜源站分类：现代
- 标签：responsive
- 配色：primary `#0f0f0f`｜secondary `#ffffff`｜accent `#ff4757` `#2ed573` `#1e90ff` `#ffa502`
- 摘要：左右对称或不对称的分屏布局，通过对比和平衡创造视觉张力，常用于产品展示、品牌故事、比较页面。
- English: Symmetric or asymmetric split-screen layout creating visual tension through contrast and balance. Commonly used for product showcases, brand stories, and comparison pages.
- 关键词：分屏、对比、左右布局、对称、品牌、展示
- 可搭配：`neo-brutalist`、`minimalist-flat`、`editorial`、`modern-gradient`、`geometric-bold`
- 素材：[规格](../styles/split-screen.md)｜[CSS 变量](../registry/split-screen.json)｜[封面](../../assets/covers/split-screen.svg)
- 源页面：https://www.stylekit.top/zh/styles/split-screen

## `oversized-typography` 超大字体排版 / Oversized Typography

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast
- 配色：primary `#0A0A0A`｜secondary `#FAFAF8`｜accent `#FF4D00` `#71717A` `#E4E4E7` `#18181B`
- 摘要：2026 年作品集网站头号趋势——文字即布局。姓名与标题以视口级 fluid clamp() 巨字充当 hero 和视觉主体，图像退居次要，黑白底色配唯一国际橙强调。
- English: The defining portfolio trend of 2026: type IS the layout. Names and headlines become viewport-scale heroes via fluid clamp() sizing, imagery recedes to accents, and a single international orange cuts through near-black on warm white.
- 关键词：超大字体、巨字排版、作品集、fluid typography、clamp、marquee
- 素材：[规格](../styles/oversized-typography.md)｜[CSS 变量](../registry/oversized-typography.json)｜[封面](../../assets/covers/oversized-typography.svg)
- 源页面：https://www.stylekit.top/zh/styles/oversized-typography

## `kinetic-typography` 动力学排印 / Kinetic Typography

- 类型：视觉风格｜源站分类：表现
- 配色：primary `#0B0B0C`｜secondary `#F4F1EB`｜accent `#FF4D00` `#141416` `#8A857B`
- 摘要：文字即界面的动态排印风格。墨黑舞台上，可变字体的字重与字宽成为动画本体：逐字登场、字重呼吸、滚动速度拉伸字宽，唯一的信号橙负责指路。
- English: Type is the interface. On an ink-black stage the variable font itself becomes the animation: staggered mask entrances, breathing weights, scroll-stretched widths — and one signal orange.
- 关键词：动态排印、可变字体、文字动画、跑马灯、动效
- 素材：[规格](../styles/kinetic-typography.md)｜[CSS 变量](../registry/kinetic-typography.json)｜[封面](../../assets/covers/kinetic-typography.svg)
- 源页面：https://www.stylekit.top/zh/styles/kinetic-typography

## `f-pattern-layout` F型布局 / F-Pattern Layout

- 类型：布局结构｜源站分类：现代
- 标签：responsive
- 配色：primary `#1a1a2e`｜secondary `#f8f9fa`｜accent `#e63946` `#457b9d` `#2a9d8f` `#e9c46a`
- 摘要：基于眼动追踪研究的F型扫描布局，用户视线从左上角开始，沿顶部水平扫描后向下移动，适合内容密集型页面、博客文章和新闻列表。
- English: An F-pattern scanning layout based on eye-tracking research, where the user's gaze starts from the top-left, scans horizontally across the top, then moves downward, ideal for content-heavy pages, blog posts, and news listings.
- 关键词：F型、眼动、内容优先、扫描、阅读、博客、新闻
- 可搭配：`editorial`、`corporate-clean`、`minimalist-flat`、`notion-style`、`swiss-style`
- 素材：[规格](../styles/f-pattern-layout.md)｜[CSS 变量](../registry/f-pattern-layout.json)｜[封面](../../assets/covers/f-pattern-layout.svg)
- 源页面：https://www.stylekit.top/zh/styles/f-pattern-layout

## `z-pattern-layout` Z型布局 / Z-Pattern Layout

- 类型：布局结构｜源站分类：现代
- 标签：responsive
- 配色：primary `#0f172a`｜secondary `#ffffff`｜accent `#6366f1` `#06b6d4` `#f59e0b` `#ec4899`
- 摘要：基于眼动追踪的Z型扫描布局，视线从左上到右上，斜穿到左下再到右下，形成Z字路径。适合着陆页、营销页面和简洁信息展示。
- English: A Z-pattern scanning layout based on eye-tracking, where the gaze moves from top-left to top-right, diagonally to bottom-left, then to bottom-right, forming a Z-path. Ideal for landing pages, marketing pages, and concise information displays.
- 关键词：Z型、着陆页、营销、视觉引导、CTA、扫描路径
- 可搭配：`modern-gradient`、`apple-style`、`stripe-style`、`minimalist-flat`、`corporate-clean`
- 素材：[规格](../styles/z-pattern-layout.md)｜[CSS 变量](../registry/z-pattern-layout.json)｜[封面](../../assets/covers/z-pattern-layout.svg)
- 源页面：https://www.stylekit.top/zh/styles/z-pattern-layout
