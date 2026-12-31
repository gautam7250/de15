drop schema if exists p4 cascade;   -- reset this demo
create schema p4;
create table p4.events (seq int, order_id int, amount int, op text);  -- I, U, D
create table p4.target (order_id int primary key, amount int,
                        is_deleted boolean, last_seq int);

create function p4.apply_changes() returns void language sql as $$
  insert into p4.target as t
  select distinct on (order_id) order_id, amount, op = 'D', seq  -- D marks deleted
  from p4.events
  order by order_id, seq desc                -- newest change per order
  on conflict (order_id) do update
    set amount = excluded.amount, is_deleted = excluded.is_deleted,
        last_seq = excluded.last_seq
    where excluded.last_seq > t.last_seq;    -- only newer changes
$$;

insert into p4.events values (1,101,50,'I'), (2,102,70,'I');
select p4.apply_changes();
insert into p4.events values (3,101,65,'U'), (3,101,65,'U'),  -- duplicate
  (4,102,null,'D'), (5,103,20,'I');
select p4.apply_changes();
select p4.apply_changes();                   -- rerun: no change
select * from p4.target order by order_id;
