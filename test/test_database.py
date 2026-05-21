import pytest
import app.database as database

@pytest.mark.usefixtures("temp_db")
class TestDatabase:

    def test_save_and_get_from_cache(self):

        database.save_to_cache("moscow", "+18°C")
        result = database.get_from_cache("moscow", ttl_minutes=10)
        assert result is not None
        assert result["temperature"] == "+18°C"
        assert "cached_at" in result

    def test_get_expired_cache(self):
        # Сохранение с искусственно старым временем
        conn = database.get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO weather_cache (city, temperature, cached_at)
            VALUES (?, ?, datetime('now', '-20 minutes'))
        """, ("old_city", "надо обновить"))
        conn.commit()
        conn.close()

        # Должно вернуть None (устарело)
        result = database.get_from_cache("old_city", ttl_minutes=10)
        assert result is None

    def test_cache_miss_for_unknown_city(self):
        result = database.get_from_cache("never_saved_city", ttl_minutes=10)
        assert result is None