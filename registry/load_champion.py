# load_champion.py - load the champion by its alias and predict one hour (Lab 4)
import sys
import mlflow
import mlflow.sklearn
import pandas as pd
sys.path.append("data")
from prepare_data import add_date_features, FEATURES
mlflow.set_tracking_uri("sqlite:///mlflow.db")
# by the alias: we don't need to know the version or the run
model = mlflow.sklearn.load_model("models:/voltcast-model@champion")
print("Model loaded :", type(model).__name__)
# a summer evening: the time of the peaks
hour = pd.DataFrame([{"datetime": pd.Timestamp("2017-07-15 21:00"), "temperature": 30, "humidity": 50,
                      "wind_speed": 0.08, "general_diffuse_flows": 0, "diffuse_flows": 0}])
hour = add_date_features(hour)
print("Predicted consumption :", round(model.predict(hour[FEATURES])[0]), "kW")