"""
Configuration file for the Customer Churn Analysis project.

This module centralizes all file paths and shared settings so every script
uses the same locations. When you move the project folder, you only need
to update paths here.
"""

from pathlib import Path

# ---------------------------------------------------------------------------
# Project root directory (parent of the 'python' folder)
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------------------
# Data paths
# ---------------------------------------------------------------------------
DATA_DIR = PROJECT_ROOT / "data"
RAW_CSV_PATH = DATA_DIR / "Customer-Churn.csv"
CLEANED_CSV_PATH = DATA_DIR / "Customer-Churn-Cleaned.csv"
SQLITE_DB_PATH = DATA_DIR / "churn.db"

# ---------------------------------------------------------------------------
# Output paths
# ---------------------------------------------------------------------------
SCREENSHOTS_DIR = PROJECT_ROOT / "screenshots"
SQL_DIR = PROJECT_ROOT / "sql"
NOTEBOOKS_DIR = PROJECT_ROOT / "notebooks"

# Name of the main table inside the SQLite database
DB_TABLE_NAME = "customers"

# Columns that store Yes/No answers in the raw CSV
BINARY_COLUMNS = [
    "Partner",
    "Dependents",
    "PhoneService",
    "PaperlessBilling",
    "Churn",
]

# Service-related columns that use Yes/No/No internet service values
SERVICE_COLUMNS = [
    "MultipleLines",
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies",
]

# Numeric columns we expect in the dataset
NUMERIC_COLUMNS = ["tenure", "MonthlyCharges", "TotalCharges"]

# Categorical columns used in business analysis
CATEGORICAL_COLUMNS = [
    "gender",
    "SeniorCitizen",
    "Contract",
    "PaymentMethod",
    "InternetService",
]

# Chart styling defaults (professional, readable look)
CHART_STYLE = {
    "figure.figsize": (10, 6),
    "axes.titlesize": 14,
    "axes.labelsize": 12,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "font.family": "sans-serif",
}

# Color palette for churn (No = retained, Yes = churned)
CHURN_COLORS = {"No": "#2ecc71", "Yes": "#e74c3c"}
