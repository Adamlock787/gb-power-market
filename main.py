"""
Run the whole project: fetch prices, fetch demand, then draw the chart.

HOW TO RUN
1. Once only:    pip install requests pandas matplotlib
2. Yesterday:    python main.py
3. One day:      python main.py 2026-12-21
4. A range:      python main.py 2026-12-15 2026-12-21
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
dates = sys.argv[1:]

# Order matters: demand uses the dates in the price file.
STEPS = [
    ["fetch_prices.py", *dates],
    ["fetch_demand.py"],
    ["plot_prices.py"],
]

for script, *args in STEPS:
    print(f"\n--- {script} ---", flush=True)
    result = subprocess.run([sys.executable, script, *args], cwd=HERE)
    if result.returncode != 0:
        raise SystemExit(f"Stopped: {script} failed. See the error above.")

print("\nDone. Chart saved to prices.png")
