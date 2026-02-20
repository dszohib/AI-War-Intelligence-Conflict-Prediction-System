import os
import pandas as pd

def generate_intelligence_report():
    os.makedirs("outputs", exist_ok=True)

    df = pd.read_csv("outputs/war_predictions.csv")
    top = df.sort_values("predicted_war_probability", ascending=False).head(10)

    avg_risk = df["predicted_war_probability"].mean()
    high_risk_count = len(df[df["predicted_war_probability"] > 70])

    report = []
    report.append("GLOBAL WAR INTELLIGENCE REPORT (AI GENERATED)")
    report.append("=" * 80)
    report.append(f"Total Countries/Records Analyzed: {len(df)}")
    report.append(f"Average Global War Probability: {avg_risk:.2f}%")
    report.append(f"High Risk Records (>70%): {high_risk_count}")
    report.append("=" * 80)

    report.append("\nTOP 10 WAR RISK COUNTRIES:")
    report.append(top[["country", "region", "predicted_war_probability", "predicted_war_type", "predicted_severity"]].to_string(index=False))

    report.append("\nAI EARLY WARNING SIGNALS:")
    report.append("- Rapid increase in border tension score")
    report.append("- High unemployment + inflation spike")
    report.append("- Increased cyberattack incidents")
    report.append("- Refugee migration spikes + food shortage")
    report.append("- Political instability score rising sharply")

    report.append("\nAI STRATEGIC RECOMMENDATIONS:")
    if avg_risk > 60:
        report.append("- Immediate diplomatic intervention required.")
        report.append("- Increase humanitarian support and cyber defense.")
        report.append("- Stabilize trade and reduce sanctions escalation.")
    else:
        report.append("- Current global stability is moderate.")
        report.append("- Focus on early warning monitoring and economic stabilization.")

    report_path = "outputs/intelligence_report.txt"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(report))

    print(f"✅ Intelligence report generated: {report_path}")

if __name__ == "__main__":
    generate_intelligence_report()
