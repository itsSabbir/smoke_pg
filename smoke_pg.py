import os
import psycopg

conninfo = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/postgres")

with psycopg.connect(conninfo) as conn:
    with conn.cursor() as cur:
        cur.execute("CREATE TABLE IF NOT EXISTS smoke_test (id SERIAL PRIMARY KEY, msg TEXT NOT NULL);")
        cur.execute("INSERT INTO smoke_test (msg) VALUES (%s) RETURNING id;", ("hello from WSL",))
        new_id = cur.fetchone()[0]
        cur.execute("SELECT id, msg FROM smoke_test ORDER BY id DESC LIMIT 5;")
        rows = cur.fetchall()

print(f"Inserted id={new_id}")
for r in rows:
    print(r)
