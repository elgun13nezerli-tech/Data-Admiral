# Data Admiral — başlanğıc layihəsi

## Layihənin quruluşu
- `app.py` — Flask serveri, formanı göstərir, yoxlayır və PostgreSQL-ə yazır.
- `schema.sql` — 3 cədvəl, PK/FK/CHECK qaydaları və ilkin seçimlər.
- `init_db.py` — SQL sxemini bazada işə salır.
- `templates/` — Jinja2 HTML səhifələri.
- `static/style.css` — mobilə uyğun dizayn.
- `requirements.txt` — Python kitabxanaları.
- `.env.example` — verilənlər bazası bağlantısı nümunəsi.

## Windows-da lokal işə salmaq
1. Python 3.11+ quraşdırın.
2. ZIP-i açın, həmin qovluqda terminal/CMD açın.
3. Virtual mühit yaradın:
   `py -m venv .venv`
4. Aktivləşdirin:
   `.venv\Scripts\activate`
5. Paketləri quraşdırın:
   `pip install -r requirements.txt`
6. Neon-da PostgreSQL layihəsi yaradın və connection string-i götürün.
7. `.env.example` faylının surətini `.env` adlandırın. `DATABASE_URL` sətrinə Neon connection string-i yazın.
8. `.env` faylındakı `DATABASE_URL` avtomatik oxunacaq.
9. Cədvəlləri yaradın:
   `python init_db.py`
10. Serveri başladın:
    `python app.py`
11. Brauzerdə `http://127.0.0.1:5000` açın.


## GitHub və Render
1. `.env` faylını GitHub-a yükləməyin. `.gitignore` onu qoruyur.
2. Layihəni GitHub repository-yə göndərin.
3. Render-də New → Web Service → GitHub repository seçin.
4. Build Command: `pip install -r requirements.txt`
5. Start Command: `gunicorn app:app`
6. Render Environment bölməsində `DATABASE_URL` adlı dəyişən yaradın və Neon connection string-i daxil edin.
7. Deploy tamamlandıqdan sonra Render linkini açın.

## Power BI
Neon PostgreSQL-ə Power BI Desktop-dan qoşulmaq üçün PostgreSQL driver/Npgsql tələb oluna bilər. Get Data → PostgreSQL database seçin, server və database məlumatlarını daxil edin. Lazım gələrsə Neon connection məlumatlarından host, database, username və password sahələrini ayrı götürün. SSL aktiv olmalıdır.

SQL sorğusu (Power BI-də cavabları hobbi və kiminlə məlumatları ilə birləşdirmək üçün):
```sql
SELECT
  r.id, r.age, r.grade, r.free_day,
  a.name AS activity,
  c.name AS companion,
  r.hours_per_day, r.satisfaction, r.created_at
FROM responses r
JOIN activities a ON a.id = r.activity_id
JOIN companions c ON c.id = r.companion_id;
```

Tövsiyə edilən DAX ölçüləri:
```DAX
Cavab sayı = COUNTROWS(responses)
Orta saat = AVERAGE(responses[hours_per_day])
Orta məmnunluq = AVERAGE(responses[satisfaction])
Hobbi çeşidi = DISTINCTCOUNT(responses[activity])
```

Dashboard vizualları:
- Card: Cavab sayı, Orta saat, Orta məmnunluq, Hobbi çeşidi
- Bar chart: activity üzrə cavab sayı (Top 5)
- Slicer: grade və age
- Donut (əlavə): companion üzrə cavab sayı
- Line chart (əlavə): created_at tarixini gün/ay üzrə, cavab sayını göstər
