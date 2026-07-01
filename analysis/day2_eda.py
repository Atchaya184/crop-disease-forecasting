import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned data
df = pd.read_csv("../cleaned_data/cleaned_agriculture_data.csv")

print("Dataset Loaded Successfully")
print(df.head())

# 1. Top Diseases
top_disease = df["Disease"].value_counts()
print("\nTop Diseases:\n", top_disease)

top_disease.plot(kind="bar")
plt.title("Top Diseases")
plt.show()

# 2. Crop-wise Disease Count
crop_disease = df.groupby("Crop")["Disease"].count()
print("\nCrop-wise Disease Count:\n", crop_disease)

crop_disease.plot(kind="bar")
plt.title("Crop vs Disease Count")
plt.show()

# 3. Risk Level Distribution
risk = df["Risk_Level"].value_counts()
print("\nRisk Level:\n", risk)

risk.plot(kind="bar")
plt.title("Risk Level Distribution")
plt.show()

# 4. Severity Distribution
severity = df["Disease_Severity"].value_counts()
print("\nSeverity:\n", severity)

severity.plot(kind="bar")
plt.title("Severity Distribution")
plt.show()