import pandas as pd

def build_star_schema(df):
    """
    Builds a star schema from the cleaned agricultural data.
    """
    # Dimension Tables

    # Dim_Date
    dim_date = df[["Date"]].copy()
    dim_date["Year"] = pd.to_datetime(dim_date["Date"]).dt.year
    dim_date["Month"] = pd.to_datetime(dim_date["Date"]).dt.month
    # Assuming season based on month for simplicity (e.g., India's seasons)
    def get_season(month):
        if month in [12, 1, 2]: return "Winter"
        elif month in [3, 4, 5]: return "Summer"
        elif month in [6, 7, 8, 9]: return "Monsoon"
        else: return "Autumn"
    dim_date["Season"] = dim_date["Month"].apply(get_season)
    dim_date.drop_duplicates(inplace=True)
    dim_date["Date_ID"] = dim_date.reset_index().index + 1 # Generate surrogate key
    dim_date = dim_date[["Date_ID", "Date", "Year", "Month", "Season"]]

    # Dim_Location
    dim_location = df[["State", "District"]].copy()
    dim_location.drop_duplicates(inplace=True)
    dim_location["Location_ID"] = dim_location.reset_index().index + 1
    dim_location = dim_location[["Location_ID", "State", "District"]]

    # Dim_Crop
    dim_crop = df[["Crop"]].copy()
    dim_crop.drop_duplicates(inplace=True)
    dim_crop["Crop_ID"] = dim_crop.reset_index().index + 1
    dim_crop = dim_crop[["Crop_ID", "Crop"]]

    # Dim_Weather (Categorization based on ranges)
    # This dimension will be created based on the numerical ranges of weather parameters.
    # For simplicity, we'll create broad categories. In a real scenario, these would be defined more precisely.
    def categorize_temperature(temp):
        if temp < 10: return "Cold"
        elif 10 <= temp < 25: return "Mild"
        else: return "Hot"

    def categorize_humidity(hum):
        if hum < 40: return "Low"
        elif 40 <= hum < 70: return "Moderate"
        else: return "High"

    def categorize_rainfall(rain):
        if rain < 10: return "Low"
        elif 10 <= rain < 50: return "Moderate"
        else: return "High"

    def categorize_soil_moisture(sm):
        if sm < 30: return "Dry"
        elif 30 <= sm < 60: return "Moderate"
        else: return "Wet"

    df["Temperature_Category"] = df["Temperature_C"].apply(categorize_temperature)
    df["Humidity_Category"] = df["Humidity_%"].apply(categorize_humidity)
    df["Rainfall_Category"] = df["Rainfall_mm"].apply(categorize_rainfall)
    df["Soil_Moisture_Category"] = df["Soil_Moisture_%"].apply(categorize_soil_moisture)

    dim_weather = df[["Temperature_Category", "Humidity_Category", "Rainfall_Category", "Soil_Moisture_Category"]].copy()
    dim_weather.drop_duplicates(inplace=True)
    dim_weather["Weather_ID"] = dim_weather.reset_index().index + 1
    dim_weather = dim_weather[["Weather_ID", "Temperature_Category", "Humidity_Category", "Rainfall_Category", "Soil_Moisture_Category"]]

    # Dim_Disease
    dim_disease = df[["Disease", "Disease_Detected"]].copy() # Assuming Disease_Detected can help define Disease_Type
    dim_disease.drop_duplicates(inplace=True)
    dim_disease["Disease_ID"] = dim_disease.reset_index().index + 1
    dim_disease = dim_disease[["Disease_ID", "Disease", "Disease_Detected"]]

    # Fact Table: Fact_Crop_Disease
    fact_crop_disease = df.merge(dim_date, on="Date", how="left") \
                          .merge(dim_location, on=["State", "District"], how="left") \
                          .merge(dim_crop, on="Crop", how="left") \
                          .merge(dim_weather, on=["Temperature_Category", "Humidity_Category", "Rainfall_Category", "Soil_Moisture_Category"], how="left") \
                          .merge(dim_disease, on=["Disease", "Disease_Detected"], how="left")

    fact_crop_disease = fact_crop_disease[[
        "Date_ID", "Location_ID", "Crop_ID", "Weather_ID", "Disease_ID",
        "Disease_Severity", "Risk_Level", "Rainfall_mm", "Temperature_C", "Humidity_%", "Soil_Moisture_%"
    ]]

    return {
        "fact_crop_disease": fact_crop_disease,
        "dim_date": dim_date,
        "dim_location": dim_location,
        "dim_crop": dim_crop,
        "dim_weather": dim_weather,
        "dim_disease": dim_disease
    }
