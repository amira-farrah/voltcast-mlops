# deplacer_alias.py - move the alias champion to another version, then put it back (Lab 4)
import mlflow
from mlflow import MlflowClient
mlflow.set_tracking_uri("sqlite:///mlflow.db")
client = MlflowClient()
# 1. the weakest run: the linear regression
runs = mlflow.search_runs(experiment_names=["voltcast"],
                          filter_string="tags.mlflow.runName = 'linear-regression'")
run_id = runs.iloc[0]["run_id"]
# 2. register it: this makes a NEW version of voltcast-model
v = mlflow.register_model(f"runs:/{run_id}/model", "voltcast-model")
print("New version created :", v.version)
# 3. where is champion today?
current = client.get_model_version_by_alias("voltcast-model", "champion")
print("Current champion : version", current.version)
# 4. move the alias, then put it back on the good model
client.set_registered_model_alias("voltcast-model", "champion", v.version)
print("After the move : champion -> version",
      client.get_model_version_by_alias("voltcast-model", "champion").version)
client.set_registered_model_alias("voltcast-model", "champion", current.version)
print("After going back : champion -> version",
      client.get_model_version_by_alias("voltcast-model", "champion").version)