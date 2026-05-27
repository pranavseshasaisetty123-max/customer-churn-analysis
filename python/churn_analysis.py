"""
Churn Analysis Script
=====================

This script performs business-focused churn analysis, breaking down churn rates
by contract type, payment method, internet service, tenure, monthly charges,
and senior citizen status.

Run from the project root:
    python python/churn_analysis.py
"""

import pandas as pd

from config import CLEANED_CSV_PATH
from data_cleaning import clean_data


def load_data(use_cached=True) -> pd.DataFrame:
    """Load cleaned data from CSV or run cleaning if needed."""
    if use_cached and CLEANED_CSV_PATH.exists():
        return pd.read_csv(CLEANED_CSV_PATH)
    return clean_data()


def calculate_churn_rate(df: pd.DataFrame, group_column: str) -> pd.DataFrame:
    """
    Calculate churn rate grouped by any categorical column.

    Parameters
    ----------
    df : pd.DataFrame
        The customer dataset.
    group_column : str
        Column to group by (e.g., 'Contract', 'PaymentMethod').

    Returns
    -------
    pd.DataFrame
        Columns: group value, total customers, churned count, churn rate %.
    """
    # Group by the column and count total vs churned customers
    grouped = df.groupby(group_column).agg(
        total_customers=("ChurnFlag", "count"),
        churned=("ChurnFlag", "sum"),
    )

    # Churn rate as a percentage
    grouped["churn_rate_pct"] = (grouped["churned"] / grouped["total_customers"] * 100).round(2)

    # Sort by churn rate descending (highest risk groups first)
    grouped = grouped.sort_values("churn_rate_pct", ascending=False)

    return grouped.reset_index()


def print_analysis(title: str, result: pd.DataFrame, group_col: str) -> None:
    """Pretty-print a churn analysis table to the console."""
    print(f"\n{'=' * 60}")
    print(title)
    print("=" * 60)

    for _, row in result.iterrows():
        print(
            f"  {row[group_col]:<30} | "
            f"Customers: {int(row['total_customers']):>5,} | "
            f"Churned: {int(row['churned']):>4,} | "
            f"Rate: {row['churn_rate_pct']:>6.2f}%"
        )


def analyze_churn_by_contract(df: pd.DataFrame) -> pd.DataFrame:
    """
    Business insight: Month-to-month contracts typically have the highest churn
    because customers have no long-term commitment.
    """
    result = calculate_churn_rate(df, "Contract")
    print_analysis("CHURN BY CONTRACT TYPE", result, "Contract")
    return result


def analyze_churn_by_payment_method(df: pd.DataFrame) -> pd.DataFrame:
    """
    Business insight: Electronic check users often churn more — possibly due to
    less automated, less convenient payment experience.
    """
    result = calculate_churn_rate(df, "PaymentMethod")
    print_analysis("CHURN BY PAYMENT METHOD", result, "PaymentMethod")
    return result


def analyze_churn_by_internet_service(df: pd.DataFrame) -> pd.DataFrame:
    """
    Business insight: Fiber optic customers may churn more due to higher prices
    and competitive alternatives in the market.
    """
    result = calculate_churn_rate(df, "InternetService")
    print_analysis("CHURN BY INTERNET SERVICE", result, "InternetService")
    return result


def analyze_churn_by_tenure(df: pd.DataFrame) -> pd.DataFrame:
    """
    Business insight: New customers (low tenure) churn at much higher rates.
    The first year is critical for retention efforts.
    """
    result = calculate_churn_rate(df, "TenureGroup")
    print_analysis("CHURN BY TENURE GROUP", result, "TenureGroup")
    return result


def analyze_churn_by_monthly_charges(df: pd.DataFrame) -> pd.DataFrame:
    """
    Business insight: Higher monthly charges correlate with higher churn —
    price sensitivity is a key retention lever.
    """
    result = calculate_churn_rate(df, "ChargeGroup")
    print_analysis("CHURN BY MONTHLY CHARGE GROUP", result, "ChargeGroup")
    return result


def analyze_senior_citizen_churn(df: pd.DataFrame) -> pd.DataFrame:
    """
    Business insight: Compare churn rates between senior citizens and others
    to identify if this segment needs targeted retention programs.
    """
    result = calculate_churn_rate(df, "SeniorCitizen")
    print_analysis("CHURN BY SENIOR CITIZEN STATUS", result, "SeniorCitizen")
    return result


def analyze_monthly_charges_stats(df: pd.DataFrame) -> None:
    """Compare average monthly charges for churned vs retained customers."""
    print(f"\n{'=' * 60}")
    print("MONTHLY CHARGES: CHURNED VS RETAINED")
    print("=" * 60)

    stats = df.groupby("Churn")["MonthlyCharges"].agg(["mean", "median", "std", "min", "max"])
    stats = stats.round(2)

    for churn_status in ["No", "Yes"]:
        if churn_status in stats.index:
            row = stats.loc[churn_status]
            label = "Retained" if churn_status == "No" else "Churned"
            print(f"\n  {label} customers:")
            print(f"    Mean:   ${row['mean']:.2f}")
            print(f"    Median: ${row['median']:.2f}")
            print(f"    Std:    ${row['std']:.2f}")
            print(f"    Range:  ${row['min']:.2f} - ${row['max']:.2f}")


def analyze_tenure_stats(df: pd.DataFrame) -> None:
    """Compare average tenure for churned vs retained customers."""
    print(f"\n{'=' * 60}")
    print("TENURE: CHURNED VS RETAINED")
    print("=" * 60)

    stats = df.groupby("Churn")["tenure"].agg(["mean", "median", "std", "min", "max"])
    stats = stats.round(1)

    for churn_status in ["No", "Yes"]:
        if churn_status in stats.index:
            row = stats.loc[churn_status]
            label = "Retained" if churn_status == "No" else "Churned"
            print(f"\n  {label} customers:")
            print(f"    Mean tenure:   {row['mean']:.1f} months")
            print(f"    Median tenure: {row['median']:.1f} months")


def generate_key_insights(results: dict) -> None:
    """Summarize the most actionable business findings."""
    print(f"\n{'=' * 60}")
    print("KEY BUSINESS INSIGHTS (SUMMARY)")
    print("=" * 60)

    contract = results["contract"]
    worst_contract = contract.iloc[0]
    best_contract = contract.iloc[-1]
    print(
        f"\n1. CONTRACT: '{worst_contract['Contract']}' has the highest churn "
        f"({worst_contract['churn_rate_pct']}%), while '{best_contract['Contract']}' "
        f"has the lowest ({best_contract['churn_rate_pct']}%)."
    )

    payment = results["payment"]
    worst_payment = payment.iloc[0]
    print(
        f"\n2. PAYMENT: '{worst_payment['PaymentMethod']}' customers churn at "
        f"{worst_payment['churn_rate_pct']}% — consider promoting automatic payments."
    )

    internet = results["internet"]
    worst_internet = internet.iloc[0]
    print(
        f"\n3. INTERNET: '{worst_internet['InternetService']}' subscribers have "
        f"{worst_internet['churn_rate_pct']}% churn — review pricing and service quality."
    )

    tenure = results["tenure"]
    worst_tenure = tenure.iloc[0]
    print(
        f"\n4. TENURE: Customers in '{worst_tenure['TenureGroup']}' churn at "
        f"{worst_tenure['churn_rate_pct']}% — focus onboarding in the first year."
    )

    charges = results["charges"]
    worst_charge = charges.iloc[0]  # Sorted highest churn first
    print(
        f"\n5. PRICING: '{worst_charge['ChargeGroup']}' tier has "
        f"{worst_charge['churn_rate_pct']}% churn — review pricing and bundle value at higher tiers."
    )

    senior = results["senior"]
    for idx, (_, row) in enumerate(senior.iterrows(), start=6):
        print(
            f"\n{idx}. SENIOR CITIZENS ({row['SeniorCitizen']}): "
            f"{row['churn_rate_pct']}% churn rate ({int(row['churned'])} of "
            f"{int(row['total_customers'])} customers)."
        )


def run_churn_analysis(use_cached=True) -> dict:
    """
    Run all churn analyses and return results as a dictionary.

    Other scripts (like visualization_generation.py) can import this function.
    """
    df = load_data(use_cached=use_cached)

    # Ensure ChurnFlag exists (needed if loading older CSV without derived columns)
    if "ChurnFlag" not in df.columns:
        df["ChurnFlag"] = (df["Churn"] == "Yes").astype(int)

    print("\n" + "#" * 60)
    print("#  CUSTOMER CHURN BUSINESS ANALYSIS")
    print("#" * 60)

    overall_rate = df["ChurnFlag"].mean() * 100
    print(f"\nOverall churn rate: {overall_rate:.2f}%")
    print(f"Total customers analyzed: {len(df):,}")

    results = {
        "contract": analyze_churn_by_contract(df),
        "payment": analyze_churn_by_payment_method(df),
        "internet": analyze_churn_by_internet_service(df),
        "tenure": analyze_churn_by_tenure(df),
        "charges": analyze_churn_by_monthly_charges(df),
        "senior": analyze_senior_citizen_churn(df),
    }

    analyze_monthly_charges_stats(df)
    analyze_tenure_stats(df)
    generate_key_insights(results)

    print(f"\n{'=' * 60}")
    print("CHURN ANALYSIS COMPLETE")
    print("=" * 60)

    return results


if __name__ == "__main__":
    run_churn_analysis()
