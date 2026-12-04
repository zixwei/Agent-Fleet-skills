# 生活方式与自然东方 `lifestyle-natural`

自然材质、暖调与东方留白气质；适合品牌与内容型产品。

整组对比图：[assets/sheets/lifestyle-natural.jpg](../../assets/sheets/lifestyle-natural.jpg)——本组 10 条风格的封面拼图；部分封面内自带关键数值，可先看图再决定读哪条。

先按下面的表筛出 1-2 条候选，再打开对应 `styles/slug.md` 读完整约束。列的含义：

- 圆角：该条 `registry/slug.json` 的 `radius`，从 `0`（直角）到全圆。
- 基底：`light.background` 的明度，>=45% 记为浅；该条 light 与 dark 变量相同时只算一套底色。
- 主色：源站目录的 `colors.primary`。
- 关键词：源站目录 `keywords` 的前 4 个，完整列表见下方每条。
- 规格：`styles/slug.md` 体积 / 规则条目数（`Do's`、`Don'ts`、`AI Rules` 与全部约束区块的条目合计；数值越高约束越细，越要逐条照做）。

| slug | 名称 | 源站分类 | 类型 | 圆角 | 基底 | 主色 | 关键词 | 规格 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [`natural-organic`](../styles/natural-organic.md) | 自然有机风 / Natural Organic | 极简 | 视觉风格 | 全圆 | 浅 | `#5c4033` | 自然、有机、大地色、手工 | 9 KB · 36 条 |
| [`scandinavian`](../styles/scandinavian.md) | 北欧极简风 / Scandinavian Minimalism | 极简 | 视觉风格 | 2px | 浅 | `#3d3d3d` | 北欧、斯堪的纳维亚、Hygge、木质 | 8 KB · 26 条 |
| [`terracotta`](../styles/terracotta.md) | 赤陶暖调 / Terracotta | 极简 | 视觉风格 | 8px | 浅 | `#b5654a` | 赤陶、大地色、地中海、暖调 | 8 KB · 26 条 |
| [`solarpunk`](../styles/solarpunk.md) | 太阳朋克 / Solarpunk | 现代 | 视觉风格 | 16px | 浅 | `#2d6a4f` | 太阳朋克、生态未来、可持续、绿色科技 | 11 KB · 40 条 |
| [`cottagecore`](../styles/cottagecore.md) | 田园核风 / Cottagecore | 复古 | 视觉风格 | 16px | 浅 | `#5a8f5a` | 田园、乡村、花卉、手工 | 11 KB · 23 条 |
| [`zen-garden`](../styles/zen-garden.md) | 枯山水 / Zen Garden | 极简 | 视觉风格 | 直角 | 浅 | `#4a5548` | 枯山水、日式、禅、砂纹 | 9 KB · 24 条 |
| [`wabi-sabi`](../styles/wabi-sabi.md) | 侘寂风 / Wabi-Sabi | 极简 | 视觉风格 | 直角 | 浅 | `#3a3a3a` | 侘寂、日式、禅、不完美 | 8 KB · 24 条 |
| [`japanese-fresh`](../styles/japanese-fresh.md) | 日系清新风 / Japanese Fresh | 极简 | 视觉风格 | 12px | 浅 | `#64b5f6` | 日系、清新、淡雅、轻量 | 12 KB · 38 条 |
| [`ink-wash`](../styles/ink-wash.md) | 水墨画风 / Ink Wash | 极简 | 视觉风格 | 直角 | 浅 | `#2c2c2c` | 水墨、国画、留白、意境 | 8 KB · 26 条 |
| [`warm-organic`](../styles/warm-organic.md) | 暖感有机风 / Warm Organic | 极简 | 视觉风格 | 8px | 浅 | `#2D2A24` | 有机、温暖、自然、大地色 | 14 KB · 32 条 |

## 本组逐条明细

下文每条：源站摘要与元数据来自 StyleKit 目录；完整设计 tokens、Do/Don't、AI 规则、组件示例与提示词在上表「规格」列所指的 `styles/slug.md`，本组共 10 条。

## `natural-organic` 自然有机风 / Natural Organic

- 类型：视觉风格｜源站分类：极简
- 配色：primary `#5c4033`｜secondary `#faf6f1`｜accent `#8b9d77` `#d4a373` `#e9e0d4`
- 摘要：温暖自然的有机风格，大地色系、自然纹理、手工感元素。适合健康品牌、有机食品、环保产品、手工艺品。
- English: Warm and natural organic style with earth tones, natural textures, and handcrafted elements. Ideal for health brands, organic food, eco-friendly products, and artisan crafts.
- 关键词：自然、有机、大地色、手工、健康、环保、可持续
- 素材：[规格](../styles/natural-organic.md)｜[CSS 变量](../registry/natural-organic.json)｜[封面](../../assets/covers/natural-organic.svg)
- 源页面：https://www.stylekit.top/zh/styles/natural-organic

## `scandinavian` 北欧极简风 / Scandinavian Minimalism

- 类型：视觉风格｜源站分类：极简
- 配色：primary `#3d3d3d`｜secondary `#f5f0eb`｜accent `#5a7a6b` `#7ba0b8` `#c9a88c`
- 摘要：源自北欧的温暖极简设计，强调自然材质、舒适留白、木质色调和Hygge生活美学，营造宁静温馨的视觉体验。
- English: Warm minimalist design rooted in Scandinavian tradition, emphasizing natural materials, generous whitespace, wood tones, and Hygge living aesthetics for a serene, cozy visual experience.
- 关键词：北欧、斯堪的纳维亚、Hygge、木质、自然、温暖、留白、舒适
- 素材：[规格](../styles/scandinavian.md)｜[CSS 变量](../registry/scandinavian.json)｜[封面](../../assets/covers/scandinavian.svg)
- 源页面：https://www.stylekit.top/zh/styles/scandinavian

## `terracotta` 赤陶暖调 / Terracotta

- 类型：视觉风格｜源站分类：极简
- 配色：primary `#b5654a`｜secondary `#faf5ef`｜accent `#d4a373` `#7a6350` `#8b9d77`
- 摘要：地中海赤陶与暖色大地的设计风格，温暖的陶土色调、粗糙手工质感和自然纹理。适合生活方式品牌、餐饮、旅行和手工艺品展示。
- English: A Mediterranean terracotta and warm earth design style with warm clay tones, rough handcrafted textures, and natural patterns. Ideal for lifestyle brands, dining, travel, and artisan product showcases.
- 关键词：赤陶、大地色、地中海、暖调、手工、陶土、自然、温暖
- 素材：[规格](../styles/terracotta.md)｜[CSS 变量](../registry/terracotta.json)｜[封面](../../assets/covers/terracotta.svg)
- 源页面：https://www.stylekit.top/zh/styles/terracotta

## `solarpunk` 太阳朋克 / Solarpunk

- 类型：视觉风格｜源站分类：现代
- 配色：primary `#2d6a4f`｜secondary `#f0fdf4`｜accent `#fbbf24` `#22c55e` `#0ea5e9`
- 摘要：生态未来主义的乌托邦愿景，融合可持续科技与自然元素，明亮的绿色调、太阳能美学和有机形态。
- English: An optimistic eco-futurism style blending nature and technology in harmonious aesthetics. Organic curves, plant elements, warm gradients, and soft rounded corners. Ideal for eco-friendly, sustainable development, and green tech products.
- 关键词：太阳朋克、生态未来、可持续、绿色科技、乌托邦、自然
- 素材：[规格](../styles/solarpunk.md)｜[CSS 变量](../registry/solarpunk.json)｜[封面](../../assets/covers/solarpunk.svg)
- 源页面：https://www.stylekit.top/zh/styles/solarpunk

## `cottagecore` 田园核风 / Cottagecore

- 类型：视觉风格｜源站分类：复古
- 标签：retro、hand-drawn、texture-heavy
- 配色：primary `#5a8f5a`｜secondary `#f5f0e1`｜accent `#f5d75f` `#8b7355` `#d4a0a0`
- 摘要：灵感源自乡村田园生活的设计风格，柔和自然色、花卉纹样、手工质感和温馨舒适的氛围，传递对简单纯粹生活的向往。
- English: Pastoral countryside aesthetics with floral patterns, embroidery textures, mushroom elements, and cozy homey feel. Soft serif fonts, rounded corners, and warm natural colors evoke a longing for simple rural life.
- 关键词：田园、乡村、花卉、手工、温馨、自然
- 素材：[规格](../styles/cottagecore.md)｜[CSS 变量](../registry/cottagecore.json)｜[封面](../../assets/covers/cottagecore.svg)
- 源页面：https://www.stylekit.top/zh/styles/cottagecore

## `zen-garden` 枯山水 / Zen Garden

- 类型：视觉风格｜源站分类：极简
- 配色：primary `#4a5548`｜secondary `#f5f3ee`｜accent `#8a9a7b` `#c4bba8` `#7a7062`
- 摘要：日本枯山水庭园的数字化诠释，以砂纹、石组、苔藓为灵感，追求极致静谧与冥想感。沙白与苔绿的搭配传递出自然之道的宁静力量。
- English: A digital interpretation of Japanese Karesansui dry landscape gardens, inspired by raked sand patterns, stone arrangements, and moss, pursuing ultimate tranquility and meditative calm. The pairing of sand white and moss green conveys the serene power of nature.
- 关键词：枯山水、日式、禅、砂纹、石组、苔藓、冥想、庭园、karesansui
- 素材：[规格](../styles/zen-garden.md)｜[CSS 变量](../registry/zen-garden.json)｜[封面](../../assets/covers/zen-garden.svg)
- 源页面：https://www.stylekit.top/zh/styles/zen-garden

## `wabi-sabi` 侘寂风 / Wabi-Sabi

- 类型：视觉风格｜源站分类：极简
- 配色：primary `#3a3a3a`｜secondary `#f2ede4`｜accent `#8a9a7b` `#b5a78c` `#8b6f4e`
- 摘要：日本侘寂美学的数字化呈现，崇尚不完美之美、自然衰老之雅和极致留白之禅，以墨色、茶色和纸张质感传递东方诗意。
- English: A digital expression of Japanese Wabi-Sabi aesthetics, celebrating the beauty of imperfection, the elegance of natural aging, and the zen of extreme whitespace, conveyed through ink tones, tea hues, and paper textures.
- 关键词：侘寂、日式、禅、不完美、留白、Ma、纸张、自然、东方
- 素材：[规格](../styles/wabi-sabi.md)｜[CSS 变量](../registry/wabi-sabi.json)｜[封面](../../assets/covers/wabi-sabi.svg)
- 源页面：https://www.stylekit.top/zh/styles/wabi-sabi

## `japanese-fresh` 日系清新风 / Japanese Fresh

- 类型：视觉风格｜源站分类：极简
- 配色：primary `#64b5f6`｜secondary `#fafaf8`｜accent `#98d8c8` `#ffb7c5` `#b8d4e3`
- 摘要：以淡雅配色、大面积留白和纤细线条为特征的日系清新设计，营造清新治愈、轻盈透气的视觉感受。
- English: Centered on Ma (space) philosophy, wabi-sabi aesthetics, and extreme breathing room, using hairline borders, botanical line-drawing accents, and minimal warm neutral colors to create a serene, healing design experience.
- 关键词：日系、清新、淡雅、轻量、简约、治愈、生活
- 素材：[规格](../styles/japanese-fresh.md)｜[CSS 变量](../registry/japanese-fresh.json)｜[封面](../../assets/covers/japanese-fresh.svg)
- 源页面：https://www.stylekit.top/zh/styles/japanese-fresh

## `ink-wash` 水墨画风 / Ink Wash

- 类型：视觉风格｜源站分类：极简
- 配色：primary `#2c2c2c`｜secondary `#f8f5f0`｜accent `#6b7b6e` `#a89279` `#c4b9a8`
- 摘要：源自中国传统水墨画的设计风格，以墨色浓淡干湿变化营造空灵意境，大量留白表达'气韵生动'，适合文化品牌、茶道、书法和东方美学项目。
- English: A design style rooted in traditional Chinese ink wash painting, creating ethereal moods through variations in ink density and moisture, with generous whitespace expressing 'vivid spirit resonance'. Ideal for cultural brands, tea ceremony, calligraphy, and Eastern aesthetics projects.
- 关键词：水墨、国画、留白、意境、东方、书法、文化、气韵
- 素材：[规格](../styles/ink-wash.md)｜[CSS 变量](../registry/ink-wash.json)｜[封面](../../assets/covers/ink-wash.svg)
- 源页面：https://www.stylekit.top/zh/styles/ink-wash

## `warm-organic` 暖感有机风 / Warm Organic

- 类型：视觉风格｜源站分类：极简
- 标签：texture-heavy
- 配色：primary `#2D2A24`｜secondary `#F5F0EB`｜accent `#C86A4A` `#7A8B5E` `#D4BFA5` `#E8DED1`
- 摘要：温暖自然的大地色设计风格：赤陶与黏土色调、柔和阴影、自然纹理、有机曲线。适合建筑师、产品设计师、室内设计师和手工艺术家的作品集。
- English: A warm, naturalist portfolio style for architects, interior designers, product designers, ceramic artists, and landscape architects. Think warm-toned minimalism: terracotta and clay colors, natural textures, soft shadows, organic curves, and a palpable sense of craft. The design itself feels handmade — like it was printed on textured paper.
- 关键词：有机、温暖、自然、大地色、陶土、作品集、手工、建筑师
- 素材：[规格](../styles/warm-organic.md)｜[CSS 变量](../registry/warm-organic.json)｜[封面](../../assets/covers/warm-organic.svg)
- 源页面：https://www.stylekit.top/zh/styles/warm-organic
