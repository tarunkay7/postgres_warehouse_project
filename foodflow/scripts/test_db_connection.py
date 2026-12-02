import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

conn = psycopg.connect(
    host=os.getenv("PGHOST"),
    port=os.getenv("PGPORT"),
    dbname=os.getenv("PGDATABASE"),
    user=os.getenv("PGUSER"),
    password=os.getenv("PGPASSWORD")
)

with conn:
    with conn.cursor() as cur:
        cur.execute("""
            SELECT COUNT(*)
            FROM raw.orders
        """)
        result = cur.fetchone()

        print(f"Successfully connected!")
        print(f"Orders available: {result[0]}")

conn.close()