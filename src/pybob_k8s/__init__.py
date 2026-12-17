"""
Modern lightweight Python client for Kubernetes.

This package is derived from pykube-ng and retains its Apache-2.0 licensing
and upstream attribution.
"""

__version__ = "0.1.0"

from .config import KubeConfig
from .exceptions import (
    APIConnectionError,
    APITimeoutError,
    AuthenticationError,
    ConfigurationError,
    HTTPError,
    KubernetesError,
    ObjectDoesNotExist,
    PyKubeError,
)
from .http import HTTPClient
from .objects import (  # noqa: F401
    ClusterRole,
    ClusterRoleBinding,
    ConfigMap,
    CronJob,
    CustomResourceDefinition,
    DaemonSet,
    Deployment,
    Endpoint,
    Event,
    HorizontalPodAutoscaler,
    Ingress,
    Job,
    LimitRange,
    Namespace,
    Node,
    PersistentVolume,
    PersistentVolumeClaim,
    Pod,
    PodDisruptionBudget,
    PodSecurityPolicy,
    ReplicaSet,
    ReplicationController,
    ResourceQuota,
    Role,
    RoleBinding,
    Secret,
    Service,
    ServiceAccount,
    StatefulSet,
    object_factory,
)
from .query import all_ as all
from .query import everything, now

__all__ = [
    "APIConnectionError",
    "APITimeoutError",
    "AuthenticationError",
    "ConfigurationError",
    "HTTPClient",
    "HTTPError",
    "KubeConfig",
    "KubernetesError",
    "ObjectDoesNotExist",
    "PyKubeError",
    "all",
    "everything",
    "now",
    "object_factory",
]
