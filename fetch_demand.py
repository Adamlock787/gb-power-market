"""
Fetch actual GB half-hourly demand from Elexon.

HOW TO RUN
1. Fetch price data first (fetch_prices.py).
2. Run:    python fetch_demand.py

It fetches demand for every date in your price files.
Output: a CSV in data/demand/ (replaces whatever was there)
"""
import pandas as pd
import requests

from storage import load_data, save_data

URL = "https://data.elexon.co.uk/bmrs/api/v1/demand/outturn"

prices = load_data("prices")
if prices.empty:
    raise SystemExit("No price data. Run fetch_prices.py first.")

days = sorted(prices["settlementDate"].unique())

rows = []
for day in days:
    params = {"settlementDateFrom": day, "settlementDateTo": day, "format": "json"}
    r = requests.get(URL, params=params, timeout=30)
    r.raise_for_status()
    rows += r.json()["data"]

save_data(pd.DataFrame(rows), "demand", f"demand_{days[0]}_to_{days[-1]}.csv")
print(f"Saved {len(rows)} half-hours for {len(days)} days")
