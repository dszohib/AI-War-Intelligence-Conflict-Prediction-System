import pandas as pd

def preprocess_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df = pd.get_dummies(df, columns=["country", "region"], drop_first=True)

    df["economic_pressure_index"] = df["inflation_rate"] + df["unemployment_rate"] - df["gdp_growth"]
    df["crisis_index"] = df["food_shortage_index"] + df["water_crisis_index"] + df["refugee_migration_spike"]
    df["threat_activity_index"] = df["terrorism_incidents"] + df["cyber_attack_incidents"]

    return df
