# MyApp - Приветственное приложение с мониторингом

## Описание
Простое Flask приложение, которое выводит "привет, пользователь!" с настройками логирования и метрик.

## Быстрый запуск

# 1. Клонируйте репозиторий (или используйте существующую структуру)
cd myapp

# 2. Запустите все сервисы одной командой
docker-compose -f docker/docker-compose.yml up --build -d

# 3. Проверьте состояние контейнеров
docker ps


# Адреса микросервисов

Приложение http://localhost:5000	

Метрики приложения	http://localhost:5000/metrics	

Health check	http://localhost:5000/health	

Prometheus	http://localhost:9090

Grafana	http://localhost:3000

Loki API	http://localhost:3100

# Структура проекта

myapp/
├── app/                    # Исходный код приложения
├── docker/                # Docker-конфигурации
├── monitoring/            # Конфигурации мониторинга
├── logs/                  # Директория для логов (создается автоматически)
├── requirements.txt       # Зависимости Python
├── .env.example          # Пример переменных окружения
├── .dockerignore         # Исключения для Docker
└── README.md             # Эта документация

# Очистка и перезапуск

# Полная очистка
docker-compose -f docker/docker-compose.yml down -v

# Удаление всех образов
docker rmi $(docker images -q)

# Запуск с чистого листа
docker-compose -f docker/docker-compose.yml up --build -d