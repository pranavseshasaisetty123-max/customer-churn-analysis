-- =============================================================================
-- Query 07: Senior Citizen Churn Analysis
-- =============================================================================
-- Purpose: Compare churn rates between senior citizens and non-seniors.
-- Business insight: Helps decide if senior-specific retention programs are needed.
-- =============================================================================

SELECT
    SeniorCitizen,
    COUNT(*) AS total_customers,
    SUM(ChurnFlag) AS churned,
    COUNT(*) - SUM(ChurnFlag) AS retained,
    ROUND(SUM(ChurnFlag) * 100.0 / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY SeniorCitizen;

-- Cross-tab: Senior citizen status AND contract type (deeper segment view)
SELECT
    SeniorCitizen,
    Contract,
    COUNT(*) AS total_customers,
    ROUND(SUM(ChurnFlag) * 100.0 / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY SeniorCitizen, Contract
ORDER BY SeniorCitizen, churn_rate_pct DESC;
