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

COPY cars
FROM '/docker-entrypoint-initdb.d/cars.csv'
WITH (FORMAT csv, HEADER true);
