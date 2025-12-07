"""
data_cleaning.py

This script loads a raw sales CSV file, cleans the data,
and saves a cleaned version as sales_data_clean.csv.
"""

import pandas as pd


# Load the raw sales data from a CSV file
def load_data(file_path: str) -> pd.DataFrame:
    return pd.read_csv(file_path)


# Standardize column names (lowercase, underscores, no extra spaces)
def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [
        col.strip().lower().replace(" ", "_").replace("-", "_")
        for col in df.columns
    ]
    return df


# Strip whitespace from all text columns (product names, categories, etc.)
def strip_whitespace_from_strings(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    string_cols = df.select_dtypes(include=["object"]).columns

    for col in string_cols:
        df[col] = df[col].astype(str).str.strip()

    return df


# Handle missing and invalid numeric values for price and quantity
def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    price_cols = [col for col in df.columns if "price" in col]
    qty_cols = [col for col in df.columns if "qty" in col or "quantity" in col]

    if not price_cols or not qty_cols:
        print("Warning: Could not find price or quantity columns.")
        return df

    price_col = price_cols[0]
    qty_col = qty_cols[0]

    df[price_col] = pd.to_numeric(df[price_col], errors="coerce")
    df[qty_col] = pd.to_numeric(df[qty_col], errors="coerce")

    df = df.dropna(subset=[price_col, qty_col])

    return df


# Remove rows with negative price or quantity values
def remove_invalid_rows(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    price_cols = [col for col in df.columns if "price" in col]
    qty_cols = [col for col in df.columns if "qty" in col or "quantity" in col]

    if not price_cols or not qty_cols:
        print("Warning: Could not find price or quantity columns.")
        return df

    price_col = price_cols[0]
    qty_col = qty_cols[0]

    df = df[(df[price_col] >= 0) & (df[qty_col] >= 0)]

    return df


if __name__ == "__main__":
    raw_path = "sales_data_raw.csv"
    cleaned_path = "sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = strip_whitespace_from_strings(df_clean)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)

    df_clean.to_csv(cleaned_path, index=False)

    print("Cleaning complete. First few rows:")
    print(df_clean.head())
