"""Один раз скачать Bike Sharing Demand с OpenML и сохранить в data/ (дальше демо работает офлайн)."""
from pathlib import Path

from sklearn.datasets import fetch_openml

OUT = Path(__file__).parent / "data" / "bike_sharing.csv"

# parser="liac-arff": парсер по умолчанию (pandas) падает на булевых категориях holiday/workingday
df = fetch_openml("Bike_Sharing_Demand", version=2, as_frame=True, parser="liac-arff").frame
OUT.parent.mkdir(exist_ok=True)
df.to_csv(OUT, index=False)

print(f"Сохранено {len(df)} строк -> {OUT}")
print(df.dtypes)
print(df.head())
for col in ["season", "weather", "holiday", "workingday"]:
    print(col, sorted(df[col].astype(str).unique()))
