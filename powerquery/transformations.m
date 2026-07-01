/*
    Power Query M Code for AI-Enabled Crop Disease Forecasting ETL
    This script performs data loading, cleaning, and transformation into a star schema.
*/

let
    // 1. Load the Excel Dataset
    Source = Excel.Workbook(File.Contents("/home/ubuntu/Crop_Disease_ETL_Project/raw_data/Master_Agriculture_Data.xlsx"), null, true),
    Sheet1_Table = Source{[Item="Sheet1",Kind="Table"]}[Data],
    #"Promoted Headers" = Table.PromoteHeaders(Sheet1_Table, [PromoteAllScalars=true]),
    RawData = #"Promoted Headers",

    // 2. Data Cleaning and Preprocessing
    #"Fill Missing Values" = Table.ReplaceValue(
        RawData, each [State], each if [State] = null then "Unknown" else [State], Replacer.ReplaceValue, {"State"}),
    #"Fill Missing Values1" = Table.ReplaceValue(
        #"Fill Missing Values", each [District], each if [District] = null then "Unknown" else [District], Replacer.ReplaceValue, {"District"}),
    #"Fill Missing Values2" = Table.ReplaceValue(
        #"Fill Missing Values1", each [Crop], each if [Crop] = null then "Unknown" else [Crop], Replacer.ReplaceValue, {"Crop"}),
    #"Fill Missing Values3" = Table.ReplaceValue(
        #"Fill Missing Values2", each [Disease], each if [Disease] = null then "Unknown" else [Disease], Replacer.ReplaceValue, {"Disease"}),
    #"Fill Missing Values4" = Table.ReplaceValue(
        #"Fill Missing Values3", each [Disease_Detected], each if [Disease_Detected] = null then "Unknown" else [Disease_Detected], Replacer.ReplaceValue, {"Disease_Detected"}),
    #"Fill Missing Values5" = Table.ReplaceValue(
        #"Fill Missing Values4", each [Risk_Level], each if [Risk_Level] = null then "Unknown" else [Risk_Level], Replacer.ReplaceValue, {"Risk_Level"}),
    #"Fill Missing Values6" = Table.ReplaceValue(
        #"Fill Missing Values5", each [Disease_Severity], each if [Disease_Severity] = null then "Unknown" else [Disease_Severity], Replacer.ReplaceValue, {"Disease_Severity"}),

    // For numerical columns, filling with median is complex in M. For simplicity, we'll fill with 0 or a reasonable default.
    // In a real Power Query scenario, one would calculate the median first or use more advanced custom functions.
    #"Fill Temp Nulls" = Table.ReplaceValue(
        #"Fill Missing Values6", each [Temperature_C], each if [Temperature_C] = null then 25 else [Temperature_C], Replacer.ReplaceValue, {"Temperature_C"}),
    #"Fill Humidity Nulls" = Table.ReplaceValue(
        #"Fill Temp Nulls", each [Humidity_%], each if [Humidity_%] = null then 60 else [Humidity_%], Replacer.ReplaceValue, {"Humidity_%"}),
    #"Fill Rainfall Nulls" = Table.ReplaceValue(
        #"Fill Humidity Nulls", each [Rainfall_mm], each if [Rainfall_mm] = null then 20 else [Rainfall_mm], Replacer.ReplaceValue, {"Rainfall_mm"}),
    #"Fill Soil Moisture Nulls" = Table.ReplaceValue(
        #"Fill Rainfall Nulls", each [Soil_Moisture_%], each if [Soil_Moisture_%] = null then 50 else [Soil_Moisture_%], Replacer.ReplaceValue, {"Soil_Moisture_%"}),

    // Remove duplicate rows
    #"Removed Duplicates" = Table.Distinct(#"Fill Soil Moisture Nulls"),

    // Standardize text columns (Trim and Title Case)
    #"Clean Text Columns" = Table.TransformColumns(
        #"Removed Duplicates",
        {{"State", Text.Clean & Text.Proper, type text},
         {"District", Text.Clean & Text.Proper, type text},
         {"Crop", Text.Clean & Text.Proper, type text},
         {"Disease", Text.Clean & Text.Proper, type text},
         {"Disease_Severity", Text.Clean & Text.Proper, type text},
         {"Disease_Detected", Text.Clean & Text.Proper, type text},
         {"Risk_Level", Text.Clean & Text.Proper, type text}}),

    // Fix inconsistent date formats into YYYY-MM-DD
    #"Changed Date Type" = Table.TransformColumnTypes(#"Clean Text Columns",{{"Date", type date}}),
    #"Formatted Date" = Table.TransformColumns(#"Changed Date Type",{{"Date", each Date.ToText(_, "yyyy-MM-dd"), type text}}),

    // Numerical range correction (simplified: assuming values are within reasonable bounds after initial fill)
    // Outlier removal (IQR) is very complex in M and usually done in a later stage or with custom functions.
    // For this example, we'll rely on the Python script for robust outlier handling.

    // Ensure correct data types
    CleanedData = Table.TransformColumnTypes(
        #"Formatted Date",
        {{"Temperature_C", type number},
         {"Humidity_%", type number},
         {"Rainfall_mm", type number},
         {"Soil_Moisture_%", type number}}),

    // 3. Star Schema Design

    // Dim_Date
    Dim_Date = Table.Distinct(
        Table.AddColumn(
            CleanedData, "Year", each Date.Year(Date.From([Date])),
            type number
        ),
        {"Date"}
    ),
    Dim_Date_AddMonth = Table.AddColumn(Dim_Date, "Month", each Date.Month(Date.From([Date])), type number),
    Dim_Date_AddSeason = Table.AddColumn(Dim_Date_AddMonth, "Season", each
        if List.Contains({12, 1, 2}, [Month]) then "Winter"
        else if List.Contains({3, 4, 5}, [Month]) then "Summer"
        else if List.Contains({6, 7, 8, 9}, [Month]) then "Monsoon"
        else "Autumn", type text
    ),
    Dim_Date_Final = Table.AddIndexColumn(Dim_Date_AddSeason, "Date_ID", 1, 1, Int64.Type),
    Dim_Date_SelectColumns = Table.SelectColumns(Dim_Date_Final, {"Date_ID", "Date", "Year", "Month", "Season"}),

    // Dim_Location
    Dim_Location = Table.Distinct(CleanedData, {"State", "District"}),
    Dim_Location_Final = Table.AddIndexColumn(Dim_Location, "Location_ID", 1, 1, Int64.Type),
    Dim_Location_SelectColumns = Table.SelectColumns(Dim_Location_Final, {"Location_ID", "State", "District"}),

    // Dim_Crop
    Dim_Crop = Table.Distinct(CleanedData, {"Crop"}),
    Dim_Crop_Final = Table.AddIndexColumn(Dim_Crop, "Crop_ID", 1, 1, Int64.Type),
    Dim_Crop_SelectColumns = Table.SelectColumns(Dim_Crop_Final, {"Crop_ID", "Crop"}),

    // Dim_Weather (Categorization)
    #"Added Temperature Category" = Table.AddColumn(CleanedData, "Temperature_Category", each
        if [Temperature_C] < 10 then "Cold"
        else if [Temperature_C] >= 10 and [Temperature_C] < 25 then "Mild"
        else "Hot", type text
    ),
    #"Added Humidity Category" = Table.AddColumn(#"Added Temperature Category", "Humidity_Category", each
        if [Humidity_%] < 40 then "Low"
        else if [Humidity_%] >= 40 and [Humidity_%] < 70 then "Moderate"
        else "High", type text
    ),
    #"Added Rainfall Category" = Table.AddColumn(#"Added Humidity Category", "Rainfall_Category", each
        if [Rainfall_mm] < 10 then "Low"
        else if [Rainfall_mm] >= 10 and [Rainfall_mm] < 50 then "Moderate"
        else "High", type text
    ),
    #"Added Soil Moisture Category" = Table.AddColumn(#"Added Rainfall Category", "Soil_Moisture_Category", each
        if [Soil_Moisture_%] < 30 then "Dry"
        else if [Soil_Moisture_%] >= 30 and [Soil_Moisture_%] < 60 then "Moderate"
        else "Wet", type text
    ),
    Dim_Weather = Table.Distinct(#"Added Soil Moisture Category", {"Temperature_Category", "Humidity_Category", "Rainfall_Category", "Soil_Moisture_Category"}),
    Dim_Weather_Final = Table.AddIndexColumn(Dim_Weather, "Weather_ID", 1, 1, Int64.Type),
    Dim_Weather_SelectColumns = Table.SelectColumns(Dim_Weather_Final, {"Weather_ID", "Temperature_Category", "Humidity_Category", "Rainfall_Category", "Soil_Moisture_Category"}),

    // Dim_Disease
    Dim_Disease = Table.Distinct(CleanedData, {"Disease", "Disease_Detected"}),
    Dim_Disease_Final = Table.AddIndexColumn(Dim_Disease, "Disease_ID", 1, 1, Int64.Type),
    Dim_Disease_SelectColumns = Table.SelectColumns(Dim_Disease_Final, {"Disease_ID", "Disease", "Disease_Detected"}),

    // Fact_Crop_Disease
    Fact_Crop_Disease_MergedDate = Table.NestedJoin(CleanedData, {"Date"}, Dim_Date_SelectColumns, {"Date"}, "NewColumn", JoinKind.LeftOuter),
    Fact_Crop_Disease_ExpandedDate = Table.ExpandTableColumn(Fact_Crop_Disease_MergedDate, "NewColumn", {"Date_ID"}, {"Date_ID"}),

    Fact_Crop_Disease_MergedLocation = Table.NestedJoin(Fact_Crop_Disease_ExpandedDate, {"State", "District"}, Dim_Location_SelectColumns, {"State", "District"}, "NewColumn1", JoinKind.LeftOuter),
    Fact_Crop_Disease_ExpandedLocation = Table.ExpandTableColumn(Fact_Crop_Disease_MergedLocation, "NewColumn1", {"Location_ID"}, {"Location_ID"}),

    Fact_Crop_Disease_MergedCrop = Table.NestedJoin(Fact_Crop_Disease_ExpandedLocation, {"Crop"}, Dim_Crop_SelectColumns, {"Crop"}, "NewColumn2", JoinKind.LeftOuter),
    Fact_Crop_Disease_ExpandedCrop = Table.ExpandTableColumn(Fact_Crop_Disease_MergedCrop, "NewColumn2", {"Crop_ID"}, {"Crop_ID"}),

    Fact_Crop_Disease_MergedWeather = Table.NestedJoin(Fact_Crop_Disease_ExpandedCrop, {"Temperature_Category", "Humidity_Category", "Rainfall_Category", "Soil_Moisture_Category"}, Dim_Weather_SelectColumns, {"Temperature_Category", "Humidity_Category", "Rainfall_Category", "Soil_Moisture_Category"}, "NewColumn3", JoinKind.LeftOuter),
    Fact_Crop_Disease_ExpandedWeather = Table.ExpandTableColumn(Fact_Crop_Disease_MergedWeather, "NewColumn3", {"Weather_ID"}, {"Weather_ID"}),

    Fact_Crop_Disease_MergedDisease = Table.NestedJoin(Fact_Crop_Disease_ExpandedWeather, {"Disease", "Disease_Detected"}, Dim_Disease_SelectColumns, {"Disease", "Disease_Detected"}, "NewColumn4", JoinKind.LeftOuter),
    Fact_Crop_Disease_ExpandedDisease = Table.ExpandTableColumn(Fact_Crop_Disease_MergedDisease, "NewColumn4", {"Disease_ID"}, {"Disease_ID"}),

    Fact_Crop_Disease_Final = Table.SelectColumns(
        Fact_Crop_Disease_ExpandedDisease,
        {"Date_ID", "Location_ID", "Crop_ID", "Weather_ID", "Disease_ID",
         "Disease_Severity", "Risk_Level", "Rainfall_mm", "Temperature_C", "Humidity_%", "Soil_Moisture_%"}
    ),

    // Output all tables as a record
    Output = [
        Fact_Crop_Disease = Fact_Crop_Disease_Final,
        Dim_Date = Dim_Date_SelectColumns,
        Dim_Location = Dim_Location_SelectColumns,
        Dim_Crop = Dim_Crop_SelectColumns,
        Dim_Weather = Dim_Weather_SelectColumns,
        Dim_Disease = Dim_Disease_SelectColumns
    ]

in
    Output
