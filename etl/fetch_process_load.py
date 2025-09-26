import requests
import psycopg2
import json
import os

DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "velib")
DB_USER = os.getenv("DB_USER", "velib")
DB_PASS = os.getenv("DB_PASS", "velib")

def fetch_data(limit=1000):
    url = "https://opendata.paris.fr/api/records/1.0/search/"
    params = {
        "dataset": "velib-disponibilite-en-temps-reel",
        "rows": limit
    }
    r = requests.get(url, params=params, timeout=30)
    r.raise_for_status()
    data = r.json()
    return data.get("records", [])

def process_data(records):
    processed = []
    for rec in records:
        fields = rec.get("fields", {})
        processed.append((
            fields.get("stationcode"),
            fields.get("name") or fields.get("nom"),
            fields.get("capacity"),
            fields.get("numdocksavailable"),
            fields.get("numbikesavailable"),
            json.dumps(fields)
        ))
    return processed

def load_data(records):
    conn = psycopg2.connect(
        host=DB_HOST, dbname=DB_NAME, user=DB_USER, password=DB_PASS
    )
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS velib_status (
            stationcode TEXT PRIMARY KEY,
            name TEXT,
            capacity INT,
            numdocksavailable INT,
            numbikesavailable INT,
            raw JSONB
        );
    """)
    for rec in records:
        cur.execute("""
            INSERT INTO velib_status (stationcode, name, capacity, numdocksavailable, numbikesavailable, raw)
            VALUES (%s, %s, %s, %s, %s, %s)
            ON CONFLICT (stationcode) DO UPDATE
            SET name = EXCLUDED.name,
                capacity = EXCLUDED.capacity,
                numdocksavailable = EXCLUDED.numdocksavailable,
                numbikesavailable = EXCLUDED.numbikesavailable,
                raw = EXCLUDED.raw;
        """, rec)
    conn.commit()
    cur.close()
    conn.close()

def main():
    records = fetch_data()
    print(f"Fetched {len(records)} records")
    processed = process_data(records)
    load_data(processed)
    print(f"Inserted/Updated {len(processed)} records")

if __name__ == "__main__":
    main()
