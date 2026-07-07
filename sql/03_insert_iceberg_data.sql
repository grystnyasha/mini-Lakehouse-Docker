INSERT INTO iceberg.demo.orders (order_id, customer_id, amount, created_at)
VALUES
    (1, 101, 120.50, CAST(current_timestamp AS TIMESTAMP(3))),
    (2, 102, 89.90, CAST(current_timestamp AS TIMESTAMP(3))),
    (3, 103, 240.00, CAST(current_timestamp AS TIMESTAMP(3)));
