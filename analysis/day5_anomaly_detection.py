import pandas as pd

# Load data
df = pd.read_csv("../cleaned_data/cleaned_agriculture_data.csv")

print("Data Loaded")

# -----------------------------
# 1. Rule-Based Detection
# -----------------------------

# Create empty column
df["Anomaly_Flag"] = "Normal"

# Rule 1: Temperature out of range
df.loc[(df["Temperature_C"] < -10) | (df["Temperature_C"] > 50), "Anomaly_Flag"] = "Temperature Issue"

# Rule 2: Humidity out of range
df.loc[(df["Humidity_%"] < 0) | (df["Humidity_%"] > 100), "Anomaly_Flag"] = "Humidity Issue"

# Rule 3: Rainfall abnormal
df.loc[df["Rainfall_mm"] > 300, "Anomaly_Flag"] = "High Rainfall"

# Rule 4: Logical mismatch
df.loc[(df["Risk_Level"] == "Low") & (df["Disease_Severity"] == "High"), "Anomaly_Flag"] = "Logic Issue"

# -----------------------------
# 2. Statistical Detection (Simple)
# -----------------------------

# Using mean ± 3*std
temp_mean = df["Temperature_C"].mean()
temp_std = df["Temperature_C"].std()

df.loc[(df["Temperature_C"] > temp_mean + 3*temp_std), "Anomaly_Flag"] = "Statistical Outlier"

# -----------------------------
# Output
# -----------------------------

anomalies = df[df["Anomaly_Flag"] != "Normal"]

print("\nAnomalies Found:\n", anomalies.head())

# Save output
df.to_csv("../analysis/day5_output.csv", index=False)

print("Day 5 Completed!")