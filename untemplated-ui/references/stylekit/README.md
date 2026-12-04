# StyleKit 风格素材库

给 AI 助手（Codex、Claude Code 等）调用的本地 UI 风格素材库：把 [StyleKit](https://www.stylekit.top) 的 148 条公开风格素材镜像到本地，按使用场景分成 13 组，并提供目录索引、配色速查、组件配方与页面骨架。

本目录位于 `untemplated-ui` skill 的 `references/stylekit/`，不是独立 skill；入口与授权边界见 skill 根目录的 `SKILL.md`，本目录的使用原则见 `guide.md`。

## 文件结构

```text
guide.md                            入口：使用原则、场景路由、加载预算
README.md                           分发目录与使用方式
NOTICE.md                           来源与 MIT 许可全文
skill 根目录 agents/openai.yaml       界面显示名与简介
preferences/selection-defaults.md 可替换的选择默认
references/catalog.md               13 组总览与全部 slug
references/catalog.json             机器可读索引（含本地路径）
references/groups/<gid>.md          13 个场景组：对比表、对比图链接与逐条摘要
references/wording-map.md           口语词到候选风格的映射（本库整理，非源站字段）
references/color-palettes.md        按源站分类的配色速查
references/component-registry.md    175 条组件配方
references/layout-archetypes.md     16 个页面骨架
references/styles/<slug>.md         148 条风格完整规格
references/registry/<slug>.json     148 个 shadcn 主题变量
assets/covers/<slug>.svg           148 张预览图
assets/sheets/<gid>.jpg            13 张组对比图（每组一张封面拼图）
```

## 数量（2026-09-21 抓取）

- 148 条风格：视觉风格 130 + 布局结构 18
- 源站分类：表现 54、现代 43、复古 26、极简 25
- 13 个使用场景组
- 175 条组件配方，16 个页面骨架；13 张组对比图
- 口语词映射覆盖全部 148 个 slug（高级感 / 科技感 / 可爱 / 复古等 → 候选 slug）
- 目录 API 提供 primary / secondary / accent 色值；完整语义角色（background、foreground、border 等）在 registry JSON 中

## 怎么用

AI 助手读取 `guide.md` 后按场景组挑风格，只加载命中的 1–2 条风格规格。用户只给口语词时先查 `references/wording-map.md`；组内比较先看 `assets/sheets/<gid>.jpg` 对比图，再看组文件的对比表。人工浏览时直接看 `references/catalog.md`，预览图在 `assets/covers/`。

## 许可与致谢

- 风格素材版权归 [AnxForever/stylekit](https://github.com/AnxForever/stylekit) 所有，MIT 许可。本库逐字镜像并保留来源注释，见 `NOTICE.md`。
- 本库的整理部分（分组、目录、速查、脚本）同样以 MIT 许可分发。

## 上游官方渠道

本库是离线镜像，字段停留在抓取日。联网可用时，官方渠道通常更新更快：

- 官方 skill：`npx skills add AnxForever/stylekit-skill`
- CLI 包：`stylekit-cli`（npm）
- MCP 包：`stylekit-mcp`（npm）
- shadcn 主题：`npx shadcn add https://www.stylekit.top/r/<slug>.json`
