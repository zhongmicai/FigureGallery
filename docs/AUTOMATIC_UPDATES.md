# 自动更新与扩展

FigureGallery 使用 GitHub Actions 做可审阅的上游更新，不会自动把上游改动直接合入 `main`。

## 上游同步

`.github/workflows/upstream-sync.yml` 每月运行一次，也可在 GitHub Actions 页面手动触发。它会：

1. 检出 `Dsadd4/AgentFigureGallery` 最新 `main`。
2. 只同步 `scripts/sync_upstream.py` 明确列出的代码、前端、skill、示例、文档、索引和 manifest。
3. 保留 FigureGallery 自己的模板、README、安装器与项目配置。
4. 排除上游的大型预览图集和个人偏好文件。
5. 更新 `UPSTREAM_SOURCE_COMMIT`，并创建或更新一个待审核 PR。

所有同步修改需通过 `Validate FigureGallery` 检查，并由维护者审核后合并。若上游调整目录或文件名，同步会失败并留待人工处理，而不是猜测路径。

若同步工作流能运行但不能创建 PR，请在仓库 **Settings → Actions → General → Workflow permissions** 允许 workflow 写入仓库内容，并启用 **Allow GitHub Actions to create and approve pull requests**。工作流使用 `GITHUB_TOKEN`，不会保存额外密钥。

## 社区扩展

- 通过 GitHub 的 **Community Pack** issue 提交成套图库建议。
- 通过 **Gallery Expansion** issue 建议新领域、图型和公开数据来源。
- 小型可审阅 pack 放入 `community_pool/packs/<pack_name>/`，参考 `community_pool/pack_schema.example.yaml` 和 `community_pool/candidate_schema.example.json`。
- 大型预览资源通过发布包或外部 manifest 分发，避免仓库膨胀。
- 提交会自动检查 Python/JSON、图库 CLI 健康状态和公开仓库路径信号。
- `tests/` 中包含同步脚本的回归测试，CI 会运行这些测试。

所有新增候选需要稳定 ID、图型、来源、许可说明和可见预览。未确认再分发权的第三方图像不能直接打包进仓库。
