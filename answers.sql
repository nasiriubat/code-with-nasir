-- Try the two tasks yourself first!

-- Who spent the most money?
select name, sum(price) as spent
from orders
join customers on customers.id = orders.customer_id
group by customers.id
order by spent desc
limit 1;

-- Who never ordered anything?
select name
from customers
left join orders on orders.customer_id = customers.id
where orders.id is null;
