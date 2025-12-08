from fastapi import FastAPI
import os
import psycopg2
from psycopg2.extras import RealDictCursor

app = FastAPI()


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


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/total_sales")
def total_sales():
    conn = get_connection()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(
                """
                SELECT SUM(quantity * price_per_unit) AS total_revenue
                FROM sales
                """
            )
            row = cur.fetchone()
            if row["total_revenue"] is None:
                row["total_revenue"] = 0
            return row
    finally:
        conn.close()


@app.get("/sales_by_country")
def sales_by_country():
    conn = get_connection()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(
                """
                SELECT country,
                       SUM(quantity * price_per_unit) AS revenue
                FROM sales
                GROUP BY country
                ORDER BY revenue DESC
                """
            )
            rows = cur.fetchall()
            return rows
    finally:
        conn.close()
