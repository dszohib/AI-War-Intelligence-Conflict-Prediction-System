import os

def run_pipeline():
    print("\n🚀 Running AI War Intelligence & Conflict Prediction System...\n")

    if not os.path.exists("data/global_intelligence_data.csv"):
        print("⚠️ Dataset missing. Generating dataset...")
        os.system("python generate_dataset.py")

    if not os.path.exists("models/war_probability_model.pkl"):
        print("⚠️ Models missing. Training models...")
        os.system("python train_model.py")

    print("✅ Predicting conflicts...")
    os.system("python predict_conflict.py")

    print("✅ Forecasting future conflict trend...")
    os.system("python forecasting.py")

    print("✅ Plotting intelligence graphs...")
    os.system("python plot_graphs.py")

    print("✅ Generating intelligence report...")
    os.system("python generate_report.py")

    print("\n🔥 Pipeline Completed Successfully.")
    print("📌 Check outputs/ folder for results.")

if __name__ == "__main__":
    run_pipeline()
