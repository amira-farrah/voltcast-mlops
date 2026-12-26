# Dockerfile for our VoltCast API

# same python version as our venv, slim = smaller image
FROM python:3.12-slim

# all the next commands run in this folder
WORKDIR /app

# we copy only the requirements first
# so if we change the code, docker doesn't install everything again
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# now the API code (the model will be in api/model)
COPY api/ ./api/

# where the API finds the model inside the image
ENV MODEL_URI=api/model

# show the print messages in docker logs right away
ENV PYTHONUNBUFFERED=1

# the API uses port 8000
EXPOSE 8000

# start the API, with 0.0.0.0 we can open it from outside the container
CMD ["uvicorn", "api.app:app", "--host", "0.0.0.0", "--port", "8000"]