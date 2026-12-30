# VoltCast - journal

## How we work

- every day we write here what we did: Amira first, then Aline
- we never work directly on develop or main, always on our own branch (projet-...)
- before starting, we pull develop to have the last work of the other one
- small commits, several times a day, message "Project: ..." in english
- when a part is finished we open a pull request to develop and the other one checks it before merge
- we don't touch the other one's branch or files without telling her
- no passwords or tokens in the code, commits or screenshots
- if there is a problem or a conflict, we tell each other and fix it together

## 22/12/2026

### Amira

- I registered our subject in the prof's sheet: "VoltCast – Electricity demand forecasting for summer peaks"

![alt text](image-1.png)

- For the data we chose the Tetouan city power consumption dataset (UCI). The UCI site was not working so I downloaded the same file from Kaggle

![dataset](image-2.png)

- I checked the file: 52416 rows, all 2017, one line every 10 minutes

![alt text](image-3.png)

- I created the repo voltcast-mlops and added Aline and Mr. Bilel

![alt text](image-4.png)

- first commit on main ("Project: add README"), then I created develop from main and put it as default branch

- I created the branch projet-setup from develop to write this journal, so I don't work directly on develop
- I wrote the journal in VS Code with the screenshots inside, then I did Commit & Push from the Source Control panel ("Project: add work journal for day 1")

![alt text](image.png)

- I created the virtual environment (venv) and installed the libraries: pandas, numpy, scikit-learn, matplotlib, jupyter, mlflow, fastapi, uvicorn, requests, pytest, httpx
- venv is not pushed to GitHub, we add the .gitignore tomorrow

![alt text](image-5.png)

![alt text](image-6.png)

![alt text](image-8.png)

![alt text](image-7.png)

- I sent the tasks of today to Aline
- we use the same versions: Python 3.12.10, scikit-learn 1.10.0, mlflow 3.19.0
- I pushed the journal

### Aline

- I received the invitation from Amira and accepted it

![alt text](aline-image.png)

- I joined the repo voltcast-mlops

![alt text](aline-image-1.png)

- I cloned the repo on my PC with git clone and I switched to the branch projet-setup

![alt text](aline-image-2.png)

![alt text](aline-image-3.png)

- I checked Docker: docker --version and hello-world work

![alt text](aline-image-4.png)

- I pulled the Docker image python 3.12-slim, I already had mlflow v3.17.1 from the labs

![alt text](aline-image-5.png)

- I created my venv with the same versions as Amira

![alt text](aline-image-6.png)

- I pushed my part of the journal from the terminal ("Project: add Aline notes to journal for day 2")

![alt text](aline-image-7.png)

- I opened a pull request from projet-setup to develop and I asked Amira to review it

## 23/12/2026

### Amira

- I checked Aline's pull request #1 (journal), left a comment and merged it into develop
- I pulled develop in VS Code to get Aline's work
- I opened the journal in a second VS Code window (git worktree) so I can write my notes after each step

![alt text](image-9.png)

- I created the branch projet-structure from develop for the base of the project (gitignore, data, requirements, README)

![alt text](image-10.png)

- I added the .gitignore so venv, mlflow files, models and secrets are never pushed

![alt text](image-11.png)

- I added the dataset in data/tetouan_power.csv (the Tetouan 2017 file we kept since day 1)

![alt text](image-12.png)

- I added requirements.txt with the exact versions of our libraries, so Aline and the Docker image use the same ones

![alt text](image-13.png)

![alt text](image-14.png)

- I updated the README with the project, our names, the teacher and the data

![alt text](image-15.png)

- I opened a pull request from projet-structure to develop (base of the project) and asked Aline to check it

![alt text](image-16.png)

- I created the branch projet-modele for the data preparation and the first model

![alt text](image-17.png)


- I wrote data/prepare_data.py: it reads the csv, gives simple names to the columns, adds the date features (hour, day of week, month, weekend, Ramadan) and splits the data by time: January to September for training, October to December for testing

![alt text](image-18.png)

- I ran it: 52416 rows, 39312 for train, 13104 for test, 4320 rows in Ramadan (30 days x 144 lines per day)

![alt text](image-19.png)

- pandas showed a warning: dt.dayofweek is old in pandas 3, so I changed it to dt.day_of_week

![alt text](image-20.png)

- I ran it again: same results and no warning anymore

![alt text](image-21.png)

- I wrote training/train_first.py: it trains a linear regression and a random forest on January to September and tests them on October to December, with 3 metrics (MAE, RMSE, R2)

![alt text](image-22.png)

- first run: linear regression MAE = 3115 kW, R2 = 0.630 and random forest MAE = 3787 kW, R2 = 0.528, so the linear regression was saved as best model

![alt text](image-23.png)

- the forest was worse because of the month column: the test months (10, 11, 12) never appear in the training data, so the model cannot learn them. I removed month from the features

![alt text](image-24.png)

- second run: random forest MAE = 2526 kW, R2 = 0.769 and linear regression MAE = 3321 kW, R2 = 0.583. The random forest is now the best model and it is saved in training/model_first.pkl (not pushed, it is in .gitignore)

![alt text](image-25.png)

### Aline
- I did my day 2 tasks on 24/12

- I was still on the journal branch from yesterday, so I went back to develop before starting

![alt text](aline-image-8.png)

- My journal is on projet-setup but my work today is on another branch, and I didn't want to switch all the time. So I used git worktree: it makes a second folder that always stays on projet-setup

![alt text](aline-image-9.png)

![alt text](aline-image-10.png)

- I did git pull in this folder to get Amira's notes for day 2, now I have her part and her pictures

![alt text](aline-image-11.png)

- Amira asked me to check her pull request #2, it is the base of the project. I opened "Files changed" and I looked at the files: the .gitignore, the dataset, the requirements and the README .I checked that there is no venv and no token in it, everything was good so I left her a comment

![alt text](aline-image-12.png)

- I merged it into develop

![alt text](aline-image-13.png)

![alt text](aline-image-14.png)

![alt text](aline-image-15.png)

- The merge was only on GitHub, so I did git pull on develop to get the base of the project on my PC

![alt text](aline-image-16.png)

- I looked at the history with git log: I can see Amira's commits and my merge of the pull request #2

![alt text](aline-image-17.png)

- I created my branch projet-docker from develop, all my Docker work will be on it

![alt text](aline-image-18.png)

- I started with the .dockerignore. It is like the .gitignore but for Docker: the venv, the data and the secrets don't go in the image, so it stays smaller

![alt text](aline-image-19.png)

- I wrote the first version of the Dockerfile. It starts from python 3.12-slim, installs the requirements, copies the api folder and starts the API with uvicorn on port 8000

![alt text](aline-image-20.png)

- I made one commit for each file and I pushed my branch. I can't build the image for now because the API is not ready, I will do it when Amira pushes app.py

![alt text](aline-image-21.png)

- Next step: build the image and test it when the API is ready

## 25/12/2026

### Amira
- before starting, I got Aline's work from GitHub: git fetch and git pull on develop in my work folder (it now has the merge of PR #2), and git pull in the journal folder (her day 2 notes and pictures)

![alt text](image-26.png)

![alt text](image-27.png)

- I brought develop into my branch projet-modele and pushed it, so my branch has the base of the project

![alt text](image-29.png)

- I opened the pull request #3 (projet-modele -> develop) and asked Aline to check it. In the text I wrote that the commit "update journal for day 2" is in fact the first model, I wrote the wrong message

![alt text](image-28.png)

- I created the branch projet-mlflow from projet-modele, so I can continue without waiting for Aline to merge the pull request #3

- I wrote train_mlflow.py: it trains 3 models and saves each one as a run in MLflow, with its parameters, its results (MAE, RMSE, R2), the data file and its fingerprint (md5), and the model

![alt text](image-30.png)

- results on october-december: linear regression R2 = 0.583, random forest R2 = 0.769, gradient boosting R2 = 0.778 (MAE 2505 kW). Gradient boosting is the best

![alt text](image-31.png)

- I pushed the new branch projet-mlflow ("Project: add 3 compared runs in MLflow")

![alt text](image-32.png)


- I wrote lire_runs.py: it reads the 3 runs from MLflow, sorts them by MAE (smallest error first) and shows the best one. Gradient boosting is first with MAE = 2505 kW and R2 = 0.778, then random forest and linear regression

![alt text](image-33.png)

![alt text](image-34.png)

- I pushed it ("Project: add script to read the runs")

![alt text](image-35.png)

- I wrote train_autolog.py: with mlflow.sklearn.autolog(), MLflow saves the parameters, the metrics and the model by itself when fit() runs. It is in another experiment (voltcast-autolog) so it does not mix with our 3 runs. Same random forest, same R2 = 0.769

![alt text](image-36.png)

- I pushed it ("Project: add autolog training")

![alt text](image-37.png)

- I opened the MLflow interface (mlflow ui on port 5000), in "Model training". In the experiment voltcast I see my 3 runs, each one with its model. I added the mae column to compare them: gradient boosting has the smallest error (2505 kW), then random forest (2526 kW), then linear regression (3321 kW)

![alt text](image-39.png)

- I selected the 3 runs and clicked Compare. The chart shows for each run its settings (max_depth, model_type, n_estimators) and its mae, so we can see which settings give the smallest error


![alt text](image-40.png)

![alt text](image-41.png)


- in the run gradient-boosting, the Artifacts tab shows the model saved by MLflow: model.pkl (700 KB), the MLmodel file that describes it, and the libraries it needs (requirements.txt, conda.yaml, python_env.yaml). It is saved in mlruns on my PC, not on GitHub

![alt text](image-42.png)

- in the experiment voltcast-autolog, the run autolog-random-forest has 15 parameters and the training metrics saved by MLflow without writing log_param or log_metric. The R2 on the training data is 0.970 but only 0.769 on october-december: the model is better on data it already saw, so we always check it on the test months

![alt text](image-43.png)

- I opened the pull request #4 (projet-mlflow -> develop) and asked Aline to check it. This branch starts from projet-modele, so I wrote in it to merge #3 first

![alt text](image-44.png)


- I created the branch projet-api from projet-mlflow for the Registry and the API, so I continue without waiting for the merges

![alt text](image-45.png)

- I wrote register_model.py: it takes the run with the smallest MAE (gradient boosting), registers its model in the MLflow Registry as voltcast-model (version 1) and puts the alias champion on it. The API will load the model by this alias, so we don't need to know the run id

![alt text](image-46.png)

- I pushed the new branch projet-api ("Project: register the best model as champion")

![alt text](image-48.png)

- I wrote deplacer_alias.py: it registers the linear regression as a new version (version 2), moves the alias champion to it, then puts it back on version 1. So we can change the model used by the API without changing the code, just by moving the alias

![alt text](image-47.png)

- in the MLflow interface, voltcast-model has 2 versions and champion is on version 1 (gradient boosting)

![alt text](image-49.png)

- I pushed it ("Project: add script to move the champion alias")

![alt text](image-50.png)


- I wrote load_champion.py: it loads the model by its alias (models:/voltcast-model@champion), without knowing the version or the run. It is the gradient boosting, and for a summer evening (15 July 2017, 21:00, 30°C) it predicts 44376 kW, which is above 43000 kW so it will be a "high" risk in the API

![alt text](image-51.png)

- I pushed it ("Project: add script to load the champion")

- I wrote charger_modele.py: it reloads the model of the best run directly from the run (runs:/<id>/model), without the Registry and without training again. The model expects 9 variables, and for a winter night (15 January 2017, 04:00, 8°C) it predicts 20917 kW, so a "low" risk

![alt text](image-52.png)

- I pushed it ("Project: add script to reload a model from its run")


- I wrote exporter_modele.py: it takes the champion from the Registry and saves it in the folder api/model with a file version.txt (version 1). Aline's Docker image will copy this folder, so the API in the container does not need the Registry. api/model is in the .gitignore, it is not pushed

![alt text](image-53.png)

- I checked the folder api/model in VS Code: it has the 6 files of the champion (MLmodel, model.pkl, requirements.txt, conda.yaml, python_env.yaml and version.txt). They are grey because api/model is in the .gitignore, so Source Control shows only exporter_modele.py to commit

![alt text](image-54.png)

- I pushed it ("Project: add export of the champion for Docker")

- I wrote api/app.py with FastAPI. It loads the model only once at startup, from the folder api/model or from the Registry (MODEL_URI), and reads the model version. It builds the same features as prepare_data.py (hour, day of week, weekend, Ramadan) and Pydantic checks the values (for example humidity between 0 and 100, temperature between -5 and 50)

![alt text](image-55.png)

- it has 2 routes: GET /health to check the API is alive, and POST /predict that returns the predicted consumption, the risk level (low under 33000 kW, medium under 43000 kW, high above) and the model version

![alt text](image-56.png)


- I started the API with uvicorn on port 8000: "Model loaded from: api/model (version 1)" then "Application startup complete"

![alt text](image-57.png)

- I tested the API on the /docs page (Swagger made by FastAPI): POST /predict with a summer evening (15 July 2017, 21:00, 30°C) gives 44376.2 kW, risk "high", model version 1, code 200

![alt text](image-59.png)

- the /docs page also shows the 422 answer (Validation Error) that FastAPI sends when the data is wrong

![alt text](image-58.png)

- I pushed it ("Project: add API with predict and health")

- I wrote tests/test_api.py: it calls the running API with requests, like in Lab 4. /health answers ok, the summer evening gives 44376.2 kW (high), the winter night gives 20916.5 kW (low), and humidity = 150 is refused with code 422 and the message "Input should be less than or equal to 100"

![alt text](image-60.png)

- I pushed it ("Project: add API test script")

- I opened the pull request #5 (projet-api -> develop) and asked Aline to check it. It starts from projet-mlflow, so the order to merge is #3, then #4, then #5. After #5 Aline can build the Docker image with the API

![alt text](image-61.png)

### Aline
-


## 26/12/2026

### Amira

- I created the branch projet-drift from projet-api, so it already has all my work of day 3 (training, MLflow, registry and API). Today I add the drift check and the retraining on this branch

![alt text](image-62.png)

- I added registry/enregistrer_local.py: it trains the gradient boosting model and registers it in one step with registered_model_name, in its own experiment voltcast-local so lire_runs.py still shows only our 3 runs. It created version 3 of voltcast-model and the champion stays on version 1

![alt text](image-63.png)

- In the MLflow UI the model voltcast-model now has 3 versions and the alias champion is still on version 1, because a new version is not used by the API until we move the alias

![alt text](image-64.png)

![alt text](image-65.png)

- I committed and pushed it on projet-drift with the message "Project: add local registration in one step"

- Before installing Evidently I did a test install with pip install --dry-run evidently, to see what pip would install. It adds evidently 0.7.23 and new libraries only, none of our libraries (pandas, numpy, scikit-learn, mlflow, fastapi...) change versions, so the API and Aline's Docker image are not affected

![alt text](image-66.png)

![alt text](image-67.png)

![alt text](image-68.png)


- Then I installed Evidently for real with pip install evidently. The install finished with "Successfully installed", and our libraries kept the same versions

- But when I checked it with import evidently I got an ImportError: cannot import name 'infer_dtype_from_object' from pandas. Evidently 0.7.23 (the newest version) does not work with pandas 3 yet, and our model, API and Docker image use pandas 3.1.2. pip freeze shows it was installed, so the problem is the import and not the install

![alt text](image-69.png)

- We decided not to change pandas, because it would change the model, the API and Aline's Docker image only for one extra part. So I removed Evidently and all the libraries it had added (none of them were there before)

![alt text](image-70.png)

- Then I checked that nothing is broken: pip check says "No broken requirements found" and pip freeze shows only pandas 3.1.2 and scipy 1.18.1, so the environment is the same as before. I do the drift check with the KS test of scipy, which was already installed with scikit-learn

![alt text](image-71.png)

- I created the folder drift with drift/requirements-drift.txt. It has only scipy 1.18.1, the library the drift check uses. I put it in a separate file and not in requirements.txt, so the API image and the CI of Aline stay the same

![alt text](image-72.png)

- In .gitignore I added drift/*.html, because the drift report page is rebuilt each time we run the script, so it does not go on GitHub

- I committed and pushed both files on projet-drift with the message "Project: add drift requirements"


- I added drift/detecter_derive.py: it compares the weather data the model learned on (January to September) with the new data (October to December). For each column it does a KS test, and if the p-value is under 0.05 the column changed. Result: the 5 weather columns all changed, temperature the most (KS = 0.266) because autumn is colder. So the data that arrives now is not the same as the training data, and the model must be checked again. This is why we do the retraining in the next step

- The script also saves a small report page drift/rapport_derive.html with the same table and the mean of each column before and after (temperature 19.44 then 16.91). The page is in .gitignore because it is rebuilt each time

![alt text](image-73.png)

- In the report we also see that the sun is weaker in autumn: general_diffuse_flows goes from 205.89 to 113.11 and diffuse_flows from 84.04 to 47.98, and the wind is lower (2.13 then 1.45)

![alt text](image-74.png)


- I committed and pushed it on projet-drift with the message "Project: add data drift check"

- Because the data changed, I added drift/reentrainer.py: it trains a new model (the challenger) on more recent data, January to October, and compares it with the champion (version 1, trained on January to September). Both are tested on November and December, that neither of them saw. Result: champion MAE = 2725 kW, challenger MAE = 2700 kW. The challenger is a bit better, so the script registered it as version 4 and moved the alias champion to it. If the challenger was worse, nothing would be registered and the champion would stay the same

![alt text](image-75.png)

- In the MLflow UI voltcast-model now has 4 versions and the alias champion is on version 4. The API takes the champion, so it will use the new model after the next export. The old versions 1, 2 and 3 are still in the registry, so we can move the alias back to version 1 if the new model gives problems

![alt text](image-76.png)

- I committed and pushed it on projet-drift with the message "Project: add retraining with champion and challenger"

- I exported the new champion with registry/exporter_modele.py. It now exports version 4 to api/model/ (on day 3 it was version 1), because the script always takes the model with the alias champion. api/model/ is in .gitignore, so there is nothing to commit for this, the CI and Docker rebuild it

![alt text](image-77.png)

- I started the API again with uvicorn. The first line shows "Model loaded from: api/model (version 4)", so the API now uses the new champion without changing any code in app.py, only by exporting the model again

![alt text](image-78.png)

- I ran tests/test_api.py again with the new model. /health is ok, and /predict now answers model_version '4': summer evening 45521.6 kW (high), winter night 21670.6 kW (low). On day 3 with version 1 it was 44376.2 and 20916.5, so the values moved a little but the risk levels stay the same. The wrong humidity (150) still gives the error 422. So the whole chain works: the data changed, we retrained, the new champion is exported and the API serves it

![alt text](image-79.png)

- I opened the pull request #6 (projet-drift -> develop) with Aline as reviewer. It has my 3 new files (enregistrer_local.py, detecter_derive.py, reentrainer.py), drift/requirements-drift.txt and the .gitignore change. It also shows my day 3 commits, because projet-drift starts from projet-api and #3, #4, #5 are not merged yet. The order to merge is #3, #4, #5, then the PRs of Aline, then #6

![alt text](image-80.png)

- My tasks of the day are done. The owner tasks for Aline (webhook with her ngrok address, Actions permissions and the merges) wait for her work, so I do them when she is ready

### Aline
I did my day 3 tasks on 26/12

- Amira opened 4 pull requests, I merged them in order because each branch starts from the one before. First #3: the data preparation and the first model. I checked that there is no venv, no model file and no token

![alt text](aline-image-22.png)

- Then #4: the 3 runs in MLflow. The gradient boosting is the best model, with R2 = 0.778

![alt text](aline-image-23.png)

- Then #5: the Registry and the API. This is the one I was waiting for to build my Docker image

![alt text](aline-image-24.png)

- And #6: the drift check and the retraining. It doesn't change my Docker files

![alt text](aline-image-25.png)

- I did git pull on develop, now I have all her work on my PC

![alt text](aline-image-26.png)

![alt text](aline-image-27.png)

- I created the branch projet-cicd from develop, it is for the CI/CD

![alt text](aline-image-28.png)

- The model is not on GitHub, so the CI has to train it. I wrote ci/entrainer_ci.py: it trains the gradient boosting with the same settings as Amira and saves it in api/model with the version "ci"

![alt text](aline-image-29.png)

- I made a second requirements file for the tests, with pytest and httpx. They are not in requirements.txt because the API doesn't need them in the Docker image

![alt text](aline-image-30.png)

- I pushed the 2 files. api/model is not in the commit because of the .gitignore

![alt text](aline-image-31.png)

- I went back to projet-docker and I pulled develop into it to get Amira's API

- I added MODEL_URI in the Dockerfile, it tells the API where the model is in the image

![alt text](aline-image-32.png)

- I built my image voltcast-api:1.0. On day 2 it was not possible because the api folder was missing

![alt text](aline-image-33.png)

- In Docker Desktop I can see my image voltcast-api with the tag 1.0

![alt text](aline-image-47.png)

- I started the container and tested a summer evening on /docs: 44376 kW and the risk is high. The version is "ci" because the model comes from my script

![alt text](aline-image-34.png)

![alt text](aline-image-35.png)

- I also ran test_api.py on the container: high, low and 422 for the wrong humidity, same results as Amira on her PC

![alt text](aline-image-36.png)

- I looked inside the container: there is only the api folder and requirements.txt. The venv and the data are not there, so my .dockerignore works

![alt text](aline-image-37.png)

- I published my image on GHCR, the registry of GitHub. I gave it a new name with docker tag, because the name says where the image goes

![alt text](aline-image-38.png)

![alt text](aline-image-39.png)

- I did the same on Docker Hub. I pasted my tokens in the hidden password field, so they are not in a file or in a screenshot

![alt text](aline-image-40.png)

- Before, the model was inside my image. Now I use Docker Compose to start 2 containers together: the MLflow server and our API. I wrote docker/docker-compose.yml, the API takes the champion model from MLflow

![alt text](aline-image-41.png)

- The MLflow server is empty the first time, so I wrote registry/enregistrer_modele.py. It trains the gradient boosting, registers it as voltcast-model and gives it the alias champion

- On the MLflow page I can see voltcast-model with the alias @champion

![alt text](aline-image-43.png)

![alt text](aline-image-42.png)

- I started the API with Compose. The logs show that the model comes from MLflow (models:/voltcast-model@champion) and no longer from the folder. test_api.py gives high, low and 422, and the version is now 1 and not "ci"

![alt text](aline-image-44.png)

- I deleted the containers with docker compose down and started everything again with one command. The model was still there, because it is saved in the volume

![alt text](aline-image-45.png)

- In Docker Desktop I also see the 2 containers of Compose running together: mlflow on port 5000 and the api on port 8000

![alt text](aline-image-46.png)

- My Docker part is finished and tested, so I opened the pull request projet-docker to develop and I asked Amira to check it

![alt text](aline-image-48.png)

- I went back to projet-cicd. I pulled develop and also my branch projet-docker, because the CI needs my Dockerfile

![alt text](aline-image-49.png)

- I wrote tests/test_ci.py with 5 tests: the API answers, summer evening is high, winter night is low, wrong humidity is refused, and the R2 must be at least 0.70. The last one is the quality gate: a bad model can't pass

![alt text](aline-image-50.png)

- I wrote ci.yml, the pipeline. At each push GitHub trains the model, runs the tests, builds the image and scans it with Trivy. It publishes the image only from develop. I used the full commit id for Trivy, because the old versions of this action were hacked in 2026

![alt text](aline-image-51.png)

- In the Actions tab the 2 jobs are green. The publish step is skipped, because I'm not on develop

![alt text](aline-image-52.png)

![alt text](aline-image-53.png)

![alt text](aline-image-54.png)

- I made a mistake on purpose: I changed "ok" to "ko" in /health. The tests job failed and the image job didn't start, so a broken API can't become an image

![alt text](aline-image-55.png)

![alt text](aline-image-56.png)

![alt text](aline-image-57.png)

![alt text](aline-image-58.png)

- I put "ok" back and pushed again, now the pipeline passes

![alt text](aline-image-59.png)

- I opened the pull request projet-cicd to develop for Amira. She has to merge projet-docker first, because the CI uses my Dockerfile

![alt text](aline-image-60.png)

- I created the branch projet-jenkins from projet-cicd, because Jenkins needs my CI files

![alt text](aline-image-61.png)

- I made the folder jenkins with 3 files: a Dockerfile (Jenkins with python, docker and the plugins), plugins.txt (the list of 10 plugins) and docker-compose.yml (to start the server)

![alt text](aline-image-62.png)

- I started Jenkins with docker compose, the first build took some minutes. I gave it another name because I still have the Jenkins of the labs on my PC

![alt text](aline-image-63.png)

- I opened localhost:8080, unlocked Jenkins and created the admin user. I chose "None" for the plugins because they are already in the image

![alt text](aline-image-64.png)

- I checked the tools inside Jenkins: docker and python work. docker ps shows the Jenkins container itself, so it really uses the docker of my PC

![alt text](aline-image-65.png)

- I wrote the Jenkinsfile. It has the same steps as ci.yml: install, train, test, build the image, and publish only from develop

![alt text](aline-image-66.png)

- I saved my GitHub token in the Credentials of Jenkins with the id github-pat, so it is never written in the Jenkinsfile

- I created a multibranch job: Jenkins looks at all our branches and builds the ones that have a Jenkinsfile. For now it is only projet-jenkins

![alt text](aline-image-67.png)

- My first Jenkins build passed. Publish is skipped because I'm not on develop

![alt text](aline-image-70.png)

![alt text](aline-image-69.png)

- The 5 tests are in the Tests tab, it is the same result as in GitHub Actions

![alt text](aline-image-71.png)

- My Jenkins is on my PC, so GitHub can't reach it. I used ngrok to give it a public address

![alt text](aline-image-72.png)

![alt text](aline-image-73.png)

- Amira added the webhook with my address, because only the owner of the repo can do it. I pushed an empty commit to test, and ngrok shows that GitHub called Jenkins with the code 200

![alt text](aline-image-74.png)

- The build started by itself, I didn't click on anything

![alt text](aline-image-75.png)

![alt text](aline-image-76.png)

- Amira merged my Docker and CI/CD pull requests. The pipeline ran on develop, and this time it published the image on GHCR

![alt text](aline-image-77.png)

![alt text](aline-image-78.png)

- I downloaded this image from GHCR and tested it on my PC: high, low and 422. So the image made by GitHub works like the one I built by hand

![alt text](aline-image-79.png)

- Amira merged my Jenkins pull request. Jenkins started by itself on develop, and this time it published the image on my GHCR

![alt text](aline-image-80.png)

![alt text](aline-image-81.png)


## 30/12/2026
### Amira
- I got Aline's work from GitHub: git fetch, then git pull on develop. It brought her Docker, Compose, GitHub Actions and Jenkins files (29 files), and git pull in my journal folder brought her notes and pictures

![alt text](image-81.png)

- On 26/12 I did the owner tasks for Aline, I write them here:
- Aline sent me her ngrok address. Only the owner of the repo can add a webhook, so I added it in Settings -> Webhooks with the address + /github-webhook/, content type application/json and just the push event

![alt text](image-82.png)

- The first ping gave a 404 because Jenkins was not reachable yet on Aline's side. After she fixed it, I clicked Redeliver and the ping was green: GitHub can now call her Jenkins at each push

![alt text](image-83.png)

![alt text](image-84.png)

- I checked and merged Aline's pull requests #7 (Docker and Compose) and #8 (CI with GitHub Actions). I looked at Files changed first: no venv, no model, no token

![alt text](image-85.png)

- After the merge of #8, the CI on develop failed at "Publish the image" with denied, because the image goes on my GHCR account. I changed Workflow permissions to Read and write and gave the repo voltcast-mlops access to the package voltcast-api. Then I re-ran the failed job and it was green: the image is published on GHCR

![alt text](image-86.png)

- I checked and merged Aline's pull request #9 (Jenkins pipeline with webhook): all checks passed and no conflicts

![alt text](image-87.png)



### Aline
-
