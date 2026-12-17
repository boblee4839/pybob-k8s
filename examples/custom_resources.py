import pybob_k8s

api = pybob_k8s.HTTPClient(pybob_k8s.KubeConfig.from_env())
Widget = pybob_k8s.object_factory(api, "example.io/v1", "Widget")
