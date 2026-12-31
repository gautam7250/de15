DROP SCHEMA IF EXISTS mart CASCADE;   -- rebuild only the mart on each run
CREATE SCHEMA mart;                   -- a separate area for report tables

-- dimension: one row per customer
CREATE TABLE mart.dim_customer AS
SELECT id AS customer_id, name, city FROM customers;
-- placeholder for orders with no customer
INSERT INTO mart.dim_customer VALUES (0, 'Unknown', 'Unknown');

-- fact: one row per paid order
CREATE TABLE mart.fact_sales AS
SELECT id AS order_id,
       COALESCE(customer_id, 0) AS customer_id,  -- missing becomes 0
       order_date, amount
FROM orders
WHERE status = 'paid';

-- report: sales by city
SELECT d.city, COUNT(*) AS orders, SUM(f.amount) AS revenue
FROM mart.fact_sales f
JOIN mart.dim_customer d ON d.customer_id = f.customer_id
GROUP BY d.city
ORDER BY revenue DESC;

-- quality check: both totals must match
SELECT (SELECT SUM(amount) FROM mart.fact_sales) AS mart_total,
       (SELECT SUM(amount) FROM orders WHERE status = 'paid') AS source_total;
