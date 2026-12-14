"""Обучение модели спроса на велосипеды и сохранение в BentoML Model Store.

    python train.py v1   # только погода
    python train.py v2   # погода + час, день недели, выходной
"""
import sys
import time
from pathlib import Path

import bentoml
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

DATA = Path(__file__).parent / "data" / "bike_sharing.csv"

FEATURES = {
    "v1": {"cat": ["season", "weather"], "num": ["temp", "humidity", "windspeed"]},
    "v2": {
        "cat": ["season", "weather"],
        "num": ["temp", "humidity", "windspeed", "hour", "weekday", "workingday", "holiday"],
    },
}

version = sys.argv[1] if len(sys.argv) > 1 else "v2"
cat, num = FEATURES[version]["cat"], FEATURES[version]["num"]

df = pd.read_csv(DATA)
X, y = df[cat + num], df["count"]
# Хронологическое разбиение: последние 20% часов — тест (как будет в реальной жизни)
split = int(len(df) * 0.8)
X_train, X_test, y_train, y_test = X[:split], X[split:], y[:split], y[split:]

# Препроцессинг — часть модели: сервис принимает «сырые» поля.
# ColumnTransformer видит только нужные столбцы — лишние поля запроса игнорируются,
# поэтому v1 и v2 работают за одним и тем же API
pipe = Pipeline([
    ("select", ColumnTransformer(
        [("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), cat),
         ("num", "passthrough", num)],
        remainder="drop",
    )),
    ("model", HistGradientBoostingRegressor(random_state=42)),
])

t0 = time.perf_counter()
pipe.fit(X_train, y_train)
fit_sec = time.perf_counter() - t0
mae = mean_absolute_error(y_test, pipe.predict(X_test))

model = bentoml.sklearn.save_model(
    "bike_demand",
    pipe,
    labels={"version": version},
    metadata={
        "mae_test": round(float(mae), 2),
        "features": cat + num,
        "dataset": "OpenML Bike_Sharing_Demand v2 (id 42712)",
        "train_rows": len(X_train),
        "fit_seconds": round(fit_sec, 2),
    },
)
print(f"{version}: MAE = {mae:.1f} велосипедов/час, обучение {fit_sec:.1f} с")
print(f"Сохранено: {model.tag}")
