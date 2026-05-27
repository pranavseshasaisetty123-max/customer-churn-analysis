-- =============================================================================
-- Query 04: Churn Rate by Internet Service Type
-- =============================================================================
-- Purpose: Compare churn for DSL, Fiber optic, and customers with no internet.
-- Business insight: Premium services (Fiber) may have higher churn due to cost.
-- =============================================================================

SELECT
    InternetService,
    COUNT(*) AS total_customers,
    SUM(ChurnFlag) AS churned,
    ROUND(SUM(ChurnFlag) * 100.0 / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY InternetService
ORDER BY churn_rate_pct DESC;
