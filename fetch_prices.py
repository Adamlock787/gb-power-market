"""
Fetch GB half-hourly power prices from Elexon.

HOW TO RUN
1. Once only:    pip install requests pandas
2. Yesterday:    python fetch_prices.py
3. One day:      python fetch_prices.py 2026-12-21
4. A range:      python fetch_prices.py 2026-12-01 2026-12-21

Output: a CSV in data/prices/ (replaces whatever was there)
"""
import sys
from datetime import date, timedelta

import pandas as pd
import requests

from storage import save_data

URL = "https://data.elexon.co.uk/bmrs/api/v1/balancing/pricing/market-index"


def fetch_day(day):
    """Return one day of half-hourly prices."""
    params = {
        "from": f"{day - timedelta(days=1)}T00:00Z",
        "to": f"{day + timedelta(days=1)}T00:00Z",
        "dataProviders": "APXMIDP",
    }
    r = requests.get(URL, params=params, timeout=30)
    r.raise_for_status()
    df = pd.DataFrame(r.json()["data"])
    if df.empty:
        return df
    return df[df["settlementDate"] == str(day)].sort_values("settlementPeriod")


def fetch_prices(start, end):
    """Return every day from start to end, inclusive."""
    days = [start + timedelta(days=i) for i in range((end - start).days + 1)]
    return pd.concat([fetch_day(d) for d in days], ignore_index=True)


if __name__ == "__main__":
    yesterday = date.today() - timedelta(days=1)
    start = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else yesterday
    end = date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else start

    df = fetch_prices(start, end)

    save_data(df, "prices", f"prices_{start}_to_{end}.csv")

    print(df.groupby("settlementDate")["price"].agg(["mean", "min", "max"]).round(2))