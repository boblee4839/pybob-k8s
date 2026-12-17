import pybob_k8s

api = pybob_k8s.HTTPClient(pybob_k8s.KubeConfig.from_env())
configmap = pybob_k8s.ConfigMap(
    api,
    {
        "apiVersion": "v1",
        "kind": "ConfigMap",
        "metadata": {"name": "example", "namespace": "default"},
        "data": {"key": "value"},
    },
)
configmap.create()
