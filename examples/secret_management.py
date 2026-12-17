import base64

import pybob_k8s

api = pybob_k8s.HTTPClient(pybob_k8s.KubeConfig.from_env())
secret = pybob_k8s.Secret(
    api,
    {
        "apiVersion": "v1",
        "kind": "Secret",
        "metadata": {"name": "example", "namespace": "default"},
        "type": "Opaque",
        "data": {"token": base64.b64encode(b"example-only").decode()},
    },
)
secret.create()
