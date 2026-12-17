import pybob_k8s

api = pybob_k8s.HTTPClient(pybob_k8s.KubeConfig.from_env())
try:
    pybob_k8s.Pod.objects(api).get_by_name("missing")
except pybob_k8s.ObjectDoesNotExist:
    print("Pod not found")
except pybob_k8s.HTTPError as exc:
    print(exc.code, exc.reason)
