drop schema if exists cdc cascade;

create schema cdc;

create table cdc.clean(order_id int primary key, amount int);
insert into cdc.clean values (1,55), (2,70), (3,20);
create table cdc.changes (order_id int, amount int, op text);
insert into cdc.changes values (1,60,'U'), (3,null,'D'), (4,90,'I');

-- CDC step 1: apply deletes

delete from cdc.clean c using cdc.changes x
where c.order_id = x.order_id and x.op = 'D';

-- CDC step 2: upsert inserts and updates
insert into cdc.clean
select order_id, amount from cdc.changes where op in ('I', 'U')
on conflict (order_id) do update set amount = excluded.amount;

select * from cdc.clean order by order_id;


-- SCD Type 2: keep the old city, add the new one
create table cdc.history (customer_id int, city text, start_date date,
end_date date);

insert into cdc.history values (1,'Berlin','2026-01-01',null);

update cdc.history set end_date = '2026-12-31'
where customer_id = 1 and end_date is null;

insert into cdc.history values (1, 'Hamburg', '2026-12-31',null);  

select * from cdc.history order by start_date;
