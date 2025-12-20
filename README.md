# AI - News bot for telegram chanel on FastAPI.



## Описание проекта.

### Стэк ПО: FastAPI, Celery, Redis, Telephone.

## Функциональные блоки проекта.
1. Поиск и парсинг новостей по тематике.
2. Очередь задач + фоновые процессы (Celery + Redis).
3. Фильтрация новостей по ключевым словам.
4. Публикация новостей в Телеграм.
5. REST API интерфейс для настройки бота.
6. Логирование и учет истории публикаций.

## Отражение блоков в структуре проекта.
1. Поиск и парсинг новостей по тематике.
    каталог - /app/news_parser
2. Очередь задач + фоновые процессы (Celery + Redis).
    файл - celery_worker.py
    файл - /app/tasks.py
3. Фильтрация новостей по ключевым словам.
    ююю
4. Публикация новостей в Телеграм.
    каталог - /app/telegram
5. REST API интерфейс для настройки бота.
    файл - /app/main.py
6. Логирование и учет истории публикаций.
    файл - /app/config.py

## Схема поступления данных.
Источник новостей -> Парсер -> Задачи Celery -> Redis -> Telegram

## Структура каталога проекта (ТЗ)
```
/aibot/
├── app/
│   ├── main.py
│   ├── api/
│   │   ├── endpoints.py
│   │   └── schemas.py
│   ├── news_parser/
│   │   ├── sites.py
│   │   └── telegram.py
│   ├── ai/
│   │   ├── openai_client.py
│   │   └── generator.py
│   ├── telegram/
│   │   ├── bot.py
│   │   └── publisher.py
│   ├── tasks.py
│   ├── models.py
│   ├── config.py
│   └── utils.py
├── celery_worker.py
├── requirements.txt
├── README.md
└── .env
```


