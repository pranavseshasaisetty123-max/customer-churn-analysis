-- =============================================================================
-- Query 05: Monthly Charges vs Churn
-- =============================================================================
-- Purpose: Compare average, min, and max monthly charges for churned vs retained.
-- Business insight: Higher bills may push customers to cancel or switch providers.
-- =============================================================================

SELECT
    Churn,
    COUNT(*) AS customer_count,
    ROUND(AVG(MonthlyCharges), 2) AS avg_monthly_charges,
    ROUND(MIN(MonthlyCharges), 2) AS min_monthly_charges,
    ROUND(MAX(MonthlyCharges), 2) AS max_monthly_charges,
    ROUND(AVG(MonthlyCharges) - (
        SELECT AVG(MonthlyCharges) FROM customers WHERE Churn = 'No'
    ), 2) AS diff_from_retained_avg
FROM customers
GROUP BY Churn;

-- Churn rate by monthly charge tier (derived column from cleaning step)
SELECT
    ChargeGroup,
    COUNT(*) AS total_customers,
    SUM(ChurnFlag) AS churned,
    ROUND(SUM(ChurnFlag) * 100.0 / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY ChargeGroup
ORDER BY churn_rate_pct DESC;
