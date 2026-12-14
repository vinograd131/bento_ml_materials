# Источники

Все утверждения о BentoML — по официальной документации версии 1.4 (latest).
Сайт docs.bentoml.com собирается из папки `docs/source` репозитория BentoML: каждой странице соответствует файл `docs/source/<раздел>.rst`. Факты ниже сверены по этим исходникам 13.12.2026.

| Тема | Страница документации | Исходник в репозитории | Что берём оттуда |
|---|---|---|---|
| Обзор | https://docs.bentoml.com/en/latest/ | `docs/source/index.rst` | «Unified Model Serving Framework»; open-source Python-библиотека для онлайн-сервинга |
| Сервисы | https://docs.bentoml.com/en/latest/build-with-bentoml/services.html | `build-with-bentoml/services.rst` | `@bentoml.service`, `@bentoml.api`, `resources`, `traffic.timeout` |
| Model Store | https://docs.bentoml.com/en/latest/build-with-bentoml/model-loading-and-management.html | `build-with-bentoml/model-loading-and-management.rst` | локальный каталог моделей с версиями; загрузка через `BentoModel(tag)` |
| Типы входа/выхода | https://docs.bentoml.com/en/latest/build-with-bentoml/iotypes.html | `build-with-bentoml/iotypes.rst` | Pydantic-модели как вход API, валидация |
| Упаковка | https://docs.bentoml.com/en/latest/get-started/packaging-for-deployment.html | `get-started/packaging-for-deployment.rst` | состав Bento (код, зависимости, модели, конфиг); `bentoml build`, `bentoml list`, `bentoml containerize`; `.bentoignore` |
| Окружение | https://docs.bentoml.com/en/latest/build-with-bentoml/runtime-environment.html | `build-with-bentoml/runtime-environment.rst` | `bentoml.images.Image`, `python_packages` |
| Опции сборки | https://docs.bentoml.com/en/latest/reference/bentoml/bento-build-options.html | `reference/bentoml/bento-build-options.rst` | с 1.3.20 рекомендован Python SDK вместо `bentofile.yaml` (тот поддерживается для совместимости) |
| Клиенты | https://docs.bentoml.com/en/latest/build-with-bentoml/clients.html | `build-with-bentoml/clients.rst` | `bentoml.SyncHTTPClient` |
| Воркеры | https://docs.bentoml.com/en/latest/build-with-bentoml/parallelize-requests.html | `build-with-bentoml/parallelize-requests.rst` | `workers=N` — N процессов; `max_concurrency` в `traffic` |
| CLI | https://docs.bentoml.com/en/latest/reference/bentoml/cli.html | `reference/bentoml/cli.rst` | справка генерируется из самих команд: `bentoml models list`, `bentoml export <bento> [путь]` — выгрузить Bento в файл-архив (проверено `bentoml export --help`) |
| Репозиторий и релиз | https://github.com/bentoml/BentoML, https://github.com/bentoml/BentoML/releases/tag/v1.4.40 | — | версия 1.4.40 — последний релиз на момент подготовки |
| Датасет | https://www.openml.org/d/42712 | — | Bike_Sharing_Demand, версия 2, 17 379 строк |

## Своё

- Код: `train.py`, `service.py`, `client.py`.
- Результаты: `results/summary.md`, `results/packaging.json`.
- Сравнение с FastAPI / MLflow / Triton — оценка автора.
