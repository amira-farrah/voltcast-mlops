# enregistrer_modele.py : put our model in the MLflow server of Compose (Lab 5)
# this server is empty the first time, so the API has no model to load
import sys

import mlflow
import mlflow.sklearn
from mlflow import MlflowClient
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, r2_score

sys.path.append("data")  # so python finds prepare_data.py
from prepare_data import load_data, add_date_features, split_by_time, FEATURES, TARGET

# from our PC, the server is on localhost
mlflow.set_tracking_uri("http://localhost:5000")
mlflow.set_experiment("voltcast-docker")

# 1. train the same gradient boosting as in the CI
data = add_date_features(load_data())
train, test = split_by_time(data)
model = GradientBoostingRegressor(n_estimators=200, max_depth=4, random_state=42)
model.fit(train[FEATURES], train[TARGET])
pred = model.predict(test[FEATURES])

# 2. save the results and register the model at the same time
with mlflow.start_run(run_name="gradient-boosting-docker"):
    mlflow.log_metric("mae", mean_absolute_error(test[TARGET], pred))
    mlflow.log_metric("r2", r2_score(test[TARGET], pred))
    mlflow.sklearn.log_model(model, name="model", registered_model_name="voltcast-model",
                             serialization_format="cloudpickle")

# 3. put the alias champion on the newest version
client = MlflowClient()
versions = client.search_model_versions("name='voltcast-model'")
version = max(int(v.version) for v in versions)
client.set_registered_model_alias("voltcast-model", "champion", version)
print(f"Version {version} of voltcast-model registered with the champion alias")