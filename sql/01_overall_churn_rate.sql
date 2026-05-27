-- =============================================================================
-- Query 01: Overall Churn Rate
-- =============================================================================
-- Purpose: Calculate the company-wide churn rate as a baseline metric.
-- Churn rate = (customers who left / total customers) × 100
--
-- How to run (from project root):
--   sqlite3 data/churn.db < sql/01_overall_churn_rate.sql
-- =============================================================================

SELECT
    COUNT(*) AS total_customers,
    SUM(ChurnFlag) AS churned_customers,
    COUNT(*) - SUM(ChurnFlag) AS retained_customers,
    ROUND(SUM(ChurnFlag) * 100.0 / COUNT(*), 2) AS churn_rate_pct
FROM customers;
