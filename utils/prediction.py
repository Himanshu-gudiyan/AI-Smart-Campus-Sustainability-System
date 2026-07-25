import joblib
import pandas as pd
import os

# -----------------------------
# Load Saved Model
# -----------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_DIR = os.path.join(BASE_DIR, "models")

model = joblib.load(os.path.join(MODEL_DIR, "waste_model.pkl"))

location_encoder = joblib.load(os.path.join(MODEL_DIR, "location_encoder.pkl"))
day_encoder = joblib.load(os.path.join(MODEL_DIR, "day_encoder.pkl"))
event_encoder = joblib.load(os.path.join(MODEL_DIR, "event_encoder.pkl"))


def predict_waste(
    location,
    day,
    hour,
    fill_level,
    temperature,
    humidity,
    rainfall,
    event
):

    location = location_encoder.transform([location])[0]
    day = day_encoder.transform([day])[0]
    event = event_encoder.transform([event])[0]

    sample = pd.DataFrame([{
        "Bin_ID": 1,
        "Location": location,
        "Day": day,
        "Hour": hour,
        "Fill_Level": fill_level,
        "Temperature": temperature,
        "Humidity": humidity,
        "Rainfall": rainfall,
        "Event": event
    }])

    prediction = model.predict(sample)[0]

    probability = model.predict_proba(sample)[0][1]

    return prediction, probability