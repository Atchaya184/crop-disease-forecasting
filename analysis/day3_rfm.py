import pandas as pd

# Load cleaned data
df = pd.read_csv("../cleaned_data/cleaned_agriculture_data.csv")

# Convert date
df["Date"] = pd.to_datetime(df["Date"])

# Use District as entity
rfm = df.groupby("District").agg({
    "Date": lambda x: (df["Date"].max() - x.max()).days,  # Recency
    "Disease": "count",                                   # Frequency
    "Disease_Severity": lambda x: (x == "High").sum()     # Monetary
})

rfm.columns = ["Recency", "Frequency", "Monetary"]

print("\nRFM Table:\n", rfm.head())

# Ranking (lower recency better, higher freq & monetary better)
# R score (lower recency = better)
rfm["R_score"] = pd.cut(rfm["Recency"].rank(method="first"), 4, labels=[4,3,2,1])

# F score (higher frequency = better)
rfm["F_score"] = pd.cut(rfm["Frequency"].rank(method="first"), 4, labels=[1,2,3,4])

# M score (higher severity = better)
rfm["M_score"] = pd.cut(rfm["Monetary"].rank(method="first"), 4, labels=[1,2,3,4])

rfm["RFM_Score"] = rfm["R_score"].astype(str) + rfm["F_score"].astype(str) + rfm["M_score"].astype(str)

print("\nRFM Scores:\n", rfm.head())

# Segment logic
def segment(row):
    if row["RFM_Score"] == "444":
        return "High Risk"
    elif row["F_score"] == 4:
        return "Frequent Cases"
    elif row["R_score"] == 4:
        return "Recent Cases"
    else:
        return "Low Risk"

rfm["Segment"] = rfm.apply(segment, axis=1)

print("\nSegments:\n", rfm.head())

# Save output
rfm.to_csv("../analysis/rfm_output.csv")

print("\nRFM Analysis Completed!")