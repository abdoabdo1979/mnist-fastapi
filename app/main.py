from fastapi import FastAPI
from app.schemas import DigitInput
import numpy as np
import joblib

# Load the model
model = joblib.load("app/model.pkl")

app = FastAPI(title="MNIST API")

@app.post("/predict")
def predict_digit(data: DigitInput):
    x = np.array(data.pixels).reshape(1, -1)
    pred = model.predict(x)[0]
    print(int(pred))
    return {"prediction": int(pred)}
