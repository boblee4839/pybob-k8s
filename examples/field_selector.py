import pybob_k8s

api = pybob_k8s.HTTPClient(pybob_k8s.KubeConfig.from_env())
for pod in pybob_k8s.Pod.objects(api).filter(
    field_selector={"metadata.name": "example"}
):
    print(pod.name)
