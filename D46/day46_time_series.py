"""
Day 46 - Time Series Basics (PSX)
----------------------------------
A time series is just a DataFrame whose index is time-aware. Once Date
is a DatetimeIndex, pandas can do date math for us: slicing by month,
slicing by date range, and - the new concept tonight - RESAMPLING rows
into fixed time buckets (like groupby, but bucketed by time).

Frequency codes used here:
    D   calendar day
    B   business day
    W   week (ends Sunday) - last() => Friday's close for a Mon-Fri index
    M   month end
    MS  month start

.ohlc() is special: per bucket it computes Open(first), High(max),
Low(min), Close(last) automatically - exactly what the roadmap's
"weekly OHLC" wants.
"""

import pandas as pd

from pathlib import Path

DATA = Path(__file__).resolve().parent / "psx_kse100.csv"


def main():
    print("=" * 62)
    print("CORE: build a proper time-aware index")
    print("=" * 62)

    # --- read + parse + sort + set index (the fixed recipe) ---
    df = pd.read_csv(DATA)
    df["Date"] = pd.to_datetime(df["Date"])   # Day 23's to_datetime
    df = df.sort_values("Date")               # MUST sort before resample
    df = df.set_index("Date")

    print(f"Rows: {len(df):,}   index type: {type(df.index).__name__}")
    print(f"Trading days: {df.index.min().date()} -> {df.index.max().date()}")

    # --- date slicing unlocked by the DatetimeIndex ---
    print("\n" + "=" * 62)
    print("DATE SLICING (only works with a DatetimeIndex)")
    print("=" * 62)
    jan = df.loc["2024-01"]
    print(f"January 2024 had {len(jan)} trading days")
    print(f"  first close: {jan['Close'].iloc[0]:,.2f}")

    q1 = df.loc["2024-01-01":"2024-03-31"]
    print(f"Q1 2024 range       -> {len(q1)} rows")

    # --- RESAMPLING: the new concept ---
    print("\n" + "=" * 62)
    print("RESAMPLING - weekly buckets using .ohlc()")
    print("=" * 62)
    weekly = df["Close"].resample("W").last()        # last close per week
    weekly_ohlc = df["Close"].resample("W").ohlc()   # OHLC per week
    print("\nWeekly last-close (first 5 weeks):")
    print(weekly.head().to_string())
    print("\nWeekly OHLC (first 5 weeks):")
    print(weekly_ohlc.head().to_string())

    # --- monthly resampling demo ---
    monthly_ohlc = df["Close"].resample("MS").ohlc()
    print("\nMonthly OHLC (first 5 months):")
    print(monthly_ohlc.head().to_string())

    # --- handling missing days (weekends / holidays) ---
    print("\n" + "=" * 62)
    print("HANDLING GAPS (PSX has no weekend/holiday bars)")
    print("=" * 62)
    print("The CSV already has only business days, so the index is dense "
          "on weekdays and short on weekends - we normally LEAVE the gaps.")
    print(f"Unique calendar days -> {len(df)}  (weekend bars are simply absent)")

    # Only reindex to a continuous index when you really need it:
    continuous = df["Close"].reindex(
        pd.bdate_range(df.index.min(), df.index.max())
    )
    # bdate_range fills that gap back in for you
    print(f"After reindex to bdate_range -> {len(continuous):,} rows "
          "(weekdays only; still no fake weekends)")

    print("\n" + "-" * 62)
    print("Takeaway: resample only after sort_values('Date'), otherwise "
          "out-of-order dates corrupt the buckets.")


if __name__ == "__main__":
    main()
