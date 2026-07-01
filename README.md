# AI-Enabled Crop Disease Forecasting ETL Project

This project implements an ETL (Extract, Transform, Load) pipeline for agricultural data, focusing on crop disease forecasting. It cleans raw agricultural records, transforms them into a star schema design, and prepares them for analytics and Power BI visualization.

## Project Structure

```
/Crop_Disease_ETL_Project
   ├── raw_data/
   │     └── Master_Agriculture_Data.xlsx
   ├── cleaned_data/
   │     └── cleaned_agriculture_data.csv
   ├── star_schema/
   │     ├── fact_crop_disease.csv
   │     ├── dim_date.csv
   │     ├── dim_location.csv
   │     ├── dim_crop.csv
   │     ├── dim_weather.csv
   │     └── dim_disease.csv
   ├── scripts/
   │     ├── etl_pipeline.py
   │     ├── data_cleaning.py
   │     └── schema_builder.py
   ├── powerquery/
   │     └── transformations.m
   └── README.md
```

## Setup and Installation

1.  **Clone the repository (if applicable) or ensure all project files are in the `Crop_Disease_ETL_Project` directory.**

2.  **Install Python Dependencies:**
    This project requires `pandas` and `numpy`. You can install them using pip:
    ```bash
    pip install pandas numpy openpyxl
    ```
    `openpyxl` is needed for pandas to read `.xlsx` files.

## How to Run the ETL Pipeline (Python)

1.  **Navigate to the project directory:**
    ```bash
    cd Crop_Disease_ETL_Project
    ```

2.  **Run the main ETL script:**
    ```bash
    python scripts/etl_pipeline.py
    ```

    This script will perform the following steps:
    *   Load `Master_Agriculture_Data.xlsx` from the `raw_data/` directory.
    *   Clean and preprocess the data using logic defined in `data_cleaning.py`.
    *   Build the star schema (Fact and Dimension tables) using logic defined in `schema_builder.py`.
    *   Save the cleaned dataset to `cleaned_data/cleaned_agriculture_data.csv`.
    *   Save the Fact and Dimension tables to individual CSV files in the `star_schema/` directory.

## Power Query (M Code)

The `powerquery/transformations.m` file contains the equivalent Power Query M code logic for data loading, cleaning, and star schema transformation. This can be imported into Power BI or Excel Power Query Editor to replicate the ETL process.

### How to Use in Power BI/Excel:

1.  Open Power BI Desktop or Excel.
2.  Go to `Get Data` -> `Blank Query`.
3.  Open the `Advanced Editor`.
4.  Copy the content of `powerquery/transformations.m` and paste it into the Advanced Editor.
5.  **Important:** You will need to adjust the file path within the M code to point to the `Master_Agriculture_Data.xlsx` file on your local system.
    Look for the line:
    `Source = Excel.Workbook(File.Contents("/home/ubuntu/Crop_Disease_ETL_Project/raw_data/Master_Agriculture_Data.xlsx"), null, true),`
    And change the path accordingly.
6.  Apply the steps to load the data. The output will be a record containing the Fact and Dimension tables.
