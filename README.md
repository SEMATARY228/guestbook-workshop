# guestbook-workshop

Гостевая книга на FastAPI + PostgreSQL. Проект показывает путь от коммита до
прода: CI/CD, версионированные релизы, откат.

## Запуск

1. Скопируй настройки: `cp .env.example .env` и заполни значения.
2. `docker compose up --build`
3. Открой http://localhost:8000/docs

## Переменные окружения

| Переменная | Назначение |
|---|---|
| `GREETING` | приветствие на `/` |
| `POSTGRES_PASSWORD` | пароль PostgreSQL |
| `DATABASE_URL` | нужен только при запуске без Docker |

Секреты хранятся в `.env` (в `.gitignore`), в репозитории только `.env.example`.

## Эндпоинты

- `GET /health`: статус
- `GET /version`: версия образа
- `GET /messages`, `POST /messages`: сообщения (`author`, `text`, необязательный `email`)

## Разработка

    uv sync
    uv run ruff check . && uv run ruff format --check .
    uv run pytest

## CI/CD и релизы

- На push и pull_request: Ruff и pytest.
- После зелёного CI на `main` образ публикуется как `:latest`.
- Тег `vX.Y.Z` на коммите из `main` публикует образ `X.Y.Z` в ghcr.io.
- История версий: [CHANGELOG.md](CHANGELOG.md).

## Выкат и откат

    APP_VERSION=1.1.0 docker compose pull app && APP_VERSION=1.1.0 docker compose up -d --no-build app
    APP_VERSION=1.0.1 docker compose up -d --no-build app

Подробности и аварийные сценарии: [RUNBOOK.md](RUNBOOK.md).
