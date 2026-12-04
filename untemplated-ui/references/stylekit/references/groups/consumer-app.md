# 消费级应用界面 `consumer-app`

高频使用的友好界面；状态颜色清晰、圆角与柔和阴影为主要语言。

整组对比图：[assets/sheets/consumer-app.jpg](../../assets/sheets/consumer-app.jpg)——本组 9 条风格的封面拼图；部分封面内自带关键数值，可先看图再决定读哪条。

先按下面的表筛出 1-2 条候选，再打开对应 `styles/slug.md` 读完整约束。列的含义：

- 圆角：该条 `registry/slug.json` 的 `radius`，从 `0`（直角）到全圆。
- 基底：`light.background` 的明度，>=45% 记为浅；该条 light 与 dark 变量相同时只算一套底色。
- 主色：源站目录的 `colors.primary`。
- 关键词：源站目录 `keywords` 的前 4 个，完整列表见下方每条。
- 规格：`styles/slug.md` 体积 / 规则条目数（`Do's`、`Don'ts`、`AI Rules` 与全部约束区块的条目合计；数值越高约束越细，越要逐条照做）。

| slug | 名称 | 源站分类 | 类型 | 圆角 | 基底 | 主色 | 关键词 | 规格 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [`soft-ui`](../styles/soft-ui.md) | 柔和界面风 / Soft UI | 现代 | 视觉风格 | 16px | 浅 | `#6366f1` | 柔和、圆润、友好、消费类 | 9 KB · 36 条 |
| [`claymorphism`](../styles/claymorphism.md) | 粘土拟态 / Claymorphism | 现代 | 视觉风格 | 24px | 浅 | `#f8b4d9` | 粘土、3D、可爱、柔软 | 13 KB · 31 条 |
| [`pastel-ui`](../styles/pastel-ui.md) | 粉彩应用风 / Pastel App UI | 现代 | 视觉风格 | 8px | 浅 | `#66508f` | 粉彩、手机应用、社区、柔和 | 5 KB · 29 条 |
| [`kawaii-minimal`](../styles/kawaii-minimal.md) | 可爱极简 / Kawaii Minimal | 极简 | 视觉风格 | 16px | 浅 | `#F9A8D4` | 可爱、极简、粉彩、圆润 | 10 KB · 34 条 |
| [`soft-utility`](../styles/soft-utility.md) | 柔和工具风 / Soft Utility | 现代 | 视觉风格 | 8px | 浅 | `#2d5b63` | 工具应用、手机应用、效率、状态色 | 5 KB · 30 条 |
| [`korean-minimal`](../styles/korean-minimal.md) | 韩式极简 / Korean Minimal | 极简 | 视觉风格 | 16px | 浅 | `#3d4a5c` | 韩式、极简、K-beauty、留白 | 11 KB · 34 条 |
| [`material-design`](../styles/material-design.md) | 材料设计 / Material Design | 现代 | 视觉风格 | 6px | 浅 | `#6200ee` | Material、Google、层次、动效 | 12 KB · 30 条 |
| [`fluent-design`](../styles/fluent-design.md) | 流利设计 / Fluent Design | 现代 | 视觉风格 | 8px | 浅 | `#0078d4` | Fluent、微软、亚克力、Reveal | 13 KB · 36 条 |
| [`neumorphism`](../styles/neumorphism.md) | 新拟物派 / Neumorphism | 现代 | 视觉风格 | 12px | 浅 | `#e0e5ec` | 立体感、双重阴影、柔和、浅色系 | 15 KB · 26 条 |

## 本组逐条明细

下文每条：源站摘要与元数据来自 StyleKit 目录；完整设计 tokens、Do/Don't、AI 规则、组件示例与提示词在上表「规格」列所指的 `styles/slug.md`，本组共 9 条。

## `soft-ui` 柔和界面风 / Soft UI

- 类型：视觉风格｜源站分类：现代
- 配色：primary `#6366f1`｜secondary `#f1f5f9`｜accent `#ec4899` `#10b981` `#f59e0b`
- 摘要：温和友好的界面风格，柔和的阴影、圆润的边角、低饱和度的配色。适合消费类应用、社交产品、生活服务类 App。
- English: Gentle and friendly interface style with soft shadows, rounded corners, and low-saturation colors. Ideal for consumer apps, social products, and lifestyle service apps.
- 关键词：柔和、圆润、友好、消费类、App、社交、生活服务
- 素材：[规格](../styles/soft-ui.md)｜[CSS 变量](../registry/soft-ui.json)｜[封面](../../assets/covers/soft-ui.svg)
- 源页面：https://www.stylekit.top/zh/styles/soft-ui

## `claymorphism` 粘土拟态 / Claymorphism

- 类型：视觉风格｜源站分类：现代
- 标签：glassmorphic
- 配色：primary `#f8b4d9`｜secondary `#fef3c7`｜accent `#a7f3d0` `#c4b5fd` `#fcd34d`
- 摘要：柔软的粘土质感设计，通过超大圆角、内外阴影组合和柔和渐变，创造出可爱的 3D 立体效果，适合儿童应用和趣味产品。
- English: A soft clay-textured design that creates adorable 3D effects through extra-large border radii, combined inner and outer shadows, and gentle gradients, ideal for children's apps and playful products.
- 关键词：粘土、3D、可爱、柔软、圆润、儿童、趣味
- 素材：[规格](../styles/claymorphism.md)｜[CSS 变量](../registry/claymorphism.json)｜[封面](../../assets/covers/claymorphism.svg)
- 源页面：https://www.stylekit.top/zh/styles/claymorphism

## `pastel-ui` 粉彩应用风 / Pastel App UI

- 类型：视觉风格｜源站分类：现代
- 标签：responsive、colorful
- 配色：primary `#66508f`｜secondary `#fff8f0`｜accent `#d9c7ff` `#cbefdf` `#ffe49a` `#ffb5a7`
- 摘要：为手机应用设计的温柔粉彩界面，以暖奶油底色、淡紫、薄荷绿和珊瑚色建立轻松但清晰的社区与内容体验。
- English: A mobile-first pastel interface for community and content apps, using warm cream, lilac, mint, butter yellow, and coral to create a friendly but legible experience.
- 关键词：粉彩、手机应用、社区、柔和、高可读性、圆角卡片、快捷反馈
- 素材：[规格](../styles/pastel-ui.md)｜[CSS 变量](../registry/pastel-ui.json)｜[封面](../../assets/covers/pastel-ui.svg)
- 源页面：https://www.stylekit.top/zh/styles/pastel-ui

## `kawaii-minimal` 可爱极简 / Kawaii Minimal

- 类型：视觉风格｜源站分类：极简
- 配色：primary `#F9A8D4`｜secondary `#FFF7ED`｜accent `#A78BFA` `#67E8F9` `#FDE68A`
- 摘要：融合日系可爱文化与极简设计的温柔风格。柔和的粉彩色系、圆润形状、轻盈留白和细腻的微交互，适合生活方式应用、儿童产品和创意工具。
- English: A gentle style blending Japanese kawaii culture with minimalist design. Soft pastel palettes, rounded shapes, airy whitespace, and delicate micro-interactions, ideal for lifestyle apps, children's products, and creative tools.
- 关键词：可爱、极简、粉彩、圆润、温柔、日系、卡哇伊
- 素材：[规格](../styles/kawaii-minimal.md)｜[CSS 变量](../registry/kawaii-minimal.json)｜[封面](../../assets/covers/kawaii-minimal.svg)
- 源页面：https://www.stylekit.top/zh/styles/kawaii-minimal

## `soft-utility` 柔和工具风 / Soft Utility

- 类型：视觉风格｜源站分类：现代
- 标签：responsive、high-contrast
- 配色：primary `#2d5b63`｜secondary `#f4f8f6`｜accent `#a9d8cc` `#f3c98b` `#e6b7b0` `#b8c9ed`
- 摘要：面向高频使用的手机工具 App，使用浅色背景、清晰状态色和柔和层级，在效率与亲和力之间取得平衡。
- English: A soft utility style for frequently used mobile tools, balancing efficiency and warmth with calm surfaces, clear state colors, and friendly hierarchy.
- 关键词：工具应用、手机应用、效率、状态色、柔和层级、高频使用
- 素材：[规格](../styles/soft-utility.md)｜[CSS 变量](../registry/soft-utility.json)｜[封面](../../assets/covers/soft-utility.svg)
- 源页面：https://www.stylekit.top/zh/styles/soft-utility

## `korean-minimal` 韩式极简 / Korean Minimal

- 类型：视觉风格｜源站分类：极简
- 配色：primary `#3d4a5c`｜secondary `#faf9f7`｜accent `#d4a5a5` `#a8c5b8` `#e8d4b8`
- 摘要：韩国极简设计美学，受K-beauty和韩国建筑影响。柔和的粉彩色调、大量留白、精致的圆角和克制的装饰。
- English: Korean minimalist design aesthetic influenced by K-beauty and Korean architecture. Soft pastel tones, generous whitespace, refined rounded corners, and restrained ornamentation.
- 关键词：韩式、极简、K-beauty、留白、粉彩、克制、精致
- 素材：[规格](../styles/korean-minimal.md)｜[CSS 变量](../registry/korean-minimal.json)｜[封面](../../assets/covers/korean-minimal.svg)
- 源页面：https://www.stylekit.top/zh/styles/korean-minimal

## `material-design` 材料设计 / Material Design

- 类型：视觉风格｜源站分类：现代
- 标签：brand-inspired
- 配色：primary `#6200ee`｜secondary `#03dac6`｜accent `#ff0266` `#ffde03` `#00c853`
- 摘要：Google 推出的设计系统，基于纸张和墨水的隐喻，强调层次、动效、大胆色彩和响应式交互，是现代移动端设计的标准。
- English: Google's design system based on the metaphor of paper and ink, emphasizing hierarchy, motion, bold colors, and responsive interactions -- the standard for modern mobile design.
- 关键词：Material、Google、层次、动效、海拔、涟漪、卡片
- 素材：[规格](../styles/material-design.md)｜[CSS 变量](../registry/material-design.json)｜[封面](../../assets/covers/material-design.svg)
- 源页面：https://www.stylekit.top/zh/styles/material-design

## `fluent-design` 流利设计 / Fluent Design

- 类型：视觉风格｜源站分类：现代
- 标签：brand-inspired、glassmorphic
- 配色：primary `#0078d4`｜secondary `#106ebe`｜accent `#ffb900` `#e81123` `#00cc6a`
- 摘要：微软推出的设计系统，融合了光效、深度、动效、材质和缩放五大元素，打造自然直观的跨平台体验。
- English: Microsoft's design system integrating five key elements -- light, depth, motion, material, and scale -- to create natural and intuitive cross-platform experiences.
- 关键词：Fluent、微软、亚克力、Reveal、光效、深度、动效
- 素材：[规格](../styles/fluent-design.md)｜[CSS 变量](../registry/fluent-design.json)｜[封面](../../assets/covers/fluent-design.svg)
- 源页面：https://www.stylekit.top/zh/styles/fluent-design

## `neumorphism` 新拟物派 / Neumorphism

- 类型：视觉风格｜源站分类：现代
- 配色：primary `#e0e5ec`｜secondary `#d1d9e6`｜accent `#6d5dfc` `#ff6b6b` `#4ecdc4` `#ffe66d`
- 摘要：柔和的内凹外凸立体效果，通过双重阴影模拟光源，浅色背景配同色系元素，营造精致的立体感。
- English: Soft concave and convex 3D effects using dual shadows to simulate light sources. Light backgrounds with same-tone elements create a refined sense of depth.
- 关键词：立体感、双重阴影、柔和、浅色系、内凹外凸
- 素材：[规格](../styles/neumorphism.md)｜[CSS 变量](../registry/neumorphism.json)｜[封面](../../assets/covers/neumorphism.svg)
- 源页面：https://www.stylekit.top/zh/styles/neumorphism
