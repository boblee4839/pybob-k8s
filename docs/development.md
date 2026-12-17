# Development

```bash
uv sync
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run mypy src
uv build
```

No Poetry configuration is used. The wheel and source distribution are built
with Hatchling and PEP 517.
