"""
Day 48 - Financial Visualization
--------------------------------
Two-layer approach:
  1) Moving averages (rolling mean) to smooth the series and see trend.
  2) mplfinance candlesticks - purpose-built for OHLC data; one line
     overlays MA20/50/200 instead of a dozen raw-matplotlib lines.

Also reuse Day 29's storytelling instinct: annotate ONE insight on the
chart rather than letting the reader hunt for it.
"""

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mplfinance as mpf

from pathlib import Path

DATA = Path(__file__).resolve().parent / "psx_kse100.csv"
FIG = Path(__file__).resolve().parent / "candlestick.png"


def main():
    df = pd.read_csv(DATA)
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date").set_index("Date")

    # --- moving averages: rolling means that smooth the noisy daily line ---
    df["MA20"] = df["Close"].rolling(20).mean()
    df["MA50"] = df["Close"].rolling(50).mean()
    df["MA200"] = df["Close"].rolling(200).mean()

    # --- find the FIRST (and best) bullish cross ABOVE MA200 in the data ---
    # A "golden cross" across the long-term 200-day average is a classic
    # bullish regime change signal.
    above200 = df["Close"] > df["MA200"]
    crosses = above200.ne(above200.shift(1)) & above200
    first_cross = crosses[crosses].index.min()

    print("=" * 60)
    print("MOVING AVERAGE CROSSOVERS")
    print("=" * 60)
    print(f"First close above the 200-day MA: {first_cross.date()}")
    print("Close vs MA200 on that day: "
          f"{df.loc[first_cross, 'Close']:,.0f} vs "
          f"{df.loc[first_cross, 'MA200']:,.0f}")

    # --- mplfinance needs a clean DatetimeIndex OHLCV frame ---
    df_ohlc = df[["Open", "High", "Low", "Close", "Volume"]].copy()
    df_ohlc.columns = ["Open", "High", "Low", "Close", "Volume"]

    print("\n" + "=" * 60)
    print("RENDERING CANDLESTICKS (mplfinance)")
    print("=" * 60)

    # mav=(20,50,200) overlays all three moving averages automatically
    # volume=True stacks a volume panel below the price panel
    mpf.plot(
        df_ohlc,
        type="candle",
        mav=(20, 50, 200),
        volume=True,
        style="yahoo",
        title="\nKSE-100 - Daily Candles with MA20 / MA50 / MA200",
        figsize=(15, 9),
        savefig=FIG,
    )
    print(f"Candlestick chart saved -> {FIG.name}")
    print("\nStorytelling note: find the golden cross point on the chart -")
    print("the moment price first traded above its long-term 200-day")


if __name__ == "__main__":
    main()
