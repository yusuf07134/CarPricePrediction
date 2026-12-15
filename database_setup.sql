-- Used Car Price Prediction System
-- PostgreSQL Database Setup

-- Create the database separately:
-- CREATE DATABASE car_price_db;

-- Connect to car_price_db before running the following code.

CREATE TABLE IF NOT EXISTS cars (
    name VARCHAR(255),
    year INTEGER,
    selling_price NUMERIC,
    km_driven INTEGER,
    fuel VARCHAR(50),
    seller_type VARCHAR(50),
    transmission VARCHAR(50),
    owner VARCHAR(100)
);

-- Import cars.csv into the cars table using pgAdmin.
-- Make sure the CSV header option is enabled.

-- Verify the imported records.
SELECT COUNT(*) FROM cars;

-- Display the first 10 records.
SELECT * FROM cars LIMIT 10;