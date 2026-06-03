-- Скрипт инициализации структуры реляционных таблиц БД
DROP TABLE IF EXISTS maintenance_logs CASCADE;
DROP TABLE IF EXISTS cars CASCADE;
DROP TABLE IF EXISTS engines CASCADE;

CREATE TABLE engines (
    engine_id SERIAL PRIMARY KEY,
    engine_name VARCHAR(50) NOT NULL UNIQUE,
    displacement NUMERIC(2,1) CHECK (displacement > 0),
    cylinder_layout VARCHAR(20) DEFAULT 'Inline-6',
    max_power INTEGER CHECK (max_power > 0)
);

CREATE TABLE cars (
    car_id SERIAL PRIMARY KEY,
    brand VARCHAR(50) NOT NULL,
    model VARCHAR(50) NOT NULL,
    chassis_code VARCHAR(30) NOT NULL,
    production_year INTEGER CHECK (production_year BETWEEN 1990 AND 2005),
    drive_type VARCHAR(10) CHECK (drive_type IN ('RWD', 'AWD', 'FWD', '4WD')),
    engine_id INTEGER,
    CONSTRAINT fk_car_engine FOREIGN KEY (engine_id) REFERENCES engines(engine_id) ON DELETE SET NULL
);

CREATE TABLE maintenance_logs (
    log_id SERIAL PRIMARY KEY,
    car_id INTEGER NOT NULL,
    operation_date DATE DEFAULT CURRENT_DATE,
    description TEXT NOT NULL,
    CONSTRAINT fk_log_car FOREIGN KEY (car_id) REFERENCES cars(car_id) ON DELETE CASCADE
);

-- Заполнение демонстрационными данными
INSERT INTO engines (engine_name, displacement, cylinder_layout, max_power) VALUES
('1JZ-GTE', 2.5, 'Inline-6', 280),
('2JZ-GTE', 3.0, 'Inline-6', 280),
('RB26DETT', 2.6, 'Inline-6', 280);

INSERT INTO cars (brand, model, chassis_code, production_year, drive_type, engine_id) VALUES
('Toyota', 'Chaser Tourer V', 'JZX100', 1998, 'RWD', 1),
('Toyota', 'Mark II', 'JZX90', 1994, 'RWD', 1),
('Toyota', 'Supra RZ', 'JZA80', 1997, 'RWD', 2),
('Nissan', 'Skyline GT-R', 'BNR34', 1999, 'AWD', 3);
