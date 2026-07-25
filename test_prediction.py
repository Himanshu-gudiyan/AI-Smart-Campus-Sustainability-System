from utils.prediction import predict_waste

prediction, probability = predict_waste(
    location="Library",
    day="Monday",
    hour=19,
    fill_level=90,
    temperature=34,
    humidity=68,
    rainfall=5,
    event="Normal"
)

print("=" * 50)

print("Prediction :", prediction)

print("Probability :", round(probability * 100, 2), "%")

if prediction == 1:
    print("Overflow Risk : HIGH")
else:
    print("Overflow Risk : LOW")