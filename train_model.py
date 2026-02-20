import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier

from feature_engineering import preprocess_features


def train_models():
    if not os.path.exists("data/global_intelligence_data.csv"):
        raise FileNotFoundError("❌ Dataset missing. Run generate_dataset.py first.")

    os.makedirs("models", exist_ok=True)

    df = pd.read_csv("data/global_intelligence_data.csv")

    # Preprocess features (one-hot encoding + new engineered columns)
    df_processed = preprocess_features(df)

    # Targets
    y_prob = df["war_probability"]
    y_type = df["war_type"]
    y_severity = df["severity"]

    # Drop all target columns from features
    X = df_processed.drop(["war_probability", "war_type", "severity"], axis=1, errors="ignore")

    # Encode war type and severity
    type_encoder = LabelEncoder()
    severity_encoder = LabelEncoder()

    y_type_encoded = type_encoder.fit_transform(y_type)
    y_severity_encoded = severity_encoder.fit_transform(y_severity)

    # Scale features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Train-test split
    X_train, X_test, y_train_prob, y_test_prob = train_test_split(
        X_scaled, y_prob, test_size=0.2, random_state=42
    )

    _, _, y_train_type, y_test_type = train_test_split(
        X_scaled, y_type_encoded, test_size=0.2, random_state=42
    )

    _, _, y_train_sev, y_test_sev = train_test_split(
        X_scaled, y_severity_encoded, test_size=0.2, random_state=42
    )

    # Models
    prob_model = RandomForestRegressor(n_estimators=400, max_depth=18, random_state=42)
    type_model = RandomForestClassifier(n_estimators=400, max_depth=18, random_state=42)
    severity_model = RandomForestClassifier(n_estimators=400, max_depth=18, random_state=42)

    prob_model.fit(X_train, y_train_prob)
    type_model.fit(X_train, y_train_type)
    severity_model.fit(X_train, y_train_sev)

    # Save everything
    joblib.dump(prob_model, "models/war_probability_model.pkl")
    joblib.dump(type_model, "models/war_type_model.pkl")
    joblib.dump(severity_model, "models/war_severity_model.pkl")

    joblib.dump(scaler, "models/scaler.pkl")
    joblib.dump(X.columns.tolist(), "models/feature_columns.pkl")

    joblib.dump(type_encoder, "models/type_encoder.pkl")
    joblib.dump(severity_encoder, "models/severity_encoder.pkl")

    print("✅ Models trained and saved successfully in models/ folder")


if __name__ == "__main__":
    train_models()
