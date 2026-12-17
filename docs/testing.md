# Testing

Unit tests require no Kubernetes cluster:

```bash
uv run pytest -m "not integration"
uv run pytest -m "not integration" --cov=pybob_k8s
```

Integration tests use an isolated kind cluster:

```bash
uv run pytest -m integration
```
