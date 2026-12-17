# Contributing

Use Python 3.12 or newer. Run `uv sync`, make changes in a focused branch, and
execute `uv run pytest`, `uv run ruff check .`,
`uv run ruff format --check .`, and `uv run mypy src`.

Integration tests require a kind cluster and are never required for unit-only
pull request mocks. Never commit credentials, kubeconfigs, private keys, or
cluster URLs containing secrets.
