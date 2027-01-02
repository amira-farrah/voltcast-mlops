# test_ci.py - the tests GitHub runs at each push (Lab 6)
import os
import sys

# we say where the model is BEFORE importing the API, because app.py loads it at the start
os.environ["MODEL_URI"] = "api/model"
sys.path.append(".")
sys.path.append("data")

from fastapi.testclient import TestClient  # tests the API without starting uvicorn
from sklearn.metrics import r2_score

from api.app import app, model
from prepare_data import load_data, add_date_features, split_by_time, FEATURES, TARGET

client = TestClient(app)

# a hot summer evening, we use it in the tests
SUMMER = {"datetime": "2017-07-15T21:00", "temperature": 30, "humidity": 50,
          "wind_speed": 0.08, "general_diffuse_flows": 0, "diffuse_flows": 0}


# 1. the API answers
def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


# 2. summer evening = high risk
def test_summer_evening_is_high():
    response = client.post("/predict", json=SUMMER)
    assert response.status_code == 200
    assert response.json()["risk_level"] == "high"


# 3. winter night = low risk
def test_winter_night_is_low():
    winter = dict(SUMMER, datetime="2017-01-15T04:00", temperature=8, humidity=80)
    response = client.post("/predict", json=winter)
    assert response.status_code == 200
    assert response.json()["risk_level"] == "low"


# 4. humidity 150 is impossible, the API must refuse it
def test_invalid_data_rejected():
    bad = dict(SUMMER, humidity=150)
    response = client.post("/predict", json=bad)
    assert response.status_code == 422


# 5. quality gate: if the model is not good enough, everything stops
def test_quality_gate():
    data = add_date_features(load_data())
    _, test = split_by_time(data)
    assert r2_score(test[TARGET], model.predict(test[FEATURES])) >= 0.70

# 6. after a prediction, /metrics must show our counter
def test_metrics():
    client.post("/predict", json=SUMMER)
    response = client.get("/metrics")
    assert response.status_code == 200
    assert "voltcast_predictions_total" in response.text