# RUNBOOK

Аварийная инструкция. Образы: `ghcr.io/sematary228/guestbook-workshop:<версия>`.
Все команды выполняются в папке с `compose.yaml`.

## 1. Проверить, что сервис жив

    docker compose ps
    curl localhost:8000/health      # {"status":"ok"}
    curl localhost:8000/version     # какая версия сейчас запущена
    docker compose logs app --tail 50

## 2. Выкатить новую версию

1. Убедись, что в Actions зелёный прогон по тегу, а образ есть в Packages.
2. Выполни:

        APP_VERSION=1.1.0 docker compose pull app
        APP_VERSION=1.1.0 docker compose up -d --no-build app

3. Проверь `curl localhost:8000/version` и `/health`.

## 3. Откатиться на предыдущую версию

Миграции только добавляют (nullable-колонки), поэтому старая версия работает
с новой схемой. Данные откатывать не нужно.

    APP_VERSION=1.0.1 docker compose up -d --no-build app
    curl localhost:8000/version
    curl localhost:8000/messages

## 4. Не стартует приложение

- `docker compose logs app`: смотри traceback.
- `ValidationError ... greeting/database_url`: не заданы переменные, проверь `.env`.
- `password authentication failed`: пароль в `.env` не совпадает с тем, с которым
  создан volume `pgdata`. Верни прежний пароль. Если данные не нужны:
  `docker compose down -v` (удалит базу).

## 5. Не стартует база

    docker compose ps
    docker compose logs db --tail 50

Статус `unhealthy` значит, что `pg_isready` не проходит: смотри логи.
Приложение ждёт базу (`depends_on: service_healthy`) и само не стартует.

## 6. Сменить пароль БД

1. Измени `POSTGRES_PASSWORD` в `.env`.
2. Смени пароль внутри базы:

        docker compose exec db psql -U appuser -d appdb -c "ALTER USER appuser PASSWORD 'новый_пароль';"

3. `docker compose up -d --force-recreate app`.

## 7. Выпустить релиз

1. Обнови `CHANGELOG.md`, закоммить в `main`, дождись зелёного CI.
2. `git tag vX.Y.Z && git push origin vX.Y.Z`
3. Дождись образа `X.Y.Z` в Packages.
