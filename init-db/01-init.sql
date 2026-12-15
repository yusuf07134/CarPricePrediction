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
CREATE TABLE IF NOT EXISTS predictions (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    year INTEGER NOT NULL,
    km_driven INTEGER NOT NULL,
    fuel VARCHAR(50) NOT NULL,
    seller_type VARCHAR(50) NOT NULL,
    transmission VARCHAR(50) NOT NULL,
    owner VARCHAR(100) NOT NULL,
    predicted_price NUMERIC(15,2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);