# test_api.py - call the running API with requests (Lab 4)
import requests
URL = "http://localhost:8000"  # the address of our API
# 1. is the API alive?
print("GET /health ->", requests.get(URL + "/health").json())
# 2. a summer evening: the time of the peaks
summer = {"datetime": "2017-07-15T21:00", "temperature": 30, "humidity": 50,
          "wind_speed": 0.08, "general_diffuse_flows": 0, "diffuse_flows": 0}
r = requests.post(URL + "/predict", json=summer)  # json= sends the dictionary as JSON
print("POST /predict (summer evening) ->", r.status_code, r.json())
# 3. a winter night: low consumption
winter = dict(summer, datetime="2017-01-15T04:00", temperature=8, humidity=80)
r = requests.post(URL + "/predict", json=winter)
print("POST /predict (winter night) ->", r.status_code, r.json())
# 4. a mistake on purpose: humidity 150 % does not exist
bad = dict(summer, humidity=150)
r = requests.post(URL + "/predict", json=bad)
print("POST /predict (humidity=150) ->", r.status_code)
print("Message :", r.json()["detail"][0]["msg"])