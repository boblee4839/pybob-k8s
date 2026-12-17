import pybob_k8s

api = pybob_k8s.HTTPClient(pybob_k8s.KubeConfig.from_env())
for item in pybob_k8s.Deployment.objects(api):
    print(item.namespace, item.name)
