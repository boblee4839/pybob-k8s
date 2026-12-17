# Migration guide

| pykube-ng | pybob-k8s |
|---|---|
| `import pykube` | `import pybob_k8s` |
| `pykube.HTTPClient` | `pybob_k8s.HTTPClient` |
| `pykube.KubeConfig` | `pybob_k8s.KubeConfig` |

No compatibility shim for the `pykube` namespace is enabled by default.
