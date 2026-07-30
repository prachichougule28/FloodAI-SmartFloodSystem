import pandas as pd
import numpy as np
import random

rows = []

for _ in range(10000):

    water_level = round(random.uniform(0, 20), 2)

    rate_of_rise = round(random.uniform(-1.5, 3), 2)

    level_change = round(random.uniform(-3, 6), 2)

    rolling_avg_3 = round(
        water_level + random.uniform(-2, 2),
        2
    )

    if water_level < 10:
        risk = "Safe"

    elif water_level < 16:
        risk = "Warning"

    else:
        risk = "Flood"

    rows.append([
        water_level,
        rate_of_rise,
        level_change,
        rolling_avg_3,
        risk
    ])

df = pd.DataFrame(
    rows,
    columns=[
        "water_level",
        "rate_of_rise",
        "level_change",
        "rolling_avg_3",
        "risk"
    ]
)

df.to_csv(
    "../dataset/flood_data.csv",
    index=False
)

print("✅ 10,000-row dataset created")
print(df.head())