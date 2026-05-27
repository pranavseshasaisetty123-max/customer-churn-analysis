"""
Visualization Generation Script
================================

Creates professional charts for the churn analysis and saves them as PNG files
in the screenshots/ folder. Charts are designed to be presentation-ready.

Run from the project root:
    python python/visualization_generation.py
"""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from churn_analysis import calculate_churn_rate, load_data
from config import CHART_STYLE, CHURN_COLORS, SCREENSHOTS_DIR


def setup_style() -> None:
    """Apply consistent chart styling across all visualizations."""
    plt.rcParams.update(CHART_STYLE)
    sns.set_theme(style="whitegrid", palette="muted")


def ensure_output_dir() -> None:
    """Create the screenshots folder if it doesn't exist yet."""
    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)


def save_figure(fig, filename: str) -> None:
    """Save a matplotlib figure as a high-resolution PNG."""
    filepath = SCREENSHOTS_DIR / filename
    fig.savefig(filepath, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"  Saved: {filepath.name}")


def plot_overall_churn(df: pd.DataFrame) -> None:
    """Pie chart showing overall churn vs retention split."""
    churn_counts = df["Churn"].value_counts()

    fig, ax = plt.subplots(figsize=(8, 6))
    colors = [CHURN_COLORS.get(label, "#95a5a6") for label in churn_counts.index]

    wedges, texts, autotexts = ax.pie(
        churn_counts.values,
        labels=[f"{label}\n({count:,})" for label, count in churn_counts.items()],
        autopct="%1.1f%%",
        colors=colors,
        startangle=90,
        explode=[0.02] * len(churn_counts),
    )

    for autotext in autotexts:
        autotext.set_fontsize(11)
        autotext.set_fontweight("bold")

    ax.set_title("Overall Customer Churn Distribution", fontweight="bold", pad=20)
    save_figure(fig, "01_overall_churn_distribution.png")


def plot_churn_by_category(df: pd.DataFrame, column: str, title: str, filename: str) -> None:
    """
    Generic bar chart: churn rate (%) by any categorical column.

    This reusable function avoids duplicating chart code for each analysis.
    """
    result = calculate_churn_rate(df, column)

    fig, ax = plt.subplots(figsize=(10, 6))

    bars = ax.bar(
        result[column].astype(str),
        result["churn_rate_pct"],
        color="#3498db",
        edgecolor="white",
        linewidth=0.7,
    )

    # Color the highest churn bar red to draw attention
    max_idx = result["churn_rate_pct"].idxmax()
    bars[max_idx - result.index[0]].set_color("#e74c3c")

    # Add percentage labels on top of each bar
    for bar, rate in zip(bars, result["churn_rate_pct"]):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.5,
            f"{rate:.1f}%",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
        )

    ax.set_title(title, fontweight="bold", pad=15)
    ax.set_xlabel(column)
    ax.set_ylabel("Churn Rate (%)")
    ax.set_ylim(0, max(result["churn_rate_pct"]) * 1.15)
    plt.xticks(rotation=25, ha="right")

    save_figure(fig, filename)


def plot_monthly_charges_vs_churn(df: pd.DataFrame) -> None:
    """
    Box plot comparing monthly charges for churned vs retained customers.

    Box plots show median (line), quartiles (box), and outliers (dots).
    """
    fig, ax = plt.subplots(figsize=(8, 6))

    sns.boxplot(
        data=df,
        x="Churn",
        y="MonthlyCharges",
        hue="Churn",
        palette=CHURN_COLORS,
        ax=ax,
        legend=False,
    )

    ax.set_title("Monthly Charges vs Churn Status", fontweight="bold", pad=15)
    ax.set_xlabel("Churn Status")
    ax.set_ylabel("Monthly Charges ($)")
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["Retained (No)", "Churned (Yes)"])

    save_figure(fig, "05_monthly_charges_vs_churn.png")


def plot_tenure_vs_churn(df: pd.DataFrame) -> None:
    """
    Histogram showing tenure distribution, split by churn status.

    Helps visualize how long customers stay before leaving.
    """
    fig, ax = plt.subplots(figsize=(10, 6))

    for churn_status, color in CHURN_COLORS.items():
        subset = df[df["Churn"] == churn_status]["tenure"]
        label = "Retained" if churn_status == "No" else "Churned"
        ax.hist(
            subset,
            bins=30,
            alpha=0.6,
            label=label,
            color=color,
            edgecolor="white",
        )

    ax.set_title("Customer Tenure Distribution by Churn Status", fontweight="bold", pad=15)
    ax.set_xlabel("Tenure (months)")
    ax.set_ylabel("Number of Customers")
    ax.legend()

    save_figure(fig, "06_tenure_vs_churn.png")


def plot_churn_heatmap(df: pd.DataFrame) -> None:
    """
    Heatmap of churn rates across Contract × Internet Service combinations.

    Heatmaps make it easy to spot high-risk segment combinations at a glance.
    """
    pivot = df.pivot_table(
        index="Contract",
        columns="InternetService",
        values="ChurnFlag",
        aggfunc="mean",
    ) * 100

    fig, ax = plt.subplots(figsize=(10, 6))

    sns.heatmap(
        pivot,
        annot=True,
        fmt=".1f",
        cmap="RdYlGn_r",
        linewidths=0.5,
        ax=ax,
        cbar_kws={"label": "Churn Rate (%)"},
    )

    ax.set_title("Churn Rate Heatmap: Contract × Internet Service", fontweight="bold", pad=15)
    ax.set_xlabel("Internet Service")
    ax.set_ylabel("Contract Type")

    save_figure(fig, "08_churn_heatmap_contract_internet.png")


def plot_senior_citizen_analysis(df: pd.DataFrame) -> None:
    """Grouped bar chart: senior citizen churn with customer counts."""
    result = calculate_churn_rate(df, "SeniorCitizen")

    fig, ax1 = plt.subplots(figsize=(8, 6))

    x = range(len(result))
    bars = ax1.bar(x, result["churn_rate_pct"], color=["#3498db", "#e67e22"], width=0.5)
    ax1.set_ylabel("Churn Rate (%)")
    ax1.set_xlabel("Senior Citizen Status")
    ax1.set_xticks(x)
    ax1.set_xticklabels(result["SeniorCitizen"])
    ax1.set_title("Senior Citizen Churn Analysis", fontweight="bold", pad=15)

    for bar, rate, count in zip(bars, result["churn_rate_pct"], result["total_customers"]):
        ax1.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.5,
            f"{rate:.1f}%\n(n={int(count):,})",
            ha="center",
            va="bottom",
            fontsize=10,
        )

    save_figure(fig, "07_senior_citizen_churn.png")


def generate_all_charts(use_cached=True) -> None:
    """Generate and save all project visualizations."""
    setup_style()
    ensure_output_dir()

    print("\nGenerating visualizations...")
    df = load_data(use_cached=use_cached)

    if "ChurnFlag" not in df.columns:
        df["ChurnFlag"] = (df["Churn"] == "Yes").astype(int)

    plot_overall_churn(df)
    plot_churn_by_category(df, "Contract", "Churn Rate by Contract Type", "02_churn_by_contract.png")
    plot_churn_by_category(
        df, "PaymentMethod", "Churn Rate by Payment Method", "03_churn_by_payment_method.png"
    )
    plot_churn_by_category(
        df, "InternetService", "Churn Rate by Internet Service", "04_churn_by_internet_service.png"
    )
    plot_monthly_charges_vs_churn(df)
    plot_tenure_vs_churn(df)
    plot_senior_citizen_analysis(df)
    plot_churn_heatmap(df)

    print(f"\nAll charts saved to: {SCREENSHOTS_DIR}")


if __name__ == "__main__":
    generate_all_charts()
