DROP SCHEMA IF EXISTS retention CASCADE;   -- safe to rerun
CREATE SCHEMA retention;
CREATE TABLE retention.orders (customer_id INT, order_date DATE);
INSERT INTO retention.orders VALUES
 (1,'2026-10-05'),(1,'2026-11-03'),(1,'2026-12-02'),
 (2,'2026-10-10'),(2,'2026-11-15'),(3,'2026-10-20'),
 (4,'2026-11-07'),(4,'2026-12-09'),(5,'2026-11-12'),(6,'2026-12-01');

WITH first_orders AS (          -- each customer's first month
  SELECT customer_id, date_trunc('month', MIN(order_date))::date AS cohort_month
  FROM retention.orders GROUP BY customer_id
),
activity AS (                   -- months in which each customer ordered
  SELECT DISTINCT customer_id, date_trunc('month', order_date)::date AS active_month
  FROM retention.orders
),
counts AS (                     -- month_number 0 = first month
  SELECT f.cohort_month,
    (EXTRACT(YEAR FROM a.active_month) - EXTRACT(YEAR FROM f.cohort_month)) * 12
    + EXTRACT(MONTH FROM a.active_month) - EXTRACT(MONTH FROM f.cohort_month) AS month_number,
    COUNT(*) AS customers
  FROM first_orders f JOIN activity a ON a.customer_id = f.customer_id
  GROUP BY 1, 2                 -- the first two selected columns
)
SELECT *,                       -- share of the starting group still ordering
  ROUND(100.0 * customers /
    FIRST_VALUE(customers) OVER (PARTITION BY cohort_month ORDER BY month_number), 1) AS retention_pct
FROM counts
ORDER BY cohort_month, month_number;
