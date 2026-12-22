"""
Plot GB power prices from every CSV in the data folder.

HOW TO RUN
1. Once only:    pip install pandas matplotlib
2. Run:          python plot_prices.py

Output: prices.png
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

files = sorted(Path("data").glob("*.csv"))
if not files:
    raise SystemExit("No CSVs in data/. Run fetch_prices.py first.")

df = pd.concat([pd.read_csv(f, parse_dates=["startTime"]) for f in files])
# date ranges can overlap, so keep each half-hour once
df = df.drop_duplicates(subset="startTime").sort_values("startTime")
# leave a gap in the line for any missing half-hours
prices = df.set_index("startTime")["price"].asfreq("30min")

plt.figure(figsize=(12, 4))
plt.plot(prices.index, prices)
plt.title(f"GB Market Index Price, {df['settlementDate'].min()} to {df['settlementDate'].max()}")
plt.ylabel("£/MWh")
plt.tight_layout()
plt.savefig("prices.png")
plt.show()

top = df.loc[df["price"].idxmax()]
print(f"Highest: £{top['price']:.2f} on {top['settlementDate']}, period {top['settlementPeriod']}")
