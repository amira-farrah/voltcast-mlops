# exporter_modele.py - copy the champion into the api/model folder, for the Docker image (Lab 5)
import shutil
import mlflow
import mlflow.sklearn
from mlflow import MlflowClient
mlflow.set_tracking_uri("sqlite:///mlflow.db")
model = mlflow.sklearn.load_model("models:/voltcast-model@champion")
version = MlflowClient().get_model_version_by_alias("voltcast-model", "champion").version
# save_model refuses a folder that already exists: we delete the old one first
shutil.rmtree("api/model", ignore_errors=True)
# cloudpickle: same format as in the labs; the image will not need the Registry
mlflow.sklearn.save_model(model, "api/model", serialization_format="cloudpickle")
# we keep the version number, the API sends it back in every answer
with open("api/model/version.txt", "w") as f:
    f.write(str(version))
print("Champion version", version, "exported to api/model/")