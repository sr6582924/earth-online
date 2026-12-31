**English** · [简体中文](CONTRIBUTING.zh-CN.md)

# Contributing to Earth Online

Choose a [starter task](docs/starter-issues.md) or propose a change. Search existing issues first. Comment with your intended scope so others can coordinate. Use Discussions for exploratory questions when available.

You can also email suggestions to [sr6582924sr@gmail.com](mailto:sr6582924sr@gmail.com). Tell us what you are trying to do and what would help. For vulnerabilities or sensitive data, follow the [security policy](SECURITY.md).

1. Fork the repository, clone your fork and branch from main.
2. Follow the [local test instructions](README.md). A virtual environment created with `python -m venv .venv` keeps dependencies isolated.
3. Keep changes focused. For protocol changes, include a compatibility note, positive and negative fixtures and updated documentation. Keep English and Simplified Chinese documentation in sync.
4. Run the tests and `git diff --check`. Open a pull request with the motivation, evidence and remaining limitations. Describe any AI-assisted changes you verified.
5. Respond to review and keep planned behavior clearly labeled. Maintainers should verify tests, rights and compatibility before merging.

Submit only work you can license under [Apache-2.0](LICENSE) for code and docs. Discuss external assets before submitting anything and follow the [data policy](docs/data-policy.md). Keep private information out of issues and logs. See [conduct](CODE_OF_CONDUCT.md) and [security](SECURITY.md).

The [GitHub Actions example](docs/checks.example.yml) is inactive. Run the checks locally before opening a pull request.
