-- 1. paid orders above 60
with paid as (select * from orders where status='paid' and amount > 60) select * from paid;
-- 2. customers with paid total above 100
with totals as (select customer_id, sum(amount) as total from orders where status='paid' and customer_id is not null group by customer_id) select * from totals where total > 100;
-- 3. number orders by date
select *, row_number() over (order by order_date) as row_num from orders;
-- 4. rank orders by amount
select *, rank() over (order by amount desc) as rnk from orders;
-- 5. customer total on each order
select *, sum(amount) over (partition by customer_id) as customer_total from orders where customer_id is not null;
-- 6. running total of paid orders
select *, sum(amount) over (order by order_date) as running_total from orders where status='paid';
-- 7. latest order per customer
with latest as (select *, row_number() over (partition by customer_id order by order_date desc) as rn from orders where customer_id is not null) select * from latest where rn=1;
-- 8. largest order per customer
with largest as (select *, row_number() over (partition by customer_id order by amount desc) as rn from orders where customer_id is not null) select * from largest where rn=1;
-- 9. difference from the customer's previous order
select id, customer_id, amount, amount - lag(amount) over (partition by customer_id order by order_date) as diff from orders where customer_id is not null;
-- 10. rank customers by paid total
with totals as (select customer_id, sum(amount) as total from orders where status='paid' and customer_id is not null group by customer_id) select *, rank() over (order by total desc) as rnk from totals;
