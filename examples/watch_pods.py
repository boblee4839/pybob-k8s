import pybob_k8s

api = pybob_k8s.HTTPClient(pybob_k8s.KubeConfig.from_env())
for event in pybob_k8s.Pod.objects(api, namespace="default").watch():
    print(event["type"], event["object"]["metadata"]["name"])
