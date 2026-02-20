import os
import random
import numpy as np
import pandas as pd

def generate_global_intelligence_dataset(output_path="data/global_intelligence_data.csv", n_rows=2500):
    os.makedirs("data", exist_ok=True)

    countries = [
        "USA", "China", "Russia", "India", "Pakistan", "Iran", "Saudi Arabia",
        "Israel", "Turkey", "Ukraine", "Afghanistan", "Germany", "France",
        "UK", "Egypt", "UAE", "Qatar", "Iraq", "Syria", "Yemen"
    ]

    regions = ["Asia", "Europe", "Middle East", "Africa", "North America"]

    war_types = ["civil_war", "border_war", "proxy_war", "cyber_war", "economic_war"]
    severities = ["low", "medium", "high", "catastrophic"]

    data = []

    for i in range(n_rows):
        country = random.choice(countries)
        region = random.choice(regions)

        gdp_growth = round(random.uniform(-10, 10), 2)
        inflation_rate = round(random.uniform(0, 50), 2)
        unemployment_rate = round(random.uniform(1, 40), 2)

        military_spending = round(random.uniform(0.5, 15), 2)  # % GDP
        border_tension_score = round(random.uniform(0, 100), 2)
        political_instability_score = round(random.uniform(0, 100), 2)

        terrorism_incidents = random.randint(0, 200)
        cyber_attack_incidents = random.randint(0, 300)

        refugee_migration_spike = round(random.uniform(0, 100), 2)
        water_crisis_index = round(random.uniform(0, 100), 2)
        food_shortage_index = round(random.uniform(0, 100), 2)

        sanctions_severity = round(random.uniform(0, 100), 2)
        trade_dependency_index = round(random.uniform(0, 100), 2)
        propaganda_activity_score = round(random.uniform(0, 100), 2)

        # War probability logic (synthetic intelligence scoring)
        war_probability = (
            (border_tension_score * 0.25) +
            (political_instability_score * 0.25) +
            (terrorism_incidents * 0.10) +
            (cyber_attack_incidents * 0.08) +
            (inflation_rate * 0.10) +
            (unemployment_rate * 0.08) +
            (water_crisis_index * 0.06) +
            (food_shortage_index * 0.06) +
            (sanctions_severity * 0.05) +
            (propaganda_activity_score * 0.07)
        )

        war_probability += np.random.normal(0, 5)
        war_probability = max(0, min(100, war_probability))

        # War type assignment
        if cyber_attack_incidents > 200:
            war_type = "cyber_war"
        elif sanctions_severity > 70:
            war_type = "economic_war"
        elif terrorism_incidents > 120:
            war_type = "civil_war"
        elif border_tension_score > 70:
            war_type = "border_war"
        else:
            war_type = random.choice(war_types)

        # Severity assignment
        if war_probability > 85:
            severity = "catastrophic"
        elif war_probability > 70:
            severity = "high"
        elif war_probability > 50:
            severity = "medium"
        else:
            severity = "low"

        data.append({
            "country": country,
            "region": region,
            "gdp_growth": gdp_growth,
            "inflation_rate": inflation_rate,
            "unemployment_rate": unemployment_rate,
            "military_spending": military_spending,
            "border_tension_score": border_tension_score,
            "political_instability_score": political_instability_score,
            "terrorism_incidents": terrorism_incidents,
            "cyber_attack_incidents": cyber_attack_incidents,
            "refugee_migration_spike": refugee_migration_spike,
            "water_crisis_index": water_crisis_index,
            "food_shortage_index": food_shortage_index,
            "sanctions_severity": sanctions_severity,
            "trade_dependency_index": trade_dependency_index,
            "propaganda_activity_score": propaganda_activity_score,
            "war_probability": round(war_probability, 2),
            "war_type": war_type,
            "severity": severity
        })

    df = pd.DataFrame(data)
    df.to_csv(output_path, index=False)

    print(f"✅ Global intelligence dataset generated: {output_path}")
    print("Rows:", len(df))

if __name__ == "__main__":
    generate_global_intelligence_dataset()
