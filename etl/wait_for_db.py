import os
import time
import psycopg2
from psycopg2 import OperationalError
import fetch_process_load

db_host = os.getenv("DB_HOST", "db")
db_port = int(os.getenv("DB_PORT", 5432))
db_name = os.getenv("DB_NAME", "velib")
db_user = os.getenv("DB_USER", "velib")
db_pass = os.getenv("DB_PASS", "velib")

print(f"Waiting for Postgres at {db_host}:{db_port}...")

while True:
    try:
        conn = psycopg2.connect(
            host=db_host,
            port=db_port,
            dbname=db_name,
            user=db_user,
            password=db_pass
        )
        conn.close()
        break
    except OperationalError as e:
        print("Postgres not ready yet, retrying in 2s...")
        time.sleep(2)

print("Postgres is up! Running ETL...")
fetch_process_load.main()
