-- =============================================================================
-- Query 02: Churn Rate by Contract Type
-- =============================================================================
-- Purpose: Compare churn across Month-to-month, One year, and Two year contracts.
-- Business insight: Longer contracts usually mean lower churn (more commitment).
-- =============================================================================

SELECT
    Contract,
    COUNT(*) AS total_customers,
    SUM(ChurnFlag) AS churned,
    COUNT(*) - SUM(ChurnFlag) AS retained,
    ROUND(SUM(ChurnFlag) * 100.0 / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY Contract
ORDER BY churn_rate_pct DESC;
