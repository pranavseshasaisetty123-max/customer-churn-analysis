"""
Exploratory Data Analysis (EDA) Script
=======================================

EDA is the process of exploring a dataset to understand its shape, quality,
and basic patterns BEFORE diving into deeper analysis.

This script prints summary statistics and distributions to the console.

Run from the project root:
    python python/exploratory_data_analysis.py
"""

import pandas as pd

from config import CLEANED_CSV_PATH, NUMERIC_COLUMNS
from data_cleaning import clean_data


def load_data(use_cached=True) -> pd.DataFrame:
    """
    Load cleaned data from CSV if available, otherwise run the cleaning pipeline.

    Parameters
    ----------
    use_cached : bool
        If True, read the cleaned CSV (faster). If False, re-run cleaning.
    """
    if use_cached and CLEANED_CSV_PATH.exists():
        print(f"Loading cleaned data from: {CLEANED_CSV_PATH}")
        return pd.read_csv(CLEANED_CSV_PATH)
    print("Cleaned CSV not found — running data cleaning first...")
    return clean_data()


def print_dataset_overview(df: pd.DataFrame) -> None:
    """Display high-level information about the dataset."""
    print("\n" + "=" * 60)
    print("DATASET OVERVIEW")
    print("=" * 60)
    print(f"Total customers: {len(df):,}")
    print(f"Total features (columns): {len(df.columns)}")
    print(f"\nColumn names:\n  {list(df.columns)}")


def print_missing_values(df: pd.DataFrame) -> None:
    """Show how many missing values exist in each column."""
    print("\n" + "=" * 60)
    print("MISSING VALUES")
    print("=" * 60)

    missing = df.isnull().sum()
    missing = missing[missing > 0]

    if missing.empty:
        print("No missing values found — dataset is complete!")
    else:
        for col, count in missing.items():
            pct = (count / len(df)) * 100
            print(f"  {col}: {count} ({pct:.2f}%)")


def print_numeric_summary(df: pd.DataFrame) -> None:
    """
    Print descriptive statistics for numeric columns.

    Key metrics explained:
    - mean: average value
    - std: how spread out the values are
    - min/max: lowest and highest values
    - 25%/50%/75%: quartiles (50% = median)
    """
    print("\n" + "=" * 60)
    print("NUMERIC SUMMARY STATISTICS")
    print("=" * 60)
    print(df[NUMERIC_COLUMNS].describe().round(2).to_string())


def print_categorical_distributions(df: pd.DataFrame) -> None:
    """Show value counts for important categorical columns."""
    print("\n" + "=" * 60)
    print("CATEGORICAL DISTRIBUTIONS")
    print("=" * 60)

    categorical_cols = [
        "gender",
        "SeniorCitizen",
        "Partner",
        "Dependents",
        "PhoneService",
        "InternetService",
        "Contract",
        "PaymentMethod",
        "Churn",
    ]

    for col in categorical_cols:
        if col not in df.columns:
            continue
        print(f"\n--- {col} ---")
        counts = df[col].value_counts()
        for value, count in counts.items():
            pct = (count / len(df)) * 100
            print(f"  {value}: {count:,} ({pct:.1f}%)")


def print_churn_baseline(df: pd.DataFrame) -> None:
    """
    Print the overall churn rate — the most important baseline metric.

    Churn rate = (number of customers who left / total customers) × 100
    """
    print("\n" + "=" * 60)
    print("CHURN BASELINE")
    print("=" * 60)

    churn_counts = df["Churn"].value_counts()
    total = len(df)
    churned = churn_counts.get("Yes", 0)
    retained = churn_counts.get("No", 0)

    print(f"  Retained (No):  {retained:,} ({retained/total*100:.2f}%)")
    print(f"  Churned (Yes):  {churned:,} ({churned/total*100:.2f}%)")
    print(f"\n  >>> Overall churn rate: {churned/total*100:.2f}%")


def print_correlation_hints(df: pd.DataFrame) -> None:
    """
    Show correlations between numeric features and churn.

    Correlation ranges from -1 to +1:
    - Close to +1: as one goes up, the other tends to go up
    - Close to -1: as one goes up, the other tends to go down
    - Close to 0: no linear relationship
    """
    print("\n" + "=" * 60)
    print("CORRELATION WITH CHURN (ChurnFlag)")
    print("=" * 60)

    if "ChurnFlag" not in df.columns:
        df["ChurnFlag"] = (df["Churn"] == "Yes").astype(int)

    numeric_cols = NUMERIC_COLUMNS + ["ChurnFlag"]
    corr = df[numeric_cols].corr()["ChurnFlag"].drop("ChurnFlag")

    for col, value in corr.items():
        direction = "increases" if value > 0 else "decreases"
        print(f"  {col}: {value:+.3f} (higher {col} {direction} churn likelihood)")


def run_eda(use_cached=True) -> pd.DataFrame:
    """Run the full EDA pipeline and return the DataFrame."""
    df = load_data(use_cached=use_cached)

    print_dataset_overview(df)
    print_missing_values(df)
    print_numeric_summary(df)
    print_categorical_distributions(df)
    print_churn_baseline(df)
    print_correlation_hints(df)

    print("\n" + "=" * 60)
    print("EDA COMPLETE")
    print("=" * 60)

    return df


if __name__ == "__main__":
    run_eda()
