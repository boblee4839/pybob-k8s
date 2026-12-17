# Releasing

The manually dispatched GitHub release workflow first requires the complete
Python matrix, a real Kubernetes integration run, security checks, and package
build validation. It uses the repository-provided `GITHUB_TOKEN` (exposed to
python-semantic-release as `GH_TOKEN`) to create the GitHub release; no personal
access token is required.

Production PyPI publication is a separate workflow using OIDC trusted
publishing and does not accept API tokens.

Before release: register the repository and `publish-pypi.yml` in PyPI, create
the `pypi` GitHub environment with required reviewers, and configure branch
protection for `master`. For TestPyPI, configure a separate trusted publisher.
