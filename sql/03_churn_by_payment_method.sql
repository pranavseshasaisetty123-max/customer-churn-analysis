-- =============================================================================
-- Query 03: Churn Rate by Payment Method
-- =============================================================================
-- Purpose: Identify which payment methods correlate with higher churn.
-- Business insight: Automatic payments often reduce churn vs manual methods.
-- =============================================================================

SELECT
    PaymentMethod,
    COUNT(*) AS total_customers,
    SUM(ChurnFlag) AS churned,
    ROUND(SUM(ChurnFlag) * 100.0 / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY PaymentMethod
ORDER BY churn_rate_pct DESC;
