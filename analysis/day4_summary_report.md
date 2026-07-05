# Day 4 Report: Product Performance & Sales Analysis (Adapted to Crop Disease Domain)

## 0. Why "Product Performance & Sales Analysis" on a Disease Dataset?

This is a standard analysis module used in Retail/Business Analytics projects.
Since our project is about crop diseases (not retail sales), we reuse the
**same analytical thinking**, just with different labels:

| Retail Analytics Term     | Our Project Equivalent          |
|----------------------------|----------------------------------|
| Product                    | Crop                             |
| Sale / Transaction         | A recorded disease occurrence    |
| Sales Performance           | Risk Level / Disease Severity   |
| Factors affecting Sales     | Weather (Temperature, Humidity, Rainfall, Soil Moisture) |

So instead of asking *"which product sold the most?"*, we ask
**"which crop is affected by disease the most, and under what weather
conditions?"**

## 1. Step-by-Step Explanation (Beginner Friendly)

**Step 0 — Load Data**
We reuse the same cleaned file from Day 1 (`cleaned_agriculture_data.csv`),
so there is no need to clean anything again.

**Step 1 — Filter valid records**
Some rows still have "Unknown" as Crop or Disease (because the original
data had missing values). For *performance* analysis we only want rows
where the crop and disease are actually known, so we filter those out
into a `df_valid` view. (The original file is left untouched.)

**Step 2 — Crop-wise Disease Performance**
For each crop we count:
- `Total_Records` → how many times this crop appears in the data (its "sample size")
- `Disease_Detected_Count` → how many of those records had an actual disease detected
- `Disease_Rate_%` → `Disease_Detected_Count / Total_Records * 100`

A higher `Disease_Rate_%` means that crop is "underperforming" (i.e., more
prone to disease in this dataset) — similar to a product with a high
return/complaint rate.

**Step 3 — Risk Level Distribution**
We count how many records fall into `Low`, `Medium`, `High` risk overall,
and then break it down **crop-by-crop** using a stacked bar chart, so we
can see which crop has the largest share of `High` risk cases.

**Step 4 — Disease Severity Impact**
Same idea as Step 3, but using `Disease_Severity` (`High`, `Medium`,
`Unknown`) instead of Risk Level. This tells us which crop suffers the
most severe disease impact.

**Step 5 — Weather Impact on Disease**
We calculate the **average** Temperature, Humidity, Rainfall, and Soil
Moisture for each Risk Level and each Severity Level. If, for example,
`High` risk records have a much higher average Humidity than `Low` risk
records, that tells us humidity is a key driver of disease risk.

All charts are saved automatically to the `day4_outputs/` folder so they
can be reused in your PPT/report without re-running the code.

## 2. Key Insights (from this dataset)

1. **Highest disease detection rate:** Tomato and Rice show the highest
   disease detection rates (~27%) among the five crops, followed closely
   by Cotton (~26%), while Wheat has the lowest rate (~22%). This suggests
   Wheat is comparatively the most resilient crop in this dataset.

2. **Risk level is fairly balanced across crops:** No single crop
   dominates the "High Risk" category — High risk cases are spread
   almost evenly (37–51 records) across Cotton, Maize, Rice, Tomato, and
   Wheat, meaning disease risk here is more weather-driven than
   crop-specific.

3. **Humidity is the strongest weather driver of risk:** Average humidity
   is noticeably higher for `Medium` (≈84.5%) and `High` (≈84.2%) risk
   records compared to `Low` risk records (≈61%). This is the biggest gap
   among all four weather parameters, suggesting **high humidity
   strongly correlates with increased disease risk**.

4. **Rainfall shows a similar pattern:** Average rainfall is also higher
   for `Medium` (≈48.7 mm) and `High` (≈49.5 mm) risk groups compared to
   `Low` risk (≈36.8 mm), reinforcing that wetter conditions increase
   disease risk.

5. **Temperature and Soil Moisture are not major differentiators:**
   Average temperature stays close to 27–28°C and soil moisture stays
   close to 54–56% across all risk levels, so on their own they do not
   separate high-risk from low-risk conditions as clearly as humidity
   and rainfall do.

6. **Severity mirrors the risk pattern:** The same humidity/rainfall
   pattern repeats when grouped by Disease Severity — `High` and
   `Medium` severity cases have humidity around 84%, while records with
   `Unknown` severity (mostly healthy/no-disease cases) average only
   ~61% humidity.

   **Additional Insight (Important):**

     ## Key Insights

     1. Tomato has highest disease rate...
     2. Risk is evenly distributed...
     3. Humidity is major factor...
     4. Rainfall increases risk...
     5. Humidity and rainfall are the primary drivers of disease risk, hence they will be key features for predictive modeling.

## 3. How This Feeds Into the Forecasting Model (Next Steps)

These insights directly support the project's end goal — AI-based
forecasting. Since **Humidity** and **Rainfall** show the clearest
relationship with Risk Level, they should be treated as **priority
features** in the upcoming machine learning model (Day 5+), alongside
Crop type and Season.

## 4. Files Generated in This Step

```
analysis/
 ├── day4_product_performance.py         <- main analysis script
 ├── day4_summary_report.md              <- this file
 ├── day4_crop_performance_summary.csv   <- crop-wise performance table
 ├── day4_weather_by_risk_summary.csv    <- avg weather by risk level table
 └── day4_outputs/                       <- all 8 charts (.png)
      ├── 1_crop_total_records.png
      ├── 2_crop_disease_rate.png
      ├── 3_overall_risk_level.png
      ├── 4_risk_level_by_crop.png
      ├── 5_overall_severity.png
      ├── 6_severity_by_crop.png
      ├── 7_weather_by_risk_level.png
      └── 8_weather_by_severity.png
```
