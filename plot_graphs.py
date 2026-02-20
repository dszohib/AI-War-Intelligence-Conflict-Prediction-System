import os
import pandas as pd
import matplotlib.pyplot as plt

def plot_graphs():
    os.makedirs("outputs", exist_ok=True)

    df = pd.read_csv("outputs/war_predictions.csv")
    forecast_df = pd.read_csv("outputs/war_forecast.csv")

    # Heatmap-like plot (top 15)
    top = df.sort_values("predicted_war_probability", ascending=False).head(15)

    plt.figure(figsize=(10, 7))
    plt.barh(top["country"], top["predicted_war_probability"])
    plt.title("Top 15 War Risk Countries (Predicted Probability)")
    plt.xlabel("War Probability (%)")
    plt.ylabel("Country")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(os.path.abspath("outputs/risk_heatmap.png"))
    plt.close()

    # Forecast trend plot
    plt.figure(figsize=(10, 6))
    plt.plot(forecast_df["month"], forecast_df["forecasted_war_probability"], marker="o")
    plt.title("Forecasted Global War Probability Trend (Next 6 Months)")
    plt.xlabel("Time Period")
    plt.ylabel("Forecasted War Probability (%)")
    plt.tight_layout()
    plt.savefig(os.path.abspath("outputs/war_probability_trend.png"))
    plt.close()

    # Severity distribution
    plt.figure(figsize=(10, 6))
    df["predicted_severity"].value_counts().plot(kind="bar")
    plt.title("Predicted Conflict Severity Distribution")
    plt.xlabel("Severity Level")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(os.path.abspath("outputs/severity_distribution.png"))
    plt.close()

    print("✅ Graphs saved successfully in outputs/ folder.")

if __name__ == "__main__":
    plot_graphs()
