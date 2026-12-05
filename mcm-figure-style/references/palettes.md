# 色板说明

所有色板定义在 `scripts/mcm_style.py` 的 `PALETTES`。来源：对 10 篇 O 奖论文（2025 A/B/C/D/F，2026 A/B/C×2/E）正文页面做饱和像素 k-means 聚类（6 类）。注意 2025 年那 4 篇带青色水印（数模乐园），其青色比例被高估，已在归纳时剔除。

## 每篇论文的主色（占着色像素比例）

| 论文 | 主色簇（按占比） | 归纳 |
|---|---|---|
| 2519935 (2025 D, 欧拉奖) | #8692B8 25%, #F0C9AB 24%, #5D7299 20%, #ADBCDB 15%, #C99578 11% | 靛紫/长春花 + 桃色，冷暖约 6:4 |
| 2611034 (2026 C) | #AFDBE1 30%, #6E8491 24%, #89B2BD 20%, #F1D0B3 9%, #BE8C81 4% | 青色单色系 + 鲑红强调 |
| 2604153 (2026 E) | #97BED5 36%, #6C92AB 22%, #4B6880 15%, #206FAA 12%, #EADFA8 8% | 钢蓝单色系 + 沙金 |
| 2608346 (2026 A) | #77859A 30%, #9FAEDC 28%, #4E555F 16%, #DBCEA4 11%, #F0971B 10% | 灰蓝 + 橙 |
| 2625185 (2026 B) | #738595 27%, #596875 19%, #374351 17%, #8FA4B3 15%, #BDDAF1 14% | 几乎全冷色，图少 |
| 2627711 (2026 C) | #778A94 33%, #37595F 22%, #9DC9D8 16%, #DED297 12%, #5CB869 10%, #E46258 5% | 冷灰 + 少量黄/绿/红 |
| 2500759 (2025 C) | #6F96AB 24%, #B5A481 9%, #BE601C 4%（另有水印青） | 钢蓝 + 棕橙 |
| 2501687 (2025 B) | #7C97C4 30%, #886A79 16%, #C29F5C 8% | 蓝 + 紫红 |
| 2504223 (2025 F) | #868884 15%, #E7A5A5 10%, #44A2D5 4%（另有水印青） | 蓝 + 粉 |
| 2500836 (2025 A) | 照片 + jet 色图为主 | 反例：jet 色图不推荐 |

共同规律：**冷色系做主体、一个暖色做强调、灰色做背景/基线**；饱和度偏低（莫兰迪感），没有纯红纯绿的大面积使用。

## 四套色板

| 名称 | primary | accent | secondary | light | light_accent | 适用 |
|---|---|---|---|---|---|---|
| `euler` | #4C5D91 | #E8956A | #A99BCF | #E4E1F1 | #FBE3D0 | 网络/城市/社会/政策类；欧拉奖同款气质 |
| `teal` | #2F7F91 | #E2876A | #7DB3C0 | #DCEEF1 | #F8DDD2 | 数据洞察、评价、机制设计 |
| `steel` | #206FAA | #D9A441 | #6C92AB | #DDEAF4 | #F6EACB | 工程/物理/能源/工业过程（如传感器、信号处理） |
| `slate` | #3E5C76 | #E07B39 | #748CA3 | #E3EAF0 | #FBE2D0 | 最稳重；公式多、图少的论文 |

`series`（多系列顺序）前 3 色的检查结果（`python scripts/mcm_style.py`）：

```
euler  normal 26.5 | deuteranopia 25.3 | protanopia 23.8 | tritanopia 28.8 | 灰度 ΔL 12.1
teal   normal 19.9 | deuteranopia 18.7 | protanopia 19.5 | tritanopia 20.8 | 灰度 ΔL 16.1
steel  normal 29.7 | deuteranopia 30.3 | protanopia 30.0 | tritanopia 26.0 | 灰度 ΔL 21.7
slate  normal 21.6 | deuteranopia 21.4 | protanopia 21.9 | tritanopia 22.1 | 灰度 ΔL 20.0
```

（ΔE 为 CIELAB 最小两两距离；>15 一般可分辨。）若自定义色板，用 `ms.check_palette([...])` 复核。

## 语义分配速查

| 角色 | 颜色 | 说明 |
|---|---|---|
| 我们的模型 / 主结果 / 被强调的柱 | `C.primary` | 全文固定 |
| 基线、对照、其余类别 | `C.baseline`（灰） | 永远是灰，不要给基线鲜艳色 |
| 第二系列（改进前/拟合线/另一工况） | `C.accent` 或 `C.secondary` | 两系列对比时用 accent，冷暖对比最强 |
| 关键区间、最优点、异常段 | `C.accent` / `C.light_accent` 底色 | 一张图只强调一处 |
| 置信带、区域底色、表头底色 | `C.light` | 与 LaTeX 表头色同名 |
| 增益 / 损失（仅限有正负的变化量） | `C.good` / `C.bad` | 不用于区分类别 |
| 注释文字、箭头、轮廓 | `C.dark` | |

## 与 LaTeX 共享

mcm-latex-layout 的 `o-style.sty` 用同样的十六进制值定义了 `mcmPrimary`、`mcmAccent`、`mcmLight`、`mcmLightAccent`、`mcmDark`，用 `\mcmpalette{euler}` 切换。换色板时两边一起换。
