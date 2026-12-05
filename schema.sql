CREATE TABLE IF NOT EXISTS activities (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE,
    category VARCHAR(30) NOT NULL
);

CREATE TABLE IF NOT EXISTS companions (
    id SERIAL PRIMARY KEY,
    name VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS responses (
    id SERIAL PRIMARY KEY,
    age INTEGER NOT NULL CHECK (age BETWEEN 6 AND 18),
    grade INTEGER NOT NULL CHECK (grade BETWEEN 1 AND 11),
    free_day VARCHAR(20) NOT NULL CHECK (
        free_day IN ('Bazar ertəsi', 'Çərşənbə axşamı', 'Çərşənbə',
                     'Cümə axşamı', 'Cümə', 'Şənbə', 'Bazar')
    ),
    activity_id INTEGER NOT NULL REFERENCES activities(id),
    companion_id INTEGER NOT NULL REFERENCES companions(id),
    hours_per_day NUMERIC(3,1) NOT NULL CHECK (hours_per_day BETWEEN 0 AND 12),
    satisfaction INTEGER NOT NULL CHECK (satisfaction BETWEEN 1 AND 5),
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

INSERT INTO activities (name, category) VALUES
('Şahmat', 'Zehni oyun'),
('Kitab oxumaq', 'Təhsil'),
('Musiqi', 'İncəsənət'),
('Video oyunlar', 'Əyləncə'),
('Futbol', 'İdman')
ON CONFLICT (name) DO NOTHING;

INSERT INTO companions (name) VALUES
('Sinif yoldaşım'),
('Qonşuluq dostları'),
('Özüm tək'),
('Ailə üzvü'),
('Digər')
ON CONFLICT (name) DO NOTHING;
