from flask import Flask, jsonify, send_from_directory
import os
import psycopg2
from psycopg2.extras import RealDictCursor

DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "parisdb")
DB_USER = os.getenv("DB_USER", "parisuser")
DB_PASS = os.getenv("DB_PASS", "parispass")

app = Flask(__name__, static_folder="static")

def get_conn():
    return psycopg2.connect(host=DB_HOST, dbname=DB_NAME, user=DB_USER, password=DB_PASS)

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/api/stations")
def stations():
    conn = get_conn()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("""
    SELECT stationcode, name, capacity, numdocksavailable, numbikesavailable
    FROM velib_status
    LIMIT 100;
""")

    rows = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(rows)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
