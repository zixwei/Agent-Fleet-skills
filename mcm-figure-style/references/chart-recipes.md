# 按问题选图 + 代码片段

所有片段假设已执行：

```python
import numpy as np, mcm_style as ms
ms.use_style("steel", profile="apmcm")
C = ms.C
```

## 目录
1. 选图速查表
2. 预测/拟合：时间序列 + 区间带；预测-实测对角图；残差
3. 模型对比/消融
4. 灵敏度与稳健性：tornado、双参数热力图、蒙特卡洛扇形图、阈值曲线
5. 分布与关系：箱线+散点、相关矩阵（下三角）、特征重要性
6. 结构/降维：奇异值碎石图、时间×频率热图（信号类）、成分载荷
7. 统计推断：系数森林图、生存曲线、安慰剂检验分布
8. 优化：收敛曲线、Pareto 前沿、方案对比雷达（慎用）

## 1. 选图速查

| 想证明的事 | 首选 | 备选 | 避免 |
|---|---|---|---|
| 模型能复现观测 | 观测/预测时间序列 + 区间带 + 局部放大 | 预测-实测对角散点 + RMSE/R² 框 | 只给一张大散点不给误差 |
| 我们的方法比基线好 | 柱状图（主模型高亮 + 增幅标签）| 指标表（精确值） | 每个模型一个鲜艳颜色 |
| 每个组成部分都有用 | 消融柱状图 / 逐步加模块的阶梯图 | 表 | |
| 结论对参数不敏感 | tornado（单因素）| 双参数热力图、扰动扇形带 | 只写"结果稳健"不画 |
| 系统存在几个阶段/区间 | 折线 + 命名区间底色 | 分段着色散点 | |
| 两变量关系 | 散点 + 拟合线 + CI | 六边形密度（点多时） | 3D 散点 |
| 多变量相关 | 下三角相关热力图（div 色图、0 居中，格内写数）| 聚类热图 | jet |
| 低秩/降维结构 | 碎石图 + 拐点标注；前 k 个成分曲线 | | |
| 时间 × 频率/空间 场 | `imshow`/`pcolormesh` + seq 色图 + 色条单位 | 等高线 | 3D 曲面（除非强调形状） |
| 因素效应大小 | 森林图（点 + 95% CI，0/1 参考线） | 系数表 | |
| 方案/策略选择 | Pareto 前沿 + 选中点高亮 | 雷达图（≤6 维，≤3 方案）| 饼图 |

## 2. 预测/拟合

```python
fig, ax = ms.subplots(frac=0.9, aspect=0.42)
ms.band(ax, t, lo, hi, label="90% prediction interval")
ax.plot(t, y_obs, color=C.baseline, lw=0.8, label="Observed")
ax.plot(t, y_hat, color=C.primary, label="Predicted")
ms.shade_regions(ax, [(t_ev0, t_ev1, "Flood event")])        # 可选：命名阶段
ax.set(xlabel="Time (s)", ylabel="Turbidity (NTU)")
axin = ms.inset_zoom(ax, (0.62, 0.1, 0.34, 0.38), xlim=(a, b), ylim=(c, d))
axin.plot(t, y_obs, color=C.baseline, lw=0.6); axin.plot(t, y_hat, color=C.primary, lw=1)
ax.legend(loc="upper left")
ms.save(fig, "figures/fig_q3_pred_heat08")
```

对角图：

```python
fig, ax = ms.subplots(frac=0.45, aspect=1.0)
ax.scatter(y_obs, y_hat, s=6, color=C.primary, alpha=0.5, edgecolor="none")
lim = [min(y_obs.min(), y_hat.min()), max(y_obs.max(), y_hat.max())]
ax.plot(lim, lim, ls="--", color=C.accent2, lw=0.9)
ax.text(0.04, 0.96, f"RMSE = {rmse:.2f}\n$R^2$ = {r2:.2f}", transform=ax.transAxes, va="top",
        fontsize=7, bbox=dict(boxstyle="round,pad=0.3", fc=C.light, ec="none"))
ax.set(xlabel="Observed", ylabel="Predicted"); ax.set_aspect("equal")
```

多站点/多工况的预测：用 small multiples（`ms.subplots(2, 5, frac=1.0, aspect=0.4, sharex=True, sharey=True)`），只在最左列写 y 轴名、最下行写 x 轴名，每个子图角落写编号和 R²；不要把 10 张大图依次排在正文里——正文放 1 张代表 + 1 张网格，其余进附录。

## 3. 模型对比 / 消融

```python
names = ["Baseline", "+Align", "+Season", "+Rainfall", "Full"]
fig, ax = ms.subplots(frac=0.6, aspect=0.6)
bars = ax.bar(names, vals, color=ms.emphasize(len(vals), len(vals) - 1), width=0.62)
bars[0].set_color(C.baseline)
ms.label_bars(ax, bars, "{:.2f}")
ms.delta_label(ax, len(vals) - 1, vals[-1], (vals[-1] - vals[0]) / vals[0] * 100, dy=11)
ax.set(ylabel="Median $R^2$ (leave-one-station-out)", ylim=(0, 1.12))
```

两个指标（如浊度与硝酸盐）用分组柱：同一模型同色，指标用深浅区分（`C.primary` / `C.secondary`），不要给每个模型一个色。

## 4. 灵敏度与稳健性

```python
fig, ax = ms.subplots(frac=0.6, aspect=0.6)
ms.tornado(ax, ["Window", "Rank r", "Lag", "Discharge"], low, high, base)
ax.set_xlabel("Median $R^2$ under ±20% perturbation")
```

双参数网格：

```python
im = ax.imshow(Z, origin="lower", cmap=ms.cmap("seq"), aspect="auto",
               extent=[p1.min(), p1.max(), p2.min(), p2.max()])
cs = ax.contour(P1, P2, Z, levels=[0.85, 0.9], colors=[C.dark], linewidths=0.7)
ax.clabel(cs, fmt="%.2f", fontsize=7)
ax.plot(p1_star, p2_star, marker="*", ms=9, color=C.accent, mec="white")   # 选用参数
fig.colorbar(im, ax=ax, label="Median $R^2$")
```

蒙特卡洛扇形：画 5–95% 与 25–75% 两层 `ms.band`（alpha 0.15 / 0.3）+ 中位数线。

## 5. 分布与关系

相关矩阵（下三角、0 居中）：

```python
R = np.corrcoef(X.T); mask = np.triu(np.ones_like(R, bool), 1)
im = ax.imshow(np.ma.array(R, mask=mask), cmap=ms.cmap("div"), vmin=-1, vmax=1)
for i in range(len(R)):
    for j in range(i + 1):
        ax.text(j, i, f"{R[i, j]:.2f}", ha="center", va="center", fontsize=6,
                color="white" if abs(R[i, j]) > 0.6 else C.dark)
ax.grid(False)
```

特征重要性：水平条形按大小排序，前 k 个用 `C.primary`、其余 `C.tertiary`，条尾写数值。

## 6. 结构 / 降维 / 信号

```python
# 碎石图 + 选定秩
ax.semilogy(np.arange(1, k + 1), s[:k], marker="o", color=C.primary)
ax.axvline(r, ls="--", color=C.accent); ax.annotate(f"r = {r}", (r, s[r - 1]), xytext=(6, 6), textcoords="offset points")
ax.set(xlabel="Component index", ylabel="Singular value (log)")

# 时间 × 频率热图
im = ax.pcolormesh(freq, time, I, cmap=ms.cmap("seq"), shading="auto", rasterized=True)
fig.colorbar(im, ax=ax, label="Intensity (a.u.)")
ax.set(xlabel="Frequency (Hz)", ylabel="Time (s)")
```

`rasterized=True`：大网格在 PDF 中栅格化，避免 PDF 体积暴涨、翻页卡顿，同时坐标轴文字仍是矢量。

## 7. 统计推断

森林图：

```python
y = np.arange(len(names))[::-1]
ax.errorbar(coef, y, xerr=[coef - lo, hi - coef], fmt="o", color=C.primary, ecolor=C.primary, capsize=2, ms=4)
ax.axvline(0, color=C.baseline, ls="--", lw=0.8)
ax.set_yticks(y, names); ax.grid(axis="x"); ax.grid(axis="y", visible=False)
```

显著项用实心点、不显著项用空心点（`mfc="white"`），比加星号更直观。生存曲线用阶梯线 + `ms.band` 置信带 + 底部风险人数表；安慰剂检验画安慰剂估计的直方图/核密度，真实估计用 `ms.ref_line(..., axis="x")` 标出。

## 8. 优化

收敛曲线：多次独立运行画中位数 + 四分位带，标出最终最优值；Pareto 前沿：全部可行解浅灰点、前沿 `C.primary` 线、选中方案 `C.accent` 星号并注释三项目标值。雷达图只在维度 ≤6、方案 ≤3 时使用，并且各维度已同向归一化。
