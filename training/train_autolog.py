# train_autolog.py - MLflow saves params, metrics and model by itself (Lab 3, autolog)
import sys
import mlflow
from sklearn.ensemble import RandomForestRegressor
sys.path.append("data")
from prepare_data import load_data, add_date_features, split_by_time, FEATURES, TARGET
mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("voltcast-autolog")  # other experiment, so it does not mix with our 3 runs
# from here MLflow records everything automatically
# cloudpickle: like in the lab, the default format (skops) refuses the random forest
mlflow.sklearn.autolog(serialization_format="cloudpickle")
data = add_date_features(load_data())
train, test = split_by_time(data)
with mlflow.start_run(run_name="autolog-random-forest"):
    model = RandomForestRegressor(n_estimators=100, max_depth=12, random_state=42, n_jobs=-1)
    model.fit(train[FEATURES], train[TARGET])  # the recording starts with fit()
    # score() gives the R2 on october-december
    print("R2 on october-december:", round(model.score(test[FEATURES], test[TARGET]), 3))