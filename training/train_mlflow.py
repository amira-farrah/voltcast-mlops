# train_mlflow.py - 3 runs in MLflow to compare 3 models (Lab 3)
import hashlib, sys
import mlflow.sklearn  # also gives us mlflow
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
sys.path.append("data")  # so python finds prepare_data.py
from prepare_data import load_data, add_date_features, split_by_time, FEATURES, TARGET, CSV_PATH
# same database for all our scripts (runs and registry)
mlflow.set_tracking_uri("sqlite:///mlflow.db")
mlflow.set_experiment("voltcast")
# time split: january-september for training, october-december for testing
train, test = split_by_time(add_date_features(load_data()))
X_train, y_train, X_test, y_test = train[FEATURES], train[TARGET], test[FEATURES], test[TARGET]
# fingerprint of the data file: we always know which data gave each run (Chapter 3, reproducibility)
DATA_MD5 = hashlib.md5(open(CSV_PATH, "rb").read()).hexdigest()
def run_trial(name, model, params):
    # one trial = one run in MLflow
    with mlflow.start_run(run_name=name):
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        mae = mean_absolute_error(y_test, pred)
        rmse = mean_squared_error(y_test, pred) ** 0.5
        r2 = r2_score(y_test, pred)
        # parameters: the settings of this trial + what we need to redo it
        mlflow.log_params(params)
        mlflow.log_params({"model_type": type(model).__name__, "features": ",".join(FEATURES),
                           "data_file": CSV_PATH, "data_md5": DATA_MD5,
                           "train_rows": len(X_train), "test_rows": len(X_test)})
        # metrics: the results on october-december
        mlflow.log_metrics({"mae": mae, "rmse": rmse, "r2": r2})
        # artifact: the model of this run (same format as in the labs)
        mlflow.sklearn.log_model(model, name="model", serialization_format="cloudpickle")
        print(f"{name}: MAE = {mae:.0f} kW | RMSE = {rmse:.0f} kW | R2 = {r2:.3f}")
# trial 1: the simple model
run_trial("linear-regression", LinearRegression(), {})
# trial 2: our first model of day 2
run_trial("random-forest", RandomForestRegressor(n_estimators=100, max_depth=12, random_state=42, n_jobs=-1),
          {"n_estimators": 100, "max_depth": 12, "random_state": 42})
# trial 3: boosting, the trees learn one after the other from the errors
run_trial("gradient-boosting", GradientBoostingRegressor(n_estimators=200, max_depth=4, random_state=42),
          {"n_estimators": 200, "max_depth": 4, "random_state": 42})