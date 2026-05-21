# Weather API

**Кеширующий прокси для погодного API** на FastAPI + SQLite + Docker.

Проект принимает запросы на получение погоды в городе, кеширует результаты в SQLite на заданное время (TTL) и при повторных запросах отдаёт данные из кеша. Это ускоряет ответы и снижает нагрузку на внешнее API.

---

## Возможности

- Получение температуры в любом городе
- Кеширование результатов в SQLite с настраиваемым TTL
- Принудительное обновление кеша (параметр `force_refresh`)
- Автоматическая документация Swagger UI (`/docs`)
- Готовность к деплою через Docker
- Юнит-тесты (pytest)

---

## Технологии

| Технология | Назначение |
|------------|------------|
| **FastAPI** | Веб-фреймворк |
| **SQLite** | Кеширование данных |
| **Docker / docker-compose** | Контейнеризация |
| **pytest** | Тестирование |
| **requests** | HTTP-клиент для внешнего API |

**Внешнее API:** [wttr.in](https://wttr.in) - бесплатное погодное API без регистрации.

---

## Быстрый старт

### Через Docker

```bash
# Склонировать репозиторий
git clone https://github.com/your-username/weather-api.git
cd weather-api

# Запустить контейнер
docker-compose up --build
```

API будет доступно на http://localhost:8000

### Вручную

```bash
# Создать виртуальное окружение
python -m venv venv
source venv/Scripts/activate  # Windows Git Bash
# или
venv\Scripts\activate  # Windows CMD
# или
source venv/bin/activate  # Mac/Linux

# Установить зависимости
pip install -r requirements.txt

# Запустить сервер
uvicorn app.main:app --reload --port 8000
```
### API Endpoints


| Метод |	Эндпоинт | Описание|
|-------|----------|----------|
|GET|	/	|Главная страница со списком доступных эндпоинтов|
|GET|	/health	|Проверка работоспособности сервера|
|GET|	/weather?city=moscow|	Получить погоду в городе|
|GET|	/weather?city=moscow&force_refresh=true|	Принудительное обновление (игнорирует кеш)|
|GET|	/weather?city=moscow&ttl=5|	Установить TTL кеша в минутах (по умолчанию 10)|
|GET|	/docs|	Интерактивная документация Swagger|


### Docker команды 

```bash
# Собрать и запустить
docker-compose up --build
 
# Остановить
docker-compose down

# Пересобрать без кеша
docker-compose logs -f
```
### Послесловие
Я не умею писать ридми, не бейте палками, пожалуйста, я даже не знаю зачем я его пишу, если всё в отчете по курсовой лежит.