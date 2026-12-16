import json
from pathlib import Path

RAW_DIR = Path("data/raw")

def load_raw(path): 
    with open(path, "r") as f: 
        return json.load(f)



if __name__ == "__main__":
    data = load_raw(RAW_DIR / "fern_ridge_lake_2026-12-16.json")
    print(data.keys())
    print(data["hourly"]["wind_speed_10m"][:5])