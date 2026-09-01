"""
Day 49 - Signals & Naive Backtest
---------------------------------
DISCLAIMER: this is a data-analysis / programming exercise in vectorized
logic, NOT trading advice. Real backtesting requires handling costs,
slippage, and survivorship bias far beyond a toy exercise.

Idea: when MA20 crosses above MA50 -> go long (+1); when it crosses below
-> go short (-1). We act on YESTERDAY's signal via .shift(1) so we never
'know' today's close before the market has closed (no look-ahead bias).
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from pathlib import Path

DATA = Path(__file__).resolve().parent / "psx_kse100.csv"
FIG = Path(__file__).resolve().parent / "equity_curve.png"


def main():
    df = pd.read_csv(DATA)
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date").set_index("Date")

    # --- price analytics needed for the signal ---
    df["return"] = df["Close"].pct_change()
    df["MA20"] = df["Close"].rolling(20).mean()
    df["MA50"] = df["Close"].rolling(50).mean()

    # --- vectorized signal generation ---
    df["signal"] = 0
    df.loc[df["MA20"] > df["MA50"], "signal"] = 1    # bullish crossover
    df.loc[df["MA20"] < df["MA50"], "signal"] = -1   # bearish

    # --- act on YESTERDAY's signal to avoid look-ahead bias ---
    df["position"] = df["signal"].shift(1)
    df["position"] = df["position"].fillna(0)

    # --- strategy vs buy & hold ---
    df["strategy_return"] = df["position"] * df["return"]
    df["equity"] = (1 + df["strategy_return"].fillna(0)).cumprod()
    df["buy_hold"] = (1 + df["return"].fillna(0)).cumprod()

    # start comparison after signals are valid (50-day MA warm-up)
    valid = df["MA50"].notna()
    df_valid = df.loc[valid]

    strat_total = df_valid["equity"].iloc[-1] - 1
    bh_total = df_valid["buy_hold"].iloc[-1] - 1

    print("=" * 60)
    print("MA20/MA50 CROSSOVER - TOY BACKTEST")
    print("=" * 60)
    print(f"Backtest window: {df_valid.index.min().date()} -> "
          f"{df_valid.index.max().date()}")
    print(f"Long periods (in market): "
          f"{(df_valid['position'] == 1).mean()*100:.1f}% of days")
    print(f"Short/flat periods      : "
          f"{(df_valid['position'] != 1).mean()*100:.1f}% of days")
    print(f"\nStrategy total return  : {strat_total*100:+.1f}%")
    print(f"Buy & hold total return: {bh_total*100:+.1f}%")

    print("\n" + "-" * 60)
    print("WHY THIS IS A TOY (2-3 sentences)")
    print("-" * 60)
    print("There are no transaction costs, no bid/ask spread, and no "
          "slippage, so every hypothetical trade fills instantly at the "
          "printed close with zero impact on the market.")
    print("There is no real order execution or capital / position sizing, "
          "and the whole 'universe' is a single index from one CSV with no "
          "survivorship or look-ahead on delisting.")
    print("Finally, no risk controls (stop-loss, leverage limits, maximum "
          "drawdown cap) exist - so the curve is an upper bound on what a "
          "live, fee-paying strategy could ever hope to achieve.")

    # --- plot strategy vs buy & hold (Day 26 / 29 style) ---
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(df_valid.index, df_valid["buy_hold"], linewidth=1.6,
            color="#8A8D91", label="Buy & Hold")
    ax.plot(df_valid.index, df_valid["equity"], linewidth=2.0,
            color="#02F8E0", label="MA20/50 Crossover")

    ax.set_title("Toy Backtest: MA20/50 Crossover vs Buy & Hold (KSE-100)",
                 fontsize=15, fontweight="bold", loc="left", pad=16)
    ax.set_ylabel("Growth of Rs 1")
    ax.legend(frameon=False)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.3, linestyle=":")

    fig.tight_layout()
    fig.savefig(FIG, dpi=300, bbox_inches="tight")
    print(f"\nEquity curve chart saved -> {FIG.name}")


if __name__ == "__main__":
    main()
