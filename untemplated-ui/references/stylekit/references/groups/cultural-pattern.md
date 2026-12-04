# 文化纹样与民族风 `cultural-pattern`

以传统纹样、节庆色彩为主视觉；需考虑文化语境的使用边界。

整组对比图：[assets/sheets/cultural-pattern.jpg](../../assets/sheets/cultural-pattern.jpg)——本组 4 条风格的封面拼图；部分封面内自带关键数值，可先看图再决定读哪条。

先按下面的表筛出 1-2 条候选，再打开对应 `styles/slug.md` 读完整约束。列的含义：

- 圆角：该条 `registry/slug.json` 的 `radius`，从 `0`（直角）到全圆。
- 基底：`light.background` 的明度，>=45% 记为浅；该条 light 与 dark 变量相同时只算一套底色。
- 主色：源站目录的 `colors.primary`。
- 关键词：源站目录 `keywords` 的前 4 个，完整列表见下方每条。
- 规格：`styles/slug.md` 体积 / 规则条目数（`Do's`、`Don'ts`、`AI Rules` 与全部约束区块的条目合计；数值越高约束越细，越要逐条照做）。

| slug | 名称 | 源站分类 | 类型 | 圆角 | 基底 | 主色 | 关键词 | 规格 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [`islamic-geometric`](../styles/islamic-geometric.md) | 伊斯兰几何 / Islamic Geometric | 表现 | 视觉风格 | 8px | 深 | `#1a3a5c` | 伊斯兰、几何、镶嵌、阿拉伯 | 12 KB · 37 条 |
| [`indian-festive`](../styles/indian-festive.md) | 印度节庆 / Indian Festive | 表现 | 视觉风格 | 12px | 浅 | `#e63946` | 印度、排灯节、色彩节、曼荼罗 | 12 KB · 50 条 |
| [`african-textile`](../styles/african-textile.md) | 非洲纺织 / African Textile | 表现 | 视觉风格 | 8px | 深 | `#c4501f` | 非洲、Kente、编织、扎染 | 12 KB · 37 条 |
| [`cyber-chinese`](../styles/cyber-chinese.md) | 赛博中华风 / Cyber Chinese | 表现 | 视觉风格 | 直角 | 深 | `#d4553a` | 赛博中华、霓虹灯笼、数字山水、东方未来 | 11 KB · 30 条 |

## 本组逐条明细

下文每条：源站摘要与元数据来自 StyleKit 目录；完整设计 tokens、Do/Don't、AI 规则、组件示例与提示词在上表「规格」列所指的 `styles/slug.md`，本组共 4 条。

## `islamic-geometric` 伊斯兰几何 / Islamic Geometric

- 类型：视觉风格｜源站分类：表现
- 标签：geometric、texture-heavy
- 配色：primary `#1a3a5c`｜secondary `#f5ecd7`｜accent `#c9a74e` `#2d7d46` `#8b2332`
- 摘要：伊斯兰几何纹理设计风格，精密的几何镶嵌图案、阿拉伯式花纹、金色与深蓝的经典配色。
- English: Islamic geometric pattern design style with precise tessellation patterns, arabesque motifs, and the classic pairing of gold and deep blue.
- 关键词：伊斯兰、几何、镶嵌、阿拉伯、花纹、纹理
- 素材：[规格](../styles/islamic-geometric.md)｜[CSS 变量](../registry/islamic-geometric.json)｜[封面](../../assets/covers/islamic-geometric.svg)
- 源页面：https://www.stylekit.top/zh/styles/islamic-geometric

## `indian-festive` 印度节庆 / Indian Festive

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、colorful、texture-heavy
- 配色：primary `#e63946`｜secondary `#fff8e7`｜accent `#ff9f1c` `#7b2d8e` `#2a9d8f` `#d4af37`
- 摘要：印度排灯节与色彩节的绚丽美学，丰富的金色装饰、宝石色调、曼荼罗纹饰。适合庆典、活动、生活方式品牌。
- English: The dazzling aesthetics of Indian Diwali and Holi festivals, with rich gold ornamentation, jewel-tone palettes, and mandala motifs. Ideal for celebrations, events, and lifestyle brands.
- 关键词：印度、排灯节、色彩节、曼荼罗、金色、宝石色、节庆
- 素材：[规格](../styles/indian-festive.md)｜[CSS 变量](../registry/indian-festive.json)｜[封面](../../assets/covers/indian-festive.svg)
- 源页面：https://www.stylekit.top/zh/styles/indian-festive

## `african-textile` 非洲纺织 / African Textile

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、colorful、texture-heavy
- 配色：primary `#c4501f`｜secondary `#2c1810`｜accent `#f0c75e` `#1a5632` `#e8d5b5`
- 摘要：西非Kente布和Adire扎染为灵感的设计风格，大胆的几何编织图案、大地色与鲜明色彩的碰撞、手工质感。
- English: Design style inspired by West African Kente cloth and Adire tie-dye, featuring bold geometric weave patterns, earth tones clashing with vivid colors, and handcrafted textures.
- 关键词：非洲、Kente、编织、扎染、纺织、大地、手工
- 素材：[规格](../styles/african-textile.md)｜[CSS 变量](../registry/african-textile.json)｜[封面](../../assets/covers/african-textile.svg)
- 源页面：https://www.stylekit.top/zh/styles/african-textile

## `cyber-chinese` 赛博中华风 / Cyber Chinese

- 类型：视觉风格｜源站分类：表现
- 标签：high-contrast、dark-theme、anime-aesthetic
- 配色：primary `#d4553a`｜secondary `#0a0a0a`｜accent `#c9a227` `#00d4ff` `#a020f0`
- 摘要：融合赛博朋克科技感与中华传统美学的设计风格，霓虹灯笼、数字山水、电路纹样与传统元素碰撞，创造东方未来主义的视觉体验。
- English: A collision and fusion of traditional Chinese aesthetics with cyberpunk sci-fi -- vermilion and gold paired with neon blue-purple, dragon-phoenix seals intertwined with neon lanterns in a futuristic Eastern fantasy.
- 关键词：赛博中华、霓虹灯笼、数字山水、东方未来、国潮、科技国风
- 素材：[规格](../styles/cyber-chinese.md)｜[CSS 变量](../registry/cyber-chinese.json)｜[封面](../../assets/covers/cyber-chinese.svg)
- 源页面：https://www.stylekit.top/zh/styles/cyber-chinese
