"""
Day 47 - Returns & Rolling Stats
--------------------------------
From a price series we build the analytics a risk / quant analyst
actually looks at:
    return  = % change day-over-day                  (pct_change)
    log     = ln(close today / close yesterday)      (additive over time)
    rolling = trailing-window stats, e.g. 30-day std  (volatility)
    drawdown= how far price sits below its running peak  (risk)

Matplotlib patterns reused from Day 26 (fig, ax + savefig) and Day 29
(highlighting one insight).
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")          # headless-friendly, like Day 45
import matplotlib.pyplot as plt

from pathlib import Path

DATA = Path(__file__).resolve().parent / "psx_kse100.csv"
FIG = Path(__file__).resolve().parent / "drawdown.png"


def main():
    df = pd.read_csv(DATA)
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date").set_index("Date")

    # --- simple return ---
    df["return"] = df["Close"].pct_change()          # (today - yday)/yday

    # --- log return (preferred; additive over time) ---
    df["log_return"] = np.log(df["Close"] / df["Close"].shift(1))

    # --- rolling volatility: std of trailing 30 days at every point ---
    df["rolling_vol"] = df["return"].rolling(30).std()

    # --- annualized volatility (finance convention ~252 trading days) ---
    annualized_vol = df["return"].std() * np.sqrt(252)

    print("=" * 60)
    print("SAMPLE OF THE BUILT SERIES (tail shows NaN warm-up)")
    print("=" * 60)
    print(df[["Close", "return", "log_return", "rolling_vol"]].head(8).to_string())

    print("\n" + "=" * 60)
    print("VOLATILITY")
    print("=" * 60)
    print(f"Daily   std (return)      : {df['return'].std()*100:.2f}%")
    print(f"Annualized vol (x sqrt252): {annualized_vol*100:.2f}%")
    print(f"30-day rolling vol, last  : {df['rolling_vol'].iloc[-1]*100:.2f}%")

    # --- drawdown curve (roadmap bonus): drop from running peak ---
    cumulative = (1 + df["return"]).cumprod()
    running_max = cumulative.cummax()
    drawdown = (cumulative - running_max) / running_max   # always <= 0

    peak = cumulative.max()
    trough = cumulative.min()
    print("\n" + "=" * 60)
    print("DRAWDOWN")
    print("=" * 60)
    print(f"Start Rs 1 -> peak Rs {peak:.2f} -> min Rs {trough:.2f}")
    print(f"Worst drawdown: {drawdown.min()*100:.1f}%")
    print(f"Today still {drawdown.iloc[-1]*100:.1f}% below the all-time peak")

    # ------------------------------------------------------------------
    # PLOT: drawdown curve with the worst trough highlighted (Day 29 style)
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(df.index, drawdown * 100, linewidth=1.6, color="#D1495B")

    worst_idx = drawdown.idxmin()
    worst_val = drawdown.min() * 100
    ax.axhline(0, color="black", linewidth=0.9)
    ax.fill_between(df.index, drawdown * 100, 0, color="#D1495B", alpha=0.25)

    ax.annotate(
        f"Worst trough: {worst_val:.1f}%",
        xy=(worst_idx, worst_val),
        xytext=(worst_idx, worst_val - 12),
        arrowprops=dict(arrowstyle="->", lw=1.6, color="black"),
        fontsize=12, fontweight="bold",
    )

    ax.set_title("KSE-100 Drawdown Curve - How far below the peak we sit",
                 fontsize=15, fontweight="bold", loc="left", pad=16)
    ax.set_ylabel("Drawdown (%)")
    ax.set_ylim(bottom=drawdown.min() * 100 - 25, top=8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.3, linestyle=":")

    fig.tight_layout()
    fig.savefig(FIG, dpi=300, bbox_inches="tight")
    print(f"\nDrawdown chart saved -> {FIG.name}")


if __name__ == "__main__":
    main()
