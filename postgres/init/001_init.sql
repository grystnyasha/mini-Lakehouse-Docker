-- Iceberg JDBC catalog metadata tables.
-- DDL is based on Apache Iceberg JdbcUtil V1 schema.
CREATE TABLE IF NOT EXISTS iceberg_tables (
    catalog_name VARCHAR(255) NOT NULL,
    table_namespace VARCHAR(255) NOT NULL,
    table_name VARCHAR(255) NOT NULL,
    metadata_location VARCHAR(1000),
    previous_metadata_location VARCHAR(1000),
    iceberg_type VARCHAR(5),
    PRIMARY KEY (catalog_name, table_namespace, table_name)
);

CREATE TABLE IF NOT EXISTS iceberg_namespace_properties (
    catalog_name VARCHAR(255) NOT NULL,
    namespace VARCHAR(255) NOT NULL,
    property_key VARCHAR(255) NOT NULL,
    property_value VARCHAR(1000) NOT NULL,
    PRIMARY KEY (catalog_name, namespace, property_key)
);

-- Sample table for the federated JOIN check.
CREATE TABLE IF NOT EXISTS public.customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT NOT NULL,
    city TEXT NOT NULL
);

INSERT INTO public.customers (customer_id, customer_name, city)
VALUES
    (101, 'Alice', 'Stockholm'),
    (102, 'Bob', 'Gothenburg'),
    (103, 'Charlie', 'Malmö')
ON CONFLICT (customer_id) DO NOTHING;
