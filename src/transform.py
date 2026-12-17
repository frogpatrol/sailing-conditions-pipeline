import json
from pathlib import Path
import pandas as pd

RAW_DIR = Path("data/raw")

def load_raw(path): 
    with open(path, "r") as f: 
        return json.load(f)

def to_dataframe(forecast):
    return pd.DataFrame(forecast['hourly'])

def add_context(path, forecast, df):
    parts = path.stem.rsplit("_", 1)
    location = parts[0]
    date = parts[1]
    latitude = forecast["latitude"]
    longitude = forecast["longitude"]
    df["location"] = location
    df["forecast_date"] = date
    df["latitude"] = latitude
    df["longitude"] = longitude
    df = df["location", "latitude", "longitude", "forecast_date", "time", "wind_speed_10m", "wind_gusts_10m", "wind_direction_10m"]
    return df


if __name__ == "__main__":
    path = RAW_DIR / "fern_ridge_lake_2026-12-16.json"
    forecast = load_raw(path)
    df = to_dataframe(forecast)
    df = add_context(path, forecast, df)
    print(df.head())
    print(df.dtypes)
    print(len(df))