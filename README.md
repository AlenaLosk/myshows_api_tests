# myshows_api_tests

Тестовый проект для API сервиса MyShows

## Описание

Проект представляет собой набор автотестов для API сервиса MyShows, написанных с использованием Python и pytest.

Основные возможности:

-   Тестирование API методов
-   Валидация ответов с использованием JSON Schema
-   Работа с базой данных для подготовки тестовых данных
-   Интеграция с системой управления зависимостями

## Структура проекта

```
myshows_api_tests/
├── configs/               # Конфигурационные файлы
├── conftest.py           # Глобальные настройки pytest
├── data/                 # Тестовые данные
├── db/                   # Работа с базой данных
├── fixtures/             # Фикстуры для тестов
├── helpers/              # Вспомогательные функции
├── requirements          # Зависимости
├── schemas/              # JSON Schema для валидации
├── tests/                # Тестовые сценарии
└── README.md             # Документация проекта
```

## Требования

-   Python 3.8+
-   PostgreSQL
-   Запущенный сервис MyShows на localhost:8000

## Установка и запуск

1.  Установите зависимости:

```bash
pip install -r requirements
```

2.  Запустите тесты:

```bash
python -m pytest tests/
```

## Использование

Проект содержит тесты для GET-метода API `/api/v1/series`:

-   Проверка успешного ответа (200 OK)
-   Валидация структуры ответа по JSON Schema
-   Проверка обработки некорректных данных

Пример запуска:

```bash
python -m pytest tests/test_series.py::TestMyShowsGet::test_series_get__schema
```

Пример сборки образа и его запуска:

```bash
docker build -t my-shows-api-tests:v1 .
docker run --name my-shows-api-tests --network my-shows-rating-master_default my-shows-api-tests:v1
```

## Технологии

-   Python 3.8+
-   pytest
-   requests
-   psycopg
-   jsonschema
-   python-dotenv
-   docker