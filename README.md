# BentoML: упаковка и публикация модели

Материалы к докладу на семинаре по MLOps. Пример: прогноз почасового спроса на прокат велосипедов (sklearn) — от обучения до Docker-контейнера с помощью BentoML 1.4.

- Результаты: [`results/summary.md`](results/summary.md)
- Шаги демо: [`demo.md`](demo.md)
- Источники: [`sources.md`](sources.md)

## Что внутри

| Файл | Что делает |
|---|---|
| `prepare_data.py` | скачивает Bike Sharing Demand (OpenML id 42712) в `data/bike_sharing.csv` |
| `train.py` | обучает sklearn `Pipeline` (one-hot + `HistGradientBoostingRegressor`) и сохраняет в BentoML Model Store; `v1` — только погода, `v2` — + час и день недели |
| `service.py` | BentoML-сервис: `/predict` и `/model_info`; вход — Pydantic-схема; окружение образа — `bentoml.images.Image` |
| `client.py` | запросы через `bentoml.SyncHTTPClient` |

## Результаты коротко

- MAE: v1 — 143,1, v2 — **83,9** велосипеда/час (−41%).
- Модель 363 КиБ → Bento 33 КиБ (без модели) → Docker-образ 1,44 ГБ; контейнер стартует за ~10 с.
- Контейнер отвечает так же, как локальный сервер (639 велосипедов на летний вечер). Откат на v1 одной переменной окружения: 639 → 361.

## Как запустить

Нужны Python 3.11 и (для контейнера) Docker. Команды для PowerShell:

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt

python prepare_data.py          # один раз, нужен интернет
python train.py v1
python train.py v2
bentoml models list

bentoml serve                   # http://localhost:3000 — Swagger UI
python client.py                # в другом терминале

bentoml build service:BikeDemand
bentoml containerize bike_demand_service:latest
docker run --rm -p 3000:3000 bike_demand_service:<тег из вывода containerize>
```

Откат на другую версию модели: `$env:BIKE_MODEL = "bike_demand:<тег>"`, затем `bentoml serve`.

## Окружение

Ноутбук, 8 логических ядер, без GPU, Windows 11, Python 3.11, BentoML 1.4.40, scikit-learn 1.9.1. Размеры и время сборки зависят от машины.
