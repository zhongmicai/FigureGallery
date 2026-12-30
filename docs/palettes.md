# 科研配色方案

## 推荐项目

| 项目 | 地址 | 用途 |
|---|---|---|
| Okabe-Ito | https://jfly.uni-koeln.de/color/ | 分类数据和色盲友好配色 |
| Paul Tol | https://personal.sron.nl/~pault/ | 分类、连续与发散配色 |
| Scientific Colour Maps | https://www.fabiocrameri.ch/colourmaps/ | 感知均匀连续色图 |
| ColorBrewer | https://colorbrewer2.org/ | 分类、顺序和发散配色 |
| Viz Palette | https://projects.susielu.com/viz-palette | 配色测试与色盲模拟 |
| Coolors | https://coolors.co/ | 快速配色组合 |
| Adobe Color | https://color.adobe.com/ | 配色方案生成 |

## 使用规则

- 分类变量优先使用 Okabe-Ito 或 Paul Tol。
- 连续变量优先使用感知均匀色图。
- 红绿对比避免用于关键信息。
- 蓝橙、蓝红或紫黄比红绿更可靠。
- 不使用彩虹色图表示连续数值。
- 导出前检查灰度、投影、打印和色盲视角。
- 一个图中避免使用超过约 6–8 个主要分类颜色。

## 配置文件

仓库中的 `assets/palettes/palettes.json` 提供可直接用于 Python 和 R 的基础配色。
