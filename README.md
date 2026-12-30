# FigureGallery

一个可复用的科研作图项目：把领域图库、Python/R 模板、可视化资源索引，与 AgentFigureGallery 的交互式参考图库和个人审美进化工具整合在一起。覆盖基因组学、遗传学、进化、细胞与发育生物学及统计分析。

## 两种使用方式

### 在线浏览

可以直接打开上游维护的 [AgentFigureGallery 在线图库](https://dsadd4.github.io/AgentFigureGallery/)，查看图型示例和视觉参考，不必安装。上游工具源码见 [Dsadd4/AgentFigureGallery](https://github.com/Dsadd4/AgentFigureGallery)，完整公开图像参考库见 [AgentFigureGallery Hugging Face Dataset](https://huggingface.co/datasets/dsadd4/AgentFigureGallery)。

仓库也保留了可本地查看的静态展示页和对应缩略图，位于 `spaces/agentfiguregallery-static/`；可直接打开其中的 `index.html`。它是 showcase 快照，交互检索和偏好记录请使用下方本地 CLI 图库。

### 本地使用完整交互图库

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .

# 下载上游维护的完整公开参考包（图库图片不随本仓库重复分发）
agentfiguregallery setup --pack full-public \
  --manifest-url https://huggingface.co/datasets/dsadd4/AgentFigureGallery/resolve/main/resource_manifest.json

agentfiguregallery doctor
agentfiguregallery gallery --plot-type heatmap_matrix --limit 50 --serve
```

图库启动后，在浏览器打开命令输出的本地地址。受限网络环境可参考 [`docs/FULL_KB_DISTRIBUTION.md`](docs/FULL_KB_DISTRIBUTION.md) 中的 GitHub Release 回退方式。

## Agent 协作与审美进化

为支持的编码 Agent 安装 skill：

```bash
agentfiguregallery install-skill --target all
```

随后让 Agent 先检索参考、根据偏好筛选，再生成和检查图形，例如：

> 使用 FigureGallery 检索与我的数据和图型匹配的视觉参考；遵循我的 LIVING_STYLE_GUIDE，生成可复现的出版级图形，并用 `agentfiguregallery inspect` 检查裁切和标签重叠。

完成后可将满意作品收入个人图库，或把不满意的风格记录为反模式：

```bash
agentfiguregallery feedback --figure result.png --verdict approve \
  --plot-type multi_panel_figure --code plot.py --reason "层级清晰，标注紧凑"
```

个人偏好和审美指南保存在 `~/.agentfiguregallery/`，不会提交到本仓库。详细流程见 [`docs/agent-gallery-quickstart.md`](docs/agent-gallery-quickstart.md)。

## 领域资源与模板

| 分类 | 内容 |
|---|---|
| [基因组学与遗传学](docs/genomics.md) | 基因组轨道、GWAS、Circos、染色体与变异 |
| [进化与系统发育](docs/evolution.md) | 系统发育树、时间轴、共线性与多物种比较 |
| [细胞与发育生物学](docs/cell-development.md) | 显微图像、细胞谱系、蛋白结构与示意图 |
| [统计图形](docs/statistics.md) | 分布、热图、PCA、ROC、火山图与生存分析 |
| [配色方案](docs/palettes.md) | 色盲友好配色、连续色图与配置 |
| [作图工具索引](docs/tools.md) | Python、R、交互式图库、矢量排版和海报 |
| [Python/R 模板](templates/) | 可复制的出版级多面板模板 |
| [Agent Gallery 指南](docs/agent-gallery-quickstart.md) | 安装、检索、反馈闭环和图库使用 |
| [自动更新与社区扩展](docs/AUTOMATIC_UPDATES.md) | 上游审核 PR、CI 和社区图库提案 |

## 项目结构

```text
FigureGallery/
├── agentfiguregallery/       AgentFigureGallery CLI 与检图/偏好逻辑
├── frontend/reference_gallery/交互式图库界面
├── skills/                   可安装到编码 Agent 的 skill
├── docs/                     领域资源索引、上游文档与使用指南
├── examples/                 合成数据、绘图代码和可复现实例
├── templates/                独立 Python/R 绘图模板
├── data/                     参考候选元数据
├── manifests/                公开图库资源包清单
└── community_pool/           社区图库包规范与贡献入口
```

## 许可与图库数据

整合的 AgentFigureGallery 软件和文档遵循其上游 MIT 许可，原始许可保存在 [`LICENSES/AgentFigureGallery-MIT.txt`](LICENSES/AgentFigureGallery-MIT.txt)。本项目的引用与素材来源规则见 [`THIRD_PARTY_ATTRIBUTION.md`](THIRD_PARTY_ATTRIBUTION.md)。

上游参考图库包含来自公开项目的图像；为避免未经核验重新分发第三方图像，本仓库不复制上游预览图大包。在线浏览可用上方链接；本地图库通过公开 manifest 下载，并保留候选来源信息。使用或再发布某张图及其源代码前，仍需检查原项目许可。

## 出版工作流

1. 在 Python/R 中完成分析并输出 SVG/PDF。
2. 固定字体、字号、配色、线宽、比例尺和面板标记。
3. 优先使用色盲友好配色，并显示原始数据点与统计定义。
4. 用 Inkscape、Illustrator、Affinity 或 Figma 完成矢量拼版。
5. 按期刊要求导出，保留数据、脚本和可编辑源文件。

欢迎按 [`CONTRIBUTING.md`](CONTRIBUTING.md) 提交模板、资源和社区图库包。
