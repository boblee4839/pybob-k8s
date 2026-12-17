.PHONY: sync test lint format typecheck build
sync:
	uv sync --locked
test:
	uv run pytest -m unit
lint:
	uv run ruff check .
format:
	uv run ruff format --check .
typecheck:
	uv run mypy src
build:
	uv build
