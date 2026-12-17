# Compatibility

## Python

| Python | Unit tests | Package build | Integration |
|---|---|---|---|
| 3.12 | 13 passed locally | PASSED wheel/sdist build | NOT TESTED |
| 3.13 | 13 passed locally | PASSED wheel/sdist build | NOT TESTED |
| 3.14 | 13 passed locally | PASSED wheel/sdist build | NOT TESTED |

## Kubernetes

No Kubernetes version is currently officially tested until a real kind or other
API-server integration run has executed successfully.

Pinning Kubernetes integration images is mandatory before integration CI can
advertise support.
