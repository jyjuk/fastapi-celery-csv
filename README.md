#  FastAPI + Celery + Redis CSV Exporter

Мікросервіс для асинхронного отримання користувачів з зовнішнього API та збереження їх у CSV-файл. 
Побудовано на FastAPI, Celery, Redis та Docker.

---

## Швидкий старт

### Вимоги

- Docker & Docker Compose
- Python 3.11 (для локального запуску без контейнерів)

### Запуск у Docker

```bash
docker-compose up --build
```
## API
    GET /run-task
    Запускає фонову задачу Celery, яка:

    отримує список користувачів з https://jsonplaceholder.typicode.com/users

    зберігає їх у data/users.csv

## Swagger UI: http://localhost:8000/docs

## Результат
    Файл users.csv буде створено в папці data/ у форматі:

    csv
    id,name,email
    1,Leanne Graham,Sincere@april.biz
    ...
## Структура проєкту
    fastapi_celery_csv/
    ├── app/
    │   ├── main.py          # FastAPI ендпоінт
    │   ├── tasks.py         # Celery задача
    │   ├── utils.py         # Запит + CSV-запис
    ├── data/
    │   └── users.csv        # Результат
    ├── Dockerfile
    ├── docker-compose.yml
    ├── requirements.txt
    ├── .gitignore
    ├── .dockerignore

## Технології
  - FastAPI — REST API

  - Celery — фонові задачі

  - Redis — брокер задач

  - Docker — контейнеризація

  - requests — HTTP-запити

  - csv — збереження даних