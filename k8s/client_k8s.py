# client_k8s.py - send 20 predictions to the API in Kubernetes (Lab 7, step 7)
import sys
import requests
url = sys.argv[1]  # the address given by "minikube service --url"
summer = {"datetime": "2017-07-15T21:00", "temperature": 30, "humidity": 50,
          "wind_speed": 0.08, "general_diffuse_flows": 0, "diffuse_flows": 0}
# each requests.post opens a new connection, so the Service can choose another Pod each time
for i in range(20):
    r = requests.post(url + "/predict", json=summer)
    print(i + 1, r.status_code, r.json())