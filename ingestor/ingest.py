import time
import random
import datetime
import os
import psycopg2


def get_connection():
    host = os.environ.get("DB_HOST", "localhost")
    port = int(os.environ.get("DB_PORT", "5432"))
    user = os.environ.get("DB_USER", "postgres")
    password = os.environ.get("DB_PASSWORD", "postgres")
    dbname = os.environ.get("DB_NAME", "salesdb")

    conn = psycopg2.connect(
        host=host,
        port=port,
        user=user,
        password=password,
        dbname=dbname,
    )
    return conn


def insert_random_sale(conn):
    now = datetime.datetime.utcnow()
    product_id = random.randint(1, 10)
    quantity = random.randint(1, 5)
    price = random.choice([9.99, 19.99, 29.99, 49.99])
    country = random.choice(["IN", "US", "UK", "DE", "FR"])

    with conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO sales (sale_time, product_id, quantity, price_per_unit, country)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (now, product_id, quantity, price, country)
        )
    conn.commit()
    print(f"Inserted sale: product={product_id}, qty={quantity}, price={price}, country={country}")


def main():
    conn = None
    while True:
        try:
            if conn is None or conn.closed:
                print("Connecting to database...")
                conn = get_connection()
                print("Connected!")

            insert_random_sale(conn)
            time.sleep(5)  # wait 5 seconds between inserts

        except Exception as e:
            print("Error:", e)
            if conn is not None and not conn.closed:
                conn.close()
            conn = None
            time.sleep(5)


if __name__ == "__main__":
    main()
