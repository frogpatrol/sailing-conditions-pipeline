# sailing-conditions-pipeline
An automated data pipeline that collects wind forecasts for different sailing spots, stores them, and compares forcasts agaist actually observed buoy data

## Why I built this
I wanted to work on a project that combined data engineering with something I care about. I've sailed all my life in many different capacities and am currently on the UO sailing team. I thought it would be both interesting and useful to analyze different locations that we have or will sail at and get an idea of what the conditions will be like. 

## Current status

- [x] Ingest: fetch 7-day hourly wind forecasts and save raw JSON
- [ ] Transform: clean and reshape into tables
- [ ] Load: store in DuckDB
- [ ] Automate: daily run with GitHub Actions
- [ ] Observed data: compare forecasts to NOAA buoy readings
- [ ] Dashboard: Streamlit

## Data source

[Open-Meteo Forecast API](https://open-meteo.com/en/docs): hourly wind speed,
gusts, and direction (in knots) for each location. No API key required.

## Locations

Fern Ridge Lake (OR), Doheny Beach (CA), Bellingham Bay (WA), and Redwood City (CA).

## How to run

```bash
git clone https://github.com/frogpatrol/sailing-conditions-pipeline.git
cd sailing-conditions-pipeline
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/ingest.py
```

Raw files are saved to `data/raw/` as `<location>_<date>.json`.

## Project structure

```
src/
  ingest.py     # fetch forecasts and save raw JSON
  transform.py  # (planned) clean and reshape
  load.py       # (planned) load into DuckDB
  pipeline.py   # (planned) run all steps in order
```

## Design notes

- Each location is fetched in a `try/except`, so one failure doesn't stop the rest.
- Raw API responses are saved untouched, so any later step can be re-run
  without calling the API again.