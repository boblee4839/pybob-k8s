# Releasing

The manually dispatched GitHub release workflow requires the Python 3.12–3.14
test matrix, a real Kubernetes integration run, security checks, and package
build validation. It uses the repository-provided `GITHUB_TOKEN` (exposed to
python-semantic-release as `GH_TOKEN`) to create the GitHub release; no personal
access token is required.

Publishing is a separate workflow triggered only when a stable GitHub Release
is published. Before upload it reruns the release gates, builds and validates
wheel and source distribution artifacts, then downloads and publishes those
same artifacts. Publication requires approval through the protected `pypi`
environment and uses OIDC Trusted Publishing; no API token is stored in GitHub.
Prereleases do not publish.

## One-time GitHub and PyPI setup

1. In GitHub **Settings → Environments**, create an environment named `pypi`.
   Add required reviewers (preferably at least one reviewer other than the
   person dispatching a release), enable prevention of self-review if available,
   and restrict deployment branches/tags to the release tag pattern `v*`.
   Do not add a PyPI password or API-token secret.
2. In PyPI account settings, add a **Trusted Publisher** for:
   - Owner: `boblee4839`
   - Repository: `pybob-k8s`
   - Workflow filename: `publish-pypi.yml`
   - GitHub environment: `pypi`
3. Ensure the PyPI project name is `pybob-k8s`. If the project does not yet
   exist, configure PyPI's pending publisher for that project name before its
   first upload.
4. Ensure Actions are enabled and the repository allows OIDC token issuance.
   The workflow grants `id-token: write` only to its publish job.
5. Dispatch the protected release workflow only after approving the version
   change. Once its GitHub Release is published, the PyPI workflow starts,
   reruns every mandatory gate, and waits for approval at the `pypi`
   environment before upload.

For TestPyPI, create a separate `testpypi` GitHub environment and configure a
separate TestPyPI trusted publisher. Never reuse production publisher settings.
