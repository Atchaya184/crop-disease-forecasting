# ==================================================================
# DAY 4 : PRODUCT PERFORMANCE & SALES ANALYSIS
# ------------------------------------------------------------------
# NOTE FOR VIVA:
# This is NOT a real "sales" dataset. We are re-using the classic
# Product Performance & Sales Analysis concept from Retail Analytics
# and mapping it to our Crop Disease domain like this:
#
#       Retail Concept        ->   Our Project
#       -----------------------------------------
#       Product                ->  Crop
#       Sales / Transaction    ->  Disease Occurrence (a record)
#       Sales Performance      ->  Risk Level / Disease Severity
#       Revenue Impact         ->  Weather Impact on Disease
#
# So "Crop-wise Performance" tells us which crops are getting
# affected the most (like which product is selling/failing the most),
# and "Weather Impact" tells us which weather conditions are driving
# that performance (like which factors drive sales).
# ==================================================================

import pandas as pd
import matplotlib.pyplot as plt
import os

# ------------------------------------------------------------------
# STEP 0: Setup - load data & create a folder to save our charts
# ------------------------------------------------------------------
df = pd.read_csv("../cleaned_data/cleaned_agriculture_data.csv")

# Folder where all Day 4 charts will be saved (so they don't get lost)
output_folder = "day4_outputs"
os.makedirs(output_folder, exist_ok=True)

print("Dataset Loaded Successfully")
print("Total Records:", len(df))
print(df.head())

# ------------------------------------------------------------------
# STEP 1: Clean helper view -> remove "Unknown" placeholders
# ------------------------------------------------------------------
# During Day 1 cleaning, missing values were filled with "Unknown".
# For performance analysis we only want crops/diseases that are
# actually identified, so we filter those out here (only for this
# analysis - the original cleaned file is NOT changed).
df_valid = df[(df["Crop"] != "Unknown") & (df["Disease"] != "Unknown")]

print("\nRecords used for performance analysis:", len(df_valid))

# ==================================================================
# ANALYSIS 1: CROP-WISE DISEASE PERFORMANCE
# (Equivalent to "Product-wise Sales Performance")
# ==================================================================
# How many disease occurrence "records" (like sales transactions)
# happened for each crop, and how many of those were an actual
# detected disease (Disease_Detected == "Yes").

crop_total_records = df_valid.groupby("Crop")["Disease"].count()
crop_disease_detected = (
    df_valid[df_valid["Disease_Detected"] == "Yes"]
    .groupby("Crop")["Disease"]
    .count()
)

crop_performance = pd.DataFrame({
    "Total_Records": crop_total_records,
    "Disease_Detected_Count": crop_disease_detected
}).fillna(0)

# Disease Detection Rate (%) -> like a "sales conversion rate"
crop_performance["Disease_Rate_%"] = (
    crop_performance["Disease_Detected_Count"] / crop_performance["Total_Records"] * 100
).round(2)

crop_performance = crop_performance.sort_values("Disease_Rate_%", ascending=False)

print("\n--- Crop-wise Disease Performance ---")
print(crop_performance)

# Chart 1: Total records per crop (how much data / "sales volume" per crop)
plt.figure(figsize=(8, 5))
crop_performance["Total_Records"].plot(kind="bar", color="steelblue")
plt.title("Crop-wise Total Records (Volume)")
plt.xlabel("Crop")
plt.ylabel("Number of Records")
plt.tight_layout()
plt.savefig(f"{output_folder}/1_crop_total_records.png")
plt.show()
plt.close()

# Chart 2: Disease detection rate per crop (which crop is "underperforming")
plt.figure(figsize=(8, 5))
crop_performance["Disease_Rate_%"].plot(kind="bar", color="crimson")
plt.title("Crop-wise Disease Detection Rate (%)")
plt.xlabel("Crop")
plt.ylabel("Disease Rate (%)")
plt.tight_layout()
plt.savefig(f"{output_folder}/2_crop_disease_rate.png")
plt.show()
plt.close()

# ==================================================================
# ANALYSIS 2: RISK LEVEL DISTRIBUTION (per crop)
# (Equivalent to "Sales Performance Rating: High / Medium / Low")
# ==================================================================
risk_overall = df_valid["Risk_Level"].value_counts()
print("\n--- Overall Risk Level Distribution ---")
print(risk_overall)

plt.figure(figsize=(6, 5))
risk_overall.plot(kind="bar", color="orange")
plt.title("Overall Risk Level Distribution")
plt.xlabel("Risk Level")
plt.ylabel("Number of Records")
plt.tight_layout()
plt.savefig(f"{output_folder}/3_overall_risk_level.png")
plt.show()
plt.close()

# Risk level split by crop -> which crops fall mostly in "High" risk
risk_by_crop = pd.crosstab(df_valid["Crop"], df_valid["Risk_Level"])
print("\n--- Risk Level by Crop ---")
print(risk_by_crop)

risk_by_crop.plot(kind="bar", stacked=True, figsize=(9, 6))
plt.title("Risk Level Distribution by Crop")
plt.xlabel("Crop")
plt.ylabel("Number of Records")
plt.legend(title="Risk Level")
plt.tight_layout()
plt.savefig(f"{output_folder}/4_risk_level_by_crop.png")
plt.show()
plt.close()

# ==================================================================
# ANALYSIS 3: DISEASE SEVERITY IMPACT
# (Equivalent to "Impact of Product Returns / Defect Severity")
# ==================================================================
severity_overall = df_valid["Disease_Severity"].value_counts()
print("\n--- Overall Disease Severity Distribution ---")
print(severity_overall)

plt.figure(figsize=(6, 5))
severity_overall.plot(kind="bar", color="darkgreen")
plt.title("Overall Disease Severity Distribution")
plt.xlabel("Severity")
plt.ylabel("Number of Records")
plt.tight_layout()
plt.savefig(f"{output_folder}/5_overall_severity.png")
plt.show()
plt.close()

# Severity by crop -> which crop suffers the most "High" severity cases
severity_by_crop = pd.crosstab(df_valid["Crop"], df_valid["Disease_Severity"])
print("\n--- Disease Severity by Crop ---")
print(severity_by_crop)

severity_by_crop.plot(kind="bar", stacked=True, figsize=(9, 6))
plt.title("Disease Severity Distribution by Crop")
plt.xlabel("Crop")
plt.ylabel("Number of Records")
plt.legend(title="Severity")
plt.tight_layout()
plt.savefig(f"{output_folder}/6_severity_by_crop.png")
plt.show()
plt.close()

# ==================================================================
# ANALYSIS 4: WEATHER IMPACT ON DISEASE
# (Equivalent to "External Factors Impacting Sales")
# ==================================================================
# Average weather condition for each Risk Level.
# This tells us: "Under what weather conditions is risk usually High?"
weather_cols = ["Temperature_C", "Humidity_%", "Rainfall_mm", "Soil_Moisture_%"]

weather_by_risk = df_valid.groupby("Risk_Level")[weather_cols].mean().round(2)
print("\n--- Average Weather Conditions by Risk Level ---")
print(weather_by_risk)

weather_by_risk.plot(kind="bar", figsize=(9, 6))
plt.title("Average Weather Conditions by Risk Level")
plt.xlabel("Risk Level")
plt.ylabel("Average Value")
plt.legend(title="Weather Parameter")
plt.tight_layout()
plt.savefig(f"{output_folder}/7_weather_by_risk_level.png")
plt.show()
plt.close()

# Average weather condition for each Severity level
weather_by_severity = df_valid.groupby("Disease_Severity")[weather_cols].mean().round(2)
print("\n--- Average Weather Conditions by Disease Severity ---")
print(weather_by_severity)

weather_by_severity.plot(kind="bar", figsize=(9, 6))
plt.title("Average Weather Conditions by Disease Severity")
plt.xlabel("Disease Severity")
plt.ylabel("Average Value")
plt.legend(title="Weather Parameter")
plt.tight_layout()
plt.savefig(f"{output_folder}/8_weather_by_severity.png")
plt.show()
plt.close()

# ------------------------------------------------------------------
# STEP 5: Save the crop performance summary table (like rfm_output.csv)
# ------------------------------------------------------------------
crop_performance.to_csv("day4_crop_performance_summary.csv")
weather_by_risk.to_csv("day4_weather_by_risk_summary.csv")

print("\nAll charts saved inside the 'day4_outputs' folder.")
print("Summary tables saved as CSV files.")
print("\nDay 4 - Product (Crop) Performance & Sales (Disease) Analysis Completed!")
