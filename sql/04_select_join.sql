SELECT
    o.order_id,
    o.amount,
    c.customer_name,
    c.city
FROM iceberg.demo.orders o
JOIN postgres.public.customers c
  ON o.customer_id = c.customer_id
ORDER BY o.order_id;
