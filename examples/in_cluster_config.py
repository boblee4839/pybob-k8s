import pybob_k8s

config = pybob_k8s.KubeConfig.from_service_account()
api = pybob_k8s.HTTPClient(config)
