# Upstream technical assessment

## Provenance

The snapshot was imported from the discoverable GitHub mirror of pykube-ng at
commit `e343c7a389b94d532df991d611daa947b24e0277`. The mirror is a public source
snapshot corresponding to upstream release metadata 22.1.0. Codeberg DNS was
unavailable during the initial import and must be confirmed before release.

## Findings

- Python support and dependency metadata are obsolete.
- The upstream uses Poetry and Python 3.8-era tooling.
- `CronJob` declared `batch/v1beta1`, which is removed in recent maintained
  Kubernetes releases; it is updated to `batch/v1`.
- Temporary certificate handling should use restrictive, managed files.
- Authentication contains broad exception handling and optional auth paths.
- Kubernetes HTTP errors need structured reason, code, and status reporting.
- Exec plugins should support current stable and beta API versions.
- Watch reconnection and resource-version recovery need dedicated tests.
- Pagination and HTTP retry behavior need explicit implementation and coverage.
- The upstream's TLS default is important to preserve; insecure verification
  must never become the default.
- Unit tests should be isolated from real kubeconfig and network state.
