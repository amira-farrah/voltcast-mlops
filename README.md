# VoltCast - electricity demand forecasting

MLOps project - Polytechnique Sousse - 2026-2027

Students: Amira Farrah, Aline Aloulou Mahjoub - Teacher: Mr. Bilel Amdouni

We predict the electricity consumption of Tetouan city (Morocco, zone 1) from the weather and the hour, to see the summer evening peaks before they happen. The API gives the predicted kW and a risk level (low, medium, high).

## Data

Power Consumption of Tetouan City (UCI, id 849): one line every 10 minutes for 2017 (52416 lines), weather (temperature, humidity, wind, 2 diffuse flows) and the consumption of 3 zones. We predict zone 1. Train: January-September, test: October-December (time split).

## The chain

```mermaid
flowchart LR
  A[data/tetouan_power.csv] --> B[prepare_data.py]
  B --> C[MLflow: 3 runs]
  C --> D[Registry: voltcast-model @champion]
  D --> E[exporter_modele.py: api/model]
  E --> F[FastAPI /health /predict /metrics]
  G[git push / merge on develop] --> H[GitHub Actions: train, tests, build, Trivy]
  G --> I[Jenkins via webhook + ngrok]
  H --> J[GHCR image voltcast-api]
  I --> J
  J --> K[Docker Compose: MLflow + API + Prometheus + Grafana]
  J --> L[Kubernetes: 2 Pods + Service]
  M[drift check KS] --> N[retraining champion / challenger]
  N --> D
```

## Results (test months October-December)

| Model | MAE (kW) | RMSE (kW) | R2 |
| --- | --- | --- | --- |
| Linear regression | 3321 | 4170 | 0.583 |
| Random forest | 2526 | 3103 | 0.769 |
| Gradient boosting (champion v1) | 2505 | 3040 | 0.778 |

Drift January-September vs October-December: the 5 weather columns changed (KS test, temperature 0.266). Retraining on January-October: MAE on November-December 2700 kW vs 2725 kW for the old champion, so the challenger became champion v4.

## Repository map

| Folder | What is inside | Lab |
| --- | --- | --- |
| data/ | the csv and prepare_data.py (features, time split) | 1 |
| notebooks/ | exploration and first model | 1 |
| training/ | train_first.py, train_mlflow.py (3 runs), train_autolog.py, lire_runs.py | 1, 3 |
| registry/ | register, move alias, load, export, local and Compose registration | 4 |
| api/ | app.py: /health, /predict, /metrics | 4 |
| tests/ | test_api.py (running API), test_ci.py (CI, quality gate, metrics) | 4, 6 |
| drift/ | detecter_derive.py (KS test), reentrainer.py (champion / challenger) | 10 |
| docker/ | Dockerfile, docker-compose.yml | 5 |
| ci/ and .github/workflows/ | entrainer_ci.py, ci.yml | 6 |
| jenkins/ and Jenkinsfile | Jenkins server in Docker, pipeline | 6 |
| monitoring/ | prometheus.yml, Grafana data source and dashboard | 9 |
| k8s/ | namespace, configmap, deployment, service | 7 |
| docs/ | JOURNAL.md (our work day by day), REFLEXION.md | 2 |

## How to run

- Install: python -m venv venv, then pip install -r requirements.txt -r requirements-dev.txt
- Notebook: pip install -r notebooks/requirements-notebook.txt, then open notebooks/voltcast_model.ipynb with the venv kernel
- Train and compare: python training/train_mlflow.py, then mlflow ui --backend-store-uri sqlite:///mlflow.db
- Registry and API: python registry/register_model.py, python registry/exporter_modele.py, uvicorn api.app:app --port 8000, python tests/test_api.py
- Everything in one command: docker compose -f docker/docker-compose.yml up -d (MLflow 5000, API 8000, Prometheus 9090, Grafana 3000)
- Tests of the CI: python ci/entrainer_ci.py, then python -m pytest tests/test_ci.py -v
- Drift: pip install -r drift/requirements-drift.txt, then python drift/detecter_derive.py and python drift/reentrainer.py
- Kubernetes: minikube start, then kubectl apply -f k8s/namespace.yaml and kubectl apply -f k8s/

## CI/CD

At each push, GitHub Actions trains the model, runs 6 tests (with a quality gate R2 >= 0.70), builds the image and scans it with Trivy. From develop only, the image is published on ghcr.io/amira-farrah/voltcast-api. Jenkins runs the same steps, started by a GitHub webhook through ngrok.

## Work split

| Amira | Aline |
| --- | --- |
| Data and features, first model, notebook | Dockerfile, .dockerignore, Docker Compose |
| MLflow runs, autolog, registry, alias | GitHub Actions, GHCR, Docker Hub, Trivy |
| FastAPI API and tests | Jenkins, ngrok, webhook |
| Drift check, retraining | Prometheus and Grafana |
| Kubernetes (bonus) | |

Each of us checked and merged the pull requests of the other. No token or password is in the repository.