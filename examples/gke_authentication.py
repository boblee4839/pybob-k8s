"""Use GKE workload identity; configure a provider-specific exec kubeconfig."""

import pybob_k8s

api = pybob_k8s.HTTPClient(pybob_k8s.KubeConfig.from_file())
