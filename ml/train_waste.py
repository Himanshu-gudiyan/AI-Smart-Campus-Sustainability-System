import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# ==========================================================
# CampusSense AI
# Waste Overflow Prediction Model
# ==========================================================

np.random.seed(42)

TOTAL_RECORDS = 5000

weather_options = [
    "Sunny",
    "Cloudy",
    "Rainy"
]

dataset = []

print("Generating Smart Waste Dataset...")

for _ in range(TOTAL_RECORDS):

    fill_level = np.random.randint(0, 101)

    footfall = np.random.randint(50, 1200)

    weather = np.random.choice(
        weather_options,
        p=[0.45, 0.30, 0.25]
    )

    weekend = np.random.choice(
        ["No", "Yes"],
        p=[0.70, 0.30]
    )

    score = 0

    # -----------------------------
    # Fill Level
    # -----------------------------

    if fill_level >= 90:
        score += 5

    elif fill_level >= 80:
        score += 4

    elif fill_level >= 70:
        score += 3

    elif fill_level >= 60:
        score += 2

    # -----------------------------
    # Footfall
    # -----------------------------

    if footfall >= 900:
        score += 3

    elif footfall >= 600:
        score += 2

    elif footfall >= 300:
        score += 1

    # -----------------------------
    # Weather
    # -----------------------------

    if weather == "Rainy":
        score += 1

    # -----------------------------
    # Weekend
    # -----------------------------

    if weekend == "Yes":
        score += 1

    overflow = 1 if score >= 6 else 0

    dataset.append(
        [
            fill_level,
            footfall,
            weather,
            weekend,
            overflow
        ]
    )

df = pd.DataFrame(
    dataset,
    columns=[
        "Fill_Level",
        "Footfall",
        "Weather",
        "Weekend",
        "Overflow"
    ]
)

df.to_csv(
    "data/waste_data.csv",
    index=False
)

print("Dataset Created Successfully")
print(df.head())


# ==========================================================
# Encode Features
# ==========================================================

print("\nEncoding Features...")

weather_encoder = LabelEncoder()
weekend_encoder = LabelEncoder()

df["Weather"] = weather_encoder.fit_transform(df["Weather"])
df["Weekend"] = weekend_encoder.fit_transform(df["Weekend"])

# Save Encoders
joblib.dump(
    weather_encoder,
    "models/weather_encoder.pkl"
)

joblib.dump(
    weekend_encoder,
    "models/weekend_encoder.pkl"
)

# ==========================================================
# Prepare Dataset
# ==========================================================

X = df[
    [
        "Fill_Level",
        "Footfall",
        "Weather",
        "Weekend"
    ]
]

y = df["Overflow"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Dataset Ready")
print("Training Samples :", len(X_train))
print("Testing Samples  :", len(X_test))

# ==========================================================
# Train Model
# ==========================================================

print("\nTraining Random Forest Model...")

model = RandomForestClassifier(
    n_estimators=200,
    max_depth=8,
    random_state=42
)

model.fit(
    X_train,
    y_train
)

print("Training Completed")


# ==========================================================
# Model Evaluation
# ==========================================================

print("\nEvaluating Model...")

predictions = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    predictions
)

print("=" * 60)
print(f"Model Accuracy : {accuracy * 100:.2f}%")
print("=" * 60)

print("\nClassification Report\n")

print(
    classification_report(
        y_test,
        predictions
    )
)

print("\nConfusion Matrix\n")

print(
    confusion_matrix(
        y_test,
        predictions
    )
)

# ==========================================================
# Feature Importance
# ==========================================================

importance = pd.DataFrame({

    "Feature": X.columns,

    "Importance": model.feature_importances_

})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nFeature Importance\n")

print(importance)

# ==========================================================
# Save Model
# ==========================================================

joblib.dump(
    model,
    "models/waste_model.pkl"
)

print("\nModel Saved Successfully!")

print("Location : models/waste_model.pkl")

print("\nWeather Encoder Saved")

print("Weekend Encoder Saved")

print("=" * 60)

print("CampusSense AI Waste Model Ready!")

print("=" * 60)