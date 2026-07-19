USE CATALOG workspace;
CREATE SCHEMA IF NOT EXISTS data_engineering_demo;
USE SCHEMA data_engineering_demo;

CREATE TABLE IF NOT EXISTS raw_orders (
    order_id BIGINT,
    customer_id BIGINT,
    customer_name STRING,
    order_amount DOUBLE,
    order_date DATE
) USING DELTA;

TRUNCATE TABLE raw_orders;
INSERT INTO raw_orders VALUES
    (1, 101, 'Alice', 1200, DATE '2026-07-01'),
    (2, 102, 'Rahul', NULL, DATE '2026-07-02'),
    (3, 103, 'Priya', 850, DATE '2026-07-02'),
    (4, 104, 'David', 1500, DATE '2026-07-03');

CREATE TABLE IF NOT EXISTS cleaned_orders (
    order_id BIGINT,
    customer_id BIGINT,
    customer_name STRING,
    order_amount DOUBLE,
    order_date DATE,
    discount DOUBLE,
    final_amount DOUBLE,
    load_date DATE
) USING DELTA;
