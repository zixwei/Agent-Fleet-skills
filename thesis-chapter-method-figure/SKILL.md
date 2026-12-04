---
name: thesis-chapter-method-figure
description: Use when creating, localizing, harmonizing, auditing, or repairing per-chapter core method architecture diagrams (研究内容“方法框架”配图 / X.2 核心方法总图) for a Computer Science Master's or PhD thesis — enforces three-track construction, serif academic typography (Songti SC + Times New Roman), pictorial-first contribution layout, STIX LaTeX formulas, strict OOXML rPr schema order, atomic CRC-safe saving, and locked multi-slide verification.
---

# 研究内容“方法框架”配图生成 (`thesis-chapter-method-figure`)

为计算机硕士/博士学位论文各核心方法章的 **`X.2 核心方法框架总图`**（以及开题、中期、预答辩、毕业答辩 PPT 中的方法架构页）构建**学术质感统一、图文并茂、口径与目录严丝合缝、全原生可编辑且跨软件零损坏**的多页 `.pptx` 配图体系。

与前两类配图技能明确分工：
- `thesis-overview-figure`：绪论鸟瞰全篇 2～4 个研究内容的递进关系总图；
- `thesis-chapter-problem-figure`：各章 `X.1` 极简“图 + 词组”痛点与关键问题图；
- **`thesis-chapter-method-figure`（本技能）**：各章 `X.2` 技术深度最高的方法架构图——需要同时承载**多模块数据流、训练/冻结角色区分、核心机制图解与关键优化目标公式**，并保证全篇 3～4 章方法图放进同一份论文/答辩 PPT 时视觉风格高度统一。

---

## 一、六条实战铁律（绝不妥协）

### 铁律 1：三轨差异化构建，严禁“一刀切”乱画或硬翻译
一个计算机硕博学位论文的 3～4 个核心研究内容通常处于不同成熟度，必须先分轨再动笔（详见 `references/three-track-design-and-style.md`）：
1. **轨道 A（已有顶会原论文可编辑源图）→ 忠实精译 + 质感升级 + 目录模块对齐**：
   完整继承原论文经审稿检验的构图、配色与图标，拒绝生硬机翻；将毕业论文目录 `X.2.x` 核心模块名自然融入标题栏与框内标签；务必剥离 `<mc:AlternateContent>` 中的英文位图回退副本。
2. **轨道 B（同体系延伸的新工作）→ 像素级风格继承 + 贡献篇幅放大**：
   精确复用基准章的色板 RGB、线宽（如 `1.5pt`）、大箭头（`lg`）、步骤方块、左下角虚线图例（`0.5pt lgDashDotDot`）与字号体系；但**绝不机械照搬旧框**——果断删掉与本章贡献无关的外围模块，把最大版面留给本章真正的创新机制（如样本组织、损失归一化、权重分配等），并用**微型轨迹/柱状对比图 + 高清公式**替代大段文字解释。
3. **轨道 C（跨范式/原创重构章节）→ 先调研顶会视觉语法或对齐用户草图，再图文具象化**：
   当一页方法图变成“纯文本框堆砌”且看不出框架机理差异时，立即停止微调字句！应先调研该细分方向顶会/前沿论文的代表性作图语法（如可训练 🔥 vs 冻结 ❄️、学生/教师独立 Logo、token/step 级热力图、策略回传虚线闭环），或严格按用户手绘结构草图逐列重构，并确保同一角色图标与同论文 `X.1` 关键问题图保持 100% 一致。

### 铁律 2：中英文衬线体统一（找回英文顶会原图的“学术质感”）
- 许多英文顶会原图翻译成中文后瞬间“质感崩塌、像普通汇报 PPT”，第一罪魁祸首就是**衬线体与无衬线体混搭**：原图采用 `Times New Roman` / `Georgia` 衬线字体与衬线数学符号，直接把中文换成 `PingFang SC` / 微软雅黑等 UI 无衬线体，视觉割裂感极强；
- **学术排版金标准**：中文统一采用衬线宋体（macOS 优先 `Songti SC`，Windows 优先 `SimSun` / 思源宋体），拉丁字母、变量与数学符号统一采用 **`Times New Roman`**；同级模块框锁定**严格 3 阶字号与字重梯度**，绝不逐框随意写死不同字号。

### 铁律 3：图文并茂、坚决消灭“文字墙”
- 方法架构图中任何优化模块（如损失归一化、显著性加权、奖励塑形）严禁塞进整段正文解释；
- 强制用**直观数据可视化元件**传达核心机理：微型轨迹对比（蓝方块 + 切分符号）、演化度柱状折线图、词元级热力色块、二维权重矩阵对比（`传统均匀 ✗` vs `本文聚焦 ✓`）、堆叠权重条等，文字压缩为 **2～8 字短标签 / 胶囊**。

### 铁律 4：高清 STIX 公式嵌图（避开裸 `oMath` 与 `cm` 字体渲染坑）
- 涉及复杂分式、求和或长目标函数时，不要手拼易错位的文本框分数，也不要强塞残缺的 `<a14:m>` 节点（容易在 QuickLook 或跨平台 PowerPoint 中整块隐形）；
- 使用 `scripts/method_pptx_toolkit.py render-latex` 基于 `matplotlib` 的 **`mathtext.fontset='stix'`**（与 `Times New Roman` 完美匹配）生成 **600 DPI 透明底紧裁 PNG** 后嵌入；避开 `cm` 字体在 `\left(...\right)` 高分式括号偶发渲染为 `!` 的坑。

### 铁律 5：严守 ECMA-376 `<a:rPr>` 子节点顺序（防 PowerPoint 静默吞掉宋体）
- 修改克隆自旧 PPT 的形状字体时，若直接向 `<a:rPr>` 末尾追加 `<a:ea>` 导致出现 `latin → cs → ea` 顺序，**PowerPoint 打开并保存时会按 XSD 规则静默删除 `<a:ea>`**，导致整页中文瞬间退回默认无衬线体！
- 必须严格按 **`<a:latin>` → `<a:ea>` → `<a:cs>`** 顺序插入到 `<a:sym>/<a:hlinkClick>/<a:rtl>/<a:extLst>` 之前（`<a:endParaRPr>` 同步处理），且跳过纯 Emoji 字符 run（如 🔥 / ❄️）。完整技术细节见 `references/ooxml-pitfalls-and-qa.md`。

### 铁律 6：原子写入 + CRC 校验 + 单页哈希锁（彻底杜绝“PPT 打开丢图损坏”）
- **高危事故预警**：当 Microsoft PowerPoint 正打开目标 `.pptx`（目录中存在 `~$<文件名>.pptx` 锁文件）时，若脚本原地覆盖写入，PowerPoint 的惰性媒体流偏移读取会在自动保存/关闭时写坏大量 `ppt/media/*.png` 的 CRC-32，导致重新打开时大量图片与公式凭空消失！
- **铁律防护**：
  1. 一切写入必须走**临时文件 → `zipfile.testzip()` + `PIL.Image.verify()` 全量校验 → `os.replace` 原子替换**；
  2. 修改已定稿多页 PPT 中的某一页时，必须校验其余锁定页的 **XML SHA-256 哈希**，并为每页保留干净的独立单页备份（`slide1..N.pptx`），随时支持无损合并修复；
  3. 检测到 `~$*.pptx` 锁文件时，必须明确提醒用户：**切勿点“保存”，直接关闭旧窗口后再重新打开新文件**。

---

## 二、标准 6 步工作流

### 第 1 步：全篇素材盘点与三轨定级
读取定稿的 `毕业论文框架.md`（或 `论文标题.md`、`框架设计与材料依据.md`）以及各章已有原论文 `.pptx` / `.pdf`、同论文 `X.1` 关键问题图素材，先输出全篇方法图分轨规划表：

| 页码 | 研究内容 | 对应目录 `X.2.x` 核心模块名 | 归属轨道 | 视觉基准 / 复用资产 | 核心放大呈现区 |
|---|---|---|---|---|---|
| Slide 1 | 研究内容一 | 模块 A、模块 B | 轨道 A（原图精译） | 原论文 `method.pptx` | 模块名对齐 + 衬线质感统一 |
| Slide 2 | 研究内容二 | 模块 C、模块 D | 轨道 C（重构/草图） | 顶会范式 + 已有子图 + 同论文角色图标 | 多轮推理链 + 图解化加权机制 |
| Slide 3 | 研究内容三 | 模块 E、模块 F | 轨道 A（原图精译） | 原论文 `method.pptx`（作为体系视觉基准） | 全套色板/线宽/箭头规范锁定 |
| Slide 4 | 研究内容四 | 模块 G、模块 H | 轨道 B（风格继承） | 100% 对齐 Slide 3 样式 | 放大样本组织与图解化损失优化 |

### 第 2 步：锁定基准视觉规范与统一画布
- 全篇多页方法图采用**统一宽屏画布**（推荐 `20.0 × 8.0 in`，与双栏/跨栏论文横向架构图比例高度一致）；
- 先精修并锁定 **轨道 A 基准页**（提取精确 RGB 色值、主框/箭头 `1.5pt` 线宽、大号箭头 `lg`、`0.5pt lgDashDotDot` 图例框、衬线字体与 3 阶字号），再向其余页面推广。

### 第 3 步：逐页深化与图文并茂打磨（一页一验收）
- **切忌一次性盲改所有页**：遵循“先基准页 → 再风格继承页 → 最后跨范式重构页”的节奏，每完成一页即渲染高清 PNG 复核；
- 若某页信息密度过高，主动做减法：删掉与贡献无关的辅助系统框、把文字描述换成微型轨迹/热力图/柱状图、用 600 DPI STIX 公式图片替换手拼公式；
- 精细核对中文学术术语边界（例如连续演化场景用 `演化`/`转折` 而非生硬的 `突变`，步骤编号统一为 `步骤0/1/2` 等）。

### 第 4 步：全册字体统一与 OOXML 深度规范化
所有页面定型后，运行配套工具链统一清理字体顺序与格式，避免跨平台回退：

```bash
# 一键原子修复指定页面（或全册）的衬线字体与 ECMA-376 <a:rPr> 子节点顺序
python3 scripts/method_pptx_toolkit.py fix-fonts \
  --pptx figures/method_figures.pptx \
  --cn-font "Songti SC" \
  --latin-font "Times New Roman"
```

需要渲染复杂目标函数公式时：

```bash
# 生成 600 DPI 透明底紧裁 STIX 公式 PNG（与 Times New Roman 完美契合）
python3 scripts/method_pptx_toolkit.py render-latex \
  --expr '\mathcal{L}(\theta)=\frac{1}{N}\sum_{i=1}^{N}\tilde{w}_i\,D_{\mathrm{KL}}(\pi_\theta\|\pi_T)' \
  --out assets/eq_loss.png \
  --dpi 600 \
  --fontset stix
```

### 第 5 步：全量健康审计 + 单页渲染视觉验收
交付前**必须**执行工具审计与逐页高清渲染检查，缺一不可：

```bash
# 1. ZIP CRC-32 / 全图片 PIL 解码 / rId 完整性 / rPr 顺序 / 字体 / 锁文件全量体检
python3 scripts/method_pptx_toolkit.py audit --pptx figures/method_figures.pptx

# 2. 提取单页干净备份（既便于 QuickLook/LibreOffice 逐页渲染，也可作防损坏黄金备份）
python3 scripts/method_pptx_toolkit.py extract-slide \
  --pptx figures/method_figures.pptx --slide 1 --out qa/slide1.pptx
```

若不慎遇到 PowerPoint 并发写入导致的 ZIP 媒体损坏，可直接从干净的单页黄金备份无损重建：

```bash
python3 scripts/method_pptx_toolkit.py merge \
  --slides qa/slide1.pptx qa/slide2.pptx qa/slide3.pptx qa/slide4.pptx \
  --out figures/method_figures.pptx
```

### 第 6 步：逐页视觉终检与安全交付
逐页查看渲染图，核验以下 6 项全部通过后才可交付：
- [ ] **零英文残留**：含 `<mc:AlternateContent>` 公式框在内无未翻译的英文标签或英文回退图；
- [ ] **目录口径 100% 对齐**：各章核心模块名与 `毕业论文框架.md` 中 `X.2.x` 保持一致；
- [ ] **视觉质感统一**：全册衬线体一致（`Songti SC` + `Times New Roman`）、边框/箭头粗细统一、图例位置规整、无文字压边裁切；
- [ ] **图文比例健康**：无成段文字墙，核心创新机制均有清晰图示与清晰公式；
- [ ] **跨图符号连贯**：同一角色模型 Logo（如学生/教师/策略模型）与同论文 `X.1` 关键问题图保持一致；
- [ ] **文件健康与锁文件提示**：`audit` 报告 `0` CRC 错误、`0` 损坏图片、`0` schema 顺序错误；若检测到 `~$*.pptx`，明确提醒用户不保存关闭旧窗口后重新打开。

---

## 三、深度参考文档

- 三轨构建法、衬线排版质感规范、图文并茂设计库与跨图一致性清单：`references/three-track-design-and-style.md`
- OOXML `<a:rPr>` 排序陷阱、`<mc:AlternateContent>` 拆解、STIX 公式渲染与原子写入防损坏指南：`references/ooxml-pitfalls-and-qa.md`
