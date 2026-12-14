"""Клиент к сервису: python client.py [url]

То же через curl (PowerShell):
  curl.exe -X POST http://localhost:3000/predict -H "Content-Type: application/json" `
    -d '{\"ride\": {\"season\": \"summer\", \"weather\": \"clear\", \"temp\": 26, \"humidity\": 0.5, \"windspeed\": 10, \"hour\": 18, \"weekday\": 3, \"workingday\": true}}'
"""
import sys

import bentoml

URL = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:3000"

evening_rush = {"season": "summer", "weather": "clear", "temp": 26, "humidity": 0.5,
                "windspeed": 10, "hour": 18, "weekday": 3, "workingday": True}
rainy_night = {**evening_rush, "weather": "rain", "temp": 14, "humidity": 0.9, "hour": 3}

with bentoml.SyncHTTPClient(URL) as client:
    print("Модель:", client.model_info()["tag"])
    print("Летний вечер, час пик:", client.predict(ride=evening_rush))
    print("Дождливая ночь:      ", client.predict(ride=rainy_night))
