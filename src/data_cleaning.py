"""
data_cleaning.py
This script loads the raw sales dataset, performs cleaning steps, and saves a processed version.
"""

import pandas as pd
# Function: Load the raw CSV file into a DataFrame
# Why: Needed to begin the cleaning pipeline
def load_data(file_path: str):
    df = pd.read_csv(file_path)
    return df

# Function: Standardize column names
# Why: Makes columns easier to work with and consistent
def clean_column_names(df):
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )
    return df
# Function: Handle missing values
# Why: Rows missing price or quantity cannot be used reliably
def handle_missing_values(df):
    df = df.dropna(subset=["price", "quantity"])
    return df

# Function: Remove invalid rows
# Why: Negative price or quantity indicates data entry errors
def remove_invalid_rows(df):
    df = df[(df["price"] >= 0) & (df["quantity"] >= 0)]
    return df

# Function: Trim whitespace from text fields
# Why: Prevents issues caused by extra spaces
def clean_whitespace(df):
    if "product" in df.columns:
        df["product"] = df["product"].str.strip()
    if "category" in df.columns:
        df["category"] = df["category"].str.strip()
    return df
if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = clean_whitespace(df_clean)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)

    df_clean.to_csv(cleaned_path, index=False)

    print("Cleaning complete. First few rows:")
    print(df_clean.head())
