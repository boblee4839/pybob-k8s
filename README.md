# pybob-k8s

[![CI](https://github.com/boblee4839/pybob-k8s/actions/workflows/ci.yml/badge.svg)](https://github.com/boblee4839/pybob-k8s/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/pybob-k8s.svg)](https://pypi.org/project/pybob-k8s/)
[![Python](https://img.shields.io/pypi/pyversions/pybob-k8s.svg)](https://pypi.org/project/pybob-k8s/)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)

**pybob-k8s** is a modern, lightweight Python SDK for Kubernetes, derived from
[pykube-ng](https://codeberg.org/hjacobs/pykube-ng) and the earlier
[pykube](https://github.com/kelproject/pykube) project.

## Features

- Typed kubeconfig loading and context selection
- In-cluster ServiceAccount and explicit bearer-token authentication
- Client certificates and TLS certificate verification
- Kubernetes resource discovery and object querying
- Namespaced and cluster-scoped resources
- Label and field selectors
- CRUD operations and watch streams
- Kubernetes custom resource construction
- Kubernetes API status-aware exceptions
- Python 3.12, 3.13, and 3.14 support

## Installation

Use an isolated virtual environment:

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install pybob-k8s
```

End users do not need Poetry or uv.

## Quick start

```python
import pybob_k8s

config = pybob_k8s.KubeConfig.from_env()
api = pybob_k8s.HTTPClient(config)

for pod in pybob_k8s.Pod.objects(api).filter(namespace=config.namespace):
    print(pod.namespace, pod.name)
```

## Filtering

```python
deployments = pybob_k8s.Deployment.objects(api).filter(
    namespace="default",
    selector={"app": "web"},
    field_selector={"metadata.name": "web"},
)
for deployment in deployments:
    print(deployment.name)
```

## Watch

```python
for event in pybob_k8s.Pod.objects(api, namespace="default").watch():
    print(event["type"], event["object"]["metadata"]["name"])
```

## Errors

```python
from pybob_k8s import ObjectDoesNotExist, HTTPError

try:
    pod = pybob_k8s.Pod.objects(api).get_by_name("missing")
except ObjectDoesNotExist:
    print("Pod not found")
except HTTPError as exc:
    print(exc.code, exc.reason)
```

## Development

```bash
uv sync
uv run pytest
uv run ruff check .
uv run ruff format --check .
uv run mypy src
uv build
```

See [CONTRIBUTING.md](CONTRIBUTING.md), [docs/development.md](docs/development.md),
and [docs/testing.md](docs/testing.md).

## Compatibility

Python 3.12, 3.13, and 3.14 are release targets. Kubernetes versions are documented
in [docs/compatibility.md](docs/compatibility.md); only versions with executed CI
integration coverage are advertised as tested.

## Security

TLS verification is enabled by default. Do not log bearer tokens or embed credentials
in source code. Report vulnerabilities as described in [SECURITY.md](SECURITY.md).

## Attribution and licence

pybob-k8s is derived from pykube-ng and retains the Apache License 2.0 notices and
copyright information in [LICENSE](LICENSE), [NOTICE](NOTICE), [AUTHORS.md](AUTHORS.md),
and [UPSTREAM.md](UPSTREAM.md).
