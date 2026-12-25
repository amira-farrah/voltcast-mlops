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


### Aline
-