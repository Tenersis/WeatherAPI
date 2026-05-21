from fastapi import FastAPI, Query, HTTPException
from app import database
from app import weather_client
# Инициализация БД при старте
database.init_db()
app = FastAPI(
    title="Weather Proxy with Cache",
    description="Прокси к погодному API с кешированием в SQLite",
    version="1.0.0"
)
@app.get("/weather")
async def get_weather(
    city: str = Query(..., min_length=1, description="Название города"),
    ttl: int = Query(10, ge=1, le=1440, description="TTL кеша в минутах (1-1440)"),
    force_refresh: bool = Query(False, description="Принудительно обновить кеш")
):
    """
    Получить температуру в городе.
    - Если данные есть в кеше и не устарели, то отдаём из кеша
    - Если force_refresh=True, то игнорируем кеш
    - Иначе идём в внешнее API, сохраняем в кеш, отдаём
    """
    city = city.lower().strip()

    # Принудительное обновление
    if not force_refresh:
        cached = database.get_from_cache(city, ttl)
        if cached:
            return {
                "source": "cache",
                "city": city,
                "temperature": cached["temperature"],
                "cached_at": cached["cached_at"],
                "ttl_minutes": ttl
            }

    # Нет в кеше или force_refresh
    try:
        temperature = weather_client.fetch_weather(city)
    except Exception as e:
        raise HTTPException(status_code=404, detail=str(e))

    database.save_to_cache(city, temperature)

    return {
        "source": "api",
        "city": city,
        "temperature": temperature,
        "ttl_minutes": ttl,
        "message": "Сохранено в кеш"
    }
@app.get("/health")
async def health():

    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

@app.get("/")
async def root():
    return {
        "message": "Добро пожаловать в Weather API!",
        "endpoints": {
            "/health": "Проверка работоспособности",
            "/weather?city=moscow": "Погода в городе",
            "/docs": "Документация API"
        }
    }