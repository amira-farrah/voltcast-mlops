# entrainer_ci.py : train the model for the CI (like train_ci.py in Lab 6)
# we don't use the MLflow server here, because GitHub can't see the one on our PC
import shutil
import sys

import mlflow.sklearn
from sklearn.ensemble import GradientBoostingRegressor

sys.path.append("data")  
from prepare_data import load_data, add_date_features, split_by_time, FEATURES, TARGET

# 1. get the data, we train only on january-september
data = add_date_features(load_data())
train, test = split_by_time(data)

# 2. the gradient boosting, with the same settings as Amira's best run
# random_state=42 gives the same model each time
model = GradientBoostingRegressor(n_estimators=200, max_depth=4, random_state=42)
model.fit(train[FEATURES], train[TARGET])

# 3. save it in api/model, we delete the old folder first or save_model gives an error
shutil.rmtree("api/model", ignore_errors=True)
mlflow.sklearn.save_model(model, "api/model", serialization_format="cloudpickle")

# 4. the API shows this version, so we know the model comes from the CI
with open("api/model/version.txt", "w") as f:
    f.write("ci")

print("Model trained and written to the api/model folder")