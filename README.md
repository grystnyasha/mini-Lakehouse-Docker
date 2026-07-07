# mini-Lakehouse в Docker

## Описание проекта

В рамках проекта развёрнут mini-Lakehouse на базе Docker Compose.

В составе решения используются:
- **Trino** — SQL-движок для выполнения запросов;
- Iceberg — табличный формат;
-я README.md— S3-совместимое объектное хранилище;
- PostgreSQL — метакаталог для Iceberg и сервисная база данных.

Проект демонстрирует:
- запуск сервисов через Docker Compose;
- проверку доступности каждого сервиса;
- создание Iceberg-таблицы;
- вставку данных;
-ставе решеи JOIN запросы;
- Time Travel запросы.

---

## Структура репозитория


.
├── docker-compose.yml
├── README.md
├── trino/
│   └── catalog/
│       ├── iceberg.properties
│       └── postgresql.properties
├── sql/
│   ├── create_table.sql
│   ├── insert.sql
│   ├── select.sql
│   └── time_travel.sql
├── healthcheck/
│   ├── check.sh
│   └── check.py
└── scripts/
    └── run_demo.py

## Сервисы и порты
1. Trino
Назначение: выполнение SQL-запросов
Порт: 8080
Web UI: http://localhost:8080
2. MinIO
Назначение: объектное хранилище для данных
Порты:
9000 — S3 API
9001 — Web UI
Web UI: http://localhost:9001
3. PostgreSQL
Назначение: метакаталог Iceberg и сервисная БД
Порт: 5432

## Что делает проект
После запуска должны быть доступны:
Trino UI;
MinIO UI;
PostgreSQL контейнер;
Iceberg catalog;
SQL-скрипты для создания таблицы, вставки данных и проверки запросов;
health-check скрипты.
Также должны выполняться:
CREATE TABLE ... WITH (type='iceberg')
INSERT INTO ...
SELECT ... JOIN ...
FOR SYSTEM_TIME AS OF / Time Travel проверка



## Команда для демонстрации
Если в проекте используется demo-скрипт, его можно запустить так:
python scripts/run_demo.py

## Проверка результата
После успешного запуска должны быть видны:
работающие контейнеры;
созданная Iceberg-таблица;
вставленные данные;
результат SELECT;
результат JOIN;
результат Time Travel запроса.

