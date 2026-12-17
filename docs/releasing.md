# Releasing

The manually dispatched GitHub release workflow requires the Python 3.12–3.14
test matrix, a real Kubernetes integration run, security checks, and package
build validation. It uses the repository-provided `GITHUB_TOKEN` (exposed to
python-semantic-release as `GH_TOKEN`) to create the GitHub release; no personal
access token is required.

Publishing is a separate workflow triggered when a stable GitHub Release is
published. It reruns the release gates against the exact release tag, builds
and validates wheel and source distribution artifacts, then downloads and
publishes those same artifacts. Publication requires approval through the
protected `pypi` environment and uses OIDC Trusted Publishing; no API token is
stored in GitHub. Prereleases do not publish.

The workflow also supports manual dispatch with an existing stable release tag.
Use **Actions → Publish PyPI → Run workflow** and enter `v1.0.1` to publish the
already-created release after the PyPI Trusted Publisher is configured. The
same checks run before approval and upload.

Release-tag verification refreshes lock metadata offline before the locked
dependency install. This handles older tags whose `uv.lock` records a previous
project version while preserving their pinned dependency versions; normal
branch and pull-request CI still fails when the committed lockfile is stale.

## One-time GitHub and PyPI setup

1. In GitHub **Settings → Environments**, create an environment named `pypi`.
   Restrict deployments to stable release tags (`v*`) and the default branch
   used for manual dispatch. Required reviewers are optional; a solo maintainer
   can keep no reviewers and rely on the tag validation and mandatory gates.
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
5. Dispatch the protected Release workflow only after approving the version
   change. When semantic-release creates a new stable GitHub Release, the PyPI
   workflow starts automatically, reruns the mandatory gates, and waits for
   approval at the `pypi` environment before upload. If the Release workflow
   reports that there is no new version, manually dispatch **Publish PyPI**
   with an existing stable release tag to publish that release.

For TestPyPI, create a separate `testpypi` GitHub environment and configure a
separate TestPyPI trusted publisher. Never reuse production publisher settings.
