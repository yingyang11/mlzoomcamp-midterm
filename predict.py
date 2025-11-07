import pickle

from fastapi import FastAPI
from pydantic import BaseModel

with open("model.pkl", "rb") as f:
    dv, model = pickle.load(f)

app = FastAPI()


class Features(BaseModel):
    pregnancies: int
    glucose: int
    bloodpressure: int
    skinthickness: int
    insulin: int
    bmi: float
    diabetespedigreefunction: float
    age: int


@app.post("/predict")
def predict(input: Features) -> dict[str, float]:
    record = input.dict()
    X = dv.transform([record])
    y_pred = model.predict(X)

    return {"prediction": int(y_pred > 0.5)}
