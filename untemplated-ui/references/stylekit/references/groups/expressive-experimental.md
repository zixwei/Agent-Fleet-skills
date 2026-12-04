# 表现主义与实验风格 `expressive-experimental`

强对比、强个性，适合作为差异化的界面主张；误用会降低可读性。

整组对比图：[assets/sheets/expressive-experimental.jpg](../../assets/sheets/expressive-experimental.jpg)——本组 17 条风格的封面拼图；部分封面内自带关键数值，可先看图再决定读哪条。

先按下面的表筛出 1-2 条候选，再打开对应 `styles/slug.md` 读完整约束。列的含义：

- 圆角：该条 `registry/slug.json` 的 `radius`，从 `0`（直角）到全圆。
- 基底：`light.background` 的明度，>=45% 记为浅；该条 light 与 dark 变量相同时只算一套底色。
- 主色：源站目录的 `colors.primary`。
- 关键词：源站目录 `keywords` 的前 4 个，完整列表见下方每条。
- 规格：`styles/slug.md` 体积 / 规则条目数（`Do's`、`Don'ts`、`AI Rules` 与全部约束区块的条目合计；数值越高约束越细，越要逐条照做）。

| slug | 名称 | 源站分类 | 类型 | 圆角 | 基底 | 主色 | 关键词 | 规格 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [`neo-brutalist`](../styles/neo-brutalist.md) | 新野兽派 / Neo-Brutalist | 表现 | 视觉风格 | 直角 | 浅 | `#000000` | 粗边框、硬阴影、无圆角、高对比 | 16 KB · 23 条 |
| [`neo-brutalist-soft`](../styles/neo-brutalist-soft.md) | 柔和野兽派 / Neo-Brutalist Soft | 表现 | 视觉风格 | 直角 | 浅 | `#1a1a1a` | 柔和野兽派、温和对比、浅色阴影、细边框 | 10 KB · 32 条 |
| [`neo-brutalist-playful`](../styles/neo-brutalist-playful.md) | 俏皮野兽派 / Neo-Brutalist Playful | 表现 | 视觉风格 | 直角 | 浅 | `#000000` | 俏皮野兽派、多彩、倾斜元素、年轻化 | 11 KB · 21 条 |
| [`anti-design`](../styles/anti-design.md) | 反设计 / Anti-Design | 表现 | 视觉风格 | 直角 | 浅 | `#000000` | brutalism、anti-design、raw、experimental | 11 KB · 40 条 |
| [`brutalist-web`](../styles/brutalist-web.md) | 网页粗野主义 / Brutalist Web | 极简 | 视觉风格 | 直角 | 浅 | `#000000` | 粗野主义、原始、低保真、系统字体 | 13 KB · 48 条 |
| [`maximalism`](../styles/maximalism.md) | 极繁主义 / Maximalism | 表现 | 视觉风格 | 2px | 深 | `#d4145a` | 极繁、华丽、层叠、混搭 | 14 KB · 34 条 |
| [`glitch-art`](../styles/glitch-art.md) | 故障艺术风 / Glitch Art | 表现 | 视觉风格 | 直角 | 深 | `#00ffff` | 故障、像素、RGB分离、扫描线 | 15 KB · 24 条 |
| [`broadcast-glitch`](../styles/broadcast-glitch.md) | 故障广播 / Broadcast Glitch | 复古 | 视觉风格 | 直角 | 深 | `#0B0B0E` | 故障艺术、故障广播、CRT、扫描线 | 15 KB · 20 条 |
| [`acid-graphics`](../styles/acid-graphics.md) | 酸性平面设计 / Acid Graphics | 表现 | 视觉风格 | 直角 | 深 | `#39ff14` | 酸性、迷幻、荧光、扭曲 | 11 KB · 37 条 |
| [`surrealism`](../styles/surrealism.md) | 超现实主义风 / Surrealism | 表现 | 视觉风格 | 16px | 浅 | `#1a1a3e` | 超现实、梦境、潜意识、达利 | 11 KB · 31 条 |
| [`holographic`](../styles/holographic.md) | 全息渐变 / Holographic | 表现 | 视觉风格 | 16px | 深 | `#a855f7` | holographic、iridescent、rainbow、prismatic | 11 KB · 45 条 |
| [`dopamine-design`](../styles/dopamine-design.md) | 多巴胺设计 / Dopamine Design | 表现 | 视觉风格 | 24px | 浅 | `#ff006e` | 多巴胺、高饱和、霓虹、快乐 | 11 KB · 14 条 |
| [`cubism`](../styles/cubism.md) | 立体主义 / Cubism | 表现 | 视觉风格 | 2px | 浅 | `#5c4033` | 立体主义、毕加索、几何、碎片 | 11 KB · 34 条 |
| [`graffiti-street`](../styles/graffiti-street.md) | 涂鸦街头 / Graffiti Street | 表现 | 视觉风格 | 直角 | 深 | `#ff2d55` | 涂鸦、街头、喷漆、撞色 | 12 KB · 34 条 |
| [`pastel-goth`](../styles/pastel-goth.md) | 粉彩哥特 / Pastel Goth | 表现 | 视觉风格 | 12px | 深 | `#2d1b3d` | 粉彩哥特、柔暗、糖果色、骷髅 | 11 KB · 38 条 |
| [`pop-art`](../styles/pop-art.md) | 波普艺术 / Pop Art | 表现 | 视觉风格 | 8px | 浅 | `#ff0066` | 波普艺术、半调网点、大胆色彩、流行文化 | 12 KB · 47 条 |
| [`kinetic-constructivism`](../styles/kinetic-constructivism.md) | 动力学构成主义 / Kinetic Constructivism | 表现 | 视觉风格 | 直角 | 浅 | `#EFE9DC` | 构成主义、会动的构成主义、动态几何、机械运动 | 17 KB · 29 条 |

## 本组逐条明细

下文每条：源站摘要与元数据来自 StyleKit 目录；完整设计 tokens、Do/Don't、AI 规则、组件示例与提示词在上表「规格」列所指的 `styles/slug.md`，本组共 17 条。

## `neo-brutalist` 新野兽派 / Neo-Brutalist

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast
- 配色：primary `#000000`｜secondary `#ffffff`｜accent `#ff006e` `#ccff00` `#00d9ff` `#ff9500`
- 摘要：大胆的黑色粗边框、硬边缘阴影、无圆角、高对比度配色。源于建筑野兽派，强调功能与原始美学。包含经典、柔和、俏皮三种变体。
- English: Bold black thick borders, hard-edge shadows, no rounded corners, high-contrast color schemes. Inspired by architectural Brutalism, emphasizing function and raw aesthetics.
- 关键词：粗边框、硬阴影、无圆角、高对比、功能主义、柔和野兽派、俏皮野兽派
- 素材：[规格](../styles/neo-brutalist.md)｜[CSS 变量](../registry/neo-brutalist.json)｜[封面](../../assets/covers/neo-brutalist.svg)
- 源页面：https://www.stylekit.top/zh/styles/neo-brutalist

## `neo-brutalist-soft` 柔和野兽派 / Neo-Brutalist Soft

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast
- 配色：primary `#1a1a1a`｜secondary `#f5f5f5`｜accent `#f472b6` `#a3e635` `#38bdf8` `#fbbf24`
- 摘要：Neo-Brutalist 的温和版本。保留硬边缘阴影和无圆角特性，但使用更柔和的配色、较细的边框和更温和的对比度。
- English: A gentler version of Neo-Brutalist. Retains hard-edge shadows and no-rounded-corner characteristics, but uses softer colors, thinner borders, and milder contrast.
- 关键词：柔和野兽派、温和对比、浅色阴影、细边框、淡彩
- 素材：[规格](../styles/neo-brutalist-soft.md)｜[CSS 变量](../registry/neo-brutalist-soft.json)｜[封面](../../assets/covers/neo-brutalist-soft.svg)
- 源页面：https://www.stylekit.top/zh/styles/neo-brutalist-soft

## `neo-brutalist-playful` 俏皮野兽派 / Neo-Brutalist Playful

- 类型：视觉风格｜源站分类：表现
- 标签：colorful
- 配色：primary `#000000`｜secondary `#ffffff`｜accent `#ff6b6b` `#4ecdc4` `#ffe66d` `#95e1d3` `#f38181`
- 摘要：Neo-Brutalist 的活泼版本。保留核心特征，加入更多色彩、旋转倾斜元素和有趣的微交互，适合年轻化品牌。
- English: A lively version of Neo-Brutalist. Retains core characteristics while adding more colors, rotated/tilted elements, icon decorations, and playful micro-interactions -- ideal for youth-oriented brands.
- 关键词：俏皮野兽派、多彩、倾斜元素、年轻化
- 素材：[规格](../styles/neo-brutalist-playful.md)｜[CSS 变量](../registry/neo-brutalist-playful.json)｜[封面](../../assets/covers/neo-brutalist-playful.svg)
- 源页面：https://www.stylekit.top/zh/styles/neo-brutalist-playful

## `anti-design` 反设计 / Anti-Design

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast
- 配色：primary `#000000`｜secondary `#FFFFFF`｜accent `#FF0000` `#0000FF` `#FFFF00` `#FF00FF` `#00FFFF` `#00FF00`
- 摘要：故意打破传统UI规范的粗野主义实验风格，极粗边框、高饱和色彩、不规则排版和刻意的不协调感。源自朋克精神与实验艺术，拒绝装饰、强调原始信息传达。
- English: An experimental brutalist style that deliberately breaks traditional UI conventions, with ultra-thick borders, high-saturation colors, and irregular typography.
- 关键词：brutalism、anti-design、raw、experimental、bold、punk、rebellious
- 素材：[规格](../styles/anti-design.md)｜[CSS 变量](../registry/anti-design.json)｜[封面](../../assets/covers/anti-design.svg)
- 源页面：https://www.stylekit.top/zh/styles/anti-design

## `brutalist-web` 网页粗野主义 / Brutalist Web

- 类型：视觉风格｜源站分类：极简
- 标签：retro、high-contrast
- 配色：primary `#000000`｜secondary `#ffffff`｜accent `#0000ff` `#ff0000` `#008000`
- 摘要：90年代早期互联网的原始美学回归，系统字体、无样式链接、裸露的HTML结构感和刻意的低保真。以最少的装饰传达最直接的内容，是对过度设计的反思。
- English: A return to the raw HTML aesthetics of the early 90s internet, with system fonts, blue underlined links, pure white backgrounds, and zero decoration -- content over form.
- 关键词：粗野主义、原始、低保真、系统字体、90年代、反设计、内容优先
- 素材：[规格](../styles/brutalist-web.md)｜[CSS 变量](../registry/brutalist-web.json)｜[封面](../../assets/covers/brutalist-web.svg)
- 源页面：https://www.stylekit.top/zh/styles/brutalist-web

## `maximalism` 极繁主义 / Maximalism

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、colorful、texture-heavy
- 配色：primary `#d4145a`｜secondary `#1a0a2e`｜accent `#ffbe0b` `#3a86ff` `#8338ec` `#06d6a0`
- 摘要：极繁主义设计——更多就是更多。层叠图案、混搭字体、饱和色彩、装饰性边框。拥抱丰富、华丽和视觉冲击。
- English: Maximalist design -- more is more. Layered patterns, mixed fonts, saturated colors, and decorative borders. A stark contrast to minimalism, embracing richness, opulence, and visual impact.
- 关键词：极繁、华丽、层叠、混搭、饱和、装饰、丰富
- 素材：[规格](../styles/maximalism.md)｜[CSS 变量](../registry/maximalism.json)｜[封面](../../assets/covers/maximalism.svg)
- 源页面：https://www.stylekit.top/zh/styles/maximalism

## `glitch-art` 故障艺术风 / Glitch Art

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast
- 配色：primary `#00ffff`｜secondary `#0a0a0a`｜accent `#ff00ff` `#ffff00` `#ffffff`
- 摘要：数字故障美学风格，通过像素错位、RGB色彩分离、扫描线和数字损坏效果，呈现赛博朋克式的视觉冲击和数据腐蚀质感。
- English: An avant-garde cyberpunk aesthetic that embraces digital errors, severe chromatic aberration, and jarring screen-tearing effects.
- 关键词：故障、像素、RGB分离、扫描线、数字损坏、错位、glitch
- 素材：[规格](../styles/glitch-art.md)｜[CSS 变量](../registry/glitch-art.json)｜[封面](../../assets/covers/glitch-art.svg)
- 源页面：https://www.stylekit.top/zh/styles/glitch-art

## `broadcast-glitch` 故障广播 / Broadcast Glitch

- 类型：视觉风格｜源站分类：复古
- 标签：retro、dark-theme、high-contrast、texture-heavy
- 配色：primary `#0B0B0E`｜secondary `#EDEDED`｜accent `#FF2E4C` `#00E5D8` `#F5E000`
- 摘要：老电视信号的动态包装。CRT 黑底上，扫描线滚动、RGB 通道红青错位抖动、SMPTE 测试卡彩条横扫、画面偶尔跳帧位移。90 年代电视台呼号与 VHS 故障艺术的复兴，不是合成波日落。
- English: The motion packaging of a dying broadcast signal. On CRT black: crawling scanlines, red-cyan channel jitter, SMPTE color bars and stepped glitch jumps. A revival of 90s TV idents and VHS glitch, not a synthwave sunset.
- 关键词：故障艺术、故障广播、CRT、扫描线、MG动画
- 素材：[规格](../styles/broadcast-glitch.md)｜[CSS 变量](../registry/broadcast-glitch.json)｜[封面](../../assets/covers/broadcast-glitch.svg)
- 源页面：https://www.stylekit.top/zh/styles/broadcast-glitch

## `acid-graphics` 酸性平面设计 / Acid Graphics

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、colorful
- 配色：primary `#39ff14`｜secondary `#0a0a0a`｜accent `#e6ff00` `#a020f0` `#ff6ec7`
- 摘要：高饱和度荧光色彩、扭曲字体、液态流动形态和迷幻视觉。源于锐舞文化和地下俱乐部美学，以强烈的视觉冲击力呈现反叛与实验精神。
- English: High-saturation fluorescent colors, distorted typography, liquid flowing forms, and psychedelic visuals. Rooted in rave culture and underground club aesthetics, presenting rebellion and experimentation through intense visual impact.
- 关键词：酸性、迷幻、荧光、扭曲、液态、锐舞
- 素材：[规格](../styles/acid-graphics.md)｜[CSS 变量](../registry/acid-graphics.json)｜[封面](../../assets/covers/acid-graphics.svg)
- 源页面：https://www.stylekit.top/zh/styles/acid-graphics

## `surrealism` 超现实主义风 / Surrealism

- 类型：视觉风格｜源站分类：表现
- 标签：retro、hand-drawn
- 配色：primary `#1a1a3e`｜secondary `#f0ece4`｜accent `#d4a574` `#c38d94` `#7b68a8`
- 摘要：灵感源自超现实主义艺术运动的设计风格，融合梦境与现实、扭曲空间、不合逻辑的并置和潜意识意象，创造奇幻神秘的视觉体验。
- English: Inspired by surrealist masters like Dali -- dreamlike scene compositions, illogical spatial relationships, melting and morphing forms, and unexpected color combinations create a mysterious and captivating visual experience.
- 关键词：超现实、梦境、潜意识、达利、马格里特、奇幻
- 素材：[规格](../styles/surrealism.md)｜[CSS 变量](../registry/surrealism.json)｜[封面](../../assets/covers/surrealism.svg)
- 源页面：https://www.stylekit.top/zh/styles/surrealism

## `holographic` 全息渐变 / Holographic

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、dark-theme、colorful、gradient
- 配色：primary `#a855f7`｜secondary `#0a0a1f`｜accent `#ff0080` `#ffd700` `#00d4ff` `#00ff88` `#6366f1`
- 摘要：彩虹光谱虹彩渐变美学，模拟全息投影的棱镜折射与动态光效，营造超凡脱俗的虹彩体验。
- English: Rainbow spectrum iridescent gradient aesthetics simulating holographic prismatic refraction and dynamic light effects for an otherworldly iridescent experience.
- 关键词：holographic、iridescent、rainbow、prismatic、gradient、spectrum、foil、全息、虹彩、棱镜
- 素材：[规格](../styles/holographic.md)｜[CSS 变量](../registry/holographic.json)｜[封面](../../assets/covers/holographic.svg)
- 源页面：https://www.stylekit.top/zh/styles/holographic

## `dopamine-design` 多巴胺设计 / Dopamine Design

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、colorful
- 配色：primary `#ff006e`｜secondary `#8338ec`｜accent `#ffbe0b` `#3a86ff` `#06d6a0` `#fb5607`
- 摘要：高饱和度霓虹配色、大胆排版、充满能量感的视觉冲击力。2025-2026 年度设计趋势，用色彩直接刺激多巴胺分泌。
- English: A high-energy visual style built from saturated neon colors and bold typography. A defining 2025-2026 design trend that uses color to create an immediate sense of joy and excitement.
- 关键词：多巴胺、高饱和、霓虹、快乐、大胆、能量
- 素材：[规格](../styles/dopamine-design.md)｜[CSS 变量](../registry/dopamine-design.json)｜[封面](../../assets/covers/dopamine-design.svg)
- 源页面：https://www.stylekit.top/zh/styles/dopamine-design

## `cubism` 立体主义 / Cubism

- 类型：视觉风格｜源站分类：表现
- 标签：retro
- 配色：primary `#5c4033`｜secondary `#e8dcc8`｜accent `#8b7355` `#3d5c6e` `#9b3d25`
- 摘要：毕加索和布拉克的立体主义运动，几何碎片化构图、多视角叠加、棱角分明的形状与沉稳的大地色调。
- English: The Cubism movement of Picasso and Braque, featuring geometric fragmented compositions, multi-perspective overlays, angular shapes, and subdued earth-tone palettes.
- 关键词：立体主义、毕加索、几何、碎片、多视角、棱角、大地色
- 素材：[规格](../styles/cubism.md)｜[CSS 变量](../registry/cubism.json)｜[封面](../../assets/covers/cubism.svg)
- 源页面：https://www.stylekit.top/zh/styles/cubism

## `graffiti-street` 涂鸦街头 / Graffiti Street

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、texture-heavy
- 配色：primary `#ff2d55`｜secondary `#1c1c1e`｜accent `#00e5ff` `#ffea00` `#b620e0` `#ff6d00`
- 摘要：街头涂鸦艺术风格，喷漆质感、大胆的撞色、手写体标签、砖墙背景。都市文化与反叛精神的视觉表达。
- English: Street graffiti art style with spray-paint textures, bold clashing colors, hand-lettered tags, and brick-wall backgrounds. A visual expression of urban culture and rebellious spirit.
- 关键词：涂鸦、街头、喷漆、撞色、都市、反叛、标签
- 素材：[规格](../styles/graffiti-street.md)｜[CSS 变量](../registry/graffiti-street.json)｜[封面](../../assets/covers/graffiti-street.svg)
- 源页面：https://www.stylekit.top/zh/styles/graffiti-street

## `pastel-goth` 粉彩哥特 / Pastel Goth

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、dark-theme
- 配色：primary `#2d1b3d`｜secondary `#1a1225`｜accent `#d4a5e3` `#7ec8c8` `#f5a5b8` `#b8a5f5`
- 摘要：柔暗美学与糖果色的独特融合，粉紫粉蓝等柔和色彩搭配骷髅、十字架等暗系元素。暗色背景+粉彩高亮。
- English: A unique fusion of dark aesthetics and candy colors, pairing soft hues like pastel purple and pastel blue with gothic elements such as skulls and crosses. Dark backgrounds with pastel highlights.
- 关键词：粉彩哥特、柔暗、糖果色、骷髅、十字架、暗色、粉紫
- 素材：[规格](../styles/pastel-goth.md)｜[CSS 变量](../registry/pastel-goth.json)｜[封面](../../assets/covers/pastel-goth.svg)
- 源页面：https://www.stylekit.top/zh/styles/pastel-goth

## `pop-art` 波普艺术 / Pop Art

- 类型：视觉风格｜源站分类：表现
- 标签：retro、high-contrast、colorful
- 配色：primary `#ff0066`｜secondary `#ffff00`｜accent `#00ccff` `#ff6600` `#cc00ff`
- 摘要：安迪沃霍尔式的大胆色彩和半调网点，源自60年代流行文化，高对比度、重复图案和漫画风格的视觉冲击。
- English: Bold and vivid Pop Art style inspired by Andy Warhol and Roy Lichtenstein. Thick black outlines, halftone Ben-Day dots, comic-style speech bubbles, and highly saturated color blocks. Ideal for creative brands, pop culture, and art showcases.
- 关键词：波普艺术、半调网点、大胆色彩、流行文化、漫画风格、沃霍尔
- 素材：[规格](../styles/pop-art.md)｜[CSS 变量](../registry/pop-art.json)｜[封面](../../assets/covers/pop-art.svg)
- 源页面：https://www.stylekit.top/zh/styles/pop-art

## `kinetic-constructivism` 动力学构成主义 / Kinetic Constructivism

- 类型：视觉风格｜源站分类：表现
- 标签：geometric、high-contrast、colorful
- 配色：primary `#EFE9DC`｜secondary `#17130E`｜accent `#E0231B` `#1C4A87` `#F4B301`
- 摘要：会动的构成主义。米白纸面上，红、蓝、黄的实色几何——圆、三角、方与粗对角线——沿轴线做机械运动：圆盘公转、三角钟摆、方块行进。
- English: Constructivism set in motion. On bone-white paper, solid geometric primitives in red, blue and yellow are engineered to move: discs orbit, triangles swing, squares march.
- 关键词：构成主义、会动的构成主义、动态几何、机械运动、MG动画
- 素材：[规格](../styles/kinetic-constructivism.md)｜[CSS 变量](../registry/kinetic-constructivism.json)｜[封面](../../assets/covers/kinetic-constructivism.svg)
- 源页面：https://www.stylekit.top/zh/styles/kinetic-constructivism
