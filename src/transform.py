import json
from pathlib import Path
import pandas as pd

RAW_DIR = Path("data/raw")

def load_raw(path): 
    with open(path, "r") as f: 
        return json.load(f)

def to_dataframe(forecast):
    return pd.DataFrame(forecast['hourly'])



if __name__ == "__main__":
    forecast = load_raw(RAW_DIR / "fern_ridge_lake_2026-12-16.json")
    df = to_dataframe(forecast)
    print(df.head())
    print(df.dtypes)
    print(len(df))