# Security policy

## Supported versions

The latest published minor release and the `master` branch receive security fixes.

## Reporting

Report suspected vulnerabilities privately through
https://github.com/boblee4839/pybob-k8s/security/advisories/new.
Do not open a public issue for an unpatched vulnerability.

## Response process

Confirm the report, assess severity and affected versions, prepare a fix and
tests, coordinate disclosure, publish an advisory and patched release, and
then add a changelog entry.

## Security defaults

TLS verification is enabled by default. Credentials are not logged. Use
short-lived workload identity credentials where possible.
