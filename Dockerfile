# Базовый образ: Python 3.11 на Alpine Linux (минимальный размер)
FROM python:3.11-alpine

# RUN — устанавливаем curl (нужен для Docker Healthcheck в alpine-образе)
RUN apk add --no-cache curl

# ENV — переменные окружения для Flask и Python:
# FLASK_APP — точка входа приложения
# FLASK_DEBUG=0 — отключает режим отладки в production
# PYTHONDONTWRITEBYTECODE=1 — не создавать .pyc-файлы (меньше следов на диске)
# PYTHONUNBUFFERED=1 — логи выводятся сразу, без буферизации
ENV FLASK_APP=app.py \
    FLASK_DEBUG=0 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# WORKDIR — задаёт рабочую директорию внутри контейнера;
# все последующие команды выполняются относительно неё
WORKDIR /app

# COPY — копируем файл зависимостей в контейнер
# (отдельно от кода, чтобы Docker кэшировал слой с pip install)
COPY requirements.txt .

# RUN — устанавливаем зависимости Python из requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# COPY — копируем исходный код приложения в контейнер
COPY app.py .

# RUN — создаём непривилегированного пользователя appuser (Alpine: adduser -D)
# и передаём ему владение папкой /app, чтобы процесс не работал от root
RUN adduser -D appuser && chown -R appuser:appuser /app

# USER — переключаемся на appuser перед запуском контейнера
USER appuser

# EXPOSE — документирует, что контейнер слушает порт 5000
# (не пробрасывает порт наружу — это делает docker run -p или compose)
EXPOSE 5000

# CMD — команда по умолчанию при запуске контейнера
CMD ["python", "app.py"]
