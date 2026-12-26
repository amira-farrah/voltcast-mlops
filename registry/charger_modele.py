# charger_modele.py - reload the model of the best run by its run id (Lab 3, step 6)
import sys
import mlflow
import mlflow.sklearn
import pandas as pd
sys.path.append("data")
from prepare_data import add_date_features, FEATURES
mlflow.set_tracking_uri("sqlite:///mlflow.db")
# 1. the best run (same logic as lire_runs.py)
runs = mlflow.search_runs(experiment_names=["voltcast"], order_by=["metrics.mae ASC"])
run_id = runs.iloc[0]["run_id"]
# 2. "runs:/<id>/model" = the model folder of this run, no training again
model = mlflow.sklearn.load_model(f"runs:/{run_id}/model")
print("Model reloaded :", type(model).__name__)
print("Number of expected variables :", model.n_features_in_)
# 3. a winter night: low consumption
hour = pd.DataFrame([{"datetime": pd.Timestamp("2017-01-15 04:00"), "temperature": 8, "humidity": 80,
                      "wind_speed": 0.08, "general_diffuse_flows": 0, "diffuse_flows": 0}])
hour = add_date_features(hour)
print("Predicted consumption :", round(model.predict(hour[FEATURES])[0]), "kW")