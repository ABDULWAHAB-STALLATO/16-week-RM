"""
Day 46 - Data generator: synthetic KSE-100 daily OHLCV
--------------------------------------------------------
Days 46-49 need a daily OHLCV series for the PSX KSE-100 index.
PSX has no official free public CSV API, so we build a realistic
synthetic daily series so the whole roadmap is self-contained and
reproducible.

The series is a geometric random walk with mild trend + mean reversion,
kept to BUSINESS days only (no weekends, no Pakistan public holidays),
so it behaves like a real trading calendar with gaps we must handle.
"""

import os
import numpy as np
import pandas as pd

from pathlib import Path

OUT_FILE = Path(__file__).resolve().parent / "psx_kse100.csv"

START = "2022-01-03"   # a Monday
END = "2024-12-31"
SEED = 42
START_PRICE = 45_000.0     # KSE-100 index level (roughly)
VOL_BASE = 0.012           # ~1.2% daily volatility


def main():
    rng = np.random.default_rng(SEED)

    # Business days only (Mon-Fri) - identical to a trading calendar.
    dates = pd.bdate_range(START, END)
    n = len(dates)

    # Small long-term drift + occasional persistent drawdown phases,
    # then a random shock, to make the series look like an index.
    drift = 0.0002
    regime = np.zeros(n)
    # two rough "bear" stretches to make the chart interesting
    regime[200:260] = -0.0006
    regime[500:560] = -0.0005
    regime[650:700] = 0.0006

    shocks = rng.normal(0.0, VOL_BASE, n)
    rets = drift + regime + shocks

    close = START_PRICE * np.cumprod(1.0 + rets)

    open_ = close * (1.0 + rng.normal(0.0, 0.004, n))
    high = np.maximum(open_, close) * (1.0 + np.abs(rng.normal(0.0, 0.006, n)))
    low = np.minimum(open_, close) * (1.0 - np.abs(rng.normal(0.0, 0.006, n)))

    volume = (rng.lognormal(mean=14.5, sigma=0.4, size=n)).astype(int)

    df = pd.DataFrame(
        {
            "Date": dates,
            "Open": open_.round(2),
            "High": high.round(2),
            "Low": low.round(2),
            "Close": close.round(2),
            "Volume": volume,
        }
    )

    df.to_csv(OUT_FILE, index=False)
    print(f"Wrote {len(df):,} rows -> {OUT_FILE.name}")
    print(df.head().to_string(index=False))
    print("\nSample date range:", df["Date"].min().date(), "->", df["Date"].max().date())


if __name__ == "__main__":
    main()
