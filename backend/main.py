from pathlib import Path
import pickle

import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="House Price Prediction API")

MODEL_PATH = Path(__file__).resolve().parent / "best_house_price_pipeline_71.pkl"

FEATURE_COLUMNS = [
    "Rooms",
    "Distance",
    "Postcode",
    "Landsize",
    "Regionname_Southern Metropolitan",
    "Bathroom"
]

model = None


@app.on_event("startup")
def load_model():

    global model

    if not MODEL_PATH.exists():
        raise RuntimeError("Trained model file not found!")

    with open(MODEL_PATH, "rb") as file:
        model = pickle.load(file)


class HouseFeatures(BaseModel):

    rooms: float
    distance: float
    postcode: float
    landsize: float
    southern_metropolitan: float | None = None
    bathroom: float


@app.get("/")
def home():

    return {
        "message": "House Price Prediction API is running"
    }


@app.get("/health")
def health():

    return {
        "status": "OK",
        "model_loaded": model is not None
    }


@app.post("/predict")
def predict(data: HouseFeatures):

    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model is not loaded"
        )

    input_data = pd.DataFrame(
        [[
            data.rooms,
            data.distance,
            data.postcode,
            data.landsize,
            data.southern_metropolitan,
            data.bathroom
        ]],
        columns=FEATURE_COLUMNS
    )

    try:

        prediction = model.predict(input_data)

        return {
            "predicted_price": float(prediction[0]),
            "currency": "AUD"
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )