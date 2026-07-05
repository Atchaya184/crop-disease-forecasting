# Day 5 Report: Fraud Detection – Anomaly Detection & Rule-Based Flagging

## 1. Objective

The objective of Day 5 is to identify suspicious or abnormal data points (anomalies) in the dataset using rule-based and statistical methods.

Since this project is not related to financial fraud, anomaly detection is used to identify unusual weather conditions or inconsistent data patterns that may affect crop disease prediction.

---

## 2. Approach

### 2.1 Rule-Based Detection

We defined specific rules to identify anomalies:

- Temperature outside the range (-10°C to 50°C)
- Humidity outside the range (0% to 100%)
- Rainfall values above 300 mm
- Logical mismatch (Low Risk with High Severity)

Any record satisfying these conditions is flagged as an anomaly.

---

### 2.2 Statistical Detection

We used a simple statistical method:

- Mean ± 3 × Standard Deviation

Any value beyond this range is considered a statistical outlier.

---

## 3. Output

- A new column `Anomaly_Flag` is added to the dataset
- Output file: `day5_output.csv`
- Values include:
  - Normal
  - Temperature Issue
  - Humidity Issue
  - High Rainfall
  - Logic Issue
  - Statistical Outlier

---

## 4. Key Findings

- Most records are classified as **Normal**
- Very few or no anomalies were detected
- This indicates that the dataset is already well-cleaned and consistent

---

## 5. Conclusion

The anomaly detection process confirms that the dataset has high data quality. Since preprocessing and outlier handling were performed in earlier stages, the data does not contain significant abnormal values.

This ensures that the dataset is reliable for further machine learning modeling.

---