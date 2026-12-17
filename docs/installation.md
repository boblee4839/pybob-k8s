# Installation

Use a virtual environment:

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install pybob-k8s
```

Developer setup uses uv:

```bash
uv sync
uv run pytest
```
