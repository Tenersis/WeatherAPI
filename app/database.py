import sqlite3
import os

DB_PATH = os.environ.get("DB_PATH", "weather_cache.db")

def get_connection():
    # Возвращает соединение с БД
    return sqlite3.connect(DB_PATH)

def init_db():
    # Создаёт таблицу и индекс при первом запуске
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weather_cache (
            id INTEGER PRIMARY KEY,
            city TEXT NOT NULL,
            temperature TEXT NOT NULL,
            cached_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_city ON weather_cache(city)")
    conn.commit()
    conn.close()

def get_from_cache(city: str, ttl_minutes: int = 10):
    # Пытается взять данные из кеша
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("""
        SELECT temperature, cached_at 
        FROM weather_cache 
        WHERE city = ? AND cached_at > datetime('now', '-' || ? || ' minutes')
        ORDER BY cached_at DESC
        LIMIT 1
    """, (city, ttl_minutes))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None

def save_to_cache(city: str, temperature: str):
    # Сохраняет результат в БД
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO weather_cache (city, temperature)
        VALUES (?, ?)
    """, (city, temperature))
    conn.commit()
    conn.close()