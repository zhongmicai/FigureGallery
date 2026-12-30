# AgentFigureGallery：本地图库与 Agent 使用指南

FigureGallery 集成了 AgentFigureGallery 的 CLI、交互式图库、编码 Agent skill、偏好记录和成图检查能力。

## 1. 安装

在仓库根目录创建环境并安装：

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
agentfiguregallery doctor
```

浏览器图库需要参考图像文件。大型图像包不在 Git 仓库中，请安装公开资源包：

```bash
agentfiguregallery setup --pack full-public \
  --manifest-url https://huggingface.co/datasets/dsadd4/AgentFigureGallery/resolve/main/resource_manifest.json
```

下载完后，`agentfiguregallery doctor` 应报告参考索引、skill、前端和公开资源 manifest 均可用。

## 2. 查询与浏览参考

```bash
agentfiguregallery query --task "基因表达热图，细胞类型分组，适合论文主图"
agentfiguregallery gallery --plot-type heatmap_matrix \
  --task "cell atlas gene expression" --min-quality 40 \
  --visual-filter balanced --limit 50 --serve
```

在浏览器中使用 like/reject/select 记录偏好。支持的类型包括热图、散点图、嵌入图、显微面板、空间图、多面板图、火山/折线/分布等；精确类型以 `agentfiguregallery taxonomy` 输出为准。

## 3. 安装 Agent skill

```bash
agentfiguregallery install-skill --target all
```

支持 Codex、Claude Code、Cursor、Antigravity、Gemini CLI、OpenCode 和 Windsurf。只安装某一个时，例如：

```bash
agentfiguregallery install-skill --target codex
```

可在任务提示中要求 Agent：

```text
先读取 agent-figure-gallery skill 和 ~/.agentfiguregallery/LIVING_STYLE_GUIDE.md，
检索与本任务匹配的视觉参考，再按我的数据设计图形，最后运行
agentfiguregallery inspect 检查裁切、标签遮挡和布局问题。
```

## 4. 反馈闭环

```bash
# 将满意的成图及绘图脚本保存为个人参考
agentfiguregallery feedback --figure figure.png --verdict approve \
  --plot-type multi_panel_figure --code plot.py \
  --reason "面板层级清楚，图例和标注紧凑"

# 将需要避免的风格记录为反模式
agentfiguregallery feedback --figure draft.png --verdict revise \
  --plot-type multi_panel_figure --tags label_overlap too_sparse \
  --reason "避免标签压住数据点和大块无信息留白"
```

个人偏好和审美指南位于 `~/.agentfiguregallery/`（可通过 `AFG_PROFILE_DIR` 指定其他位置），不写入 Git 仓库。更完整的工作流与社区图库规范见 [`HUMAN_PREFERENCE_LOOP.md`](HUMAN_PREFERENCE_LOOP.md)、[`COMMUNITY_PACKS.md`](COMMUNITY_PACKS.md) 和 [`TAXONOMY_AND_QUALITY.md`](TAXONOMY_AND_QUALITY.md)。

## 5. 图库资源与来源

本仓库包含软件、前端、skill、候选元数据、模板和示例；完整参考图像包由上游公开 manifest 提供。候选记录保留可用的 `source_repo`、`source_output_path_rel` 和脚本来源字段。下载、修改或再发布候选图像与绘图代码时，应检查对应原始项目许可。
