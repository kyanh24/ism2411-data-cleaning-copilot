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
