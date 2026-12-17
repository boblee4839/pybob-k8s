import pytest

import pybob_k8s


@pytest.mark.unit
def test_explicit_public_api() -> None:
    assert pybob_k8s.__version__
    assert pybob_k8s.HTTPClient
    assert pybob_k8s.KubeConfig
    assert pybob_k8s.Pod
