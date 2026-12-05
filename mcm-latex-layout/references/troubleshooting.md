# 常见编译问题

| 症状 | 原因 | 修复 |
|---|---|---|
| `Command \assumption already defined` | apmcmthesis.cfg 已有 `assumption` 定理环境 | 用模板的 `\assume{}{}`；不要再 `\newtheorem{assumption}` |
| 图注整段加粗、`Figure 2` 后没有冒号 | apmcmthesis 在 `\begin{document}` 时加载 cfg/caption 设置 | o-style 已在 `\AtBeginDocument` 重设；若自己再写 `\captionsetup` 也要放在 `\AtBeginDocument{}` 里 |
| `File ended while scanning use of \TX@get@body` | `tabularx` 被包进自定义环境或 `\newcommand` | 直接写 `\begin{tabularx}…\end{tabularx}`，或改用 `p{}` 列 |
| `Extended mathchar used as mathchar` | `bm` 与 `unicode-math` 同时加载 | 不加载 unicode-math（o-style 用 newtxmath） |
| `Undefined color mcmLight` | `\mcmpalette{}` 名字拼错 | 只能是 euler / teal / steel / slate |
| 目录 / 交叉引用显示 `??` | 只编译了一次 | `latexmk -xelatex` 或连续编译两遍 |
| `Page x of ??` | LastPage 需二次编译 | 同上 |
| `Overfull \hbox` 很多 | 长 URL、长公式、表格过宽 | URL 用 `\url{}`；公式用 `aligned` 断行；表格 `\small` + `@{}` 去边距或 `tabularx` |
| 图片跑到节末/下一节 | 浮动体太大或太多 | 缩小宽度、减少连续浮动体、`[htbp]`；确需原位用 `[H]` |
| Overleaf 上中文字体报错 | apmcmthesis 在 XeLaTeX 下加载 ctex | 编译器选 XeLaTeX；或改 pdfLaTeX（模板两种都测试过） |
| `Font shape … TimesNewRoman … undefined` 警告 | ctex 预设字体的粗体变体 | 可忽略；o-style 已把正文字体换成 TeX Gyre Termes |
| 摘要溢出到第 2 页 | 摘要过长 | 删到 380–520 词（O 奖实测 340–590）；见 mcm-paper-writing 的摘要配方 |
| mcmthesis 摘要页年份不对 | 2026 demo 的 cls 写死 `{2027}` | 在导言区 `\renewcommand{\headset}{{<年份>}\\MCM/ICM\\Summary Sheet}` |
| 页眉出现学校/姓名 | 自定义了 `\lhead` 或 PDF 元数据 | 只保留队号与页码；o-style 已清空元数据 |
