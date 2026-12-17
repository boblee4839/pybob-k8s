import pybob_k8s

config = pybob_k8s.KubeConfig.from_file()
api = pybob_k8s.HTTPClient(config)
