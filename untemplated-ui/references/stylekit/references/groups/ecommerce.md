# 电商与零售 `ecommerce`

商品陈列、价格层级与结账路径；图片占比与信任元素优先。

整组对比图：[assets/sheets/ecommerce.jpg](../../assets/sheets/ecommerce.jpg)——本组 5 条风格的封面拼图；部分封面内自带关键数值，可先看图再决定读哪条。

先按下面的表筛出 1-2 条候选，再打开对应 `styles/slug.md` 读完整约束。列的含义：

- 圆角：该条 `registry/slug.json` 的 `radius`，从 `0`（直角）到全圆。
- 基底：`light.background` 的明度，>=45% 记为浅；该条 light 与 dark 变量相同时只算一套底色。
- 主色：源站目录的 `colors.primary`。
- 关键词：源站目录 `keywords` 的前 4 个，完整列表见下方每条。
- 规格：`styles/slug.md` 体积 / 规则条目数（`Do's`、`Don'ts`、`AI Rules` 与全部约束区块的条目合计；数值越高约束越细，越要逐条照做）。

| slug | 名称 | 源站分类 | 类型 | 圆角 | 基底 | 主色 | 关键词 | 规格 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [`shopify-clean`](../styles/shopify-clean.md) | 清爽电商 / Shopify Clean | 现代 | 视觉风格 | 8px | 浅 | `#ffffff` | 电商、独立站、产品展示、购物车 | 8 KB · 23 条 |
| [`luxury-retail`](../styles/luxury-retail.md) | 奢品零售 / Luxury Retail | 现代 | 视觉风格 | 2px | 浅 | `#faf9f6` | 奢侈品、高端、品牌、零售 | 8 KB · 25 条 |
| [`fresh-market`](../styles/fresh-market.md) | 鲜活市集 / Fresh Market | 现代 | 视觉风格 | 16px | 浅 | `#fef9f0` | 生鲜、食品、有机、电商 | 9 KB · 24 条 |
| [`luxe-lookbook`](../styles/luxe-lookbook.md) | 奢华画册 / Luxe Lookbook | 表现 | 视觉风格 | 直角 | 浅 | `#141210` | 奢华、时装、画册、高级定制 | 14 KB · 30 条 |
| [`tropical-paradise`](../styles/tropical-paradise.md) | 热带天堂 / Tropical Paradise | 现代 | 视觉风格 | 16px | 浅 | `#00897b` | 热带、天堂、棕榈、花卉 | 11 KB · 36 条 |

## 本组逐条明细

下文每条：源站摘要与元数据来自 StyleKit 目录；完整设计 tokens、Do/Don't、AI 规则、组件示例与提示词在上表「规格」列所指的 `styles/slug.md`，本组共 5 条。

## `shopify-clean` 清爽电商 / Shopify Clean

- 类型：视觉风格｜源站分类：现代
- 标签：brand-inspired
- 配色：primary `#ffffff`｜secondary `#f7f7f8`｜accent `#008060` `#1a1a1a` `#e3e3e3` `#ffd700`
- 摘要：面向独立电商站的干净现代风格，以产品为核心，清晰的价格层级和流畅的购物转化路径。
- English: A clean, modern aesthetic built for independent storefronts. Product-first layouts with clear pricing hierarchy and smooth conversion paths.
- 关键词：电商、独立站、产品展示、购物车、DTC、Shopify
- 素材：[规格](../styles/shopify-clean.md)｜[CSS 变量](../registry/shopify-clean.json)｜[封面](../../assets/covers/shopify-clean.svg)
- 源页面：https://www.stylekit.top/zh/styles/shopify-clean

## `luxury-retail` 奢品零售 / Luxury Retail

- 类型：视觉风格｜源站分类：现代
- 配色：primary `#faf9f6`｜secondary `#1a1a1a`｜accent `#c9a96e` `#8b7355` `#e8e0d4` `#2c2c2c`
- 摘要：高端零售与奢侈品牌风格，大面积留白搭配衬线字体，金色与大理石质感传递尊贵感。
- English: Premium retail aesthetic with generous whitespace, serif typography, and gold-marble accents that communicate exclusivity and refinement.
- 关键词：奢侈品、高端、品牌、零售、大留白、衬线
- 素材：[规格](../styles/luxury-retail.md)｜[CSS 变量](../registry/luxury-retail.json)｜[封面](../../assets/covers/luxury-retail.svg)
- 源页面：https://www.stylekit.top/zh/styles/luxury-retail

## `fresh-market` 鲜活市集 / Fresh Market

- 类型：视觉风格｜源站分类：现代
- 配色：primary `#fef9f0`｜secondary `#2d5016`｜accent `#e8722a` `#f5c542` `#8b4513` `#d4e4bc`
- 摘要：面向食品生鲜与有机品牌的电商风格，暖色调圆润卡片搭配自然纹理，传递新鲜与信任。
- English: E-commerce style for food, grocery, and organic brands. Warm tones with rounded cards and natural textures convey freshness and trust.
- 关键词：生鲜、食品、有机、电商、暖色、自然
- 素材：[规格](../styles/fresh-market.md)｜[CSS 变量](../registry/fresh-market.json)｜[封面](../../assets/covers/fresh-market.svg)
- 源页面：https://www.stylekit.top/zh/styles/fresh-market

## `luxe-lookbook` 奢华画册 / Luxe Lookbook

- 类型：视觉风格｜源站分类：表现
- 配色：primary `#141210`｜secondary `#F7F5F1`｜accent `#9A7B4F` `#E8E3DB` `#6B6259`
- 摘要：时装屋数字旗舰的高级定制美学：瓷白底、墨黑字、一支哑光金；超大高对比 Didone 衬线做标题，通栏丝绸动态视频首屏，画册网格悬停揭图。留白即奢侈，克制即高级，数字如艺术品——像一家敢为一件大衣标价四千欧元的时装屋。
- English: The couture aesthetic of a fashion maison's digital flagship: a porcelain ground, ink-noir type, one muted gold; oversized high-contrast Didone serif display, a full-bleed silk-motion film hero, and a lookbook grid with hover image reveals. Absence is the luxury, restraint is the polish, numerals become art -- a house that charges four thousand euros for a coat.
- 关键词：奢华、时装、画册、高级定制、编辑排版、衬线、留白、瓷白、哑光金、极简奢侈、maison、lookbook
- 素材：[规格](../styles/luxe-lookbook.md)｜[CSS 变量](../registry/luxe-lookbook.json)｜[封面](../../assets/covers/luxe-lookbook.svg)
- 源页面：https://www.stylekit.top/zh/styles/luxe-lookbook

## `tropical-paradise` 热带天堂 / Tropical Paradise

- 类型：视觉风格｜源站分类：现代
- 标签：colorful
- 配色：primary `#00897b`｜secondary `#fffde7`｜accent `#ff6f61` `#ffc107` `#4caf50`
- 摘要：热带度假风设计，棕榈叶、鲜艳花卉色彩、阳光沙滩的明快基调。适合旅游、度假村、生活方式和餐饮品牌。
- English: Tropical resort-inspired design with palm leaves, vivid floral colors, and a bright sun-and-sand tone. Ideal for travel, resorts, lifestyle, and food-and-beverage brands.
- 关键词：热带、天堂、棕榈、花卉、阳光、度假、明快
- 素材：[规格](../styles/tropical-paradise.md)｜[CSS 变量](../registry/tropical-paradise.json)｜[封面](../../assets/covers/tropical-paradise.svg)
- 源页面：https://www.stylekit.top/zh/styles/tropical-paradise
