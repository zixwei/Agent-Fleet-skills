# 口语词 → 候选风格（本库整理）

用户说的“高级感”“科技感”“可爱”“复古”这类词，不是源站字段。源站给的是每条风格的 `keywords`（中文短标签）、`tags`（英文字段）和中文简介。本文件把这些口语词整理成可查的对应表，省掉在 148 条风格里逐个翻找的过程。

**本表的对应关系是本库的整理判断，不是 StyleKit 数据。**每一行的依据都能在 `references/catalog.json` 的 `keywords` / `tags` / `descriptionZh` 里核对，最终以 `references/styles/<slug>.md` 的规格为准；两者冲突时以规格为准。

## 怎么用

1. 把用户的话拆成三层：**做什么**（场景）、**什么感觉**（调性）、**什么版式或材质**（结构 / 效果）。
2. 调性查表 1，场景查表 2，材质与年代查表 3、表 4。表 2 最后一列是该场景对应的组。
3. 候选多于 2 条时读组的对比文件 `references/groups/<gid>.md`：对比表看数值差异（圆角、底色、主色、关键词、规则条数），对比图 `assets/sheets/<gid>.jpg` 直接看观感，再决定读哪 1–2 条规格。
4. 词不在表里：按场景进组文件，对比表的“关键词”列就是源站 keywords；仍无匹配再搜 `references/catalog.json`。真实的库内无匹配就明说，不要硬凑。
5. 用户给的是纯情绪词、又分岔到互斥路线时，先按场景定路线；场景也不明就问一句，把两个具体选项摆出来，例如“偏大理石金饰的奢华，还是偏大留白的极简？”。

## 表 1：调性与氛围

| 用户常说的词 | 首选（按序） | 备选 | 什么时候换线 |
| --- | --- | --- | --- |
| 高级感、轻奢、贵气 | `luxury-retail`、`marble-luxury`、`luxe-lookbook` | `apple-style`、`monochrome`、`art-deco`、`korean-minimal` | 科技产品走 `apple-style`；摄影与作品集走 `monochrome`（源站关键词里写明“高级感”）；1920 年代味道走 `art-deco` |
| 精致、细腻、克制 | `korean-minimal`、`apple-style` | `luxe-lookbook`、`linear-style`、`monochrome` | 面向开发者、工具类走 `linear-style` |
| 科技感、未来感、数字化 | `stripe-style`、`apple-style` | `cyberpunk-neon`、`holographic`、`sci-fi-hud`、`shader-gradient`、`particle`、`cyber-chinese`、`cyber-wafuu`、`solarpunk` | B2B 客户不要上霓虹；东方未来走 `cyber-chinese` 或 `cyber-wafuu`；绿色可持续未来走 `solarpunk` |
| 极简、简洁、干净、留白 | `minimalist-flat`、`monochrome`、`apple-style` | `swiss-style`、`notion-style`、`korean-minimal`、`japanese-fresh`、`wabi-sabi`、`editorial` | 要理性排版骨架走 `swiss-style`；要文学气息走 `editorial` 或 `wabi-sabi`；要工具感走 `notion-style` |
| 专业、可信、企业、B2B | `corporate-clean`、`stripe-style` | `github-style`、`linear-style`、`distill-style` | 面向开发者走 `github-style` 或 `developer-terminal` |
| 柔和、亲和、温柔、治愈 | `soft-ui`、`watercolor-style`、`ghibli-style` | `pastel-ui`、`korean-minimal`、`cottagecore`、`japanese-fresh`、`warm-organic`、`zen-garden` | 儿童与玩具感走 `claymorphism` |
| 可爱、萌、甜、少女 | `kawaii-minimal`、`claymorphism` | `pastel-ui`、`shoujo-manga`、`gothic-lolita`、`soft-ui` | 漫画或 IP 向走 `shoujo-manga`；哥特少女走 `gothic-lolita` |
| 大胆、张扬、有态度、冲击力 | `geometric-bold`、`neo-brutalist`、`dopamine-design` | `memphis`、`studio-bold`、`maximalism`、`pop-art`、`acid-graphics`、`oversized-typography`、`brutalist-web`、`anti-design`、`neo-brutalist-soft`、`neo-brutalist-playful` | 要“故意难看”的反设计走 `anti-design` 或 `brutalist-web`；要动起来的排版走 `kinetic-typography`；野兽派嫌太冲就用 `neo-brutalist-soft`，要年轻活泼用 `neo-brutalist-playful` |
| 暗色、夜间、护眼、酷 | `dark-mode`、`linear-style` | `macos-vibrancy`、`gallery-dark`、`film-noir`、`cyberpunk-neon`、`synthwave`、`dark-academia`、`pastel-goth` | 先确认用户是要深色界面，还是只是想要“贵”：浅色同样能高级，`luxury-retail`、`marble-luxury`、`apple-style` 都是浅色 |
| 神秘、哥特、暗黑奇幻 | `gothic`、`witchcore`、`magic-circle` | `gothic-lolita`、`dark-academia`、`medieval-manuscript`、`surrealism`、`film-noir` | 宗教、巫术题材注意使用边界 |
| 游戏感、电竞、HUD | `sci-fi-hud`、`cyberpunk-neon` | `jrpg`、`mecha`、`arcade-crt`、`visual-novel`、`pixel-art`、`neon-samurai` | 像素怀旧走 `pixel-art` 或 `arcade-crt` |
| 二次元、动漫、漫画 | `cel-shading`、`comic-style`、`shoujo-manga` | `pixel-anime`、`visual-novel`、`ghibli-style`、`cyber-anime` | 少女恋爱向走 `shoujo-manga`；吉卜力式治愈走 `ghibli-style` |
| 手绘、手作、涂鸦、纸张 | `sketch-style`、`hand-drawn-doodle`、`paper-craft` | `watercolor-style`、`watercolor-art`、`collage-art`、`risograph`、`comic-style` | 颜料晕染走 `watercolor-art`；印刷网点走 `risograph` |
| 东方、国风、和风、禅意、水墨 | `ink-wash`、`wabi-sabi`、`zen-garden` | `japanese-fresh`、`ukiyo-e-digital`、`cyber-wafuu`、`neon-samurai`、`cyber-chinese` | 科技国潮走 `cyber-chinese`；霓虹和风走 `cyber-wafuu` 或 `neon-samurai`；浮世绘质感走 `ukiyo-e-digital` |
| 民族、节庆、纹样 | `islamic-geometric`、`indian-festive`、`african-textile` | `art-nouveau`、`victorian-botanical`、`medieval-manuscript` | 使用前确认文化语境，避免混用符号 |
| 街头、潮流、潮牌 | `graffiti-street`、`dopamine-design` | `neon-tokyo`、`pop-art`、`acid-graphics`、`memphis`、`brutalist-web` | 都市夜景走 `neon-tokyo`；锐舞酸性走 `acid-graphics` |
| 学术、论文、研究、严肃 | `latex-paper`、`distill-style` | `dark-academia`、`editorial`、`monochrome` | 正式论文排版走 `latex-paper`；研究科普带边注走 `distill-style` |
| 报纸、杂志、编辑感 | `editorial`、`magazine-grid` | `swiss-poster`、`mobile-editorial`、`parallax-editorial`、`collage-art` | 移动端阅读走 `mobile-editorial`；海报式排版走 `swiss-poster` |
| 电影感、影像感、叙事 | `cinematic-video-hero`、`film-noir` | `scrollytelling`、`gallery-dark`、`immersive-photo`、`launch-keynote` | 长报道式滚动叙事走 `scrollytelling`；产品揭幕走 `launch-keynote` |
| 温暖、自然、大地色、质朴 | `natural-organic`、`terracotta`、`warm-organic` | `scandinavian`、`cottagecore`、`fresh-market`、`solarpunk`、`warm-dashboard` | 北欧感走 `scandinavian`；食品与农业走 `fresh-market` |
| 软糯、有体积、气泡感 | `claymorphism`、`neumorphism`、`y2k` | `soft-ui`、`frutiger-aero` | 千禧年气泡塑料走 `y2k` 或 `frutiger-aero` |
| 结构感、骨架清晰、有序 | `swiss-style`、`bauhaus`、`blueprint` | `constructivism`、`f-pattern-layout`、`holy-grail-layout` | 工程图味道走 `blueprint` |
| 热闹、丰富、信息扎实 | `maximalism`、`dopamine-design` | `collage-art`、`pop-art`、`memphis`、`indian-festive` | 版式密集与色彩密集是两回事，前者看 `data-dense` |

## 表 2：场景与结构

| 场景 | 首选（按序） | 备选 | 组（`<gid>`） |
| --- | --- | --- | --- |
| 后台、仪表盘、管理工具 | `data-dense`、`dashboard-layout`、`sidebar-fixed` | `holy-grail-layout`、`github-style`、`linear-style`、`developer-terminal`、`warm-dashboard`、`dark-mode`、`macos-vibrancy` | admin-tools |
| 官网、SaaS 营销页、定价页 | `corporate-clean`、`stripe-style`、`minimalist-flat` | `monochrome`、`swiss-style`、`modern-gradient`、`shader-gradient`、`bento-grid`、`launch-keynote`、`marble-luxury`、`particle`、`glassmorphism`、`liquid-glass` | saas-marketing |
| 落地页、首屏 | `hero-fullscreen`、`cinematic-video-hero`、`immersive-photo` | `full-page-scroll`、`parallax-sections`、`scrollytelling`、`split-screen`、`oversized-typography`、`kinetic-typography`、`f-pattern-layout`、`z-pattern-layout` | landing-hero |
| 作品集、创意展示、画廊 | `masonry-flow`、`horizontal-gallery`、`asymmetric-grid` | `studio-bold`、`gallery-dark`、`swiss-poster`、`geometric-bold`、`op-art`、`generative-art`、`blueprint` | portfolio-creative |
| 长文、博客、文档、知识库 | `editorial`、`notion-style`、`f-pattern-layout` | `magazine-grid`、`mobile-editorial`、`distill-style`、`latex-paper`、`timeline-vertical`、`card-stack` | editorial-content |
| 电商、商品页、购物车 | `shopify-clean`、`luxury-retail` | `fresh-market`、`luxe-lookbook`、`tropical-paradise` | ecommerce |
| 游戏、HUD、状态面板 | `sci-fi-hud`、`jrpg`、`visual-novel` | `arcade-crt`、`pixel-art`、`pixel-anime`、`mecha`、`magic-circle`、`cel-shading` | game-anime |
| 移动 App、手机界面 | `soft-ui`、`material-design`、`pastel-ui` | `fluent-design`、`soft-utility`、`korean-minimal`、`claymorphism`、`neumorphism`、`kawaii-minimal`、`mobile-editorial` | consumer-app |
| 桌面软件、系统工具 | `macos-vibrancy`、`fluent-design` | `dark-mode`、`developer-terminal`、`github-style` | admin-tools |
| 品牌、自然、生活方式内容 | `natural-organic`、`japanese-fresh`、`wabi-sabi` | `scandinavian`、`terracotta`、`cottagecore`、`solarpunk`、`zen-garden`、`warm-organic`、`tropical-paradise` | lifestyle-natural |
| 时间线、历程、流程说明 | `timeline-vertical`、`scrollytelling` | `card-stack`、`parallax-editorial` | editorial-content |
| 发布、揭幕、单页活动 | `launch-keynote`、`hero-fullscreen` | `particle`、`neon-gradient`、`kinetic-typography`、`shader-gradient` | landing-hero |

## 表 3：材质与效果

| 用户常说的词 | 首选（按序） | 备选 |
| --- | --- | --- |
| 毛玻璃、半透明、亚克力 | `glassmorphism`、`macos-vibrancy` | `liquid-glass`、`fluent-design`、`frutiger-aero`、`y2k` |
| 液态玻璃、彩虹折射 | `liquid-glass` | `holographic`、`shader-gradient`、`glassmorphism` |
| 新拟物、微凸起、同色凹凸 | `neumorphism` | `soft-ui`、`claymorphism`、`skeuomorphism` |
| 粘土、玩具、3D 立体 | `claymorphism` | `skeuomorphism`、`neumorphism`、`card-stack`、`y2k` |
| 拟物、真实材质、写实 | `skeuomorphism` | `paper-craft`、`marble-luxury`、`frutiger-aero` |
| 渐变、光效、发光 | `modern-gradient`、`shader-gradient` | `neon-gradient`、`holographic`、`synthwave`、`fluent-design`、`particle` |
| 故障、失真、信号噪点 | `glitch-art`、`broadcast-glitch` | `vhs-aesthetic`、`arcade-crt`、`generative-art` |
| 半色调、网点、印刷 | `risograph`、`pop-art` | `comic-style`、`swiss-poster`、`blueprint` |
| 像素、8-bit、复古游戏机 | `pixel-art`、`pixel-anime` | `arcade-crt`、`jrpg`、`glitch-art` |
| 纸张、水彩、油画、拼贴 | `watercolor-style`、`watercolor-art`、`impressionist-oil` | `sketch-style`、`collage-art`、`paper-craft`、`wabi-sabi`、`latex-paper` |
| 大理石、金饰、高级材质 | `marble-luxury`、`art-deco` | `luxe-lookbook`、`victorian-botanical` |
| 蓝图、工程图纸、坐标系 | `blueprint` | `developer-terminal`、`constructivism`、`generative-art` |
| 全息、彩虹、棱镜 | `holographic` | `liquid-glass`、`sci-fi-hud`、`cyber-anime` |
| 几何、光学错觉、会动 | `op-art`、`geometric-bold` | `bauhaus`、`constructivism`、`cubism`、`memphis`、`kinetic-constructivism` |
| 生成、算法、程序化图案 | `generative-art` | `particle`、`glitch-art`、`op-art` |

## 表 4：年代与流派

| 用户常说的词 | 首选（按序） | 备选 |
| --- | --- | --- |
| 1920 年代、装饰艺术、盖茨比 | `art-deco` | `marble-luxury`、`luxe-lookbook` |
| 中世纪、手抄本、羊皮纸 | `medieval-manuscript` | `gothic`、`dark-academia` |
| 维多利亚、植物图谱、博物 | `victorian-botanical` | `steampunk`、`gothic-lolita`、`art-nouveau` |
| 新艺术、穆夏、藤蔓曲线 | `art-nouveau` | `victorian-botanical`、`mid-century-modern` |
| 包豪斯、现代主义、原色几何 | `bauhaus` | `swiss-style`、`constructivism` |
| 50–60 年代、原子时代、中期现代 | `mid-century-modern` | `art-deco`、`bauhaus` |
| 80 年代、合成波、蒸汽波 | `synthwave`、`vaporwave` | `outrun`、`memphis`、`vhs-aesthetic`、`arcade-crt`、`pixel-art` |
| 90 年代、低保真、网页原始感 | `brutalist-web`、`anti-design` | `risograph`、`frutiger-aero` |
| 千禧年、Y2K、2000 年代 | `y2k`、`frutiger-aero` | `holographic`、`memphis` |
| 蒸汽朋克、齿轮、黄铜 | `steampunk` | `mecha`、`victorian-botanical`、`medieval-manuscript` |
| 苏联宣传、对角线、海报 | `constructivism` | `kinetic-constructivism`、`swiss-poster` |
| 泛年代复古，说不清哪年 | `retro-vintage` | `mid-century-modern`、`risograph`、`film-noir` |

## 拆词示例

- “有科技感的后台数据页面”：场景 → 后台（组 admin-tools）；调性 → 科技感但面向内部员工，不上霓虹。先读 `dark-mode`、`linear-style`，结构用 `data-dense` 加 `dashboard-layout`。
- “可爱一点的记账 App”：场景 → 移动 App（组 consumer-app）；调性 → 可爱。首选 `kawaii-minimal` 或 `pastel-ui`；要玩具手感才上 `claymorphism`。
- “像旧报纸一样的博客”：场景 → 长文阅读（组 editorial-content）；调性 → 印刷怀旧。首选 `editorial`，印刷味再加 `risograph` 或 `monochrome`。
- “国风但别土”：场景 → 品牌或内容站（组 lifestyle-natural 或 cultural-pattern）；调性 → 东方。首选 `ink-wash` 或 `wabi-sabi`，按它们的约束限制色数和装饰；要科技感换 `cyber-chinese`。
- “高级感的作品集”：场景 → 作品集（组 portfolio-creative）；调性 → 高级感。此时不选 `luxury-retail`（那是零售语境），走 `monochrome` 或 `gallery-dark`，版式用 `masonry-flow` 或 `horizontal-gallery`。

## 容易说错的词

- **“高级感”不等于深色。**深色只是其中一条路线，源站 148 条里深色基底的风格约三分之一；浅色的 `luxury-retail`、`marble-luxury`、`apple-style` 同样被源站标为高端。用户没明说深色时，先按场景定浅深。
- **“科技感”不等于赛博霓虹。**霓虹类（`cyberpunk-neon`、`neon-gradient`、`synthwave`）适合面向玩家的消费场景，企业官网与后台用 `stripe-style`、`apple-style` 更稳。
- **“简洁”不等于空白。**极简风格自带明确的间距、层级与留白约束，把内容删掉并不会变成极简，反而会失去它们定义的节奏。
- **“可爱”分两条线。**`claymorphism` 偏玩具与儿童，`kawaii-minimal` 偏消费 App；选错方向后圆角、阴影、配色的量级都会偏。
- **“国风土”多半是配色数量失控。**东方类风格（`ink-wash`、`wabi-sabi`、`zen-garden`）的约束里通常限制色数与装饰密度，按它们的 Must Follow 执行通常就能解决，不必自创配色。

## 表里查不到时

1. 按场景进 `references/groups/<gid>.md`，对比表的“关键词”列是源站 `keywords` 前 4 个，通常够定位。
2. 还想扩：搜 `references/catalog.json` 的 `keywords` 字段（每条 3–8 个中文短标签），或按 `tags` 筛（`dark-theme`、`high-contrast`、`game-ui`、`hand-drawn`、`texture-heavy`、`anime-aesthetic`、`glassmorphic`、`retro`、`colorful`、`geometric`、`gradient`、`responsive`、`brand-inspired`）。
3. 都不匹配：说“库内无匹配风格”，按通用设计原则处理并把自拟规则标注为无来源依据。

本文件约 16 KB，比组的对比文件略大，可以整体读，读完直接进组的对比图与 1–2 条规格；`references/styles/<slug>.md` 单条 15–23 KB，不要批量读。
