"""
Data Cleaning Script for Customer Churn Analysis
=================================================

This script loads the raw telecom churn CSV, fixes common data quality issues,
saves a cleaned CSV, and stores the result in a SQLite database for SQL analysis.

Run from the project root:
    python python/data_cleaning.py
"""

import sqlite3

import pandas as pd

from config import (
    BINARY_COLUMNS,
    CLEANED_CSV_PATH,
    DB_TABLE_NAME,
    NUMERIC_COLUMNS,
    RAW_CSV_PATH,
    SERVICE_COLUMNS,
    SQLITE_DB_PATH,
)


def load_raw_data(csv_path=RAW_CSV_PATH) -> pd.DataFrame:
    """
    Load the raw CSV file into a pandas DataFrame.

    Parameters
    ----------
    csv_path : Path
        Location of the original Customer-Churn.csv file.

    Returns
    -------
    pd.DataFrame
        Unmodified data straight from the CSV.
    """
    print(f"Loading raw data from: {csv_path}")
    df = pd.read_csv(csv_path)
    print(f"  Rows loaded: {len(df):,}")
    print(f"  Columns: {len(df.columns)}")
    return df


def fix_total_charges(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert TotalCharges to numeric and handle missing values.

    The raw dataset sometimes has blank TotalCharges for brand-new customers
    (tenure = 0 or 1). We convert blanks to NaN, then fill with 0 because
    they haven't accumulated charges yet.
    """
    df = df.copy()

    # Count blanks before fixing (helps you see data quality issues)
    blank_count = (df["TotalCharges"].astype(str).str.strip() == "").sum()
    if blank_count > 0:
        print(f"  Found {blank_count} blank TotalCharges values — converting to 0")

    # pd.to_numeric with errors='coerce' turns invalid text into NaN
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df["TotalCharges"] = df["TotalCharges"].fillna(0)

    return df


def standardize_binary_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Ensure Yes/No columns use consistent string values.

    SeniorCitizen comes as 0/1 in the raw file; we map it to 'No'/'Yes'
    so it matches the other binary columns and is easier to read in charts.
    """
    df = df.copy()

    # Map numeric SeniorCitizen (0/1) to readable labels
    df["SeniorCitizen"] = df["SeniorCitizen"].map({0: "No", 1: "Yes"})

    # Strip whitespace from all Yes/No columns (guards against hidden spaces)
    for col in BINARY_COLUMNS + ["SeniorCitizen"]:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip()

    return df


def add_derived_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create helpful columns for analysis.

    Derived features make patterns easier to spot in charts and SQL queries.
    """
    df = df.copy()

    # Binary flag: 1 if customer churned, 0 if they stayed
    df["ChurnFlag"] = (df["Churn"] == "Yes").astype(int)

    # Group tenure into buckets (useful for bar charts and SQL GROUP BY)
    tenure_bins = [0, 12, 24, 48, 72]
    tenure_labels = ["0-12 months", "13-24 months", "25-48 months", "49-72 months"]
    df["TenureGroup"] = pd.cut(
        df["tenure"],
        bins=tenure_bins,
        labels=tenure_labels,
        include_lowest=True,
    )

    # Group monthly charges into price tiers
    charge_bins = [0, 35, 70, 100, 120]
    charge_labels = ["Low ($0-35)", "Mid ($35-70)", "High ($70-100)", "Premium ($100+)"]
    df["ChargeGroup"] = pd.cut(
        df["MonthlyCharges"],
        bins=charge_bins,
        labels=charge_labels,
        include_lowest=True,
    )

    return df


def validate_data(df: pd.DataFrame) -> None:
    """
    Print a quick validation report so you can spot problems early.

    This does not modify the data — it only prints checks to the console.
    """
    print("\n--- Data Validation Report ---")

    # Check for duplicate customer IDs (each customer should appear once)
    duplicate_ids = df["customerID"].duplicated().sum()
    print(f"  Duplicate customer IDs: {duplicate_ids}")

    # Check for missing values in key columns
    for col in NUMERIC_COLUMNS + ["Churn", "Contract"]:
        missing = df[col].isna().sum()
        print(f"  Missing values in '{col}': {missing}")

    # Overall churn rate (important baseline metric)
    churn_rate = df["ChurnFlag"].mean() * 100
    print(f"  Overall churn rate: {churn_rate:.2f}%")
    print("--- End Validation ---\n")


def save_to_sqlite(df: pd.DataFrame, db_path=SQLITE_DB_PATH) -> None:
    """
    Write the cleaned DataFrame to a SQLite database.

    SQLite is a lightweight, file-based database — perfect for learning SQL
    without installing PostgreSQL or MySQL.
    """
    print(f"Saving to SQLite database: {db_path}")

    # connect() creates the .db file if it doesn't exist yet
    conn = sqlite3.connect(db_path)

    # if_exists='replace' overwrites the table on each run (safe for this project)
    df.to_sql(DB_TABLE_NAME, conn, if_exists="replace", index=False)

    # Verify the save worked
    row_count = pd.read_sql(f"SELECT COUNT(*) AS cnt FROM {DB_TABLE_NAME}", conn).iloc[0]["cnt"]
    print(f"  Rows in '{DB_TABLE_NAME}' table: {row_count:,}")

    conn.close()


def clean_data(
    csv_path=RAW_CSV_PATH,
    output_csv=CLEANED_CSV_PATH,
    db_path=SQLITE_DB_PATH,
) -> pd.DataFrame:
    """
    Main cleaning pipeline — runs all steps in order.

    Returns the cleaned DataFrame so other scripts can import and reuse it.
    """
    df = load_raw_data(csv_path)
    df = fix_total_charges(df)
    df = standardize_binary_columns(df)
    df = add_derived_features(df)
    validate_data(df)

    # Save cleaned CSV (human-readable backup of the database)
    df.to_csv(output_csv, index=False)
    print(f"Cleaned CSV saved to: {output_csv}")

    save_to_sqlite(df, db_path)

    return df


if __name__ == "__main__":
    # This block runs only when you execute: python python/data_cleaning.py
    cleaned_df = clean_data()
    print("\nData cleaning complete!")
    print(f"  Shape: {cleaned_df.shape[0]:,} rows x {cleaned_df.shape[1]} columns")
