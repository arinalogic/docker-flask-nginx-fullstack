# Flask VibeCode App — Fullstack

Fullstack-приложение: **Flask** (бэкенд, API) + **Nginx** (фронтенд, веб-интерфейс) в Docker Compose.

Образ бэкенда опубликован на Docker Hub: [`arinadev2026/autodeploy-flask_vibecode_app`](https://hub.docker.com/r/arinadev2026/autodeploy-flask_vibecode_app)

## Архитектура

```
Браузер (http://localhost)
    │
    ▼
┌───────────────────────────┐
│  nginx_frontend_app :80   │  ← отдаёт index.html
│  (nginx:alpine)           │
└──────────┬────────────────┘
           │  JS fetch (из браузера)
           ▼
┌─────────────────────────────────────────────────────┐
│  flask_backend_app :5000                            │
│  (arinadev2026/autodeploy-flask_vibecode_app:latest)│
└─────────────────────────────────────────────────────┘
         app-network (bridge)
```

## Структура проекта

```
AutoDeploy/
├── app.py              # Flask-приложение и маршруты (бэкенд)
├── index.html          # Веб-интерфейс (фронтенд, монтируется в Nginx)
├── requirements.txt    # Зависимости Python (Flask, flask-cors)
├── Dockerfile          # Сборка образа бэкенда (Alpine, curl, non-root user)
├── docker-compose.yml  # Два сервиса: backend (из Docker Hub) + frontend
└── README.md           # Эта инструкция
```

## Безопасность в Dockerfile

| Настройка | Назначение |
|-----------|------------|
| `FLASK_DEBUG=0` | Отключён режим отладки |
| `PYTHONDONTWRITEBYTECODE=1` | Не создаются `.pyc`-файлы |
| `PYTHONUNBUFFERED=1` | Логи сразу попадают в stdout |
| `USER appuser` | Приложение запускается не от root |
| `curl` | Установлен для healthcheck внутри alpine-контейнера |

## Эндпоинты (Backend API — порт 5000)

| URL | Описание |
|-----|----------|
| http://localhost:5000/ | Приветствие + информация о контейнере |
| http://localhost:5000/info | Системная информация и технологии |
| http://localhost:5000/calc/10/5 | Сумма двух чисел |
| http://localhost:5000/multiply/4/3 | Умножение двух чисел |
| http://localhost:5000/divide/10/2 | Деление двух чисел |
| http://localhost:5000/health | Проверка работоспособности |

## Фронтенд (Nginx — порт 80)

| URL | Описание |
|-----|----------|
| http://localhost/ | Веб-интерфейс с системной информацией и калькулятором |

## Публикация в Docker Hub

```bash
# 1. Сборка образа с тегом Docker Hub
docker build -t arinadev2026/autodeploy-flask_vibecode_app:latest .

# 2. Авторизация (если ещё не вошли через Docker Desktop)
docker login

# 3. Отправка образа в Docker Hub
docker push arinadev2026/autodeploy-flask_vibecode_app:latest
```

После публикации образ доступен любому пользователю:

```bash
docker pull arinadev2026/autodeploy-flask_vibecode_app:latest
```

## Запуск через Docker Compose

Бэкенд автоматически скачивается из Docker Hub — локальная сборка не нужна.

```bash
# Запуск в фоне (образ бэкенда подтянется из Docker Hub)
docker compose up -d

# Если нужно принудительно обновить образ до последней версии
docker compose pull && docker compose up -d

# Просмотр логов обоих сервисов
docker compose logs -f

# Просмотр логов конкретного сервиса
docker compose logs -f backend
docker compose logs -f frontend

# Остановка
docker compose down

# Полная очистка (контейнеры + тома + сети)
docker compose down -V
```

## Локальная сборка (для разработки)

Если нужно собрать образ из исходников (вместо Docker Hub), замените в `docker-compose.yml` строку `image:` на `build: .`:

```bash
docker compose up -d --build
```

## Проверка в браузере

После запуска откройте:

- [http://localhost/](http://localhost/) — веб-интерфейс (фронтенд)
- [http://localhost:5000/](http://localhost:5000/) — API напрямую (бэкенд)
- [http://localhost:5000/health](http://localhost:5000/health) — проверка здоровья

## Проверка через curl

```bash
curl http://localhost:5000/
curl http://localhost:5000/info
curl http://localhost:5000/calc/10/5
curl http://localhost:5000/multiply/4/3
curl http://localhost:5000/divide/10/2
curl http://localhost:5000/divide/10/0
curl http://localhost:5000/health
```
