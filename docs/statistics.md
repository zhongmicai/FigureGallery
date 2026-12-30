# 统计图形

## 常用模板

| 图形 | Python | R |
|---|---|---|
| 小提琴图 | seaborn、matplotlib | ggplot2、ggpubr |
| 箱线图叠加散点 | seaborn、matplotlib | ggplot2、ggbeeswarm |
| 柱状图加误差线 | seaborn、matplotlib | ggplot2 |
| 密度图 | seaborn、matplotlib | ggridges、ggplot2 |
| 热图及聚类 | seaborn、pyplot | pheatmap、ComplexHeatmap |
| 火山图 | matplotlib、seaborn | EnhancedVolcano |
| PCA、UMAP、t-SNE | scikit-learn、umap-learn | factoextra、ggbiplot |
| 相关矩阵 | seaborn、matplotlib | corrplot、ComplexHeatmap |
| ROC 与 PR 曲线 | scikit-learn、plotnine | pROC |
| 混淆矩阵 | scikit-learn、seaborn | ggplot2、caret |
| Kaplan-Meier 曲线 | lifelines | survminer |
| 回归与置信区间 | statsmodels、seaborn | ggplot2、broom |
| 生物森林图 | matplotlib、seaborn | forestploter |
| 多面板图版 | matplotlib、patchwork | patchwork、cowplot |
| 交互式统计图 | Plotly、Altair | plotly、Shiny |

## 推荐实践

- 显示原始数据点，而不只展示摘要统计量。
- 使用独立重复作为误差线和统计分析单位。
- 不对未显示分布的柱状图推断差异。
- 明确置信区间、误差线含义和统计检验方法。
- 连续变量使用感知均匀色图。
- 分类变量使用色盲友好配色。
- 多重检验后报告校正后的 p 值或效应量。
- 多面板图使用统一坐标轴、字体和符号。

## 精选 GitHub 项目

| 项目 | 地址 |
|---|---|
| matplotlib | https://github.com/matplotlib/matplotlib |
| seaborn | https://github.com/mwaskom/seaborn |
| plotnine | https://github.com/has2k1/plotnine |
| Altair | https://github.com/vega/altair |
| Plotly.py | https://github.com/plotly/plotly.py |
| ggplot2 | https://github.com/tidyverse/ggplot2 |
| patchwork | https://github.com/thomasp85/patchwork |
| ComplexHeatmap | https://github.com/jokergoo/ComplexHeatmap |
| forestploter | https://github.com/adayim/forestploter |
| lifelines | https://github.com/CamDavidsonPilon/lifelines |
| EnhancedVolcano | https://github.com/kevinblighe/EnhancedVolcano |
| ggpubr | https://github.com/kassambara/ggpubr |
