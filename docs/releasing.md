# Releasing

Production PyPI publication is manual and protected. The release workflow uses
OIDC trusted publishing and does not accept API tokens.

Before release: register the repository and `publish-pypi.yml` in PyPI, create
the `pypi` GitHub environment with required reviewers, and configure branch
protection for `master`. For TestPyPI, configure a separate trusted publisher.
