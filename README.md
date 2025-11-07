# Diabetes Predictor

This project builds a model to predict diabetes for a patient using several medical indicators. Something like this can help identify diabetes early without having to conduct a medical test. If the model predicts true for diabetics then the person can be notified to get an actual blood test.

## How to setup the project locally

This project uses `uv`. To get started run the following commands:

- `uv sync`
- `source .venv/bin/activate`
  Once done the project setup is complete and you can follow the next steps.

## How to get the dataset to train the model

The data to train this model was obtained from [Kaggle](https://www.kaggle.com/datasets/uciml/pima-indians-diabetes-database). You can download it directly from the link provided, or just the first cell in `notebook.ipynb` which will download and unzip the file for you.

## How to run the model

To run the model locally, first run `train.py` to train the model. Then you can start the FastAPI server using `fastapi run predict.py` command.

## Dockerfile instructions

To build the docker image run `docker build -t diabetes-model .` and then to run the service use the command `docker run -p 8000:80 diabetes-model`
