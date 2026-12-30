import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
model = joblib.load("model.pkl")   

class Reading(BaseModel):
    air_temp: float
    process_temp: float
    speed: float
    torque: float
    tool_wear: float

df = pd.read_csv("ai4i2020.csv")
normal = df[df["Machine failure"] == 0][list(model.feature_names_in_)].median()

@app.post("/predict")
def predict(r: Reading):
    row = pd.DataFrame(
        [[r.air_temp, r.process_temp, r.speed, r.torque, r.tool_wear]],
        columns=model.feature_names_in_)
    risk = float(model.predict_proba(row)[0, 1])

    reasons = {}
    for col in row.columns:
        test = row.astype(float)          
        test[col] = normal[col]           
        drop = risk - float(model.predict_proba(test)[0, 1])
        if drop > 0.03:
            reasons[col] = round(drop, 2)

    return {"risk": round(risk, 3), "reasons": reasons}