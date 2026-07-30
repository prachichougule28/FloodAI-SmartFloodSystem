from model import predict_risk

prediction, confidence = predict_risk(
    water_level=18,
    rate_of_rise=1.5,
    level_change=2,
    rolling_avg_3=17
)

print(prediction)
print(confidence)