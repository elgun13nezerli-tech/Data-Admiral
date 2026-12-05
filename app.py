import os
from decimal import Decimal, InvalidOperation

import psycopg2
from dotenv import load_dotenv
from psycopg2.extras import RealDictCursor
from flask import Flask, render_template, request

load_dotenv()

app = Flask(__name__)

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL tapılmadı. .env faylını yaradın və dəyişəni təyin edin.")

def get_connection():
    return psycopg2.connect(DATABASE_URL, sslmode="require")

def get_options():
    with get_connection() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT id, name FROM activities ORDER BY name")
            activities = cur.fetchall()
            cur.execute("SELECT id, name FROM companions ORDER BY id")
            companions = cur.fetchall()
    return activities, companions

@app.route("/", methods=["GET"])
def index():
    activities, companions = get_options()
    return render_template(
        "index.html",
        activities=activities,
        companions=companions,
        days=["Bazar ertəsi", "Çərşənbə axşamı", "Çərşənbə",
              "Cümə axşamı", "Cümə", "Şənbə", "Bazar"]
    )

@app.route("/submit", methods=["POST"])
def submit():
    try:
        age = int(request.form.get("age", ""))
        grade = int(request.form.get("grade", ""))
        free_day = request.form.get("free_day", "")
        activity_id = int(request.form.get("activity_id", ""))
        companion_id = int(request.form.get("companion_id", ""))
        hours = Decimal(request.form.get("hours_per_day", ""))
        satisfaction = int(request.form.get("satisfaction", ""))
    except (ValueError, InvalidOperation):
        return "Məlumatları düzgün daxil edin.", 400

    valid_days = {"Bazar ertəsi", "Çərşənbə axşamı", "Çərşənbə",
                  "Cümə axşamı", "Cümə", "Şənbə", "Bazar"}
    if not 6 <= age <= 18:
        return "Yaş 6–18 aralığında olmalıdır.", 400
    if not 1 <= grade <= 11:
        return "Sinif 1–11 aralığında olmalıdır.", 400
    if free_day not in valid_days:
        return "Həftə gününü seçin.", 400
    if not Decimal("0") <= hours <= Decimal("12"):
        return "Saat 0–12 aralığında olmalıdır.", 400
    if not 1 <= satisfaction <= 5:
        return "Məmnunluq 1–5 aralığında olmalıdır.", 400

    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                # Parametrli INSERT SQL injection riskini azaldır.
                cur.execute(
                    """
                    INSERT INTO responses
                    (age, grade, free_day, activity_id, companion_id,
                     hours_per_day, satisfaction)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                    """,
                    (age, grade, free_day, activity_id, companion_id,
                     hours, satisfaction)
                )
    except psycopg2.Error:
        app.logger.exception("Bazaya yazma xətası")
        return "Cavab yadda saxlanılmadı. Bir az sonra yenidən yoxlayın.", 500

    return render_template("success.html")

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=True)
