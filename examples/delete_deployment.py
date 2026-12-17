import pybob_k8s

api = pybob_k8s.HTTPClient(pybob_k8s.KubeConfig.from_env())
deployment = pybob_k8s.Deployment.objects(api, namespace="default").get(name="example")
deployment.delete(propagation_policy="Foreground")
