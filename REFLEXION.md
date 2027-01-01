# REFLEXION - VoltCast

## 1. Data and time split

We test on October-December and train on January-September. A random split would put future hours in the training and give a score that is too good. We removed the month from the features, because the test months never appear in training.

## 2. Why these metrics

- MAE (main metric): the mean error in kW, easy to explain to the electricity company ("we are wrong by about 2500 kW on average").
- RMSE: punishes big errors more, important for the peaks.
- R2: the part of the consumption the model explains, to compare with a simple model.

## 3. The runs we compared

Linear regression (MAE 3321, R2 0.583), random forest (2526, 0.769), gradient boosting (2505, 0.778). Gradient boosting has the smallest MAE and RMSE, so it is our champion. With autolog, the random forest has R2 0.970 on the training data and 0.769 on the test months: the model learns the training months too well, and only the test months show the real level.

## 4. Registry and API

The API never asks for a version: it loads models:/voltcast-model@champion, so changing the champion is moving an alias, not changing code. Pydantic refuses wrong data (humidity 150 gives 422). The risk levels come from the 2017 data: half of the hours are under 33000 kW, 90 % under 43000 kW.

## 5. Drift and retraining

The 5 weather columns changed between January-September and October-December (KS test, temperature 0.266). We retrained on January-October and tested both models on November-December: 2700 vs 2725 kW, so the challenger became champion v4. A challenger that is not better is not registered. We tried Evidently 0.7.23, but it does not work with pandas 3, and we did not want to change pandas for the API and the image only for this part, so we used the KS test of scipy.

## 6. Docker and Compose (Aline)

- PYTHONUNBUFFERED=1 in the Dockerfile, so the messages of the API show at once in docker logs.
- In Compose the API loads the champion from the MLflow server, which keeps its data in a volume.

## 7. CI/CD (Aline)

- The quality gate (R2 >= 0.70) and the red / green test: a broken API never becomes an image.
- Trivy: trivy-action 0.35.0, because 0.28.0 is not available any more since the attack in March 2026.
- The image job was "denied" on develop until the repository got write permissions on packages.

## 8. Jenkins and webhook (Aline)

- The Jenkins container is called voltcast-jenkins, so it does not mix with the one of the labs.
- The first webhook ping gave 404 because ngrok was not running yet, so GitHub could not reach Jenkins; after the fix, Redeliver gave 200.

## 9. Kubernetes

2 replicas with readiness and liveness probes on /health: the update 1.0 -> 2.0 had no downtime, a wrong image (9.9) stayed in ErrImagePull while the old Pods kept answering, and rollout undo brought back the good version. A wrong MODEL_URI gives CrashLoopBackOff, a wrong probe path keeps the Pod 0/1. On our PC the C: disk was full, so we loaded the image into minikube from a file on D: (docker save, then minikube image load).

## 10. Monitoring (Aline)

The API shows its numbers on /metrics, Prometheus reads them every 5 seconds and Grafana draws 3 panels: the predictions per second for each risk level, the time of /predict (the first one after a pause is slower), and if the API is up. The dashboard is saved in monitoring/grafana/voltcast-dashboard.json, so we can import it again on another PC.

## 11. What we would do next

Retrain automatically when the drift check finds a change, load the Grafana dashboard by itself at each start (now we import the JSON by hand), and put the image of Kubernetes from GHCR instead of loading it by hand.