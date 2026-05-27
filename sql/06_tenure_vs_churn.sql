-- =============================================================================
-- Query 06: Tenure vs Churn
-- =============================================================================
-- Purpose: Analyze how customer loyalty (tenure) relates to churn.
-- Business insight: New customers (0-12 months) are the highest churn risk.
-- =============================================================================

-- Average tenure for churned vs retained customers
SELECT
    Churn,
    COUNT(*) AS customer_count,
    ROUND(AVG(tenure), 1) AS avg_tenure_months,
    MIN(tenure) AS min_tenure,
    MAX(tenure) AS max_tenure
FROM customers
GROUP BY Churn;

-- Churn rate by tenure group (buckets created during data cleaning)
SELECT
    TenureGroup,
    COUNT(*) AS total_customers,
    SUM(ChurnFlag) AS churned,
    ROUND(SUM(ChurnFlag) * 100.0 / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY TenureGroup
ORDER BY churn_rate_pct DESC;
