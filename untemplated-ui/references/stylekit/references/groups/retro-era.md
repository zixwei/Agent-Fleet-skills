# 复古与年代风格 `retro-era`

特定年代或流派的完整视觉语言；细节约束强，适合主题性产品。

整组对比图：[assets/sheets/retro-era.jpg](../../assets/sheets/retro-era.jpg)——本组 21 条风格的封面拼图；部分封面内自带关键数值，可先看图再决定读哪条。

先按下面的表筛出 1-2 条候选，再打开对应 `styles/slug.md` 读完整约束。列的含义：

- 圆角：该条 `registry/slug.json` 的 `radius`，从 `0`（直角）到全圆。
- 基底：`light.background` 的明度，>=45% 记为浅；该条 light 与 dark 变量相同时只算一套底色。
- 主色：源站目录的 `colors.primary`。
- 关键词：源站目录 `keywords` 的前 4 个，完整列表见下方每条。
- 规格：`styles/slug.md` 体积 / 规则条目数（`Do's`、`Don'ts`、`AI Rules` 与全部约束区块的条目合计；数值越高约束越细，越要逐条照做）。

| slug | 名称 | 源站分类 | 类型 | 圆角 | 基底 | 主色 | 关键词 | 规格 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [`retro-vintage`](../styles/retro-vintage.md) | 复古怀旧风 / Retro Vintage | 复古 | 视觉风格 | 直角 | 浅 | `#8b4513` | 复古、怀旧、老式、手工 | 11 KB · 43 条 |
| [`vaporwave`](../styles/vaporwave.md) | 霓虹复古 / Neon Retro | 复古 | 视觉风格 | 12px | 深 | `#ff71ce` | 蒸汽波、复古未来、霓虹、80年代 | 15 KB · 19 条 |
| [`synthwave`](../styles/synthwave.md) | 合成波 / Synthwave | 复古 | 视觉风格 | 8px | 深 | `#ff00ff` | 合成波、80年代、霓虹、复古未来 | 11 KB · 31 条 |
| [`outrun`](../styles/outrun.md) | Outrun 复古未来 / Outrun | 复古 | 视觉风格 | 8px | 深 | `#ff006e` | Outrun、复古未来、霓虹、网格 | 11 KB · 28 条 |
| [`y2k`](../styles/y2k.md) | 千禧风格 / Y2K | 复古 | 视觉风格 | 16px | 浅 | `#c0c0c0` | Y2K、千禧、未来主义、金属 | 10 KB · 23 条 |
| [`memphis`](../styles/memphis.md) | 孟菲斯风格 / Memphis | 复古 | 视觉风格 | 直角 | 浅 | `#ff6b6b` | 孟菲斯、几何、撞色、80年代 | 11 KB · 31 条 |
| [`art-deco`](../styles/art-deco.md) | 装饰艺术风格 / Art Deco | 复古 | 视觉风格 | 直角 | 深 | `#d4af37` | 装饰艺术、奢华、金色、几何 | 10 KB · 24 条 |
| [`bauhaus`](../styles/bauhaus.md) | 包豪斯风格 / Bauhaus | 现代 | 视觉风格 | 直角 | 浅 | `#000000` | 包豪斯、功能主义、几何、原色 | 10 KB · 34 条 |
| [`skeuomorphism`](../styles/skeuomorphism.md) | 拟物设计 / Skeuomorphism | 复古 | 视觉风格 | 8px | 浅 | `#8b7355` | 拟物、写实、纹理、质感 | 10 KB · 23 条 |
| [`mid-century-modern`](../styles/mid-century-modern.md) | 中世纪现代 / Mid-Century Modern | 复古 | 视觉风格 | 8px | 浅 | `#e8572a` | 中世纪、原子时代、有机曲线、星芒 | 11 KB · 34 条 |
| [`constructivism`](../styles/constructivism.md) | 构成主义 / Constructivism | 复古 | 视觉风格 | 直角 | 浅 | `#cc0000` | 构成主义、苏联、海报、几何 | 12 KB · 37 条 |
| [`frutiger-aero`](../styles/frutiger-aero.md) | Frutiger Aero / Frutiger Aero | 复古 | 视觉风格 | 24px | 浅 | `#87CEEB` | aero glass、translucent、sky blue、glossy | 15 KB · 38 条 |
| [`risograph`](../styles/risograph.md) | Risograph 印刷风 / Risograph | 表现 | 视觉风格 | 2px | 浅 | `#ff6b9d` | Risograph、孔版印刷、专色、叠印 | 11 KB · 32 条 |
| [`dark-academia`](../styles/dark-academia.md) | 暗黑学院风 / Dark Academia | 复古 | 视觉风格 | 4px | 浅 | `#3d2b1f` | 暗黑学院、古典、文学、旧书 | 10 KB · 24 条 |
| [`medieval-manuscript`](../styles/medieval-manuscript.md) | 中世纪手抄本 / Medieval Manuscript | 复古 | 视觉风格 | 2px | 浅 | `#8b1a1a` | 中世纪、手抄本、泥金、花体 | 13 KB · 41 条 |
| [`victorian-botanical`](../styles/victorian-botanical.md) | 维多利亚植物 / Victorian Botanical | 复古 | 视觉风格 | 8px | 浅 | `#2d4a2d` | 维多利亚、植物、插画、花卉 | 11 KB · 31 条 |
| [`art-nouveau`](../styles/art-nouveau.md) | 新艺术运动风 / Art Nouveau | 复古 | 视觉风格 | 16px | 浅 | `#2d5016` | 新艺术、有机曲线、藤蔓、花卉 | 10 KB · 31 条 |
| [`gothic`](../styles/gothic.md) | 哥特式风 / Gothic | 复古 | 视觉风格 | 直角 | 深 | `#2d1b4e` | 哥特、暗黑、尖拱、华丽 | 10 KB · 25 条 |
| [`ukiyo-e-digital`](../styles/ukiyo-e-digital.md) | 浮世绘数字风 / Ukiyo-e Digital | 复古 | 视觉风格 | 2px | 浅 | `#1a3055` | 浮世绘、版画、日本、扁平色块 | 11 KB · 28 条 |
| [`impressionist-oil`](../styles/impressionist-oil.md) | 油画印象派风 / Impressionist Oil | 复古 | 视觉风格 | 8px | 浅 | `#e8a87c` | 油画、印象派、笔触、光影 | 13 KB · 50 条 |
| [`film-noir`](../styles/film-noir.md) | 黑色电影 / Film Noir | 复古 | 视觉风格 | 直角 | 深 | `#1a1a1a` | 黑色电影、明暗对比、光影、戏剧 | 15 KB · 56 条 |

## 本组逐条明细

下文每条：源站摘要与元数据来自 StyleKit 目录；完整设计 tokens、Do/Don't、AI 规则、组件示例与提示词在上表「规格」列所指的 `styles/slug.md`，本组共 21 条。

## `retro-vintage` 复古怀旧风 / Retro Vintage

- 类型：视觉风格｜源站分类：复古
- 标签：retro、texture-heavy
- 配色：primary `#8b4513`｜secondary `#f5e6d3`｜accent `#c94c4c` `#2e4a3f` `#d4a373`
- 摘要：怀旧复古的设计风格，老式排版、复古色调、手工质感元素。适合咖啡馆、复古品牌、独立杂志、音乐厂牌。
- English: Nostalgic retro design style with vintage typography, retro color tones, and handcrafted texture elements. Ideal for cafes, vintage brands, indie magazines, and music labels.
- 关键词：复古、怀旧、老式、手工、咖啡馆、独立、文艺
- 素材：[规格](../styles/retro-vintage.md)｜[CSS 变量](../registry/retro-vintage.json)｜[封面](../../assets/covers/retro-vintage.svg)
- 源页面：https://www.stylekit.top/zh/styles/retro-vintage

## `vaporwave` 霓虹复古 / Neon Retro

- 类型：视觉风格｜源站分类：复古
- 标签：retro、high-contrast、colorful、gradient
- 配色：primary `#ff71ce`｜secondary `#01cdfe`｜accent `#05ffa1` `#b967ff` `#fffb96`
- 摘要：80-90年代复古未来主义美学，粉紫渐变、霓虹色彩、故障艺术效果。包含蒸汽波、合成波、赛博朋克三种变体。
- English: 80s-90s retro-futuristic aesthetics with pink-purple gradients, neon colors, and glitch art effects. Includes Vaporwave, Synthwave, and Cyberpunk variants.
- 关键词：蒸汽波、复古未来、霓虹、80年代、故障艺术、赛博、合成波、赛博朋克、vaporwave、synthwave、cyberpunk
- 素材：[规格](../styles/vaporwave.md)｜[CSS 变量](../registry/vaporwave.json)｜[封面](../../assets/covers/vaporwave.svg)
- 源页面：https://www.stylekit.top/zh/styles/vaporwave

## `synthwave` 合成波 / Synthwave

- 类型：视觉风格｜源站分类：复古
- 标签：retro、high-contrast、dark-theme、colorful、gradient
- 配色：primary `#ff00ff`｜secondary `#00ffff`｜accent `#ff6ec7` `#7b68ee` `#ff1493`
- 摘要：80年代复古未来主义音乐美学，霓虹粉紫配色、网格地平线、日落渐变和复古科技感，充满怀旧的未来想象。
- English: 80s retro-futuristic music aesthetic with neon pink-purple palette, grid horizon, sunset gradients, and vintage tech feel -- brimming with nostalgic visions of the future.
- 关键词：合成波、80年代、霓虹、复古未来、网格、日落
- 素材：[规格](../styles/synthwave.md)｜[CSS 变量](../registry/synthwave.json)｜[封面](../../assets/covers/synthwave.svg)
- 源页面：https://www.stylekit.top/zh/styles/synthwave

## `outrun` Outrun 复古未来 / Outrun

- 类型：视觉风格｜源站分类：复古
- 标签：retro、high-contrast、dark-theme、colorful、gradient
- 配色：primary `#ff006e`｜secondary `#0a0a0a`｜accent `#a020f0` `#00d4ff` `#ff6ec7`
- 摘要：灵感源自80年代赛车游戏和复古未来主义美学的设计风格，霓虹粉紫、透视网格、日落渐变和高速运动感，营造复古科幻的视觉冲击。
- English: 80s sunsets, palm tree silhouettes, sports cars, grid horizons, and retro wave aesthetics. Magenta and purple neon with cyan skies -- brimming with speed and nostalgic futurism.
- 关键词：Outrun、复古未来、霓虹、网格、赛车、80年代
- 素材：[规格](../styles/outrun.md)｜[CSS 变量](../registry/outrun.json)｜[封面](../../assets/covers/outrun.svg)
- 源页面：https://www.stylekit.top/zh/styles/outrun

## `y2k` 千禧风格 / Y2K

- 类型：视觉风格｜源站分类：复古
- 标签：retro、colorful、gradient
- 配色：primary `#c0c0c0`｜secondary `#ff69b4`｜accent `#00ffff` `#ff00ff` `#87ceeb`
- 摘要：2000年代初的未来主义美学，金属质感、透明塑料、气泡元素、银色和彩虹渐变。
- English: Early-2000s futuristic aesthetic with metallic textures, transparent plastics, bubble elements, silver and rainbow gradients, brimming with optimistic visions of the digital age.
- 关键词：Y2K、千禧、未来主义、金属、透明、气泡、2000年代
- 素材：[规格](../styles/y2k.md)｜[CSS 变量](../registry/y2k.json)｜[封面](../../assets/covers/y2k.svg)
- 源页面：https://www.stylekit.top/zh/styles/y2k

## `memphis` 孟菲斯风格 / Memphis

- 类型：视觉风格｜源站分类：复古
- 标签：retro、high-contrast、colorful、geometric
- 配色：primary `#ff6b6b`｜secondary `#feca57`｜accent `#48dbfb` `#ff9ff3` `#1dd1a1` `#5f27cd`
- 摘要：80年代意大利设计运动，大胆的几何图形、鲜艳的撞色、不规则形状和有趣的图案。
- English: An 80s Italian design movement featuring bold geometric shapes, vivid contrasting colors, irregular forms, and playful patterns that break traditional design rules.
- 关键词：孟菲斯、几何、撞色、80年代、波普、图案、大胆
- 素材：[规格](../styles/memphis.md)｜[CSS 变量](../registry/memphis.json)｜[封面](../../assets/covers/memphis.svg)
- 源页面：https://www.stylekit.top/zh/styles/memphis

## `art-deco` 装饰艺术风格 / Art Deco

- 类型：视觉风格｜源站分类：复古
- 标签：retro、geometric
- 配色：primary `#d4af37`｜secondary `#1a1a2e`｜accent `#c9a227` `#2d2d44` `#f5f5dc`
- 摘要：1920-30年代的奢华设计风格，几何对称图案、金色装饰、优雅线条和高端质感。
- English: A luxurious design style from the 1920s-30s featuring geometric symmetrical patterns, gold decorations, elegant lines, and premium textures, conveying sophistication and prosperity.
- 关键词：装饰艺术、奢华、金色、几何、1920年代、优雅、高端
- 素材：[规格](../styles/art-deco.md)｜[CSS 变量](../registry/art-deco.json)｜[封面](../../assets/covers/art-deco.svg)
- 源页面：https://www.stylekit.top/zh/styles/art-deco

## `bauhaus` 包豪斯风格 / Bauhaus

- 类型：视觉风格｜源站分类：现代
- 标签：high-contrast、colorful、geometric
- 配色：primary `#000000`｜secondary `#ffffff`｜accent `#ff0000` `#ffcc00` `#0000ff`
- 摘要：德国包豪斯学派的设计理念，强调功能主义、几何形式和原色运用，形式追随功能。
- English: The design philosophy of the German Bauhaus school, emphasizing functionalism, geometric forms, and primary color usage -- a modernist classic where form follows function.
- 关键词：包豪斯、功能主义、几何、原色、现代主义、极简
- 素材：[规格](../styles/bauhaus.md)｜[CSS 变量](../registry/bauhaus.json)｜[封面](../../assets/covers/bauhaus.svg)
- 源页面：https://www.stylekit.top/zh/styles/bauhaus

## `skeuomorphism` 拟物设计 / Skeuomorphism

- 类型：视觉风格｜源站分类：复古
- 标签：retro
- 配色：primary `#8b7355`｜secondary `#d4c4a8`｜accent `#c9a227` `#5c4033` `#2e5a3c`
- 摘要：模拟真实世界物体的数字设计风格，通过纹理、光影、材质模仿现实物品，带来熟悉感和直觉性体验。
- English: A digital design style that simulates real-world objects through textures, lighting, and materials to mimic physical items, bringing familiarity and intuitive experiences.
- 关键词：拟物、写实、纹理、质感、真实、3D、阴影
- 素材：[规格](../styles/skeuomorphism.md)｜[CSS 变量](../registry/skeuomorphism.json)｜[封面](../../assets/covers/skeuomorphism.svg)
- 源页面：https://www.stylekit.top/zh/styles/skeuomorphism

## `mid-century-modern` 中世纪现代 / Mid-Century Modern

- 类型：视觉风格｜源站分类：复古
- 标签：retro、geometric
- 配色：primary `#e8572a`｜secondary `#f5f0e1`｜accent `#2a6e5e` `#c4a35a` `#3d3d3d`
- 摘要：50年代原子时代设计美学，几何图案、有机曲线、饱和色彩。Eames椅、原子钟、星芒图案为灵感。
- English: 1950s Atomic Age design aesthetics with geometric patterns, organic curves, and saturated colors. Inspired by Eames chairs, atomic clocks, and starburst motifs.
- 关键词：中世纪、原子时代、有机曲线、星芒、复古现代
- 素材：[规格](../styles/mid-century-modern.md)｜[CSS 变量](../registry/mid-century-modern.json)｜[封面](../../assets/covers/mid-century-modern.svg)
- 源页面：https://www.stylekit.top/zh/styles/mid-century-modern

## `constructivism` 构成主义 / Constructivism

- 类型：视觉风格｜源站分类：复古
- 标签：retro、high-contrast、colorful、geometric
- 配色：primary `#cc0000`｜secondary `#f2e8d5`｜accent `#1a1a1a` `#d4a843` `#8b4513`
- 摘要：苏联构成主义海报风格，强烈的红黑配色、对角线构图、几何块面、宣传性排版。
- English: Soviet Constructivist poster style with bold red-and-black color schemes, diagonal compositions, geometric planes, and agitprop typography.
- 关键词：构成主义、苏联、海报、几何、宣传、对角线
- 素材：[规格](../styles/constructivism.md)｜[CSS 变量](../registry/constructivism.json)｜[封面](../../assets/covers/constructivism.svg)
- 源页面：https://www.stylekit.top/zh/styles/constructivism

## `frutiger-aero` Frutiger Aero / Frutiger Aero

- 类型：视觉风格｜源站分类：复古
- 标签：retro
- 配色：primary `#87CEEB`｜secondary `#5FB3CC`｜accent `#ffffff` `#e0f2fe` `#34d399` `#7dd3fc`
- 摘要：Windows Vista/7时代的玻璃质感美学，天空蓝渐变、半透明毛玻璃面板与自然元素融合，营造清新通透的数字自然感。
- English: Glass-textured aesthetics from the Windows Vista/7 era, blending sky-blue gradients, translucent frosted glass panels, and natural elements for a fresh, airy digital-nature feel.
- 关键词：aero glass、translucent、sky blue、glossy、Vista、Y2K、nature、bubbles
- 素材：[规格](../styles/frutiger-aero.md)｜[CSS 变量](../registry/frutiger-aero.json)｜[封面](../../assets/covers/frutiger-aero.svg)
- 源页面：https://www.stylekit.top/zh/styles/frutiger-aero

## `risograph` Risograph 印刷风 / Risograph

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、texture-heavy
- 配色：primary `#ff6b9d`｜secondary `#f5f5f0`｜accent `#2563eb` `#ff8a00` `#22c55e`
- 摘要：灵感源自 Risograph 孔版印刷的设计风格，鲜明的专色叠印、半色调网点、轻微的套印偏移和纸张质感，呈现独特的手工印刷美感。
- English: The distinctive aesthetics of Risograph printing -- 2-3 color overprint effects, halftone dots, registration misalignment, and limited palette, presenting a unique print texture and handmade batch feel.
- 关键词：Risograph、孔版印刷、专色、叠印、半色调、网点
- 素材：[规格](../styles/risograph.md)｜[CSS 变量](../registry/risograph.json)｜[封面](../../assets/covers/risograph.svg)
- 源页面：https://www.stylekit.top/zh/styles/risograph

## `dark-academia` 暗黑学院风 / Dark Academia

- 类型：视觉风格｜源站分类：复古
- 标签：retro、dark-theme、texture-heavy
- 配色：primary `#3d2b1f`｜secondary `#f5f0e1`｜accent `#2d4a3e` `#8b7355` `#6b4c3b`
- 摘要：灵感源自古典学院文化的设计风格，深棕色调、旧书质感、古典排版和学术氛围，传递文学、历史与知识的浪漫情怀。
- English: Classical university libraries, leather-bound books, classical literature, and vintage campus aesthetics. Deep brown and dark green palette with antique gold accents -- a warm and contemplative scholarly atmosphere.
- 关键词：暗黑学院、古典、文学、旧书、学术、复古
- 素材：[规格](../styles/dark-academia.md)｜[CSS 变量](../registry/dark-academia.json)｜[封面](../../assets/covers/dark-academia.svg)
- 源页面：https://www.stylekit.top/zh/styles/dark-academia

## `medieval-manuscript` 中世纪手抄本 / Medieval Manuscript

- 类型：视觉风格｜源站分类：复古
- 标签：retro、texture-heavy
- 配色：primary `#8b1a1a`｜secondary `#f0e6d0`｜accent `#c9a74e` `#2d4a2d` `#3d2b1f`
- 摘要：中世纪泥金手抄本风格，花体首字母、羊皮纸质感、金色与深红装饰性边框。哥特式黑体字与插画元素。
- English: Medieval illuminated manuscript style with ornate drop-cap initials, parchment textures, gold and deep-red decorative borders. Gothic blackletter combined with illustrative elements.
- 关键词：中世纪、手抄本、泥金、花体、羊皮纸、哥特字体、装饰
- 素材：[规格](../styles/medieval-manuscript.md)｜[CSS 变量](../registry/medieval-manuscript.json)｜[封面](../../assets/covers/medieval-manuscript.svg)
- 源页面：https://www.stylekit.top/zh/styles/medieval-manuscript

## `victorian-botanical` 维多利亚植物 / Victorian Botanical

- 类型：视觉风格｜源站分类：复古
- 标签：retro、texture-heavy
- 配色：primary `#2d4a2d`｜secondary `#faf5ef`｜accent `#8b6914` `#6b3a3a` `#3d5c3d`
- 摘要：维多利亚时代植物学插画风格，精细的线描植物、花卉纹饰、自然历史博物馆的优雅。暗绿与金色的经典搭配。
- English: Victorian-era botanical illustration style with delicate line-drawn plants, floral ornaments, and the elegance of a natural history museum. A classic pairing of dark green and gold.
- 关键词：维多利亚、植物、插画、花卉、自然、线描、博物馆
- 素材：[规格](../styles/victorian-botanical.md)｜[CSS 变量](../registry/victorian-botanical.json)｜[封面](../../assets/covers/victorian-botanical.svg)
- 源页面：https://www.stylekit.top/zh/styles/victorian-botanical

## `art-nouveau` 新艺术运动风 / Art Nouveau

- 类型：视觉风格｜源站分类：复古
- 标签：retro
- 配色：primary `#2d5016`｜secondary `#f5f0e1`｜accent `#c9a227` `#8b6db5` `#4a7c59`
- 摘要：灵感源自19世纪末新艺术运动的设计风格，以有机曲线、藤蔓花卉纹样、自然形态和精致装饰线条为特征，传递优雅与自然的和谐美感。
- English: Organic curve aesthetics from the late 19th century, characterized by flowing vine patterns, natural floral elements, Mucha-style poster decorations, and elegant serif typography -- conveying the harmony of nature and art.
- 关键词：新艺术、有机曲线、藤蔓、花卉、穆夏、装饰线条
- 素材：[规格](../styles/art-nouveau.md)｜[CSS 变量](../registry/art-nouveau.json)｜[封面](../../assets/covers/art-nouveau.svg)
- 源页面：https://www.stylekit.top/zh/styles/art-nouveau

## `gothic` 哥特式风 / Gothic

- 类型：视觉风格｜源站分类：复古
- 标签：retro、high-contrast、dark-theme
- 配色：primary `#2d1b4e`｜secondary `#0a0a0a`｜accent `#8b1a1a` `#c9a227` `#4a1a4a`
- 摘要：灵感源自哥特式建筑与文化的设计风格，深色调、尖拱形态、华丽装饰纹样和神秘氛围，传递庄严肃穆与暗黑浪漫的美学。
- English: Medieval Gothic architectural aesthetics -- pointed arches, rose windows, manuscript decorations, and cathedral atmosphere. Deep purple and blood red palette with gold ornamental lines, filled with dark and solemn mystery.
- 关键词：哥特、暗黑、尖拱、华丽、神秘、中世纪
- 素材：[规格](../styles/gothic.md)｜[CSS 变量](../registry/gothic.json)｜[封面](../../assets/covers/gothic.svg)
- 源页面：https://www.stylekit.top/zh/styles/gothic

## `ukiyo-e-digital` 浮世绘数字风 / Ukiyo-e Digital

- 类型：视觉风格｜源站分类：复古
- 标签：retro
- 配色：primary `#1a3055`｜secondary `#f5f0e1`｜accent `#d4553a` `#c9a227` `#3d6b8e`
- 摘要：将日本浮世绘版画美学与数字设计融合的风格，扁平色块、精致线描、浮世绘式构图和传统配色，呈现东方古典与现代数字的碰撞。
- English: Inspired by Japanese ukiyo-e woodblock prints, featuring indigo, vermilion, and gold leaf as primary colors, flat design, bold outlines, wave patterns, and Hokusai-style composition -- blending traditional Eastern aesthetics into modern digital interfaces.
- 关键词：浮世绘、版画、日本、扁平色块、线描、葛饰北斋
- 素材：[规格](../styles/ukiyo-e-digital.md)｜[CSS 变量](../registry/ukiyo-e-digital.json)｜[封面](../../assets/covers/ukiyo-e-digital.svg)
- 源页面：https://www.stylekit.top/zh/styles/ukiyo-e-digital

## `impressionist-oil` 油画印象派风 / Impressionist Oil

- 类型：视觉风格｜源站分类：复古
- 标签：retro、hand-drawn、texture-heavy
- 配色：primary `#e8a87c`｜secondary `#f5f0e1`｜accent `#c0392b` `#2c3e50` `#1abc9c`
- 摘要：受莫奈、雷诺阿等印象派大师启发，大胆的笔触纹理、光影交织、点彩色彩和温暖的画布质感，呈现如油画般的浓郁视觉体验。
- English: Inspired by Impressionist masters like Monet and Renoir, featuring bold brushstroke textures, dappled light effects, pointillist colors, and warm canvas textures for a rich, oil-painting visual experience.
- 关键词：油画、印象派、笔触、光影、莫奈、色彩、画布
- 素材：[规格](../styles/impressionist-oil.md)｜[CSS 变量](../registry/impressionist-oil.json)｜[封面](../../assets/covers/impressionist-oil.svg)
- 源页面：https://www.stylekit.top/zh/styles/impressionist-oil

## `film-noir` 黑色电影 / Film Noir

- 类型：视觉风格｜源站分类：复古
- 标签：high-contrast、dark-theme
- 配色：primary `#1a1a1a`｜secondary `#f5f5f0`｜accent `#c41e3a` `#8b7355` `#d4af37`
- 摘要：源自 1940-50 年代经典黑色电影的戏剧性视觉风格。极致的明暗对比、深沉的灰阶层次、斜线光影和神秘氛围，适合故事驱动的产品、摄影作品集和高端品牌。
- English: A dramatic visual style drawn from classic 1940-50s film noir. Extreme light-dark contrast, deep grayscale layers, diagonal shadows, and a mysterious atmosphere, suited for story-driven products, photography portfolios, and premium brands.
- 关键词：黑色电影、明暗对比、光影、戏剧、复古、神秘、高对比
- 素材：[规格](../styles/film-noir.md)｜[CSS 变量](../registry/film-noir.json)｜[封面](../../assets/covers/film-noir.svg)
- 源页面：https://www.stylekit.top/zh/styles/film-noir
