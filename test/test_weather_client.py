import pytest
from unittest.mock import patch
import app.weather_client as weather_client


class TestWeatherClient:

    @patch("app.weather_client.requests.get")
    def test_fetch_weather_success(self, mock_get):

        mock_response = mock_get.return_value
        mock_response.text = "+18°C"
        mock_response.status_code = 200
        mock_response.raise_for_status.return_value = None

        result = weather_client.fetch_weather("moscow")
        assert result == "+18°C"
        mock_get.assert_called_once_with(
            "https://wttr.in/moscow?format=%t",
            timeout=5
        )

    @patch("app.weather_client.requests.get")
    def test_fetch_weather_network_error(self, mock_get):
        mock_get.side_effect = Exception("Connection refused")

        with pytest.raises(Exception) as exc_info:
            weather_client.fetch_weather("moscow")

        assert exc_info.value is not None

    @patch("app.weather_client.requests.get")
    def test_fetch_weather_unknown_city(self, mock_get):
        mock_response = mock_get.return_value
        mock_response.text = "Unknown city"
        mock_response.status_code = 200
        mock_response.raise_for_status.return_value = None

        with pytest.raises(Exception) as exc_info:
            weather_client.fetch_weather("nonexistent")

        assert "не найден" in str(exc_info.value)