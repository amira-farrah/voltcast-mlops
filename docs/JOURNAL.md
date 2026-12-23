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

![alt text](<aline-image-4.png>)

- I pulled the Docker image python 3.12-slim, I already had mlflow v3.17.1 from the labs

![alt text](aline-image-5.png)

- I created my venv with the same versions as Amira

![alt text](aline-image-6.png)

- I pushed my part of the journal from the terminal ("Project: add Aline notes to journal for day 2")

![alt text](aline-image-7.png)

- I opened a pull request from projet-setup to develop and I asked Amira to review it


## 23/12/2026

### Amira
- 

### Aline
-



