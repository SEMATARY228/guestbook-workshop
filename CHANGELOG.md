# Changelog

Формат основан на [Keep a Changelog](https://keepachangelog.com/ru/1.1.0/),
версии следуют [SemVer](https://semver.org/lang/ru/).

## [1.0.0] - 2026-12-16

### Added
- Гостевая книга: `GET/POST /messages`, `GET /health`, `GET /version`.
- Docker-образ и `compose.yaml` с PostgreSQL (healthcheck, volume).
- CI (Ruff, pytest) и публикация образа в ghcr.io.
