# 手绘与手作质感 `handcrafted`

模拟纸、笔、颜料等真实材料的触感；边缘不规则是风格特征而非缺陷。

整组对比图：[assets/sheets/handcrafted.jpg](../../assets/sheets/handcrafted.jpg)——本组 7 条风格的封面拼图；部分封面内自带关键数值，可先看图再决定读哪条。

先按下面的表筛出 1-2 条候选，再打开对应 `styles/slug.md` 读完整约束。列的含义：

- 圆角：该条 `registry/slug.json` 的 `radius`，从 `0`（直角）到全圆。
- 基底：`light.background` 的明度，>=45% 记为浅；该条 light 与 dark 变量相同时只算一套底色。
- 主色：源站目录的 `colors.primary`。
- 关键词：源站目录 `keywords` 的前 4 个，完整列表见下方每条。
- 规格：`styles/slug.md` 体积 / 规则条目数（`Do's`、`Don'ts`、`AI Rules` 与全部约束区块的条目合计；数值越高约束越细，越要逐条照做）。

| slug | 名称 | 源站分类 | 类型 | 圆角 | 基底 | 主色 | 关键词 | 规格 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [`sketch-style`](../styles/sketch-style.md) | 铅笔手绘风 / Sketch Style | 表现 | 视觉风格 | 2px | 浅 | `#2c2c2c` | 手绘、铅笔、素描、纸张 | 11 KB · 32 条 |
| [`watercolor-style`](../styles/watercolor-style.md) | 水彩画风 / Watercolor Style | 表现 | 视觉风格 | 8px | 浅 | `#4a6fa5` | 水彩、渐变、柔和、纸张 | 11 KB · 27 条 |
| [`watercolor-art`](../styles/watercolor-art.md) | 水彩艺术风 / Watercolor Art | 表现 | 视觉风格 | 16px | 浅 | `#d4a0a0` | 水彩、晕染、透明、纸张 | 12 KB · 32 条 |
| [`hand-drawn-doodle`](../styles/hand-drawn-doodle.md) | 手绘涂鸦风 / Hand-Drawn Doodle | 表现 | 视觉风格 | 2px | 浅 | `#2c2c2c` | 手绘、涂鸦、插画、不规则 | 12 KB · 33 条 |
| [`paper-craft`](../styles/paper-craft.md) | 纸艺手作 / Paper Craft | 表现 | 视觉风格 | 12px | 浅 | `#e85d75` | 纸艺、剪纸、手作、层叠 | 12 KB · 49 条 |
| [`comic-style`](../styles/comic-style.md) | 漫画风格 / Comic Style | 表现 | 视觉风格 | 8px | 浅 | `#1a1a1a` | 漫画、manga、网点、对话气泡 | 12 KB · 34 条 |
| [`collage-art`](../styles/collage-art.md) | 拼贴艺术风 / Collage Art | 表现 | 视觉风格 | 直角 | 浅 | `#2d2d2d` | 拼贴、剪贴、混合材质、多层 | 15 KB · 36 条 |

## 本组逐条明细

下文每条：源站摘要与元数据来自 StyleKit 目录；完整设计 tokens、Do/Don't、AI 规则、组件示例与提示词在上表「规格」列所指的 `styles/slug.md`，本组共 7 条。

## `sketch-style` 铅笔手绘风 / Sketch Style

- 类型：视觉风格｜源站分类：表现
- 标签：retro、hand-drawn
- 配色：primary `#2c2c2c`｜secondary `#f5f0e8`｜accent `#e74c3c` `#3498db` `#27ae60` `#f39c12`
- 摘要：模拟铅笔手绘的设计风格，不规则线条边框、纸张纹理背景、手写字体感、素描阴影和涂鸦装饰，传达亲切温暖的手工质感。
- English: A design style simulating pencil hand-drawing, with irregular line borders, paper texture backgrounds, handwritten font feel, sketch shadows, and doodle decorations, conveying a warm and approachable handcrafted texture.
- 关键词：手绘、铅笔、素描、纸张、手写、涂鸦、不规则
- 素材：[规格](../styles/sketch-style.md)｜[CSS 变量](../registry/sketch-style.json)｜[封面](../../assets/covers/sketch-style.svg)
- 源页面：https://www.stylekit.top/zh/styles/sketch-style

## `watercolor-style` 水彩画风 / Watercolor Style

- 类型：视觉风格｜源站分类：表现
- 标签：hand-drawn
- 配色：primary `#4a6fa5`｜secondary `#faf8f5`｜accent `#e8a87c` `#85cdca` `#c38d94` `#d4a373`
- 摘要：灵感源自水彩画的设计风格，柔和的颜色渐变、模糊的边缘效果、纸张质感背景和流动的色彩扩散，传递艺术感与诗意。
- English: A design style inspired by watercolor painting, featuring soft color gradients, blurred edge effects, paper texture backgrounds, and flowing color diffusion, conveying artistry and poetry.
- 关键词：水彩、渐变、柔和、纸张、艺术、流动、诗意
- 素材：[规格](../styles/watercolor-style.md)｜[CSS 变量](../registry/watercolor-style.json)｜[封面](../../assets/covers/watercolor-style.svg)
- 源页面：https://www.stylekit.top/zh/styles/watercolor-style

## `watercolor-art` 水彩艺术风 / Watercolor Art

- 类型：视觉风格｜源站分类：表现
- 标签：hand-drawn
- 配色：primary `#d4a0a0`｜secondary `#faf8f5`｜accent `#87ceeb` `#98d8c8` `#c3b1e1`
- 摘要：真实水彩画美学，柔和的水彩晕染、透明度叠加、纸张质感和艺术笔触，营造出如同水彩画作般的精致视觉体验。
- English: Authentic watercolor aesthetics with organic bleeding edges, pigment pooling effects, paper texture overlays, and botanical watercolor accents, creating a natural and organic visual experience reminiscent of hand-painted watercolors.
- 关键词：水彩、晕染、透明、纸张、艺术、笔触、留白
- 素材：[规格](../styles/watercolor-art.md)｜[CSS 变量](../registry/watercolor-art.json)｜[封面](../../assets/covers/watercolor-art.svg)
- 源页面：https://www.stylekit.top/zh/styles/watercolor-art

## `hand-drawn-doodle` 手绘涂鸦风 / Hand-Drawn Doodle

- 类型：视觉风格｜源站分类：表现
- 标签：hand-drawn
- 配色：primary `#2c2c2c`｜secondary `#fffef5`｜accent `#ff6b6b` `#4ecdc4` `#ffd93d`
- 摘要：手绘线条、涂鸦插画、不规则形状和手写字体。像在笔记本上随手画出的设计，充满创意和趣味性，传达温暖亲切的手工感。
- English: Hand-drawn lines, doodle illustrations, irregular shapes, and handwritten fonts. Like designs casually sketched in a notebook -- full of creativity and fun, conveying a warm and approachable handmade feel.
- 关键词：手绘、涂鸦、插画、不规则、手写、创意
- 素材：[规格](../styles/hand-drawn-doodle.md)｜[CSS 变量](../registry/hand-drawn-doodle.json)｜[封面](../../assets/covers/hand-drawn-doodle.svg)
- 源页面：https://www.stylekit.top/zh/styles/hand-drawn-doodle

## `paper-craft` 纸艺手作 / Paper Craft

- 类型：视觉风格｜源站分类：表现
- 标签：hand-drawn
- 配色：primary `#e85d75`｜secondary `#fdf6ee`｜accent `#5cb8a5` `#f5c040` `#6b7fb5`
- 摘要：纸艺与剪纸风格，层叠纸张效果、柔和阴影暗示深度、手作质感边缘。适合儿童品牌、教育产品、创意工作室。
- English: Paper craft and paper-cut style with layered paper effects, soft shadows suggesting depth, and handmade textured edges. Ideal for children's brands, educational products, and creative studios.
- 关键词：纸艺、剪纸、手作、层叠、阴影、创意、质感
- 素材：[规格](../styles/paper-craft.md)｜[CSS 变量](../registry/paper-craft.json)｜[封面](../../assets/covers/paper-craft.svg)
- 源页面：https://www.stylekit.top/zh/styles/paper-craft

## `comic-style` 漫画风格 / Comic Style

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、hand-drawn
- 配色：primary `#1a1a1a`｜secondary `#ffffff`｜accent `#ff3333` `#ffcc00` `#3366ff` `#33cc33`
- 摘要：灵感源自漫画书和日式漫画的设计风格，浓重的墨线边框、网点填充、对话气泡、动作线和分镜面板布局，充满故事感和视觉冲击力。
- English: A design style inspired by comic books and manga, featuring heavy ink-line borders, halftone fills, speech bubbles, action lines, and panel layouts, full of narrative and visual impact.
- 关键词：漫画、manga、网点、对话气泡、分镜、动作线、墨线
- 素材：[规格](../styles/comic-style.md)｜[CSS 变量](../registry/comic-style.json)｜[封面](../../assets/covers/comic-style.svg)
- 源页面：https://www.stylekit.top/zh/styles/comic-style

## `collage-art` 拼贴艺术风 / Collage Art

- 类型：视觉风格｜源站分类：表现
- 标签：retro、hand-drawn、texture-heavy
- 配色：primary `#2d2d2d`｜secondary `#f5f0e8`｜accent `#e74c3c` `#3498db` `#f39c12` `#9b59b6`
- 摘要：杂志拼贴和混合材料美学，纸片剪切、多层叠加、撕纸边缘和混搭字体，营造充满创意和手工感的视觉冲击。
- English: Magazine collage and mixed-media aesthetics with paper cutouts, multi-layer stacking, torn paper edges, and mixed typography, creating a visually impactful handcrafted creative experience.
- 关键词：拼贴、剪贴、混合材质、多层、杂志、撕纸、混搭
- 素材：[规格](../styles/collage-art.md)｜[CSS 变量](../registry/collage-art.json)｜[封面](../../assets/covers/collage-art.svg)
- 源页面：https://www.stylekit.top/zh/styles/collage-art
