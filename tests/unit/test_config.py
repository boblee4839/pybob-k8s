from pathlib import Path

import pytest

from pybob_k8s import ConfigurationError, KubeConfig


@pytest.fixture
def kubeconfig(tmp_path: Path) -> Path:
    path = tmp_path / "kubeconfig"
    path.write_text(
        """
apiVersion: v1
kind: Config
clusters:
- name: local
  cluster:
    server: https://127.0.0.1:6443
users:
- name: local-user
  user:
    token: test-token
contexts:
- name: local
  context:
    cluster: local
    user: local-user
    namespace: testing
current-context: local
""",
        encoding="utf-8",
    )
    return path


@pytest.mark.unit
def test_load_kubeconfig(kubeconfig: Path) -> None:
    config = KubeConfig.from_file(kubeconfig)

    assert config.namespace == "testing"
    assert config.cluster["server"].startswith("https://127.0.0.1:")
    assert config.user["token"] == "test-token"


@pytest.mark.unit
def test_missing_kubeconfig(tmp_path: Path) -> None:
    with pytest.raises(ConfigurationError):
        KubeConfig.from_file(tmp_path / "missing")


@pytest.mark.unit
def test_current_context_missing() -> None:
    config = KubeConfig({"clusters": [], "contexts": []})

    with pytest.raises(ConfigurationError):
        _ = config.current_context


@pytest.mark.unit
def test_context_switch_and_service_account(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    token = tmp_path / "token"
    namespace = tmp_path / "namespace"
    ca = tmp_path / "ca.crt"
    token.write_text("service-token", encoding="utf-8")
    namespace.write_text("testing", encoding="utf-8")
    ca.write_text("test-ca", encoding="utf-8")
    monkeypatch.setenv("KUBERNETES_SERVICE_HOST", "127.0.0.1")
    monkeypatch.setenv("KUBERNETES_SERVICE_PORT", "7553")

    config = KubeConfig.from_service_account(tmp_path)

    assert config.namespace == "testing"
    assert config.user["token"] == "service-token"
    assert config.cluster["server"] == "https://127.0.0.1:7553"
