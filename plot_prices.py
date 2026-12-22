"""
Plot GB power prices against demand, using the files in data/prices/ and data/demand/.

HOW TO RUN
1. Once only:    pip install pandas matplotlib
2. Run:          python plot_prices.py

Output: prices.png
"""
import matplotlib.dates as mdates
import matplotlib.pyplot as plt

from storage import load_data

df = load_data("prices")
if df.empty:
    raise SystemExit("No price data. Run fetch_prices.py first.")
# leave a gap in the line for any missing half-hours
prices = df.set_index("startTime")["price"].asfreq("30min")

fig, ax = plt.subplots(figsize=(12, 4))
ax.plot(prices.index, prices, label="Price")
ax.set_title(f"GB price vs demand, {df['settlementDate'].min()} to {df['settlementDate'].max()}")
ax.set_ylabel("Price (£/MWh)")
lines = ax.get_lines()

dem = load_data("demand")
if not dem.empty:
    # only show demand for the days we have prices for
    dem = dem[dem["settlementDate"].isin(df["settlementDate"])]
if dem.empty:
    print("No demand data for these dates. Run fetch_demand.py to add it.")
else:
    ax2 = ax.twinx()
    ax2.plot(dem["startTime"], dem["initialDemandOutturn"] / 1000, color="orange", alpha=0.6, label="Demand")
    ax2.set_ylabel("Demand (GW)")
    lines = list(lines) + list(ax2.get_lines())

ax.legend(lines, [line.get_label() for line in lines], loc="upper left")

# time of day: dark line at midnight, faint dotted lines at 06:00, 12:00 and 18:00 (UTC)
ax.set_xlim(prices.index.min(), prices.index.max())
if df["settlementDate"].nunique() <= 10:
    ax.xaxis.set_major_locator(mdates.DayLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("\n%a %d %b"))
    ax.xaxis.set_minor_locator(mdates.HourLocator(byhour=[6, 12, 18]))
    ax.xaxis.set_minor_formatter(mdates.DateFormatter("%H"))
    ax.tick_params(axis="x", which="minor", labelsize=7)
    ax.grid(axis="x", which="minor", color="grey", linestyle=":", alpha=0.6)
ax.grid(axis="x", which="major", color="black", alpha=0.5)

fig.tight_layout()
fig.savefig("prices.png")
plt.show()

top = df.loc[df["price"].idxmax()]
print(f"Highest: £{top['price']:.2f} on {top['settlementDate']}, period {top['settlementPeriod']}")
