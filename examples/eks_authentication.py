"""Use EKS IRSA/workload identity or an aws eks update-kubeconfig exec credential."""

import pybob_k8s

api = pybob_k8s.HTTPClient(pybob_k8s.KubeConfig.from_file())
