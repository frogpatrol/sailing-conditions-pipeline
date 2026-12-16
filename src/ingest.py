#Fetch hourly wind forecasts from Open-Meteo and save the raw JSON data
import requests
import json
import datetime
from pathlib import Path

URL = "https://api.open-meteo.com/v1/forecast"

LOCATIONS = [
    {"name": "fern_ridge_lake", "lat": 44.114, "lon": -123.307},
    {"name": "doheny_beach", "lat": 33.447, "lon": -117.690},
    {"name": "bellingham_bay", "lat": 48.751, "lon": -122.541},
    {"name": "redwood_creek", "lat": 37.507, "lon": -122.215}
]

RAW_DIR = Path("data/raw")

def fetch_forecast(location):
#return 7-day hourly wind forecast, in knots, for a location
    params = {
        "latitude": location["lat"],
        "longitude": location["lon"],
        "hourly": "wind_speed_10m,wind_gusts_10m,wind_direction_10m",
        "wind_speed_unit": "kn", #knotts are the units sailors use
        "timezone": "auto",
        "forecast_days": 7
    }
    response = requests.get(URL, params=params, timeout=30) #dont run forever if server stops responding
    response.raise_for_status()
    return response.json()

def save_raw(location, forecast):
#Write a locations raw forecast to data/raw by loaction and date
    today = datetime.date.today()
    filename = f"{location['name']}_{today}.json"
    path = RAW_DIR / filename
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    with open(path, "w") as f:
        json.dump(forecast, f)

def main():
#fetch and save every location, one failure doesn't stop the rest
    for location in LOCATIONS: 
        try: 
            data = fetch_forecast(location)
            save_raw(location, data)
            print(f"Saved {location['name']}")
        except requests.RequestException as e:
            print(f"Failed {location['name']}: {e}")
            
if __name__ == "__main__":
    main()