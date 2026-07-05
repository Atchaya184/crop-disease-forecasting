import pandas as pd

# Load data
df = pd.read_csv("../cleaned_data/cleaned_agriculture_data.csv")

print("Dashboard Loaded")

# -----------------------------
# KPI CALCULATIONS
# -----------------------------

total_records = len(df)
disease_cases = df["Disease"].count()
high_risk = (df["Risk_Level"] == "High").sum()
medium_risk = (df["Risk_Level"] == "Medium").sum()
low_risk = (df["Risk_Level"] == "Low").sum()

avg_temp = df["Temperature_C"].mean()
avg_humidity = df["Humidity_%"].mean()

# -----------------------------
# PRINT DASHBOARD
# -----------------------------

print("\n--- KPI DASHBOARD ---")

print(f"Total Records: {total_records}")
print(f"Disease Cases: {disease_cases}")

print(f"High Risk: {high_risk}")
print(f"Medium Risk: {medium_risk}")
print(f"Low Risk: {low_risk}")

print(f"Average Temperature: {avg_temp:.2f}")
print(f"Average Humidity: {avg_humidity:.2f}")

# Save summary
summary = pd.DataFrame({
    "KPI": ["Total Records", "Disease Cases", "High Risk", "Medium Risk", "Low Risk"],
    "Value": [total_records, disease_cases, high_risk, medium_risk, low_risk]
})

summary.to_csv("../analysis/day6_kpi_summary.csv", index=False)

print("\nDashboard Completed!")


import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("../cleaned_data/cleaned_agriculture_data.csv")

# Create figure (dashboard)
plt.figure(figsize=(12, 6))

# -----------------------------
# Chart 1: Risk Distribution
# -----------------------------
plt.subplot(1, 2, 1)

risk_counts = df["Risk_Level"].value_counts()
risk_counts.plot(kind="bar")

plt.title("Risk Level Distribution")
plt.xlabel("Risk Level")
plt.ylabel("Count")

# -----------------------------
# Chart 2: Crop Distribution
# -----------------------------
plt.subplot(1, 2, 2)

crop_counts = df["Crop"].value_counts()
crop_counts.plot(kind="bar")

plt.title("Crop Distribution")
plt.xlabel("Crop")
plt.ylabel("Count")

# -----------------------------
# Show Dashboard
# -----------------------------
plt.tight_layout()
plt.show()

# import matplotlib.pyplot as plt

# # -----------------------------
# # VISUAL DASHBOARD (Charts)
# # -----------------------------

# # Risk Distribution Chart
# risk_counts = df["Risk_Level"].value_counts()

# risk_counts.plot(kind="bar")
# plt.title("Risk Level Distribution")
# plt.xlabel("Risk Level")
# plt.ylabel("Count")
# plt.show()

# # Crop Distribution
# crop_counts = df["Crop"].value_counts()

# crop_counts.plot(kind="bar")
# plt.title("Crop Distribution")
# plt.xlabel("Crop")
# plt.ylabel("Count")
# plt.show()