# Upstream provenance

- **Modern upstream:** https://codeberg.org/hjacobs/pykube-ng
- **Discoverable mirror used for import:** https://github.com/msabramo/pykube-ng
- **Original upstream:** https://github.com/kelproject/pykube
- **Original project name:** pykube-ng
- **Licence:** Apache License 2.0
- **Imported upstream release:** mirror snapshot corresponds to upstream metadata version 22.1.0
- **Exact mirror commit used:** `e343c7a389b94d532df991d611daa947b24e0277`
- **Source import date:** 2026-12-17
- **Local copyright and attribution:** preserved in `LICENSE`, `NOTICE`, and `AUTHORS.md`

Codeberg could not be resolved from the initial build environment, so a public
GitHub mirror was used as an exact snapshot source. This record must be confirmed
against Codeberg when network access is restored.

## Import method

A documented source snapshot was used rather than retaining upstream Git history.
The upstream `.git` history was not merged because the project namespace and
packaging are intentionally replaced. The source remains Apache-2.0 compliant
and local modifications are tracked in Git.

## Local modifications

- Renamed primary package from `pykube` to `pybob_k8s`
- Replaced Poetry metadata with `pyproject.toml` and uv
- Added an Apache-2.0 package metadata declaration
- Updated the `CronJob` model to `batch/v1`
- Added typed exception classes and explicit public exports
- Renamed the default HTTP user agent
- Added modern test, security, integration, and release workflows
