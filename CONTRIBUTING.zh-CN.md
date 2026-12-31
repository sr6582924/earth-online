[English](CONTRIBUTING.md) · **简体中文**

# 参与 Earth Online

选择一项[入门任务](docs/starter-issues.zh-CN.md)或提出改进建议。先搜索已有议题，再留言说明工作范围，方便大家协调。尚未成形的想法可在 Discussions 中讨论。

也可以将建议发到 [sr6582924sr@gmail.com](mailto:sr6582924sr@gmail.com)。请简要描述使用场景和希望改进的地方。涉及漏洞或敏感数据时，请按[安全政策](SECURITY.zh-CN.md)私下报告。

1. Fork 本仓库，将自己的副本克隆到本地，从 main 创建分支。
2. 按[本地测试说明](README.zh-CN.md)操作。可用 `python -m venv .venv` 创建虚拟环境以隔离依赖。
3. 每次修改聚焦一个问题。修改协议时附上兼容性说明、正反测试样例和更新后的文档。同步维护中英文版本。
4. 运行测试和 `git diff --check`。提交拉取请求时写明动机、验证依据、剩余限制，以及你核验过的 AI 辅助改动。
5. 回应评审意见，明确标注规划中的功能。维护者应在合并前检查测试、授权和兼容性。

仅提交有权按 [Apache-2.0](LICENSE) 授权的代码和文档。引入外部资产前先讨论，并遵守[数据政策](docs/data-policy.zh-CN.md)。不要在议题或日志中泄露隐私。请阅读[行为准则](CODE_OF_CONDUCT.zh-CN.md)和[安全政策](SECURITY.zh-CN.md)。

[GitHub Actions 示例](docs/checks.example.yml)尚未启用，请在提交拉取请求前执行本地检查。
