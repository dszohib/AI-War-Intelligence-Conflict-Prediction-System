import os
import pandas as pd
import numpy as np

def forecast_conflict_probability(output_path="outputs/war_forecast.csv"):
    os.makedirs("outputs", exist_ok=True)

    df = pd.read_csv("outputs/war_predictions.csv")

    avg_prob = df["predicted_war_probability"].mean()

    months = ["Month_1", "Month_2", "Month_3", "Month_4", "Month_5", "Month_6"]
    forecast_values = []

    base = avg_prob
    for i in range(6):
        base = base + np.random.normal(0, 3)
        base = max(0, min(100, base))
        forecast_values.append(round(base, 2))

    forecast_df = pd.DataFrame({
        "month": months,
        "forecasted_war_probability": forecast_values
    })

    forecast_df.to_csv(output_path, index=False)
    print(f"✅ War probability forecast saved: {output_path}")

if __name__ == "__main__":
    forecast_conflict_probability()
