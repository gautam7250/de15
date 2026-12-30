-- 1. all customers
select * from customers;

-- 2. orders above 60
select * from orders where amount > 60;

-- 3. paid orders, largest first
select * from orders where status = 'paid' order by amount desc;

-- 4. three latest orders
select * from orders order by order_date desc limit 3;

-- 5. customers in each city
select city, count(*) as customer_count from customers group by city;

-- 6. total paid amount
select sum(amount) as total_paid from orders where status = 'paid';

-- 7. paid amount per customer
select c.name, sum(o.amount) as total_paid from customers c join orders o on o.customer_id = c.id where o.status = 'paid' group by c.id, c.name;

-- 8. customers with more than one order
select c.name, count(o.id) as order_count from customers c join orders o on c.id = o.customer_id group by c.id, c.name having count(o.id) > 1;

-- 9. customers with no orders
select c.name from customers c left join orders o on c.id = o.customer_id where o.id is null;

-- 10. orders with no customer
select id from orders where customer_id is null;

-- 11. every customer with paid total, 0 if none
select c.id, c.name, coalesce(sum(o.amount), 0) as total_paid from customers c left join orders o on c.id = o.customer_id and o.status = 'paid' group by c.id, c.name order by c.id;

-- 12. customer with the largest single order
select c.id, c.name, o.amount from customers c join orders o on c.id = o.customer_id where o.amount = (select max(amount) from orders);
