# Velib ETL Project

This project fetches live data from the Paris Velib API (bikes availability), processes it, and loads it into PostgreSQL.

## Run locally with Docker Compose

```bash
docker-compose up --build
```

- The `db` service runs PostgreSQL on port **5432** (user/pass/db: velib).
- The `etl` service fetches data from the **v2 API** and inserts it into the database.

## Verify data

Connect to the database and run:

```sql
SELECT * FROM velib_status LIMIT 10;
```
