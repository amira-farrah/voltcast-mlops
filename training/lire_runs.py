# lire_runs.py - read the runs of MLflow and find the best one (Lab 3)
import mlflow
mlflow.set_tracking_uri("sqlite:///mlflow.db")
# smallest error first: MAE ascending
runs = mlflow.search_runs(experiment_names=["voltcast"], order_by=["metrics.mae ASC"])
columns = ["tags.mlflow.runName", "params.model_type", "metrics.mae", "metrics.rmse", "metrics.r2"]
print(runs[columns].to_string(index=False))  # index=False: without row numbers
best = runs.iloc[0]
print()
print("Best run :", best["tags.mlflow.runName"], "| id :", best["run_id"][:8], "...")