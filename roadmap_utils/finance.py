"""Historical price cleaning and descriptive statistics, no trading advice."""
from pathlib import Path
import numpy as np
import pandas as pd
from .paths import ROOT


def clean_prices(frame):
    """Drop invalid dates/prices; sort; keep the last duplicate date."""
    if frame.empty:
        raise ValueError("Price dataset is empty.")
    if not frame.columns.is_unique or not {"Date", "Close"}.issubset(frame.columns):
        raise ValueError("CSV requires Date and Close columns.")
    df = frame.copy()
    df["Date"] = pd.to_datetime(df["Date"], format="mixed", errors="coerce", utc=True).dt.tz_convert(None)
    df["Close"] = pd.to_numeric(df["Close"], errors="coerce")
    df = df.loc[df.Date.notna() & np.isfinite(df.Close) & (df.Close > 0)]
    df = df.drop_duplicates("Date", keep="last").sort_values("Date").reset_index(drop=True)
    if len(df) < 2:
        raise ValueError("At least two valid price rows are required.")
    return df


def load_prices(path=None):
    """Default is the documented Day 46 synthetic KSE-100-style CSV."""
    return clean_prices(pd.read_csv(Path(path) if path else ROOT / "D46/psx_kse100.csv"))


def price_features(frame, window=20):
    if isinstance(window, bool) or not isinstance(window, int) or window < 2:
        raise ValueError("Rolling window must be an integer of at least 2.")
    df = clean_prices(frame)
    df["daily_return"] = df.Close.pct_change(fill_method=None)
    df["moving_average"] = df.Close.rolling(window, min_periods=window).mean()
    # Annualized estimate assumes 252 observations per year, not a verified PSX calendar.
    df["rolling_volatility"] = df.daily_return.rolling(window).std() * np.sqrt(252)
    df["drawdown"] = df.Close / df.Close.cummax() - 1
    return df
