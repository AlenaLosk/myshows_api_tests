# Использование образа системы с Python 3.12 уменьшенной версии slim.
FROM python:3.12-slim

# Устанавливаем системные зависимости для psycopg2
RUN apt-get update && apt-get install -y \
    libpq-dev \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Установка /app как рабочей директории для команд Dockerfile, которые следуют далее.
WORKDIR /app

# Копируем только requirements (для кэширования)
COPY requirements.txt .

# Устанавливаем переменные окружения для работы с Python и установки зависимостей.
ENV BASE_URL=http://msr-nginx:80
ENV DB_HOST=msr-db

# Устанавливаем зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Копируем весь проект
COPY . .

# Команда по умолчанию при запуске контейнера
CMD ["pytest", "-v"]
