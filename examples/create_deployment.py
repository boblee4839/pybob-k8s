import pybob_k8s

api = pybob_k8s.HTTPClient(pybob_k8s.KubeConfig.from_env())
deployment = pybob_k8s.Deployment(
    api,
    {
        "apiVersion": "apps/v1",
        "kind": "Deployment",
        "metadata": {"name": "example", "namespace": "default"},
        "spec": {
            "replicas": 1,
            "selector": {"matchLabels": {"app": "example"}},
            "template": {
                "metadata": {"labels": {"app": "example"}},
                "spec": {
                    "containers": [
                        {"name": "example", "image": "registry.k8s.io/pause:3.10"}
                    ]
                },
            },
        },
    },
)
deployment.create()
