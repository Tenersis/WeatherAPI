import requests

API_URL = "https://wttr.in/{city}?format=%t"

def fetch_weather(city: str) -> str:
    # идёт в внешнее погодное API, возвращает температуру
    try:
        response = requests.get(API_URL.format(city=city), timeout=5)
        response.raise_for_status()
        temperature = response.text.strip()

        # Проверка, что вернулась не ошибка
        if "Unknown" in temperature or "ERROR" in temperature or "?" in temperature:
            raise ValueError(f"Город '{city}' не найден")

        return temperature
    except requests.exceptions.RequestException as e:
        raise Exception(f"Ошибка соединения с погодным API: {e}")
    except ValueError as e:
        raise Exception(str(e))