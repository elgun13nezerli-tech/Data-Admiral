import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("DATABASE_URL")
if not url:
    raise SystemExit("Əvvəl DATABASE_URL dəyişənini təyin edin.")

with psycopg2.connect(url, sslmode="require") as conn:
    with conn.cursor() as cur:
        with open("schema.sql", "r", encoding="utf-8") as f:
            cur.execute(f.read())
print("Cədvəllər yaradıldı və ilkin siyahılar əlavə edildi.")
