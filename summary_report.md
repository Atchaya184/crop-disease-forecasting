# Summary Report: AI-Enabled Crop Disease Forecasting ETL

## 1. Data Issues Found in Raw Dataset

The initial inspection of the `Master_Agriculture_Data.xlsx` dataset revealed several common data quality issues, which are summarized below:

*   **Missing Values:** Significant missing entries were observed across almost all columns. Notably, `Disease_Severity` had a very high number of missing values, suggesting it might be conditionally populated.
*   **Duplicate Rows:** Approximately 5% of the rows were identified as exact duplicates.
*   **Inconsistent Text Formats:** Categorical columns such as `Crop`, `Disease`, `State`, and `District` exhibited inconsistencies in casing (e.g., "wheat", "Wheat", "WHEAT"), leading to multiple representations of the same entity. There were also leading/trailing spaces (e.g., "  Maize  ").
*   **Inconsistent Date Formats:** The `Date` column, while mostly in a recognizable format, had some entries that could lead to parsing errors, requiring robust conversion.
*   **Invalid Numerical Values:** While not explicitly detected as out-of-range during the initial `describe()`, the requirement to detect and correct obvious invalid values in `Temperature_C`, `Humidity_%`, `Rainfall_mm`, and `Soil_Moisture_%` indicated a need for range validation.
*   **Outliers:** The presence of outliers in numerical columns was anticipated, requiring a method like the IQR (Interquartile Range) to identify and handle them.

## 2. Cleaning Steps Performed

The `data_cleaning.py` script implements the following preprocessing and cleaning steps:

1.  **Handling Missing Values:**
    *   Categorical columns (`State`, `District`, `Crop`, `Disease`, `Disease_Detected`, `Risk_Level`, `Disease_Severity`) were filled with the string 'Unknown'.
    *   Numerical columns (`Temperature_C`, `Humidity_%`, `Rainfall_mm`, `Soil_Moisture_%`) were filled with their respective **median** values to avoid skewing distributions.

2.  **Removing Duplicate Rows:**
    *   Exact duplicate rows across all columns were identified and removed using `df.drop_duplicates()`.

3.  **Standardizing Text Columns:**
    *   For `Crop`, `Disease`, `State`, `District`, `Disease_Severity`, `Disease_Detected`, and `Risk_Level`, values were stripped of leading/trailing spaces and converted to **Title Case** (e.g., "wheat", "WHEAT" -> "Wheat").

4.  **Fixing Inconsistent Date Formats:**
    *   The `Date` column was converted to datetime objects using `pd.to_datetime` with `errors='coerce'`, which turns unparseable dates into `NaT` (Not a Time). These `NaT` values were then filled with the **mode** (most frequent date) of the column. Finally, dates were formatted to `YYYY-MM-DD` strings.

5.  **Detecting and Correcting Invalid Numerical Values:**
    *   Numerical columns (`Temperature_C`, `Humidity_%`, `Rainfall_mm`, `Soil_Moisture_%`) were checked against predefined reasonable ranges. Values outside these ranges were replaced with `NaN` and then imputed with the **median** of their respective columns.

6.  **Outlier Treatment (IQR Method):**
    *   For numerical columns, the **Interquartile Range (IQR)** method was applied. Values falling below `Q1 - 1.5 * IQR` or above `Q3 + 1.5 * IQR` were capped at these lower and upper bounds, respectively, to mitigate their impact.

7.  **Ensuring Correct Data Types:**
    *   All numerical columns were cast to `float`, and the `Date` column was ensured to be of `str` type (after formatting).

## 3. Star Schema Design Explanation

The cleaned data is transformed into a star schema, a common dimensional modeling approach optimized for analytical queries and reporting, particularly in tools like Power BI. The design consists of one central **Fact Table** and five related **Dimension Tables**.

### Fact Table: `Fact_Crop_Disease`

This table contains the quantitative measures and foreign keys linking to the dimension tables. Each row represents an observation of crop and disease conditions at a specific time and location, along with associated weather parameters and risk levels.

**Columns:**
*   `Date_ID`: Foreign key linking to `Dim_Date`.
*   `Location_ID`: Foreign key linking to `Dim_Location`.
*   `Crop_ID`: Foreign key linking to `Dim_Crop`.
*   `Weather_ID`: Foreign key linking to `Dim_Weather`.
*   `Disease_ID`: Foreign key linking to `Dim_Disease`.
*   `Disease_Severity`: Categorical measure of disease impact.
*   `Risk_Level`: Categorical measure of risk.
*   `Rainfall_mm`: Measured rainfall.
*   `Temperature_C`: Measured temperature.
*   `Humidity_%`: Measured humidity.
*   `Soil_Moisture_%`: Measured soil moisture.

### Dimension Tables:

Dimension tables provide descriptive attributes related to the facts, allowing for detailed slicing and dicing of data.

1.  **`Dim_Date`**
    *   **Purpose:** Provides temporal attributes for analysis.
    *   **Columns:** `Date_ID` (Primary Key), `Date`, `Year`, `Month`, `Season` (derived from month).

2.  **`Dim_Location`**
    *   **Purpose:** Provides geographical context.
    *   **Columns:** `Location_ID` (Primary Key), `State`, `District`.

3.  **`Dim_Crop`**
    *   **Purpose:** Describes the crop types.
    *   **Columns:** `Crop_ID` (Primary Key), `Crop`.

4.  **`Dim_Weather`**
    *   **Purpose:** Categorizes weather conditions based on numerical ranges.
    *   **Columns:** `Weather_ID` (Primary Key), `Temperature_Category` (Cold, Mild, Hot), `Humidity_Category` (Low, Moderate, High), `Rainfall_Category` (Low, Moderate, High), `Soil_Moisture_Category` (Dry, Moderate, Wet).

5.  **`Dim_Disease`**
    *   **Purpose:** Provides details about the detected diseases.
    *   **Columns:** `Disease_ID` (Primary Key), `Disease`, `Disease_Detected`.

This star schema design facilitates efficient querying and reporting, enabling users to analyze crop disease patterns across various dimensions like time, location, crop type, weather conditions, and specific diseases.
