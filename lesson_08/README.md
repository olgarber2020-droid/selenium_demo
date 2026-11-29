# lesson_08 — автотесты API Yougile (/projects)

## Что нужно прописать наставнику

Токен в коде НЕ хранится. Перед запуском задайте переменную окружения:

Linux / macOS:
    export YOUGILE_TOKEN="ваш_api_ключ"

Windows (PowerShell):
    $env:YOUGILE_TOKEN="ваш_api_ключ"

Опционально (по умолчанию уже так):
    export YOUGILE_BASE_URL="https://ru.yougile.com/api-v2"

Ключ создаётся в интерфейсе Yougile (раздел API / интеграции).
Токен передаётся в заголовке `Authorization: Bearer <ключ>`.

## Запуск

    python -m pytest lesson_08 -v

## Линтер

    flake8 lesson_08

## Что проверяем

POST   /api-v2/projects          — создание (201) + негатив без title (400)
PUT    /api-v2/projects/{id}     — изменение (200) + негатив несущ. id (404)
GET    /api-v2/projects/{id}     — получение (200) + негатив несущ. id (404)

Каждый тест создаёт свои данные и удаляет их после себя
(в Yougile удаление — это PUT с {"deleted": true}).