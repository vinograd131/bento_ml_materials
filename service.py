"""BentoML-сервис: прогноз почасового спроса на прокат велосипедов."""
import os
from typing import Literal

import bentoml
import pandas as pd
from pydantic import BaseModel, Field

# Какую версию модели обслуживать; для отката: $env:BIKE_MODEL="bike_demand:<tag>"
MODEL_TAG = os.getenv("BIKE_MODEL", "bike_demand:latest")


class Ride(BaseModel):
    """Условия за один час — «сырые» поля, препроцессинг внутри модели."""
    season: Literal["spring", "summer", "fall", "winter"]
    weather: Literal["clear", "misty", "rain", "heavy_rain"]
    temp: float = Field(ge=-20, le=50, description="Температура, °C")
    humidity: float = Field(ge=0, le=1, description="Влажность, доля 0..1")
    windspeed: float = Field(ge=0, le=100, description="Ветер, км/ч")
    hour: int = Field(ge=0, le=23)
    weekday: int = Field(ge=0, le=6, description="0 = воскресенье")
    workingday: bool
    holiday: bool = False


# Окружение для Bento и Docker-образа (рекомендуемый способ с BentoML 1.3.20 вместо bentofile.yaml)
image = bentoml.images.Image(python_version="3.11").python_packages("scikit-learn==1.9.1", "pandas")


@bentoml.service(
    name="bike_demand_service",
    image=image,
    resources={"cpu": "1"},
    traffic={"timeout": 10},
    labels={"project": "bike-demand"},
)
class BikeDemand:
    bento_model = bentoml.models.BentoModel(MODEL_TAG)

    def __init__(self) -> None:
        self.model = bentoml.sklearn.load_model(self.bento_model)

    @bentoml.api
    def predict(self, ride: Ride) -> dict:
        """Прогноз: сколько велосипедов возьмут за этот час."""
        rentals = self.model.predict(pd.DataFrame([ride.model_dump()]))[0]
        return {"rentals": max(0, round(float(rentals)))}

    @bentoml.api
    def model_info(self) -> dict:
        """Какая версия модели сейчас обслуживается."""
        info = self.bento_model.info  # внутри работающего сервиса это уже загруженный Model
        return {"tag": str(info.tag), "labels": info.labels, "metadata": info.metadata}
