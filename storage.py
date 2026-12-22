"""Shared helpers for saving and loading data. Each data type has its own folder in data/."""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).parent / "data"


def save_data(df, data_type, filename):
    """Clear data/<data_type>/ and save df there. Keeps the old files if df is empty."""
    if df.empty:
        raise SystemExit(f"No {data_type} data came back, so the existing files were kept.")
    folder = DATA / data_type
    folder.mkdir(parents=True, exist_ok=True)
    for old in folder.glob("*.csv"):
        old.unlink()
    df.to_csv(folder / filename, index=False)


def load_data(data_type):
    """Load every CSV in data/<data_type>/, keeping each half-hour once."""
    files = sorted((DATA / data_type).glob("*.csv"))
    if not files:
        return pd.DataFrame()
    df = pd.concat([pd.read_csv(f, parse_dates=["startTime"]) for f in files])
    return df.drop_duplicates(subset="startTime").sort_values("startTime")
