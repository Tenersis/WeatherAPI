import pytest
from unittest.mock import patch
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

class TestWeatherEndpoint:
    @patch("app.weather_client.fetch_weather")
    @patch("app.database.get_from_cache")
    def test_returns_cached_data(self, mock_get_cache, mock_fetch_api):
        # Данные есть в кеше
        mock_get_cache.return_value = {
            "temperature": "+15°C",
            "cached_at": "2025-04-07 10:00:00"
        }

        response = client.get("/weather?city=spb")
        assert response.status_code == 200
        data = response.json()
        assert data["source"] == "cache"
        assert data["temperature"] == "+15°C"
        assert data["city"] == "spb"
        mock_fetch_api.assert_not_called()

    @patch("app.weather_client.fetch_weather")
    @patch("app.database.get_from_cache")
    def test_calls_api_on_cache_miss(self, mock_get_cache, mock_fetch_api):
        # Кэша нет
        mock_get_cache.return_value = None

        mock_fetch_api.return_value = "+20°C"
        response = client.get("/weather?city=krasnodar")
        assert response.status_code == 200
        data = response.json()
        assert data["source"] == "api"
        assert data["temperature"] == "+20°C"
        mock_fetch_api.assert_called_once_with("krasnodar")

    @patch("app.weather_client.fetch_weather")
    @patch("app.database.get_from_cache")
    def test_force_refresh_ignores_cache(self, mock_get_cache, mock_fetch_api):

        mock_fetch_api.return_value = "+22°C"
        response = client.get("/weather?city=krasnodar&force_refresh=true")
        assert response.status_code == 200
        data = response.json()
        assert data["source"] == "api"
        assert data["temperature"] == "+22°C"

        # Кэш не проверяется (для оптимизации)
        mock_get_cache.assert_not_called()

    @patch("app.weather_client.fetch_weather")
    def test_ttl_parameter_in_response(self, mock_fetch_api):
        mock_fetch_api.return_value = "+18°C"
        response = client.get("/weather?city=nsk&ttl=5")
        assert response.status_code == 200
        data = response.json()
        assert data["ttl_minutes"] == 5

    @patch("app.weather_client.fetch_weather")
    def test_api_error_returns_404(self, mock_fetch_api):
        mock_fetch_api.side_effect = Exception("Город не найден")
        response = client.get("/weather?city=zzz")
        assert response.status_code == 404
        assert "Город не найден" in response.json()["detail"]

    def test_health_endpoint(self):
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}

    def test_missing_city_parameter(self):
        response = client.get("/weather")
        assert response.status_code == 422

    def test_empty_city_parameter(self):
        response = client.get("/weather?city=")
        assert response.status_code == 422