# app.py - VoltCast API: receives the weather and the hour, returns the predicted consumption
import os
from datetime import datetime as DateTime
from typing import Literal
import mlflow
import mlflow.sklearn
import pandas as pd
from fastapi import FastAPI, Response
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest
from mlflow import MlflowClient
from pydantic import BaseModel, Field
app = FastAPI(title="VoltCast API")  # the title is shown on the /docs page
# configuration from the environment variables: same code on the PC, in Docker and in Compose (Lab 5)
TRACKING_URI = os.getenv("MLFLOW_TRACKING_URI", "sqlite:///mlflow.db")
MODEL_URI = os.getenv("MODEL_URI", "api/model")
# load the model ONLY ONCE, at startup (a folder or a Registry address models:/...)
mlflow.set_tracking_uri(TRACKING_URI)
model = mlflow.sklearn.load_model(MODEL_URI)
# version of the model: from the Registry (Compose) or from version.txt (folder in the image)
if MODEL_URI.startswith("models:/"):
    name, alias = MODEL_URI.replace("models:/", "").split("@")
    MODEL_VERSION = str(MlflowClient().get_model_version_by_alias(name, alias).version)
else:
    VERSION_FILE = os.path.join(MODEL_URI, "version.txt")
    MODEL_VERSION = open(VERSION_FILE).read().strip() if os.path.exists(VERSION_FILE) else "unknown"
print(f"Model loaded from: {MODEL_URI} (version {MODEL_VERSION})")
# same features as data/prepare_data.py (the data folder is not in the image)
FEATURES = ["temperature", "humidity", "wind_speed", "general_diffuse_flows", "diffuse_flows",
            "hour", "day_of_week", "is_weekend", "is_ramadan"]
# Ramadan 2017 in Morocco: our data is from 2017
RAMADAN_START = pd.Timestamp("2017-05-27")
RAMADAN_END = pd.Timestamp("2017-06-25")

# our numbers for Prometheus
# how many predictions, for each risk level
PREDICTIONS = Counter("voltcast_predictions_total", "Number of predictions", ["risk_level"])
# how long a prediction takes
LATENCY = Histogram("voltcast_predict_seconds", "Time to answer /predict")
# which consumption we predict, 33000 and 43000 are our risk limits
PREDICTED_KW = Histogram("voltcast_predicted_kw", "Predicted consumption in kW",
                         buckets=[20000, 25000, 30000, 33000, 38000, 43000, 48000, 55000])

# the data we receive, checked automatically (422 if a value is wrong)
class Hour(BaseModel):
    datetime: DateTime                              # e.g. "2017-07-15T21:00"
    temperature: float = Field(ge=-5, le=50)        # °C
    humidity: float = Field(ge=0, le=100)           # %
    wind_speed: float = Field(ge=0, le=20)
    general_diffuse_flows: float = Field(ge=0, le=1500)
    diffuse_flows: float = Field(ge=0, le=1500)
class Prediction(BaseModel):
    predicted_kw: float
    risk_level: Literal["low", "medium", "high"]
    model_version: str
def build_features(h):
    # turn the received hour into the columns the model knows
    dt = pd.Timestamp(h.datetime)
    row = {"temperature": h.temperature, "humidity": h.humidity, "wind_speed": h.wind_speed,
           "general_diffuse_flows": h.general_diffuse_flows, "diffuse_flows": h.diffuse_flows,
           "hour": dt.hour, "day_of_week": dt.day_of_week, "is_weekend": int(dt.day_of_week >= 5),
           "is_ramadan": int(RAMADAN_START <= dt.normalize() <= RAMADAN_END)}
    return pd.DataFrame([row])[FEATURES]  # one row, columns in the right order
def risk_level(kw):
    # thresholds from the 2017 data: half of the hours are under 33 000 kW, 90 % under 43 000 kW
    if kw < 33000:
        return "low"
    if kw < 43000:
        return "medium"
    return "high"
@app.get("/health")
def health():
    # to check that the API is alive
    return {"status": "ok"}
@app.get("/metrics")
def metrics():
    # Prometheus reads this page every 5 seconds
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
@app.post("/predict", response_model=Prediction)
def predict(h: Hour):
    with LATENCY.time():  # measures the time of the prediction
        kw = float(model.predict(build_features(h))[0])
    level = risk_level(kw)
    PREDICTIONS.labels(risk_level=level).inc()  # +1 for this risk level
    PREDICTED_KW.observe(kw)
    return {"predicted_kw": round(kw, 1), "risk_level": level, "model_version": MODEL_VERSION}