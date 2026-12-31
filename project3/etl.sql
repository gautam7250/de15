drop schema if exists etl cascade;   -- reset this demo only
create schema etl;
create table etl.source (order_id int, amount int, updated_at timestamp, loaded_at timestamp);
create table etl.target (order_id int primary key, amount int, updated_at timestamp);
create table etl.watermark (last_loaded timestamp);
insert into etl.watermark values ('1900-01-01');     -- nothing loaded yet

create function etl.run_load() returns void language sql as $$
  insert into etl.target as t
  select distinct on (order_id) order_id, amount, updated_at  -- one row per order
  from etl.source
  where loaded_at > (select last_loaded from etl.watermark)   -- only new arrivals
  order by order_id, updated_at desc                          -- newest version
  on conflict (order_id) do update
    set amount = excluded.amount, updated_at = excluded.updated_at
    where excluded.updated_at > t.updated_at;                 -- ignore old versions
  update etl.watermark set last_loaded = (select max(loaded_at) from etl.source);
$$;

-- first batch
insert into etl.source values (101,50,'2026-12-01','2026-12-01'), (102,70,'2026-12-02','2026-12-02');
select etl.run_load();
select * from etl.target order by order_id;

-- second batch: an update, a late order, and an outdated copy
insert into etl.source values (101,65,'2026-12-05','2026-12-05'),
  (103,20,'2026-11-30','2026-12-05'), (102,10,'2026-11-01','2026-12-05');
select etl.run_load();
select etl.run_load();               -- run again: nothing should change
select * from etl.target order by order_id;
