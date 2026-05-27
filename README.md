# Customer Churn Analysis

A data analytics project that analyzes **telecom customer churn** using Python, Pandas, SQL, and data visualizations. The project uses a real-world dataset of ~7,000 customers to uncover why subscribers leave and which segments are at highest risk.

---

## Project Overview

**Customer churn** is when a customer stops using a service. For telecom companies, every churned subscriber means lost monthly revenue. This project:

- Cleans and prepares raw customer data
- Explores patterns with exploratory data analysis (EDA)
- Calculates churn rates across business segments (contract, payment, tenure, etc.)
- Stores data in **SQLite** for SQL-based analysis
- Generates professional charts for presentations
- Documents everything in a step-by-step **Jupyter notebook**

---

## Technologies Used

| Technology | Purpose |
|------------|---------|
| **Python 3** | Core programming language |
| **Pandas** | Data loading, cleaning, and analysis |
| **Matplotlib & Seaborn** | Charts and visualizations |
| **SQLite** | Lightweight database for SQL queries |
| **Jupyter Notebook** | Interactive, step-by-step walkthrough |
| **SQL** | Standalone analysis queries in `sql/` folder |

---

## Project Structure

```
customer-churn-analysis/
├── data/
│   ├── Customer-Churn.csv          # Raw dataset (provided)
│   ├── Customer-Churn-Cleaned.csv  # Generated after cleaning
│   └── churn.db                    # SQLite database (generated)
├── notebooks/
│   └── customer_churn_analysis.ipynb
├── python/
│   ├── config.py                   # Paths and shared settings
│   ├── data_cleaning.py            # Load, clean, export to SQLite
│   ├── exploratory_data_analysis.py
│   ├── churn_analysis.py           # Business segment analysis
│   └── visualization_generation.py
├── screenshots/                    # Generated chart PNGs
├── sql/                            # SQL analysis queries
├── requirements.txt
└── README.md
```

---

## Workflow

The analysis follows this pipeline:

```
Raw CSV  →  Data Cleaning  →  Cleaned CSV + SQLite DB
                ↓
         Exploratory Data Analysis (EDA)
                ↓
         Churn Business Analysis
                ↓
         Visualizations + SQL Queries
                ↓
         Jupyter Notebook (full walkthrough)
```

1. **Data cleaning** — Fix blank `TotalCharges`, standardize labels, add derived columns
2. **EDA** — Understand distributions, missing values, and baseline churn rate
3. **Churn analysis** — Break down churn by contract, payment, internet, tenure, charges, senior status
4. **Visualizations** — Save charts to `screenshots/`
5. **SQL** — Run queries against `data/churn.db`
6. **Notebook** — Follow the interactive tutorial in `notebooks/`

---

## Business Insights

Key findings from the telecom churn dataset (run scripts for exact numbers):

| Segment | Typical Pattern |
|---------|-----------------|
| **Contract type** | Month-to-month customers churn at roughly **2–3×** the rate of two-year contract holders |
| **Payment method** | Electronic check users show the **highest churn**; automatic payments correlate with retention |
| **Internet service** | **Fiber optic** subscribers churn more than DSL or no-internet customers |
| **Tenure** | Customers in their **first 12 months** are the highest churn risk |
| **Monthly charges** | Churned customers pay **~$15–20 more** per month on average than retained customers |
| **Senior citizens** | Churn rates differ by senior status — useful for targeted retention programs |

**Overall churn rate:** ~26% of customers in this dataset churned.

---

## How to Run the Project

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)

### 1. Clone or download the project

```bash
cd customer-churn-analysis
```

### 2. Create a virtual environment (recommended)

```bash
python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the analysis pipeline

Execute scripts **in order** from the project root:

```bash
# Step 1: Clean data and create SQLite database
python python/data_cleaning.py

# Step 2: Exploratory data analysis (prints to console)
python python/exploratory_data_analysis.py

# Step 3: Business churn analysis (prints to console)
python python/churn_analysis.py

# Step 4: Generate charts in screenshots/
python python/visualization_generation.py
```

### 5. Run SQL queries

After `data_cleaning.py` creates `data/churn.db`:

```bash
sqlite3 data/churn.db < sql/01_overall_churn_rate.sql
sqlite3 data/churn.db < sql/02_churn_by_contract.sql
# ... or open any .sql file in DB Browser for SQLite
```

### 6. Open the Jupyter notebook

```bash
jupyter notebook notebooks/customer_churn_analysis.ipynb
```

---

## Generated Outputs

After running the pipeline you will have:

- `data/Customer-Churn-Cleaned.csv` — Cleaned dataset
- `data/churn.db` — SQLite database with `customers` table
- `screenshots/*.png` — 8 professional charts
- Console reports from EDA and churn analysis scripts

---

## Dataset Columns

| Column | Description |
|--------|-------------|
| customerID | Unique customer identifier |
| gender | Male / Female |
| SeniorCitizen | Senior citizen (Yes/No after cleaning) |
| Partner, Dependents | Family status |
| tenure | Months as a customer |
| PhoneService, MultipleLines | Phone features |
| InternetService | DSL, Fiber optic, or No |
| OnlineSecurity, OnlineBackup, etc. | Add-on services |
| Contract | Month-to-month, One year, Two year |
| PaperlessBilling, PaymentMethod | Billing preferences |
| MonthlyCharges, TotalCharges | Billing amounts |
| Churn | Target: Yes (left) or No (stayed) |

---

## Learning Resources

This project is designed for beginners. Read the comments in each Python file and follow the notebook cell-by-cell. Suggested learning path:

1. Start with `data_cleaning.py` — understand how real data is messy
2. Read `exploratory_data_analysis.py` — learn summary statistics
3. Study `churn_analysis.py` — practice `groupby` and business metrics
4. Explore `sql/` queries — learn `SELECT`, `GROUP BY`, `JOIN`
5. Complete the Jupyter notebook end-to-end

---

## License

This project is for educational purposes. The dataset is commonly used for churn analysis tutorials.
