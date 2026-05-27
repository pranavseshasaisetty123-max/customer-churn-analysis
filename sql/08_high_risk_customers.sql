-- =============================================================================
-- Query 08: High-Risk Customer Segments (Bonus)
-- =============================================================================
-- Purpose: Find customer segments with churn rate above the company average.
-- Uses a subquery to calculate the overall churn rate, then filters groups
-- that exceed it — useful for targeting retention campaigns.
-- =============================================================================

WITH overall AS (
    SELECT ROUND(SUM(ChurnFlag) * 100.0 / COUNT(*), 2) AS avg_churn_rate
    FROM customers
),
segment_churn AS (
    SELECT
        Contract,
        PaymentMethod,
        InternetService,
        COUNT(*) AS total_customers,
        ROUND(SUM(ChurnFlag) * 100.0 / COUNT(*), 2) AS churn_rate_pct
    FROM customers
    GROUP BY Contract, PaymentMethod, InternetService
    HAVING COUNT(*) >= 50  -- Only segments with enough customers to be meaningful
)
SELECT
    s.Contract,
    s.PaymentMethod,
    s.InternetService,
    s.total_customers,
    s.churn_rate_pct,
    o.avg_churn_rate AS company_avg_churn_pct,
    ROUND(s.churn_rate_pct - o.avg_churn_rate, 2) AS above_avg_by_pct
FROM segment_churn s
CROSS JOIN overall o
WHERE s.churn_rate_pct > o.avg_churn_rate
ORDER BY s.churn_rate_pct DESC
LIMIT 15;
