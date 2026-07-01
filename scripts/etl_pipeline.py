import pandas as pd
from data_cleaning import clean_data
from schema_builder import build_star_schema
import os

def run_etl(input_file_path, cleaned_output_dir, star_schema_output_dir):
    """
    Runs the complete ETL pipeline: loads data, cleans it, builds star schema, and saves outputs.
    """
    print(f"Loading data from {input_file_path}...")
    try:
        df = pd.read_excel(input_file_path)
        print(f"Raw data loaded. Shape: {df.shape}")
    except Exception as e:
        print(f"Error loading input file: {e}")
        return

    print("Cleaning data...")
    cleaned_df = clean_data(df.copy())
    print(f"Data cleaned. Shape: {cleaned_df.shape}")

    # Save cleaned data
    os.makedirs(cleaned_output_dir, exist_ok=True)
    cleaned_output_path = os.path.join(cleaned_output_dir, "cleaned_agriculture_data.csv")
    cleaned_df.to_csv(cleaned_output_path, index=False)
    print(f"Cleaned data saved to {cleaned_output_path}")

    print("Building star schema...")
    star_schema_tables = build_star_schema(cleaned_df.copy())
    print("Star schema built.")

    # Save star schema tables
    os.makedirs(star_schema_output_dir, exist_ok=True)
    for table_name, table_df in star_schema_tables.items():
        output_path = os.path.join(star_schema_output_dir, f"{table_name}.csv")
        table_df.to_csv(output_path, index=False)
        print(f"  - {table_name} saved to {output_path}")

    print("ETL pipeline completed successfully!")
    
    return cleaned_df


if __name__ == "__main__":
    # ✅ FIXED PATHS (Windows compatible)
    input_path = "../raw_data/Master_Agriculture_Data.xlsx"
    cleaned_data_output_dir = "../cleaned_data"
    star_schema_output_dir = "../star_schema"
    
    preview_df = run_etl(input_path, cleaned_data_output_dir, star_schema_output_dir)
    
    if preview_df is not None:
        print("\n--- Preview of Cleaned Dataset (First 5 Rows) ---")
        print(preview_df.head())
        print("\n--- Cleaned Dataset Info ---")
        print(preview_df.info())