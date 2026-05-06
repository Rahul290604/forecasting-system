from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI()

model = joblib.load("../models/xgboost_model.pkl")


@app.get("/")
def home():
    return {"message": "Forecasting API Running"}


@app.get("/forecast")
def forecast():

    dummy_data = pd.DataFrame([{
        'lag_1': 500000000,
        'lag_7': 480000000,
        'lag_30': 450000000,
        'rolling_mean_7': 470000000,
        'rolling_std_7': 20000000,
        'month': 12,
        'week_of_year': 50
    }])

    prediction = model.predict(dummy_data)

    return {
        "forecast": float(prediction[0])
    }