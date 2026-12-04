# 游戏与动漫幻想 `game-anime`

沉浸式娱乐、HUD、对话框与世界观表达；动效与氛围占比高。

整组对比图：[assets/sheets/game-anime.jpg](../../assets/sheets/game-anime.jpg)——本组 20 条风格的封面拼图；部分封面内自带关键数值，可先看图再决定读哪条。

先按下面的表筛出 1-2 条候选，再打开对应 `styles/slug.md` 读完整约束。列的含义：

- 圆角：该条 `registry/slug.json` 的 `radius`，从 `0`（直角）到全圆。
- 基底：`light.background` 的明度，>=45% 记为浅；该条 light 与 dark 变量相同时只算一套底色。
- 主色：源站目录的 `colors.primary`。
- 关键词：源站目录 `keywords` 的前 4 个，完整列表见下方每条。
- 规格：`styles/slug.md` 体积 / 规则条目数（`Do's`、`Don'ts`、`AI Rules` 与全部约束区块的条目合计；数值越高约束越细，越要逐条照做）。

| slug | 名称 | 源站分类 | 类型 | 圆角 | 基底 | 主色 | 关键词 | 规格 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [`pixel-art`](../styles/pixel-art.md) | 像素艺术风 / Pixel Art | 复古 | 视觉风格 | 直角 | 浅 | `#1a1c2c` | 像素、8-bit、复古、游戏 | 10 KB · 32 条 |
| [`pixel-anime`](../styles/pixel-anime.md) | 像素动漫风 / Pixel Anime | 复古 | 视觉风格 | 直角 | 深 | `#4a90d9` | 像素动漫、8-bit、复古游戏、Q版 | 13 KB · 37 条 |
| [`jrpg`](../styles/jrpg.md) | 日式RPG / JRPG | 表现 | 视觉风格 | 6px | 深 | `#1a1a2e` | JRPG、角色扮演、游戏UI、幻想 | 14 KB · 44 条 |
| [`visual-novel`](../styles/visual-novel.md) | 视觉小说风 / Visual Novel | 现代 | 视觉风格 | 8px | 浅 | `#4a5568` | 视觉小说、对话框、立绘、选项 | 13 KB · 34 条 |
| [`mecha`](../styles/mecha.md) | 机甲风 / Mecha | 表现 | 视觉风格 | 直角 | 深 | `#1a2744` | 机甲、高达、军事、钢铁 | 11 KB · 24 条 |
| [`cyber-anime`](../styles/cyber-anime.md) | 赛博动漫风 / Cyber Anime | 表现 | 视觉风格 | 直角 | 深 | `#7c3aed` | 赛博动漫、科幻UI、全息、霓虹 | 14 KB · 36 条 |
| [`cel-shading`](../styles/cel-shading.md) | 赛璐璐动画风 / Cel Shading | 表现 | 视觉风格 | 直角 | 浅 | `#1a1a2e` | 赛璐璐、卡通、轮廓线、平面阴影 | 9 KB · 27 条 |
| [`arcade-crt`](../styles/arcade-crt.md) | 街机CRT / Arcade CRT | 复古 | 视觉风格 | 直角 | 深 | `#39ff14` | CRT、扫描线、复古游戏、街机 | 10 KB · 29 条 |
| [`sci-fi-hud`](../styles/sci-fi-hud.md) | 科幻HUD / Sci-Fi HUD | 现代 | 视觉风格 | 4px | 深 | `#06B6D4` | 科幻、HUD、全息、雷达 | 12 KB · 37 条 |
| [`magic-circle`](../styles/magic-circle.md) | 魔法阵风 / Magic Circle | 表现 | 视觉风格 | 2px | 深 | `#1e1b4b` | 魔法阵、符文、神秘、奇幻 | 12 KB · 36 条 |
| [`shoujo-manga`](../styles/shoujo-manga.md) | 少女漫画风 / Shoujo Manga | 表现 | 视觉风格 | 16px | 浅 | `#ffb7c5` | 少女漫画、樱花、闪光、花瓣 | 13 KB · 36 条 |
| [`gothic-lolita`](../styles/gothic-lolita.md) | 哥特萝莉风 / Gothic Lolita | 表现 | 视觉风格 | 2px | 深 | `#4a1a4a` | 哥特萝莉、蕾丝、玫瑰、维多利亚 | 11 KB · 25 条 |
| [`neon-samurai`](../styles/neon-samurai.md) | 霓虹武士风 / Neon Samurai | 表现 | 视觉风格 | 直角 | 深 | `#dc2626` | 霓虹武士、赛博武士、日本、霓虹 | 12 KB · 30 条 |
| [`cyber-wafuu`](../styles/cyber-wafuu.md) | 赛博和风 / Cyber Wafuu | 表现 | 视觉风格 | 直角 | 深 | `#1e3a5f` | 赛博和风、数字和风、折纸、日式科技 | 13 KB · 35 条 |
| [`cyberpunk-neon`](../styles/cyberpunk-neon.md) | 赛博朋克霓虹 / Cyberpunk Neon | 表现 | 视觉风格 | 8px | 深 | `#00ffff` | 赛博朋克、霓虹、未来、发光 | 12 KB · 38 条 |
| [`neon-tokyo`](../styles/neon-tokyo.md) | 霓虹东京 / Neon Tokyo | 现代 | 视觉风格 | 2px | 深 | `#ff1493` | 霓虹、东京、夜景、歌舞伎町 | 12 KB · 44 条 |
| [`steampunk`](../styles/steampunk.md) | 蒸汽朋克 / Steampunk | 复古 | 视觉风格 | 4px | 深 | `#2d1810` | 蒸汽朋克、维多利亚、齿轮、黄铜 | 12 KB · 42 条 |
| [`witchcore`](../styles/witchcore.md) | 巫术核心 / Witchcore | 表现 | 视觉风格 | 直角 | 深 | `#4a1942` | 巫术、神秘、塔罗、月相 | 12 KB · 42 条 |
| [`vhs-aesthetic`](../styles/vhs-aesthetic.md) | VHS美学 / VHS Aesthetic | 复古 | 视觉风格 | 直角 | 深 | `#ff00ff` | vhs、retro、glitch、scanlines | 11 KB · 34 条 |
| [`ghibli-style`](../styles/ghibli-style.md) | 吉卜力风格 / Ghibli Style | 表现 | 视觉风格 | 16px | 浅 | `#7cb9a8` | 吉卜力、宫崎骏、手绘、治愈 | 10 KB · 25 条 |

## 本组逐条明细

下文每条：源站摘要与元数据来自 StyleKit 目录；完整设计 tokens、Do/Don't、AI 规则、组件示例与提示词在上表「规格」列所指的 `styles/slug.md`，本组共 20 条。

## `pixel-art` 像素艺术风 / Pixel Art

- 类型：视觉风格｜源站分类：复古
- 标签：retro、game-ui
- 配色：primary `#1a1c2c`｜secondary `#f4f4f4`｜accent `#ff004d` `#00e436` `#29adff` `#ffec27`
- 摘要：复古 8-bit 像素游戏风格，无圆角、像素化边框、硬边阴影和鲜明的 8-bit 配色，适合游戏、复古应用和独立开发者项目。
- English: A retro 8-bit pixel game style with no border radii, pixelated borders, hard-edge shadows, and vivid 8-bit color palettes, ideal for games, retro apps, and indie developer projects.
- 关键词：像素、8-bit、复古、游戏、怀旧、独立、retro
- 素材：[规格](../styles/pixel-art.md)｜[CSS 变量](../registry/pixel-art.json)｜[封面](../../assets/covers/pixel-art.svg)
- 源页面：https://www.stylekit.top/zh/styles/pixel-art

## `pixel-anime` 像素动漫风 / Pixel Anime

- 类型：视觉风格｜源站分类：复古
- 标签：retro、dark-theme、anime-aesthetic、game-ui
- 配色：primary `#4a90d9`｜secondary `#2d1b69`｜accent `#ff6b6b` `#ffd93d` `#50c878`
- 摘要：将像素艺术的8-bit复古质感与动漫角色美学相融合，呈现出Q版像素角色、游戏UI元素和怀旧色彩的独特风格。
- English: Merging classic JRPG game UI with pixel anime aesthetics, featuring RPG dialogue boxes, status bars, pixel borders, and NES color palette for a nostalgic 8-bit game interface style.
- 关键词：像素动漫、8-bit、复古游戏、Q版、像素、怀旧
- 素材：[规格](../styles/pixel-anime.md)｜[CSS 变量](../registry/pixel-anime.json)｜[封面](../../assets/covers/pixel-anime.svg)
- 源页面：https://www.stylekit.top/zh/styles/pixel-anime

## `jrpg` 日式RPG / JRPG

- 类型：视觉风格｜源站分类：表现
- 标签：retro、high-contrast、dark-theme、anime-aesthetic、game-ui
- 配色：primary `#1a1a2e`｜secondary `#eef2ff`｜accent `#fbbf24` `#8b5cf6` `#ef4444`
- 摘要：经典日式角色扮演游戏的UI美学，华丽的边框装饰、魔法效果、状态面板和幻想风格的视觉元素。
- English: Classic Japanese RPG menu and dialogue box aesthetics with beveled borders, gradient backgrounds, status bars, and ornate frames. Ideal for game interfaces, interactive narratives, and fantasy-style products.
- 关键词：JRPG、角色扮演、游戏UI、幻想、魔法、状态面板
- 素材：[规格](../styles/jrpg.md)｜[CSS 变量](../registry/jrpg.json)｜[封面](../../assets/covers/jrpg.svg)
- 源页面：https://www.stylekit.top/zh/styles/jrpg

## `visual-novel` 视觉小说风 / Visual Novel

- 类型：视觉风格｜源站分类：现代
- 标签：dark-theme、game-ui、anime-aesthetic
- 配色：primary `#4a5568`｜secondary `#f7fafc`｜accent `#6366f1` `#ec4899` `#10b981`
- 摘要：借鉴视觉小说游戏UI的设计风格，半透明对话框、角色立绘、选项按钮和文字动画，打造沉浸式交互故事体验。
- English: A design style inspired by ADV visual novel game UI, featuring semi-transparent dialogue panels, character nameplate badges, ornate corner decorations, branching choice buttons, and save screen interfaces for an immersive interactive storytelling experience.
- 关键词：视觉小说、对话框、立绘、选项、游戏UI、交互故事
- 素材：[规格](../styles/visual-novel.md)｜[CSS 变量](../registry/visual-novel.json)｜[封面](../../assets/covers/visual-novel.svg)
- 源页面：https://www.stylekit.top/zh/styles/visual-novel

## `mecha` 机甲风 / Mecha

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、dark-theme、game-ui、anime-aesthetic
- 配色：primary `#1a2744`｜secondary `#e5e5e5`｜accent `#4a5c3a` `#fbbf24` `#ef4444`
- 摘要：灵感源自日系机甲动画与军事工业设计的风格，钢铁质感、警示标识、技术参数标注和机械结构线条，传递力量感与科技感。
- English: Design style inspired by mecha anime like Gundam/EVA -- tech panels, warning signs, mechanical textures, military green and navy blue base with warning yellow and danger red, brimming with industrial power.
- 关键词：机甲、高达、军事、钢铁、机械、工业
- 素材：[规格](../styles/mecha.md)｜[CSS 变量](../registry/mecha.json)｜[封面](../../assets/covers/mecha.svg)
- 源页面：https://www.stylekit.top/zh/styles/mecha

## `cyber-anime` 赛博动漫风 / Cyber Anime

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、dark-theme、anime-aesthetic、game-ui
- 配色：primary `#7c3aed`｜secondary `#0f0f1a`｜accent `#06d6a0` `#ff006e` `#38bdf8`
- 摘要：融合赛博朋克科幻UI与动漫美学，以深色背景上的霓虹光效、全息投影感和锐利几何线条，打造未来感十足的动漫界面风格。
- English: Fusing cyberpunk sci-fi UI with anime aesthetics, featuring HUD overlays, holographic projection panels, mecha-frame borders, and multi-layer neon glow effects for a futuristic anime interface style.
- 关键词：赛博动漫、科幻UI、全息、霓虹、动漫、未来
- 素材：[规格](../styles/cyber-anime.md)｜[CSS 变量](../registry/cyber-anime.json)｜[封面](../../assets/covers/cyber-anime.svg)
- 源页面：https://www.stylekit.top/zh/styles/cyber-anime

## `cel-shading` 赛璐璐动画风 / Cel Shading

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、game-ui、anime-aesthetic
- 配色：primary `#1a1a2e`｜secondary `#fafaf5`｜accent `#e63946` `#4ea8de` `#2ecc71` `#f1c40f`
- 摘要：模拟传统动画赛璐璐片的渲染风格，粗黑轮廓线、平面色块填充、无渐变阴影和鲜艳饱和色彩，充满卡通游戏的活力感。
- English: A rendering style inspired by traditional cel animation, featuring bold black outlines, flat color fills, hard shadows without gradients, and vivid saturated colors full of cartoon and game energy.
- 关键词：赛璐璐、卡通、轮廓线、平面阴影、动画、游戏、toon、bold
- 素材：[规格](../styles/cel-shading.md)｜[CSS 变量](../registry/cel-shading.json)｜[封面](../../assets/covers/cel-shading.svg)
- 源页面：https://www.stylekit.top/zh/styles/cel-shading

## `arcade-crt` 街机CRT / Arcade CRT

- 类型：视觉风格｜源站分类：复古
- 标签：retro、high-contrast、dark-theme、game-ui
- 配色：primary `#39ff14`｜secondary `#050505`｜accent `#ff00ff` `#00ffff` `#ff2a2a` `#FFFF00` `#ff8533`
- 摘要：80-90年代街机显示器美学，包含扫描线、屏幕曲率、霓虹辉光和RGB色差效果。适合游戏、复古科技、创意项目。
- English: 80-90s arcade monitor aesthetics featuring scanlines, screen curvature, neon glow, and RGB chromatic aberration effects. Ideal for gaming, retro tech, and creative projects.
- 关键词：CRT、扫描线、复古游戏、街机、像素、霓虹、色差
- 素材：[规格](../styles/arcade-crt.md)｜[CSS 变量](../registry/arcade-crt.json)｜[封面](../../assets/covers/arcade-crt.svg)
- 源页面：https://www.stylekit.top/zh/styles/arcade-crt

## `sci-fi-hud` 科幻HUD / Sci-Fi HUD

- 类型：视觉风格｜源站分类：现代
- 标签：high-contrast、dark-theme、game-ui
- 配色：primary `#06B6D4`｜secondary `#020617`｜accent `#0EA5E9` `#22D3EE` `#22C55E`
- 摘要：源自星际飞船驾驶舱和战术指挥中心的全息显示界面。深空背景、青色发光边框、半透明玻璃面板、雷达扫描动效，营造'正在操作高科技设备'的沉浸体验。
- English: A holographic display interface inspired by starship cockpits and tactical command centers. Deep space backgrounds, cyan glowing borders, translucent glass panels, and radar sweep animations create an immersive experience of operating high-tech equipment.
- 关键词：科幻、HUD、全息、雷达、指挥中心、太空、发光边框、数据流
- 素材：[规格](../styles/sci-fi-hud.md)｜[CSS 变量](../registry/sci-fi-hud.json)｜[封面](../../assets/covers/sci-fi-hud.svg)
- 源页面：https://www.stylekit.top/zh/styles/sci-fi-hud

## `magic-circle` 魔法阵风 / Magic Circle

- 类型：视觉风格｜源站分类：表现
- 标签：dark-theme、geometric、anime-aesthetic
- 配色：primary `#1e1b4b`｜secondary `#0f0e2e`｜accent `#fbbf24` `#e2e8f0` `#818cf8`
- 摘要：几何魔法阵、神秘符文与光粒子效果的奇幻视觉风格，精密的同心圆纹样、金色辉光与深邃海军蓝底色营造神秘魔法氛围。
- English: A fantasy visual style featuring concentric nested ring systems, hexagram geometric cores, runic inscriptions along circular paths, Flower of Life sacred geometry, golden radiant glow, and interwoven alchemical symbols.
- 关键词：魔法阵、符文、神秘、奇幻、光效、几何、魔法
- 素材：[规格](../styles/magic-circle.md)｜[CSS 变量](../registry/magic-circle.json)｜[封面](../../assets/covers/magic-circle.svg)
- 源页面：https://www.stylekit.top/zh/styles/magic-circle

## `shoujo-manga` 少女漫画风 / Shoujo Manga

- 类型：视觉风格｜源站分类：表现
- 标签：retro、anime-aesthetic
- 配色：primary `#ffb7c5`｜secondary `#fff5f7`｜accent `#c4b5fd` `#fde68a` `#fecdd3`
- 摘要：少女漫画特有的浪漫美学，樱花花瓣装饰、闪光效果、柔和流线、爱心元素和粉色主色调，呈现梦幻柔美的视觉体验。
- English: The distinctive romantic aesthetics of shoujo manga, featuring screentone texture backgrounds, flower frame decorations, ribbon banner titles, multi-point sparkle effects, lace borders, and heart elements, presented in a pink-dominant palette for a dreamy, soft visual experience.
- 关键词：少女漫画、樱花、闪光、花瓣、爱心、浪漫、柔美
- 素材：[规格](../styles/shoujo-manga.md)｜[CSS 变量](../registry/shoujo-manga.json)｜[封面](../../assets/covers/shoujo-manga.svg)
- 源页面：https://www.stylekit.top/zh/styles/shoujo-manga

## `gothic-lolita` 哥特萝莉风 / Gothic Lolita

- 类型：视觉风格｜源站分类：表现
- 标签：retro、dark-theme
- 配色：primary `#4a1a4a`｜secondary `#e5e5e5`｜accent `#0a0a0a` `#8b1a2a` `#c9a2c9`
- 摘要：融合哥特暗黑美学与洛丽塔少女元素的设计风格，深色蕾丝、玫瑰纹样、维多利亚式装饰和精致的对比配色，传递暗黑浪漫的精致感。
- English: Victorian lace, black ribbons, crosses and roses in dark elegance -- a dark romantic aesthetic blending Gothic architectural ornamentation with Lolita's exquisite details.
- 关键词：哥特萝莉、蕾丝、玫瑰、维多利亚、暗黑、少女
- 素材：[规格](../styles/gothic-lolita.md)｜[CSS 变量](../registry/gothic-lolita.json)｜[封面](../../assets/covers/gothic-lolita.svg)
- 源页面：https://www.stylekit.top/zh/styles/gothic-lolita

## `neon-samurai` 霓虹武士风 / Neon Samurai

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、dark-theme、anime-aesthetic
- 配色：primary `#dc2626`｜secondary `#0a0a0a`｜accent `#a020f0` `#38bdf8` `#fbbf24`
- 摘要：日本传统武士美学与霓虹赛博朋克的碰撞融合，刀锋般锐利的线条、汉字书法与霓虹光效交织，浮世绘遇见霓虹灯的未来都市武道。
- English: A collision of traditional Japanese samurai aesthetics with neon cyberpunk, weaving katana slash lines, vermillion torii gate frames, calligraphy brushstrokes, and dual-color neon glow effects -- ukiyo-e meets neon lights in a futuristic urban bushido.
- 关键词：霓虹武士、赛博武士、日本、霓虹、传统融合、动作
- 素材：[规格](../styles/neon-samurai.md)｜[CSS 变量](../registry/neon-samurai.json)｜[封面](../../assets/covers/neon-samurai.svg)
- 源页面：https://www.stylekit.top/zh/styles/neon-samurai

## `cyber-wafuu` 赛博和风 / Cyber Wafuu

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、dark-theme、anime-aesthetic
- 配色：primary `#1e3a5f`｜secondary `#0a0a14`｜accent `#c41e3a` `#c9a227` `#38bdf8`
- 摘要：传统和风纹样与未来科技的数字化融合，折纸几何、青海波数字化重构、电路纹路与金箔光泽交织的日式赛博美学。
- English: A Japanese cyber aesthetic where seigaiha wave patterns merge with circuit traces, torii gate navigation frames, asanoha hemp leaf grids, kintsugi gold repair lines, and shoji screen grid panels -- traditional patterns 'hacked' by technology.
- 关键词：赛博和风、数字和风、折纸、日式科技、传统纹样、未来
- 素材：[规格](../styles/cyber-wafuu.md)｜[CSS 变量](../registry/cyber-wafuu.json)｜[封面](../../assets/covers/cyber-wafuu.svg)
- 源页面：https://www.stylekit.top/zh/styles/cyber-wafuu

## `cyberpunk-neon` 赛博朋克霓虹 / Cyberpunk Neon

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、dark-theme、colorful
- 配色：primary `#00ffff`｜secondary `#0a0a0f`｜accent `#ff00ff` `#ffff00` `#00ff00`
- 摘要：未来感十足的赛博朋克风格，霓虹发光效果、深色背景、高科技感的 UI 元素。适合游戏、科技产品、创意工作室。
- English: A futuristic cyberpunk style with neon glow effects, dark backgrounds, and high-tech UI elements. Ideal for games, tech products, and creative studios.
- 关键词：赛博朋克、霓虹、未来、发光、游戏、科技
- 素材：[规格](../styles/cyberpunk-neon.md)｜[CSS 变量](../registry/cyberpunk-neon.json)｜[封面](../../assets/covers/cyberpunk-neon.svg)
- 源页面：https://www.stylekit.top/zh/styles/cyberpunk-neon

## `neon-tokyo` 霓虹东京 / Neon Tokyo

- 类型：视觉风格｜源站分类：现代
- 标签：high-contrast、dark-theme、gradient
- 配色：primary `#ff1493`｜secondary `#0a0a1a`｜accent `#00f0ff` `#ff6b00` `#bc13fe`
- 摘要：东京歌舞伎町霓虹夜景风格，湿润的街道倒影、叠层霓虹招牌、赛博朋克城市夜色。偏向真实都市夜景质感。
- English: Tokyo Kabukicho neon nightscape style with rain-slicked street reflections, layered neon signage, and cyberpunk urban night vibes. Unlike cyberpunk-neon's sci-fi feel, this leans toward authentic urban nightscapes.
- 关键词：霓虹、东京、夜景、歌舞伎町、都市、招牌、倒影
- 素材：[规格](../styles/neon-tokyo.md)｜[CSS 变量](../registry/neon-tokyo.json)｜[封面](../../assets/covers/neon-tokyo.svg)
- 源页面：https://www.stylekit.top/zh/styles/neon-tokyo

## `steampunk` 蒸汽朋克 / Steampunk

- 类型：视觉风格｜源站分类：复古
- 标签：retro、high-contrast、dark-theme、texture-heavy
- 配色：primary `#2d1810`｜secondary `#f4e4bc`｜accent `#b87333` `#8b4513` `#cd853f`
- 摘要：维多利亚时代与工业机械的复古未来主义融合，黄铜齿轮、蒸汽管道、皮革质感和精密仪表盘的美学。
- English: Victorian-era industrial machinery aesthetics with brass and copper metallic elements, gear mechanism decorations, and steam pipe rivet details. Ideal for retro sci-fi, industrial style, and creative showcase projects.
- 关键词：蒸汽朋克、维多利亚、齿轮、黄铜、机械、复古未来
- 素材：[规格](../styles/steampunk.md)｜[CSS 变量](../registry/steampunk.json)｜[封面](../../assets/covers/steampunk.svg)
- 源页面：https://www.stylekit.top/zh/styles/steampunk

## `witchcore` 巫术核心 / Witchcore

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、dark-theme
- 配色：primary `#4a1942`｜secondary `#0d0b14`｜accent `#c9a74e` `#7b68ae` `#3d8b6e`
- 摘要：神秘学美学风格，塔罗牌、月相符号、水晶与草药元素。深紫色调搭配金色神秘符文，暗色背景上闪烁的星尘效果。
- English: Occult aesthetic style with tarot cards, moon phase symbols, crystals, and herbal elements. Deep purple tones paired with golden mystical runes and shimmering stardust effects on dark backgrounds.
- 关键词：巫术、神秘、塔罗、月相、水晶、符文、暗黑
- 素材：[规格](../styles/witchcore.md)｜[CSS 变量](../registry/witchcore.json)｜[封面](../../assets/covers/witchcore.svg)
- 源页面：https://www.stylekit.top/zh/styles/witchcore

## `vhs-aesthetic` VHS美学 / VHS Aesthetic

- 类型：视觉风格｜源站分类：复古
- 标签：retro、high-contrast、dark-theme、texture-heavy
- 配色：primary `#ff00ff`｜secondary `#000000`｜accent `#00ffff` `#ff0066` `#ffff00` `#6600ff`
- 摘要：80-90年代VHS录像带视觉美学，色彩失真、扫描线噪点、信号故障效果和磁带抖动。以模拟信号损坏的怀旧质感唤起家庭录像和地下音乐的记忆。
- English: 80-90s VHS tape visual aesthetics with color distortion, scanline noise, and signal glitch effects. Ideal for nostalgia, retro tech, and creative video projects.
- 关键词：vhs、retro、glitch、scanlines、nostalgia、80s、cassette、analog
- 素材：[规格](../styles/vhs-aesthetic.md)｜[CSS 变量](../registry/vhs-aesthetic.json)｜[封面](../../assets/covers/vhs-aesthetic.svg)
- 源页面：https://www.stylekit.top/zh/styles/vhs-aesthetic

## `ghibli-style` 吉卜力风格 / Ghibli Style

- 类型：视觉风格｜源站分类：表现
- 标签：retro、hand-drawn
- 配色：primary `#7cb9a8`｜secondary `#f4e4bc`｜accent `#e8a87c` `#85cdca` `#c38d94`
- 摘要：灵感源自吉卜力工作室动画的设计风格，温暖柔和的色调、手绘质感、自然元素和梦幻氛围，传递治愈与诗意。
- English: A design style inspired by Studio Ghibli animations, featuring warm soft tones, hand-drawn textures, natural elements, and a dreamy atmosphere that conveys healing and poetry.
- 关键词：吉卜力、宫崎骏、手绘、治愈、自然、梦幻、动画
- 素材：[规格](../styles/ghibli-style.md)｜[CSS 变量](../registry/ghibli-style.json)｜[封面](../../assets/covers/ghibli-style.svg)
- 源页面：https://www.stylekit.top/zh/styles/ghibli-style
