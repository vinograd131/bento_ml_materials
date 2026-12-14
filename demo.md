# Скрипт демо (12 минут)

## За день до доклада

- [ ] Запустить Docker Desktop, проверить `docker images bike_demand_service`
- [ ] `bentoml models list` — есть v1 (`6nn6ripxb2uw76pq`) и v2 (`7boh3n7xb2hbl6pq`); лишние версии с репетиций можно удалить: `bentoml models delete bike_demand:<тег> -y`
- [ ] Сделать запасные скриншоты: Swagger UI (639 и ошибка 400), вывод `client.py`, `bentoml list`, `docker run`, откат (361)
- [ ] Открыть два терминала PowerShell в папке проекта, в обоих активировать окружение:
  `C:\Users\HP\.venvs\bentoml-seminar\Scripts\Activate.ps1`
- [ ] Шрифт в терминале крупный (≥ 18), тёмная тема
- [ ] Порт 3000 свободен, контейнер с прошлого прогона остановлен (`docker ps`)

## Ход демо

### 1. Модели в Model Store — 1,5 мин (терминал 1)

```powershell
python train.py v2
bentoml models list
bentoml models get bike_demand:latest
```

Сказать: модель сохранена вместе с препроцессингом; тег = имя:версия; в метаданных лежат MAE и список признаков. v1 и v2 обучены заранее, сверху — только что сохранённая версия: каждое сохранение получает новый тег, `latest` — самая свежая.

### 2. Код сервиса — 2 мин (`service.py` в редакторе)

Пройтись по ①–④: окружение образа, Pydantic-схема, модель по тегу, `/model_info`.

### 3. Локальный запуск — 2,5 мин

Терминал 1:

```powershell
bentoml serve
```

Браузер: http://localhost:3000 — Swagger UI. `/predict` → Try it out → летний вечер → **639**.
Поменять `hour` на 25 → **400**, видно сообщение Pydantic.

Терминал 2:

```powershell
python client.py
```

### 4. Сборка Bento — 2 мин (терминал 2; сервер можно не останавливать)

```powershell
bentoml build service:BikeDemand
bentoml list
```

Показать содержимое: `explorer $HOME\bentoml\bentos\bike_demand_service` — `bento.yaml`, `src/`, `env/docker/Dockerfile`, `requirements.txt`.
Сказать: модель не копируется в папку Bento, там только ссылка; в образ она попадает при `containerize`.

### 5. Контейнер — 2,5 мин

Образ собран заранее (первая сборка ~5 мин). Показать команду, но не запускать:
`bentoml containerize bike_demand_service:latest`

Терминал 1: Ctrl+C (остановить serve), затем:

```powershell
docker images bike_demand_service
docker run --rm -p 3000:3000 bike_demand_service:jljm4lhxzc6rvseu
```

Терминал 2: `python client.py` → те же **639** и **0**. Это тот же ответ, что и без Docker.

### 6. Откат на v1 — 1,5 мин

Терминал 1: Ctrl+C (остановить контейнер), затем:

```powershell
$env:BIKE_MODEL = "bike_demand:6nn6ripxb2uw76pq"
bentoml serve
```

Терминал 2: `python client.py` → модель v1, **361** вместо 639 и **63** вместо 0. Вернуть: `Remove-Item Env:BIKE_MODEL`.


## Если что-то сломалось

- Порт занят: `bentoml serve --port 3001` и `python client.py http://localhost:3001`
- Docker не стартует — показать запасной скриншот `docker run` + вывод `client.py`
- Swagger не открывается — `curl.exe` из шапки `client.py`
