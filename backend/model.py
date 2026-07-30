import joblib
import pandas as pd
import os
import joblib

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "models", "flood_model.pkl")

model = joblib.load(MODEL_PATH)

def predict_risk(
    water_level,
    rate_of_rise,
    level_change,
    rolling_avg_3
):

    data = pd.DataFrame([{
        "water_level": water_level,
        "rate_of_rise": rate_of_rise,
        "level_change": level_change,
        "rolling_avg_3": rolling_avg_3
    }])

    prediction = model.predict(data)[0]

    probabilities = model.predict_proba(data)[0]

    confidence = float(max(probabilities) * 100)

    return prediction, confidence