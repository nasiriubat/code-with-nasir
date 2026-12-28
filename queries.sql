-- The questions from the video. Paste them one at a time.

-- 1. The whole table
select * from orders;

-- 2. Only the rows you want, most expensive first
select product, price from orders
where price > 50
order by price desc;

-- 3. How much money did each product bring in?
select product, sum(price)
from orders
group by product;

-- 4. Who bought what?
select name, product from orders
join customers
on customers.id = orders.customer_id;

-- 5. The safe way to delete
begin;
delete from orders;
select count(*) from orders;
rollback;
select count(*) from orders;
