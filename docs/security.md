# Security

TLS verification remains enabled unless the cluster explicitly configures
`insecure-skip-tls-verify`. Authentication fields and HTTP authorization headers
must not be logged. Use least-privilege RBAC and short-lived credentials.
