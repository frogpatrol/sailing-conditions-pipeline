import requests
import json
import datetime
import pathlib

URL = "https://api.open-meteo.com/v1/forecast"

LOCATIONS = [
    {"name": "fern_ridge_lake", "lat": 44.114, "lon": -123.307},
    {"name": "doheny_beach", "lat": 33.447, "lon": -117.690},
    {"name": "bellingham_bay", "lat": 48.751, "lon": -122.541},
    {"name": "redwood_creek", "lat": 37.507, "lon": -122.215}
]

def fetch_forecast(location):
    params = {
        "latitude": location["lat"],
        "longitude": location["lon"],
        "hourly": "wind_speed_10m,wind_gusts_10m,wind_direction_10m",
        "wind_speed_unit": "kn", 
        "timezone": "auto",
        "forecast_days": 7
    }
    response = requests.get(URL, params=params, timeout=30)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    data = fetch_forecast(LOCATIONS[0])
    print(data.keys())
    print(data["hourly"]["wind_speed_10m"][:5])