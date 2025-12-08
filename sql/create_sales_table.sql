CREATE TABLE IF NOT EXISTS sales (
	id SERIAL PRIMARY KEY,
	sale_time TIMESTAMP NOT NULL,
	product_id INT NOT NULL,
	quantity INT NOT NULL,
	price_per_unit NUMERIC(10, 2) NOT NULL,
	country TEXT NOT NULL
);
