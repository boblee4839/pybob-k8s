from unittest.mock import Mock

import pytest

from pybob_k8s import ConfigMap, CronJob, Deployment, Pod


@pytest.mark.unit
@pytest.mark.parametrize(
    ("resource", "version", "endpoint"),
    [
        (Pod, "v1", "pods"),
        (ConfigMap, "v1", "configmaps"),
        (Deployment, "apps/v1", "deployments"),
        (CronJob, "batch/v1", "cronjobs"),
    ],
)
def test_resource_metadata(resource: type, version: str, endpoint: str) -> None:
    assert resource.version == version
    assert resource.endpoint == endpoint


@pytest.mark.unit
def test_resource_crud_methods() -> None:
    import pybob_k8s

    config = pybob_k8s.KubeConfig(
        {
            "clusters": [{"name": "test", "cluster": {"server": "https://127.0.0.1"}}],
            "contexts": [
                {
                    "name": "test",
                    "context": {"cluster": "test", "namespace": "default"},
                }
            ],
            "current-context": "test",
        }
    )
    api = Mock()
    api.config = config
    api.raise_for_status = Mock()
    api.post.return_value = Mock(
        ok=True,
        json=Mock(
            return_value={"metadata": {"name": "example", "namespace": "default"}}
        ),
    )
    api.get.return_value = Mock(
        ok=True,
        status_code=200,
        json=Mock(
            return_value={"metadata": {"name": "example", "namespace": "default"}}
        ),
    )
    api.delete.return_value = Mock(status_code=200)

    pod = pybob_k8s.Pod(api, {"metadata": {"name": "example", "namespace": "default"}})
    pod.create()
    pod.reload()
    pod.exists()
    pod.delete()
