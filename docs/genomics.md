# 基因组学与遗传学

## GitHub 与开源工具

| 工具 | 项目地址 | 常用用途 |
|---|---|---|
| pyGenomeTracks | https://github.com/deeptools/pyGenomeTracks | 基因组轨道、ChIP-seq、Hi-C、RNA-seq、ATAC-seq |
| Gviz | https://github.com/steingod/Gviz | R 基因组区段、转录本、比对与注释 |
| karyoploteR | https://github.com/bernatgel/karyoploter | 染色体、GWAS、CNV 和基因组分布 |
| circlize | https://github.com/jokergoo/circlize | Circos、共线性和环形基因组图 |
| RevGadgets | https://github.com/revbayes/RevGadgets | 系统发育模型与贝叶斯分析结果 |
| igv.js | https://github.com/igvteam/igv.js | 浏览器中的交互式基因组浏览 |
| coolbox | https://github.com/GangCaoLab/CoolBox | Python 基因组轨道可视化 |
| JBrowse 2 | https://github.com/GMOD/jbrowse-components | 浏览器中的基因组注释和比对展示 |
| cytoBand | https://github.com/chunjie111/cytoBand | 染色体带型和基因组区间 |

## 推荐图形

- **GWAS：** Manhattan 图、Q-Q 图、区域关联图、LD 图
- **差异表达：** 火山图、MA 图、热图、小提琴图
- **基因组调控：** 基因组轨道、ChIP-seq 峰、ATAC-seq 和转录本结构
- **染色体水平分析：** 染色体密度图、CNV 图、核型图
- **三维基因组：** Hi-C 热图、三角形矩阵、环和结构域
- **变异与筛选：** 等位基因频率图、Lollipop 图、突变瀑布图
- **多物种基因组：** 共线性图、SyMAP、环形比较图

## Python 示例

- 使用 `coolbox` 绘制组合基因组轨道。
- 使用 `matplotlib` 绘制 Manhattan、Q-Q 和突变瀑布图。
- 使用 `pycirclize` 或 `PyCircos` 绘制环形基因组图。
- 使用 `pysam` 读取 BAM 并组合自定义基因组轨道。

## R 示例

- 使用 `karyoploteR` 绘制染色体区间。
- 使用 `circlize` 绘制 Circos 图。
- 使用 `Gviz` 叠加基因、转录本、比对和染色质图。
- 使用 `ggplot2` 绘制 GWAS、火山图和差异表达图。
