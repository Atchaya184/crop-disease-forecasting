import pandas as pd
import numpy as np

def clean_data(df):
    """
    Cleans and preprocesses the agricultural dataset.
    """
    # 1. Handle missing values
    # For categorical columns, fill with 'Unknown' or mode
    for col in ['State', 'District', 'Crop', 'Disease', 'Disease_Detected', 'Risk_Level']:
        if col in df.columns:
            df[col] = df[col].fillna('Unknown')

    # For numerical columns, fill with median or mean
    for col in ['Temperature_C', 'Humidity_%', 'Rainfall_mm', 'Soil_Moisture_%']:
        if col in df.columns:
            df[col] = df[col].fillna(df[col].median())
            
    # Disease_Severity has many NaNs, fill with 'Unknown'
    if 'Disease_Severity' in df.columns:
        df['Disease_Severity'] = df['Disease_Severity'].fillna('Unknown')

    # 2. Remove duplicate rows
    df.drop_duplicates(inplace=True)

    # 3. Standardize text columns (Crop, Disease, State, District)
    # Normalize categorical values (example: "wheat", "Wheat", "WHEAT" → "Wheat")
    for col in ['Crop', 'Disease', 'State', 'District', 'Disease_Severity', 'Disease_Detected', 'Risk_Level']:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.title()

    # 4. Fix inconsistent date formats into YYYY-MM-DD
    if 'Date' in df.columns:
        # Convert to datetime, coercing errors will turn invalid dates into NaT
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
        # Fill NaT with a placeholder or drop rows, here we'll fill with mode for simplicity
        if df['Date'].isnull().any():
            most_common_date = df['Date'].mode()[0]
            df['Date'] = df['Date'].fillna(most_common_date)
        df['Date'] = df['Date'].dt.strftime('%Y-%m-%d')

    # 5. Detect and correct obvious invalid values in numerical columns
    # Assuming reasonable ranges for agricultural data
    # Temperature_C: -10 to 50
    # Humidity_%: 0 to 100
    # Rainfall_mm: 0 to 500 (per day/event)
    # Soil_Moisture_%: 0 to 100
    
    # Replace out-of-range values with NaN, then fill with median
    if 'Temperature_C' in df.columns:
        df.loc[(df['Temperature_C'] < -10) | (df['Temperature_C'] > 50), 'Temperature_C'] = np.nan
        df['Temperature_C'] = df['Temperature_C'].fillna(df['Temperature_C'].median())
    if 'Humidity_%' in df.columns:
        df.loc[(df['Humidity_%'] < 0) | (df['Humidity_%'] > 100), 'Humidity_%'] = np.nan
        df['Humidity_%'] = df['Humidity_%'].fillna(df['Humidity_%'].median())
    if 'Rainfall_mm' in df.columns:
        df.loc[(df['Rainfall_mm'] < 0) | (df['Rainfall_mm'] > 500), 'Rainfall_mm'] = np.nan
        df['Rainfall_mm'] = df['Rainfall_mm'].fillna(df['Rainfall_mm'].median())
    if 'Soil_Moisture_%' in df.columns:
        df.loc[(df['Soil_Moisture_%'] < 0) | (df['Soil_Moisture_%'] > 100), 'Soil_Moisture_%'] = np.nan
        df['Soil_Moisture_%'] = df['Soil_Moisture_%'].fillna(df['Soil_Moisture_%'].median())

    # 6. Remove or flag outliers using IQR method
    # For simplicity, we'll cap outliers at IQR fences for numerical columns
    for col in ['Temperature_C', 'Humidity_%', 'Rainfall_mm', 'Soil_Moisture_%']:
        if col in df.columns:
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR
            df[col] = np.where(df[col] < lower_bound, lower_bound, df[col])
            df[col] = np.where(df[col] > upper_bound, upper_bound, df[col])

    # 7. Ensure correct data types for all columns
    # Numerical columns should be float, Date as string, others as string
    for col in ['Temperature_C', 'Humidity_%', 'Rainfall_mm', 'Soil_Moisture_%']:
        if col in df.columns:
            df[col] = df[col].astype(float)
    if 'Date' in df.columns:
        df['Date'] = df['Date'].astype(str)
    
    return df
