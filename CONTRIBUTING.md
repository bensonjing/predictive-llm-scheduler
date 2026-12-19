# Development workflow

Use the [quick start](README.md#try-the-model) in PowerShell or a Linux shell. Commit pyproject.toml and uv.lock together after intentional dependency updates with `uv lock`. The environment targets CPU PyTorch and Python 3.12.

| Task | Command |
| --- | --- |
| Install | `uv sync --locked` |
| Format | `uv run --locked ruff format .` |
| Check formatting | `uv run --locked ruff format --check .` |
| Lint | `uv run --locked ruff check .` |
| Types | `uv run --locked mypy` |
| All tests | `uv run --locked pytest` |
| Imports | `uv run --locked pytest tests/architecture/test_imports.py` |
| Documentation | `uv run --locked pytest tests/architecture/test_docs.py` |
| Full verification | `uv run --locked python scripts/verify.py` |

[CI](.github/workflows/ci.yml) runs the [full suite](scripts/verify.py) on pull requests and pushes to main. For documentation use relative inline Markdown links and simple heading anchors. The checker runs offline. Review semantics, external URLs and evidence manually.

Read the [repository map](AGENTS.md) before changing scope. Explain the change, affected guarantees, test results and remaining risks in your pull request. Keep local traces, credentials and generated artifacts out of the diff.
