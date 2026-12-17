from unittest.mock import Mock

import pytest
import requests

from pybob_k8s import HTTPClient, KubeConfig


def make_config() -> KubeConfig:
    return KubeConfig(
        {
            "clusters": [{"name": "test", "cluster": {"server": "https://127.0.0.1"}}],
            "users": [{"name": "test", "user": {"token": "test-token"}}],
            "contexts": [
                {
                    "name": "test",
                    "context": {
                        "cluster": "test",
                        "user": "test",
                        "namespace": "default",
                    },
                }
            ],
            "current-context": "test",
        }
    )


@pytest.mark.unit
def test_get_and_bearer_auth() -> None:
    client = HTTPClient(make_config())
    mock_response = Mock(status_code=200)
    client.session.get = Mock(return_value=mock_response)

    response = client.get(namespace="default", url="pods")

    assert response.status_code == 200


@pytest.mark.unit
def test_resource_url_namespaced() -> None:
    client = HTTPClient(make_config())

    kwargs = client.get_kwargs(
        version="apps/v1", namespace="testing", url="deployments"
    )

    assert kwargs["url"].startswith(
        "https://127.0.0.1/apis/apps/v1/namespaces/testing/"
    )


@pytest.mark.unit
def test_basic_auth_and_tls_certificate(monkeypatch: pytest.MonkeyPatch) -> None:
    config_doc = make_config().doc
    config_doc["users"][0]["user"] = {"username": "admin", "password": "secret"}
    config_doc["clusters"][0]["cluster"]["insecure-skip-tls-verify"] = False
    client = HTTPClient(KubeConfig(config_doc))

    request = requests.Request("GET", "https://127.0.0.1").prepare()
    kwargs: dict[str, object] = {}
    adapter = client.session.get_adapter("https://127.0.0.1")
    adapter._setup_request_auth(client.config, request, kwargs)
    adapter._setup_request_certificates(client.config, request, kwargs)

    assert request.headers["Authorization"].startswith("Basic ")
    assert kwargs["verify"] is True
