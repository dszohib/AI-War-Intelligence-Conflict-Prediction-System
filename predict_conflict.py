import os
import pandas as pd
import joblib
from feature_engineering import preprocess_features

def predict_conflicts():
    os.makedirs("outputs", exist_ok=True)

    df = pd.read_csv("data/global_intelligence_data.csv")
    df_processed = preprocess_features(df)

    feature_cols = joblib.load("models/feature_columns.pkl")
    scaler = joblib.load("models/scaler.pkl")

    prob_model = joblib.load("models/war_probability_model.pkl")
    type_model = joblib.load("models/war_type_model.pkl")
    severity_model = joblib.load("models/war_severity_model.pkl")

    type_encoder = joblib.load("models/type_encoder.pkl")
    severity_encoder = joblib.load("models/severity_encoder.pkl")

    X = df_processed[feature_cols]
    X_scaled = scaler.transform(X)

    war_prob_pred = prob_model.predict(X_scaled)
    war_type_pred = type_encoder.inverse_transform(type_model.predict(X_scaled))
    severity_pred = severity_encoder.inverse_transform(severity_model.predict(X_scaled))

    out = df.copy()
    out["predicted_war_probability"] = war_prob_pred
    out["predicted_war_type"] = war_type_pred
    out["predicted_severity"] = severity_pred

    out.to_csv("outputs/war_predictions.csv", index=False)

    top_risk = out.sort_values("predicted_war_probability", ascending=False).head(20)
    top_risk.to_csv("outputs/top_war_risk_countries.csv", index=False)

    print("✅ Conflict predictions generated successfully.")

if __name__ == "__main__":
    predict_conflicts()
