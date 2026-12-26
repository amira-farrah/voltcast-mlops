# enregistrer_local.py - train and register the model in one step, in our local MLflow
import sys
import mlflow
import mlflow.sklearn
from mlflow import MlflowClient
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, r2_score
sys.path.append("data")
from prepare_data import load_data, add_date_features, split_by_time, FEATURES, TARGET
mlflow.set_tracking_uri("sqlite:///mlflow.db")  # same local database as register_model.py
mlflow.set_experiment("voltcast-local")  # own experiment, so lire_runs.py still sees only our 3 runs
train, test = split_by_time(add_date_features(load_data()))
model = GradientBoostingRegressor(n_estimators=200, max_depth=4, random_state=42)
model.fit(train[FEATURES], train[TARGET])
pred = model.predict(test[FEATURES])
with mlflow.start_run(run_name="gradient-boosting-local"):
    mlflow.log_params({"model_type": "GradientBoostingRegressor", "n_estimators": 200, "max_depth": 4})
    mlflow.log_metrics({"mae": mean_absolute_error(test[TARGET], pred), "r2": r2_score(test[TARGET], pred)})
    # registered_model_name: logged and registered at the same time, no run id to copy
    mlflow.sklearn.log_model(model, name="model", registered_model_name="voltcast-model",
                             serialization_format="cloudpickle")
client = MlflowClient()
versions = [int(v.version) for v in client.search_model_versions("name='voltcast-model'")]
print("Last version of voltcast-model:", max(versions))
print("Champion is still version", client.get_model_version_by_alias("voltcast-model", "champion").version)