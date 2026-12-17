import os
import uuid

import pytest

import pybob_k8s

pytestmark = pytest.mark.integration


@pytest.fixture(scope="module")
def api() -> pybob_k8s.HTTPClient:
    config = pybob_k8s.KubeConfig.from_env()
    return pybob_k8s.HTTPClient(config)


@pytest.mark.skipif(
    not os.environ.get("KUBECONFIG"),
    reason="A real Kubernetes API server is required",
)
def test_namespace_and_configmap_lifecycle(api: pybob_k8s.HTTPClient) -> None:
    suffix = uuid.uuid4().hex[:8]
    namespace_name = f"pybob-k8s-{suffix}"

    namespace = pybob_k8s.Namespace(
        api,
        {"apiVersion": "v1", "kind": "Namespace", "metadata": {"name": namespace_name}},
    )
    try:
        namespace.create()
        configmap = pybob_k8s.ConfigMap(
            api,
            {
                "apiVersion": "v1",
                "kind": "ConfigMap",
                "metadata": {"name": "smoke", "namespace": namespace_name},
                "data": {"key": "value"},
            },
        )
        configmap.create()
        assert (
            pybob_k8s.ConfigMap.objects(api, namespace=namespace_name)
            .get(name="smoke")
            .name
            == "smoke"
        )
    finally:
        namespace.delete(propagation_policy="Foreground")
