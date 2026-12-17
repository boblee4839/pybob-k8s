# Release readiness report

## Repository

- Repository: https://github.com/boblee4839/pybob-k8s
- Package: `pybob-k8s`
- Import: `pybob_k8s`
- Version: `0.1.0`
- Date: 2026-12-17

## Provenance

- Modern upstream: https://codeberg.org/hjacobs/pykube-ng
- Mirror commit: `e343c7a389b94d532df991d611daa947b24e0277`
- Licence: Apache-2.0
- The mirror SHA is recorded because Codeberg DNS was unavailable during import.

## Package structure

The implementation uses `src/pybob_k8s/`, PEP 517 with `uv_build`, `uv.lock`,
`pyproject.toml`, Apache-2.0 notices, unit tests, integration fixtures,
documentation, examples, and GitHub Actions workflows.

## Verification results

| Gate | Result | Evidence |
|---|---|---|
| Python 3.12 unit tests | PASSED | 13 passed |
| Python 3.13 unit tests | PASSED | 13 passed |
| Python 3.14 unit tests | PASSED | 13 passed |
| Full pytest suite | PASSED | 80 passed |
| Coverage | FAILED | 74.94% measured; 90% required |
| Ruff lint | PASSED | no findings |
| Ruff format | PASSED | 65 files formatted |
| Mypy | PASSED | no issues in package baseline |
| Wheel build | PASSED | `pybob_k8s-0.1.0-py3-none-any.whl` |
| Sdist build | PASSED | `pybob_k8s-0.1.0.tar.gz` |
| Twine metadata | PASSED | wheel and sdist |
| Wheel fresh install | PASSED | import reported `0.1.0` |
| Sdist fresh install | PASSED | import reported `0.1.0` |
| Bandit | PASSED | no issues identified |
| pip-audit | PASSED | no known dependency vulnerabilities |
| SBOM | GENERATED | `sbom.json` |
| Kubernetes integration | NOT TESTED | kind/kubectl binaries unavailable from this network |

## Kubernetes versions

No Kubernetes version is claimed as tested. A kind integration workflow is
included but requires executed infrastructure.

## Open issues

- Coverage is below the mandatory 90% threshold.
- kind/kubectl integration execution was not possible locally.
- Codeberg source confirmation remains pending due to DNS resolution failure.
- TestPyPI and PyPI trusted publishers require manual owner configuration.
- GitHub branch protection and required release reviewers require manual setup.

## Release readiness

**NOT READY — PRODUCTION PYPI PUBLICATION BLOCKED**

Do not publish until coverage reaches 90%, integration tests pass against a
real Kubernetes API server, upstream provenance is confirmed, and protected
release environments are configured.
