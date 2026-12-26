# train_first.py - first model: we compare a simple linear model and a random forest
import sys
import joblib
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
sys.path.append("data")  # so python finds prepare_data.py
from prepare_data import load_data, add_date_features, split_by_time, FEATURES, TARGET
# 1. load the data and build the features
data = add_date_features(load_data())
train, test = split_by_time(data)
X_train, y_train = train[FEATURES], train[TARGET]
X_test, y_test = test[FEATURES], test[TARGET]
# 2. the two models we try (max_depth so the model file stays small)
models = {
    "linear_regression": LinearRegression(),
    "random_forest": RandomForestRegressor(n_estimators=100, max_depth=12, random_state=42, n_jobs=-1),
}
best_name, best_model, best_mae = None, None, None
for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    # 3. metrics on the test months (october to december)
    mae = mean_absolute_error(y_test, pred)
    rmse = mean_squared_error(y_test, pred) ** 0.5
    r2 = r2_score(y_test, pred)
    print(f"{name}: MAE = {mae:.0f} kW | RMSE = {rmse:.0f} kW | R2 = {r2:.3f}")
    # we keep the model with the smallest error
    if best_mae is None or mae < best_mae:
        best_name, best_model, best_mae = name, model, mae
# 4. save the best model for the first API (the .pkl is in .gitignore, not pushed)
joblib.dump(best_model, "training/model_first.pkl")
print("best model:", best_name, "-> saved in training/model_first.pkl")