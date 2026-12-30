# 贡献指南

欢迎添加新模板、工具或资源。

本仓库整合了 AgentFigureGallery 的工具和图库协议。大体量参考图像应通过公开 pack manifest 分发，不直接提交到 Git；扩展时请遵循 `docs/COMMUNITY_PACKS.md` 和 `THIRD_PARTY_ATTRIBUTION.md`。

## 添加资源

1. 确认资源处于公开可访问或开源状态。
2. 使用准确的项目名称、GitHub 地址和用途说明。
3. 放入 `docs/` 对应领域。
4. 优先选择有维护、许可证清晰、文档完整的项目。

## 添加模板

1. 放入 `templates/python/` 或 `templates/r/`。
2. 使用合成数据或最小示例，不提交敏感数据。
3. 固定随机种子。
4. 输出到可编辑的 SVG 或 PDF。
5. 使用色盲友好配色。
6. 保持脚本依赖少且可直接运行。

## 添加社区参考图库

1. 放在 `community_pool/packs/<pack_name>/`，参考 `community_pool/pack_schema.example.yaml`。
2. 每个候选保留稳定 ID、图型、预览、来源和许可证信息。
3. 不提交私人数据、私人路径、访问令牌或未经授权的源图/代码。
4. 运行 `agentfiguregallery doctor` 和 `python scripts/check_private_paths.py --root .` 后再提交。
