# register_model.py - put the best run in the Registry with the alias champion (Lab 4)
import mlflow
from mlflow import MlflowClient
mlflow.set_tracking_uri("sqlite:///mlflow.db")
# best run = smallest MAE
runs = mlflow.search_runs(experiment_names=["voltcast"], order_by=["metrics.mae ASC"])
best = runs.iloc[0]
run_id = best["run_id"]
print("Best run :", best["tags.mlflow.runName"], "| id :", run_id[:8], "...")
# register the model of this run: "voltcast-model" is created if it does not exist
result = mlflow.register_model(f"runs:/{run_id}/model", "voltcast-model")
print("Model registered : voltcast-model | version", result.version)
# the alias champion points to this version
client = MlflowClient()
client.set_registered_model_alias("voltcast-model", "champion", result.version)
print("Alias 'champion' -> version", result.version)