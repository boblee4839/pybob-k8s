# Testing

Unit tests require no Kubernetes cluster:

```bash
uv run pytest -m unit
uv run pytest --cov=pybob_k8s
```

Integration tests use an isolated kind cluster:

```bash
uv run pytest -m integration
```
