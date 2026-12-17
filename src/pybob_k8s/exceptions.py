"""
Exceptions.
"""


class KubernetesError(Exception):
    """
    Base exception for all Kubernetes errors.
    """

    pass


class PyKubeError(KubernetesError):
    """Base exception raised by pybob_k8s."""


class AuthenticationError(PyKubeError):
    """Raised when Kubernetes credentials cannot be obtained or refreshed."""


class ConfigurationError(PyKubeError):
    """Raised when kubeconfig or cluster configuration is invalid."""


class APIConnectionError(PyKubeError):
    """Raised when a Kubernetes API request cannot reach the server."""


class APITimeoutError(APIConnectionError):
    """Raised when a Kubernetes API request exceeds its timeout."""


class HTTPError(PyKubeError):
    def __init__(self, code: int, message: str, reason: str | None = None) -> None:
        super().__init__(message)
        self.code = code
        self.reason = reason


class ObjectDoesNotExist(PyKubeError):
    pass
