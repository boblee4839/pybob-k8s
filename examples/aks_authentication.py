"""Use AKS workload identity or an az get-credentials exec credential."""

import pybob_k8s

api = pybob_k8s.HTTPClient(pybob_k8s.KubeConfig.from_file())
