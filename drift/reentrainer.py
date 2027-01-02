# reentrainer.py - retrain with more recent data (challenger) and keep it only if it beats the champion
import sys
import mlflow
import mlflow.sklearn
from mlflow import MlflowClient
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, r2_score
sys.path.append("data")
from prepare_data import load_data, add_date_features, FEATURES, TARGET
mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("voltcast-retrain")
client = MlflowClient()
data = add_date_features(load_data())
# the challenger learns january-october, both models are tested on november-december
train = data[data["datetime"] < "2017-11-01"]
test = data[data["datetime"] >= "2017-11-01"]
champion = mlflow.sklearn.load_model("models:/voltcast-model@champion")
challenger = GradientBoostingRegressor(n_estimators=200, max_depth=4, random_state=42)
challenger.fit(train[FEATURES], train[TARGET])
mae_champion = mean_absolute_error(test[TARGET], champion.predict(test[FEATURES]))
mae_challenger = mean_absolute_error(test[TARGET], challenger.predict(test[FEATURES]))
print(f"Champion   MAE on nov-dec = {mae_champion:.0f} kW")
print(f"Challenger MAE on nov-dec = {mae_challenger:.0f} kW")
with mlflow.start_run(run_name="challenger-jan-oct"):
    mlflow.log_params({"train_until": "2017-10-31", "n_estimators": 200, "max_depth": 4})
    mlflow.log_metrics({"mae_nov_dec": mae_challenger, "mae_champion_nov_dec": mae_champion,
                        "r2_nov_dec": r2_score(test[TARGET], challenger.predict(test[FEATURES]))})
    if mae_challenger < mae_champion:
        # better: register it and move the alias champion to it
        mlflow.sklearn.log_model(challenger, name="model", registered_model_name="voltcast-model",
                                 serialization_format="cloudpickle")
        version = max(int(v.version) for v in client.search_model_versions("name='voltcast-model'"))
        client.set_registered_model_alias("voltcast-model", "champion", version)
        print("Challenger is better: new champion = version", version)
    else:
        print("Champion stays: the challenger is not better")