# FigureGallery

可重复使用的科研可视化模板与图库，面向基因组学、遗传学、进化生物学、细胞与发育生物学和统计分析。

## 快速导航

| 分类 | 内容 |
|---|---|
| [基因组学与遗传学](docs/genomics.md) | 基因组轨道、GWAS、Circos、染色体与变异 |
| [进化与系统发育](docs/evolution.md) | 系统发育树、时间轴、共线性与多物种比较 |
| [细胞与发育生物学](docs/cell-development.md) | 图标、显微图像、细胞谱系、蛋白结构与流程图 |
| [统计图形](docs/statistics.md) | 分布、比较、热图、PCA、ROC、火山图与生存分析 |
| [配色方案](docs/palettes.md) | 色盲友好、连续色图与科研配色工具 |
| [作图工具与资源](docs/tools.md) | Python、R、矢量排版、海报、投稿与交互式工具 |
| [可复用模板](templates/) | 可直接复制或修改的 Python、R 和 SVG 模板 |

## 推荐工具栈

- **数据分析与初版绘图：** Python、R、matplotlib、seaborn、ggplot2
- **复杂图版与矢量排版：** Inkscape、Adobe Illustrator、Affinity Designer
- **生物示意图：** BioRender、Bioicons、SciDraw
- **基因组可视化：** pyGenomeTracks、Gviz、karyoploteR、circlize、IGV
- **系统发育可视化：** ggtree、ggtreeExtra、iTOL、RevGadgets、ETE Toolkit
- **出版级热图与统计图：** ComplexHeatmap、pheatmap、patchwork、EnhancedVolcano
- **交互式展示：** Plotly、Altair、D3.js

## 选择图表

| 目标 | 推荐图形 |
|---|---|
| 两组或多组比较 | 小提琴图、箱线图叠加散点、柱状图加误差线 |
| 基因表达分布 | 小提琴图、箱线图、密度图、聚类热图 |
| 降维与样本结构 | PCA、UMAP、t-SNE |
| 差异表达 | 火山图、MA 图、热图 |
| 基因共表达 | 相关矩阵、网络图、散点图 |
| 基因组区段 | 基因组轨道、染色体图、Circos 图 |
| 系统发育关系 | 系统发育树、共线性图、群体结构图 |
| 分类模型性能 | ROC 曲线、PR 曲线、混淆矩阵 |
| 临床结局 | Kaplan-Meier 曲线、森林图、风险图 |
| 多组学整合 | 多注释热图、基因组轨道、PCA |
| 发育与时序过程 | 折线图、细胞谱系图、伪时间轨迹 |

## 出版工作流

1. 使用 Python 或 R 完成统计分析和数据清洗。
2. 输出初版为 SVG 或 PDF。
3. 使用矢量工具拼合多面板。
4. 固定字体、字号、配色、线宽和比例尺。
5. 优先使用色盲友好配色。
6. 检查打印尺寸、文字、灰度、分辨率和投稿要求。
7. 保留原始数据、分析脚本、矢量源文件和配色配置。

```text
FigureGallery/
├── docs/             图库分类与资源索引
├── templates/python/ 可复用的 Python 模板
├── templates/r/      可复用的 R 模板
├── assets/palettes/  配色配置
└── examples/         示例数据和最终图版
```
