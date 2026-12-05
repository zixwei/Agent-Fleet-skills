# LaTeX 片段（均已在 o-style 下编译通过）

## 目录
1. 图：单图 / 并排子图 / 2×2 / 图文并排
2. 表：三线表 + 表头底色 / siunitx 对齐 / 长表 / 结果对比表
3. 公式：多行对齐、分段、优化模型、where 列表
4. 算法
5. TikZ：横向流程图、带公式节点的模型结构图
6. 假设、符号表、关键发现、备忘录、AI 报告
7. 节省版面的技巧

## 1. 图

```latex
\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.85\textwidth]{fig_q2_traveltime_vs_discharge}
  \caption{Estimated travel time versus river discharge. The travel time falls as $1/Q$
           ($R^2=0.93$), which justifies the correction in \cref{eq:traveltime}.}
  \label{fig:q2_traveltime_vs_discharge}
\end{figure}
```

并排子图（子标题在下，O 奖常见）：

```latex
\begin{figure}[htbp]
  \centering
  \begin{subfigure}[b]{0.48\textwidth}
    \includegraphics[width=\textwidth]{fig_a}\caption{Before alignment}\label{fig:align_a}
  \end{subfigure}\hfill
  \begin{subfigure}[b]{0.48\textwidth}
    \includegraphics[width=\textwidth]{fig_b}\caption{After alignment}\label{fig:align_b}
  \end{subfigure}
  \caption{Effect of lag alignment on the turbidity signal. Alignment removes the 6 h lag (a $\to$ b).}
  \label{fig:align}
\end{figure}
```

2×2：两个 `subfigure` 后加 `\\[4pt]` 换行再放两个。图文并排（窄图 + 说明，省版面）：

```latex
\begin{minipage}[c]{0.55\textwidth}
  Text that explains the figure on the right ...
\end{minipage}\hfill
\begin{minipage}[c]{0.4\textwidth}
  \centering\includegraphics[width=\textwidth]{fig_small}
  \captionof{figure}{Short caption.}\label{fig:small}
\end{minipage}
```

## 2. 表

```latex
\begin{table}[htbp]
  \centering\small
  \caption{Leave-one-station-out performance (median over 12 stations; best in bold).}
  \label{tab:q3_loho}
  \begin{tabular}{@{}l S[table-format=1.2] S[table-format=1.2] S[table-format=1.2]@{}}
    \toprule
    \tabhead \textbf{Model} & {\textbf{RMSE}} & {\textbf{MAE}} & {$\bm{R^2}$} \\
    \midrule
    Rainfall only  & 3.41 & 2.80 & 0.71 \\
    Upstream only  & 2.95 & 2.31 & 0.79 \\
    \hlrow Combined (ours) & \bfseries 2.05 & \bfseries 1.62 & \bfseries 0.88 \\
    \bottomrule
  \end{tabular}
\end{table}
```

分组表头：`\multicolumn{2}{c}{Turbidity} & \multicolumn{2}{c}{Nitrate}\\ \cmidrule(lr){2-3}\cmidrule(lr){4-5}`。跨页长表用 `longtable`（mcmthesis 已加载），放附录。表注过长时在表下加 `\par\footnotesize\textit{Note:} …`。

## 3. 公式

```latex
\begin{equation}
  \tau(Q) = \frac{V}{Q} + \tau_0, \qquad Q \in [Q_{\min}, Q_{\max}],
  \label{eq:traveltime}
\end{equation}
where $V$ is the effective volume of the river reach (\si{\cubic\metre}),
$Q$ is the river discharge (\si{\cubic\metre\per\second}), and $\tau_0$ is the sensor lag.
```

优化模型：

```latex
\begin{equation}
\begin{aligned}
  \min_{\mathbf{w}} \quad & \sum_{t=1}^{T} \bigl(y_t - \mathbf{w}^{\top}\mathbf{x}_t\bigr)^2 + \lambda\|\mathbf{w}\|_1 \\
  \text{s.t.} \quad & \mathbf{w} \ge \mathbf{0}, \quad \mathbf{1}^{\top}\mathbf{w} = 1 .
\end{aligned}
\label{eq:opt}
\end{equation}
```

分段：`\begin{cases} … & \text{if } … \\ … & \text{otherwise} \end{cases}`。多行推导用 `align`，只给最后一行编号（其余 `\nonumber`）。

## 4. 算法

```latex
\begin{algorithm}[htbp]
  \caption{Online bias correction}\label{alg:online}
  \begin{algorithmic}[1]
    \Require prediction $\hat y_t$, delayed measurement $y_{t-\tau}$, forgetting factor $\rho$
    \State $b_0 \gets 0$
    \For{$t = \tau+1, \dots, T$}
      \State $b_t \gets \rho\, b_{t-1} + (1-\rho)\,(y_{t-\tau} - \hat y_{t-\tau})$
      \State $\tilde y_t \gets \hat y_t + b_t$
    \EndFor
    \State \Return $\{\tilde y_t\}$
  \end{algorithmic}
\end{algorithm}
```

## 5. TikZ 流程图

```latex
\usetikzlibrary{positioning,arrows.meta,shapes.misc}
\begin{figure}[htbp]\centering
\begin{tikzpicture}[node distance=6mm and 7mm, >={Stealth[length=2mm]},
  box/.style={draw=mcmPrimary, fill=mcmLight, rounded corners=2pt, align=center,
              font=\small, minimum height=9mm, text width=24mm},
  key/.style={box, draw=mcmAccent, fill=mcmLightAccent}]
  \node[box] (raw) {Raw sensor logs\\ \footnotesize 15 min, 12 stations};
  \node[box, right=of raw] (clean) {Outlier\\screening};
  \node[key, right=of clean] (rpca) {Advection model\\ \footnotesize $\tau=V/Q+\tau_0$};
  \node[box, right=of rpca] (out) {Travel-time\\estimates};
  \draw[->, mcmDark] (raw) -- (clean); \draw[->, mcmDark] (clean) -- (rpca); \draw[->, mcmDark] (rpca) -- (out);
\end{tikzpicture}
\caption{Pipeline of Task 1. The highlighted step is our main model.}\label{fig:q1_pipeline}
\end{figure}
```

全宽多带框架图优先用 mcm-figure-style 的 `framework_diagram.py`（可编辑 JSON，导出 PDF）。

## 6. 结构化环境

```latex
\begin{assumptions}
  \assume{The turbidity sensor responds linearly within the measured range.}
         {The calibration report shows deviations below 1\% of full scale; Section 7 tests $\pm5\%$ bias.}
\end{assumptions}

\begin{notation}[Main notations]
  \notationgroup{Observed quantities}
  $y_t$ & turbidity at time $t$ & NTU \\
  \notationgroup{Parameters}
  $\tau$ & travel time & \si{\hour} \\
\end{notation}

\begin{keyfinding}[Key finding]
The travel time scales as $1/Q$: halving the discharge doubles it to about 12 h.
\end{keyfinding}

\begin{memo*}{Water Resources Bureau}{Team \#\,0000000}{1 February 2027}{Real-time turbidity early warning}
  ...
\end{memo*}
```

## 7. 节省版面

- 先删冗余：重复的图、只复述公式的段落、空泛的背景句。
- 图从 0.9\textwidth 缩到 0.75；两张相关的图并排；小表与说明文字并排（minipage）。
- 长列表改成一段话；符号表只列全文多次出现的符号。
- 最后手段：`\linespread{1.1}`（APMCM）、`\small` 表格、`\vspace{-4pt}` 微调。**不要**缩小正文字号到 11pt 以下或缩页边距——评委能看出来。
