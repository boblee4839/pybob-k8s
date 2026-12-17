# Authentication

## Implemented

- Default or explicit kubeconfig context
- In-cluster ServiceAccount token and CA
- Bearer tokens
- Client certificate/key files
- Embedded kubeconfig certificate data
- Basic username/password from kubeconfig
- GCP and OIDC providers are retained as optional upstream features
- `exec` credential plugins for supported stable authentication API versions

## Local development

```python
import pybob_k8s

config = pybob_k8s.KubeConfig.from_file("~/.kube/config")
api = pybob_k8s.HTTPClient(config)
```

## In-cluster

```python
config = pybob_k8s.KubeConfig.from_service_account()
api = pybob_k8s.HTTPClient(config)
```

GKE, EKS, and AKS: use workload identity or each cloud provider's exec credential
plugin. OpenShift: use a kubeconfig containing a short-lived token or a provider
exec plugin. None of these providers are claimed as tested until integration
coverage is executed.
