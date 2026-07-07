CREATE TABLE IF NOT EXISTS iceberg.demo.orders (
    order_id BIGINT,
    customer_id INTEGER,
    amount DOUBLE,
    created_at TIMESTAMP(3)
)
WITH (
    format = 'PARQUET'
);
