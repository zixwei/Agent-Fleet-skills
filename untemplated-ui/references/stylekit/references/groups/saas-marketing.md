# 官网与 SaaS 营销页 `saas-marketing`

面向客户的产品介绍、定价与信任建立；通常需要明确的字体级别与一个主色。

整组对比图：[assets/sheets/saas-marketing.jpg](../../assets/sheets/saas-marketing.jpg)——本组 15 条风格的封面拼图；部分封面内自带关键数值，可先看图再决定读哪条。

先按下面的表筛出 1-2 条候选，再打开对应 `styles/slug.md` 读完整约束。列的含义：

- 圆角：该条 `registry/slug.json` 的 `radius`，从 `0`（直角）到全圆。
- 基底：`light.background` 的明度，>=45% 记为浅；该条 light 与 dark 变量相同时只算一套底色。
- 主色：源站目录的 `colors.primary`。
- 关键词：源站目录 `keywords` 的前 4 个，完整列表见下方每条。
- 规格：`styles/slug.md` 体积 / 规则条目数（`Do's`、`Don'ts`、`AI Rules` 与全部约束区块的条目合计；数值越高约束越细，越要逐条照做）。

| slug | 名称 | 源站分类 | 类型 | 圆角 | 基底 | 主色 | 关键词 | 规格 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [`corporate-clean`](../styles/corporate-clean.md) | 企业简洁风 / Corporate Clean | 极简 | 视觉风格 | 8px | 浅 | `#1e40af` | 企业、专业、简洁、B2B | 13 KB · 39 条 |
| [`stripe-style`](../styles/stripe-style.md) | Stripe 风格 / Stripe Style | 现代 | 视觉风格 | 8px | 浅 | `#635bff` | Stripe、金融、支付、SaaS | 12 KB · 34 条 |
| [`minimalist-flat`](../styles/minimalist-flat.md) | 极简扁平风 / Minimalist Flat | 极简 | 视觉风格 | 直角 | 浅 | `#000000` | 极简、扁平、无阴影、作品集 | 14 KB · 17 条 |
| [`monochrome`](../styles/monochrome.md) | 单色极简 / Monochrome | 极简 | 视觉风格 | 2px | 浅 | `#111111` | 单色、黑白、灰阶、极简 | 8 KB · 23 条 |
| [`swiss-style`](../styles/swiss-style.md) | 瑞士国际风格 / Swiss International | 现代 | 视觉风格 | 直角 | 浅 | `#000000` | 瑞士、国际主义、网格、Helvetica | 11 KB · 33 条 |
| [`modern-gradient`](../styles/modern-gradient.md) | 现代渐变风 / Modern Gradient | 表现 | 视觉风格 | 16px | 深 | `#8b5cf6` | 渐变、现代、活力、创业 | 10 KB · 37 条 |
| [`shader-gradient`](../styles/shader-gradient.md) | 着色器渐变 / Shader Gradient | 现代 | 视觉风格 | 16px | 深 | `#08090D` | shader、webgl、gradient、mesh gradient | 15 KB · 30 条 |
| [`neon-gradient`](../styles/neon-gradient.md) | 霓虹渐变 / Neon Gradient | 表现 | 视觉风格 | 16px | 深 | `#a855f7` | 霓虹、渐变、深色、发光 | 13 KB · 23 条 |
| [`liquid-glass`](../styles/liquid-glass.md) | Apple 流动玻璃 / Apple Liquid Glass | 现代 | 视觉风格 | 24px | 浅 | `rgba(255, 255, 255, 0.1)` | Apple、Liquid Glass、流动玻璃、彩虹边缘 | 19 KB · 41 条 |
| [`glassmorphism`](../styles/glassmorphism.md) | 玻璃拟态 / Glassmorphism | 现代 | 视觉风格 | 24px | 浅 | `rgba(255, 255, 255, 0.25)` | 毛玻璃、透明、模糊、现代 | 22 KB · 19 条 |
| [`bento-grid`](../styles/bento-grid.md) | 便当盒布局 / Bento Grid | 现代 | 布局结构 | 16px | 浅 | `#18181b` | 网格、卡片、不规则、作品集 | 11 KB · 40 条 |
| [`launch-keynote`](../styles/launch-keynote.md) | 发布会主题 / Launch Keynote | 现代 | 视觉风格 | 16px | 深 | `#000000` | keynote、apple、product launch、scroll scrub | 14 KB · 19 条 |
| [`apple-style`](../styles/apple-style.md) | Apple 风格 / Apple Style | 极简 | 视觉风格 | 16px | 浅 | `#000000` | Apple、极简、高端、科技 | 10 KB · 26 条 |
| [`marble-luxury`](../styles/marble-luxury.md) | 大理石奢华 / Marble Luxury | 现代 | 视觉风格 | 直角 | 浅 | `#1a1a1a` | 大理石、奢华、金色、高端 | 12 KB · 36 条 |
| [`particle`](../styles/particle.md) | 粒子系统 / Particle System | 现代 | 视觉风格 | 12px | 深 | `#0a0e1a` | particles、network、connections、floating | 11 KB · 35 条 |

## 本组逐条明细

下文每条：源站摘要与元数据来自 StyleKit 目录；完整设计 tokens、Do/Don't、AI 规则、组件示例与提示词在上表「规格」列所指的 `styles/slug.md`，本组共 15 条。

## `corporate-clean` 企业简洁风 / Corporate Clean

- 类型：视觉风格｜源站分类：极简
- 配色：primary `#1e40af`｜secondary `#f8fafc`｜accent `#3b82f6` `#64748b` `#10b981`
- 摘要：专业简洁的企业风格，强调可读性、一致性和信任感。适合B2B SaaS、企业官网、后台管理系统。
- English: Professional and clean enterprise style emphasizing readability, consistency and trustworthiness. Ideal for B2B SaaS, corporate websites, and admin dashboards.
- 关键词：企业、专业、简洁、B2B、SaaS、后台、Dashboard
- 素材：[规格](../styles/corporate-clean.md)｜[CSS 变量](../registry/corporate-clean.json)｜[封面](../../assets/covers/corporate-clean.svg)
- 源页面：https://www.stylekit.top/zh/styles/corporate-clean

## `stripe-style` Stripe 风格 / Stripe Style

- 类型：视觉风格｜源站分类：现代
- 标签：brand-inspired
- 配色：primary `#635bff`｜secondary `#0a2540`｜accent `#00d4ff` `#7a73ff` `#80e9ff`
- 摘要：精致专业的金融科技风格，以 Stripe 紫为主色调，配合渐变网格背景、精致卡片阴影和流畅动画，适合支付产品和开发者工具。
- English: A refined and professional fintech style featuring Stripe purple as the primary color, complemented by gradient grid backgrounds, elegant card shadows, and smooth animations, ideal for payment products and developer tools.
- 关键词：Stripe、金融、支付、SaaS、开发者、专业、科技
- 素材：[规格](../styles/stripe-style.md)｜[CSS 变量](../registry/stripe-style.json)｜[封面](../../assets/covers/stripe-style.svg)
- 源页面：https://www.stylekit.top/zh/styles/stripe-style

## `minimalist-flat` 极简扁平风 / Minimalist Flat

- 类型：视觉风格｜源站分类：极简
- 配色：primary `#000000`｜secondary `#ffffff`｜accent `#ff3366` `#00d4aa` `#ffcc00`
- 摘要：极致简约的扁平设计，无阴影无渐变，通过颜色和留白创造层次。适合作品集、创意机构、艺术网站。
- English: Ultra-minimal flat design with no shadows or gradients, creating hierarchy through color and whitespace. Ideal for portfolios, creative agencies, and art websites.
- 关键词：极简、扁平、无阴影、作品集、创意、艺术
- 素材：[规格](../styles/minimalist-flat.md)｜[CSS 变量](../registry/minimalist-flat.json)｜[封面](../../assets/covers/minimalist-flat.svg)
- 源页面：https://www.stylekit.top/zh/styles/minimalist-flat

## `monochrome` 单色极简 / Monochrome

- 类型：视觉风格｜源站分类：极简
- 标签：high-contrast
- 配色：primary `#111111`｜secondary `#fafafa`｜accent `#666666` `#999999` `#cccccc`
- 摘要：纯黑白灰的极致单色设计，通过精确的灰阶层次、字重对比和负空间构建视觉层次，不依赖任何色彩即达到高级感。适合摄影、建筑和高端品牌。
- English: An ultimate monochrome design in pure black, white, and gray, building visual hierarchy through precise grayscale levels, font-weight contrast, and negative space without relying on any color. Ideal for photography, architecture, and premium brands.
- 关键词：单色、黑白、灰阶、极简、无色彩、高级感、摄影、建筑
- 素材：[规格](../styles/monochrome.md)｜[CSS 变量](../registry/monochrome.json)｜[封面](../../assets/covers/monochrome.svg)
- 源页面：https://www.stylekit.top/zh/styles/monochrome

## `swiss-style` 瑞士国际风格 / Swiss International

- 类型：视觉风格｜源站分类：现代
- 标签：geometric
- 配色：primary `#000000`｜secondary `#ffffff`｜accent `#ff0000` `#0057b8` `#ffcc00`
- 摘要：源于瑞士的理性主义设计风格，强调网格系统、无衬线字体、清晰层次和客观信息传达，是现代平面设计的基石。
- English: A rationalist design style originating from Switzerland, emphasizing grid systems, sans-serif typography, clear hierarchy, and objective information delivery -- a cornerstone of modern graphic design.
- 关键词：瑞士、国际主义、网格、Helvetica、理性、排版、极简
- 素材：[规格](../styles/swiss-style.md)｜[CSS 变量](../registry/swiss-style.json)｜[封面](../../assets/covers/swiss-style.svg)
- 源页面：https://www.stylekit.top/zh/styles/swiss-style

## `modern-gradient` 现代渐变风 / Modern Gradient

- 类型：视觉风格｜源站分类：表现
- 标签：colorful、gradient
- 配色：primary `#8b5cf6`｜secondary `#1e1b4b`｜accent `#06b6d4` `#ec4899` `#f59e0b`
- 摘要：充满活力的现代渐变风格，多彩渐变背景、玻璃质感卡片、动态光影效果。适合创业公司、数字产品、活动页面。
- English: Vibrant modern gradient style with colorful gradient backgrounds, glass-textured cards, and dynamic lighting effects. Ideal for startups, digital products, and event pages.
- 关键词：渐变、现代、活力、创业、数字、动态、科技感
- 素材：[规格](../styles/modern-gradient.md)｜[CSS 变量](../registry/modern-gradient.json)｜[封面](../../assets/covers/modern-gradient.svg)
- 源页面：https://www.stylekit.top/zh/styles/modern-gradient

## `shader-gradient` 着色器渐变 / Shader Gradient

- 类型：视觉风格｜源站分类：现代
- 配色：primary `#08090D`｜secondary `#EDEEF2`｜accent `#7C5CFF` `#22D3EE` `#F472B6`
- 摘要：以实时 WebGL 片元着色器驱动的流动网格渐变作背景的高端 SaaS 美学。近黑画布上一层缓慢呼吸的虹彩渐变场，冻毛玻璃内容面板悬浮其上，干净现代无衬线配一支明亮强调色——Stripe / Linear / Vercel 首屏的活体渐变。
- English: A premium SaaS aesthetic built on a real-time WebGL fragment-shader mesh gradient. A slowly breathing iridescent field flows across a near-black canvas while frosted-glass panels float above it, paired with a clean modern sans and a single bright accent - the living-gradient look of Stripe, Linear, and Vercel heroes.
- 关键词：shader、webgl、gradient、mesh gradient、fragment shader、living background、iridescent、着色器、渐变、流体渐变、网格渐变、首屏背景、高端 SaaS
- 素材：[规格](../styles/shader-gradient.md)｜[CSS 变量](../registry/shader-gradient.json)｜[封面](../../assets/covers/shader-gradient.svg)
- 源页面：https://www.stylekit.top/zh/styles/shader-gradient

## `neon-gradient` 霓虹渐变 / Neon Gradient

- 类型：视觉风格｜源站分类：表现
- 标签：dark-theme、gradient
- 配色：primary `#a855f7`｜secondary `#0f0a1e`｜accent `#f472b6` `#22d3ee` `#a3e635` `#fbbf24` `#fb7185`
- 摘要：深色背景上的鲜艳渐变卡片，配合粗彩色边框和霓虹发光效果，适合科技产品、SaaS 着陆页、年轻化品牌。
- English: Vivid gradient cards on dark backgrounds with thick colored borders and neon glow effects. Ideal for tech products, SaaS landing pages, and youth-oriented brands.
- 关键词：霓虹、渐变、深色、发光、科技、SaaS、年轻化
- 素材：[规格](../styles/neon-gradient.md)｜[CSS 变量](../registry/neon-gradient.json)｜[封面](../../assets/covers/neon-gradient.svg)
- 源页面：https://www.stylekit.top/zh/styles/neon-gradient

## `liquid-glass` Apple 流动玻璃 / Apple Liquid Glass

- 类型：视觉风格｜源站分类：现代
- 标签：brand-inspired
- 配色：primary `rgba(255, 255, 255, 0.1)`｜secondary `rgba(255, 255, 255, 0.15)`｜accent `#ff6b6b` `#4ecdc4` `#a855f7` `#007AFF` `#FF2D55`
- 摘要：Apple WWDC 2025 发布的全新设计语言，通过 SVG 折射滤镜、彩虹边缘光晕、流体形变动画和多层玻璃堆叠，创造出超越传统毛玻璃的有机流动视觉体验。
- English: Apple's revolutionary design language from WWDC 2025, creating an organic, fluid visual experience beyond traditional frosted glass through SVG refraction filters, rainbow edge halos, fluid morphing animations, and multi-layer glass stacking.
- 关键词：Apple、Liquid Glass、流动玻璃、彩虹边缘、折射、多层堆叠、WWDC 2025
- 素材：[规格](../styles/liquid-glass.md)｜[CSS 变量](../registry/liquid-glass.json)｜[封面](../../assets/covers/liquid-glass.svg)
- 源页面：https://www.stylekit.top/zh/styles/liquid-glass

## `glassmorphism` 玻璃拟态 / Glassmorphism

- 类型：视觉风格｜源站分类：现代
- 标签：glassmorphic
- 配色：primary `rgba(255, 255, 255, 0.25)`｜secondary `rgba(255, 255, 255, 0.18)`｜accent `#667eea` `#764ba2` `#f093fb` `#f5576c`
- 摘要：半透明毛玻璃效果，通过 backdrop-blur 模糊背景、柔和边框和微妙阴影，创造现代感十足的层叠界面。
- English: Premium frosted glass inspired by Apple Liquid Glass. High gaussian blur, saturation boost, multi-layer inner glow and chromatic edges create the sensation of light flowing through real glass.
- 关键词：毛玻璃、透明、模糊、现代、层叠
- 素材：[规格](../styles/glassmorphism.md)｜[CSS 变量](../registry/glassmorphism.json)｜[封面](../../assets/covers/glassmorphism.svg)
- 源页面：https://www.stylekit.top/zh/styles/glassmorphism

## `bento-grid` 便当盒布局 / Bento Grid

- 类型：布局结构｜源站分类：现代
- 标签：responsive
- 配色：primary `#18181b`｜secondary `#fafafa`｜accent `#3b82f6` `#8b5cf6` `#ec4899` `#f97316`
- 摘要：灵感源于日式便当盒的不规则网格布局，通过大小不一的卡片组合创造视觉层次，常用于作品集和产品展示。
- English: Irregular grid layout inspired by Japanese bento boxes, creating visual hierarchy through varied card sizes. Commonly used for portfolios and product showcases.
- 关键词：网格、卡片、不规则、作品集、现代
- 可搭配：`glassmorphism`、`neo-brutalist`、`editorial`、`neumorphism`
- 素材：[规格](../styles/bento-grid.md)｜[CSS 变量](../registry/bento-grid.json)｜[封面](../../assets/covers/bento-grid.svg)
- 源页面：https://www.stylekit.top/zh/styles/bento-grid

## `launch-keynote` 发布会主题 / Launch Keynote

- 类型：视觉风格｜源站分类：现代
- 配色：primary `#000000`｜secondary `#F5F5F7`｜accent `#2997FF` `#1D1D1F` `#86868B`
- 摘要：苹果发布会式的产品揭幕美学：纯黑舞台、发光产品、超大紧字距标题、唯一电蓝强调。招牌技法是滚动逐帧序列——一个 sticky 画布随滚动播放预渲染的产品动画，一屏一产品一句话，像万亿市值的产品页。
- English: An Apple-keynote product-reveal aesthetic: a pitch-black stage, luminous product imagery, huge tight-tracking headlines and one electric-blue accent. The signature is a scroll-scrubbed frame sequence - a sticky canvas plays a pre-rendered product animation as you scroll, one product and one message per viewport, like a trillion-dollar product page.
- 关键词：keynote、apple、product launch、scroll scrub、frame sequence、发布会、产品发布、滚动逐帧、揭幕、纯黑舞台
- 素材：[规格](../styles/launch-keynote.md)｜[CSS 变量](../registry/launch-keynote.json)｜[封面](../../assets/covers/launch-keynote.svg)
- 源页面：https://www.stylekit.top/zh/styles/launch-keynote

## `apple-style` Apple 风格 / Apple Style

- 类型：视觉风格｜源站分类：极简
- 标签：brand-inspired
- 配色：primary `#000000`｜secondary `#f5f5f7`｜accent `#0071e3` `#34c759` `#ff3b30`
- 摘要：极致简约的高端设计风格，大量留白、精致圆角、微妙阴影和 SF Pro 风格字体，传达高端科技产品的品质感。
- English: An ultra-minimalist premium design style with generous whitespace, refined border radii, subtle shadows, and SF Pro-style typography, conveying the quality feel of high-end tech products.
- 关键词：Apple、极简、高端、科技、产品、留白、精致
- 素材：[规格](../styles/apple-style.md)｜[CSS 变量](../registry/apple-style.json)｜[封面](../../assets/covers/apple-style.svg)
- 源页面：https://www.stylekit.top/zh/styles/apple-style

## `marble-luxury` 大理石奢华 / Marble Luxury

- 类型：视觉风格｜源站分类：现代
- 配色：primary `#1a1a1a`｜secondary `#f8f6f3`｜accent `#c9a96e` `#8a7968` `#e8e0d6`
- 摘要：大理石纹理与金色装饰的高端设计风格，白色大理石质感背景、金色线条分隔、黑色文字。适合奢侈品牌、酒店。
- English: High-end design style with marble textures and gold accents, featuring white marble-textured backgrounds, gold line separators, and black text. Ideal for luxury brands, hotels, and premium real estate.
- 关键词：大理石、奢华、金色、高端、纹理、精致、品牌
- 素材：[规格](../styles/marble-luxury.md)｜[CSS 变量](../registry/marble-luxury.json)｜[封面](../../assets/covers/marble-luxury.svg)
- 源页面：https://www.stylekit.top/zh/styles/marble-luxury

## `particle` 粒子系统 / Particle System

- 类型：视觉风格｜源站分类：现代
- 标签：dark-theme
- 配色：primary `#0a0e1a`｜secondary `#0f1419`｜accent `#e0e8ff` `#64c8ff` `#64ffc8` `#a78bfa`
- 摘要：深色科技背景上漂浮的粒子网络，以连线、脉冲和轨迹营造数据流动感。适合科技公司、数据可视化、创意作品集。
- English: A floating particle network on deep dark tech backgrounds, using connection lines, pulses, and trails to create a sense of data flow. Ideal for tech companies, data visualization, and creative portfolios.
- 关键词：particles、network、connections、floating、tech、nodes、constellation
- 素材：[规格](../styles/particle.md)｜[CSS 变量](../registry/particle.json)｜[封面](../../assets/covers/particle.svg)
- 源页面：https://www.stylekit.top/zh/styles/particle
