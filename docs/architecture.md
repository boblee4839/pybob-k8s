# Architecture

`KubeConfig` resolves contexts, clusters, users, namespaces, and certificates.
`HTTPClient` builds Kubernetes API URLs, prepares authentication, and performs
requests. Resource classes expose object metadata and CRUD operations through
`Query` and `WatchQuery`. `object_factory` discovers custom resources and
constructs namespaced or cluster-scoped classes.
