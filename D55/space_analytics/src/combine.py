"""
combine.py - Merge APOD + Mars distance into one tidy dashboard.
-----------------------------------------------------------------
Applies Day 25 merge logic (pd.merge on 'date', how='left') and the
tidy-data principle: one row = one observation (an APOD post), one
column = one variable (title vs distance stay separate).

Renders a twinx() dashboard (Day 28): Mars distance line on the left
axis, APOD posts as markers on the right, a few titles annotated.
Output: outputs/figures/space_dashboard.png
"""

from pathlib import Path

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PROJECT = Path(__file__).resolve().parents[1]
DATA_RAW = PROJECT / "data" / "raw"
FIG_DIR = PROJECT / "outputs" / "figures"
APOD_LOG = DATA_RAW / "apod_log.jsonl"
MARS_CSV = DATA_RAW / "mars_distance_2026.csv"
FIG_OUT = FIG_DIR / "space_dashboard.png"
KM_PER_AU = 149_597_870.7


def load():
    apod = pd.read_json(APOD_LOG, lines=True)
    mars = pd.read_csv(MARS_CSV, parse_dates=["date"])
    return apod, mars


def build_combined(apod, mars):
    apod = apod.copy()
    apod["date"] = pd.to_datetime(apod["date"])
    mars = mars.copy()
    mars["distance_au"] = mars["distance_km"] / KM_PER_AU
    return pd.merge(apod[["date", "title", "media_type"]],
                    mars[["date", "distance_au"]],
                    on="date", how="left").sort_values("date").reset_index(drop=True)


def plot(combined, mars):
    mars = mars.sort_values("date").copy()
    mars["distance_au"] = mars["distance_km"] / KM_PER_AU
    apod_days = combined.dropna(subset=["title"])
    near = int(mars["distance_au"].idxmin())
    near_date = mars["date"].iloc[near]

    fig, ax1 = plt.subplots(figsize=(13, 6))
    ax1.plot(mars["date"], mars["distance_au"],
             color="#02F8E0", linewidth=1.9, label="Earth-Mars distance")
    ax1.axvline(near_date, color="#C0392B", linestyle="--", linewidth=1.1, alpha=0.7)
    ax1.set_ylabel("Earth-Mars distance (AU)")
    ax1.set_ylim(0, 2.6)
    ax1.set_xlim(pd.Timestamp("2025-12-25"), pd.Timestamp("2027-01-05"))
    ax1.annotate(f"closest {mars['distance_au'].iloc[near]:.3f} AU ({near_date.date()})",
                 xy=(near_date, mars["distance_au"].iloc[near]),
                 xytext=(0.16, 0.80), textcoords="axes fraction",
                 arrowprops=dict(arrowstyle="->", color="#C0392B"),
                 fontsize=10, color="#C0392B")

    ax2 = ax1.twinx()
    ax2.scatter(apod_days["date"], [1.0] * len(apod_days),
                color="#333333", alpha=0.5, s=22, label="APOD post")
    ax2.set_yticks([])
    ax2.set_ylim(0, 1.6)

    def au_at(d):
        m = mars[mars["date"] <= d]
        return m["distance_au"].iloc[-1] if not m.empty else None

    pool = apod_days[["date", "title"]].drop_duplicates("date")
    anchors = pool[pool["date"] == near_date]
    spread = pool.iloc[:: max(1, len(pool) // 3)].head(2)
    for _, row in pd.concat([anchors, spread]).drop_duplicates().iterrows():
        xy = (row["date"], au_at(row["date"]))
        if xy[1] is None:
            continue
        ax1.annotate(row["title"], xy=xy,
                     xytext=(0.08, 0.94 - 0.10 * len(ax1.texts)),
                     textcoords="axes fraction", fontsize=8.5,
                     color="#C0392B",
                     arrowprops=dict(arrowstyle="-", color="#C0392B", lw=0.8))

    ax1.set_title("Space Analytics 2026: Mars Distance + APOD Posts",
                  fontsize=15, fontweight="bold", loc="left", pad=14)
    ax1.spines["top"].set_visible(False)
    ax2.spines["top"].set_visible(False)
    ax1.grid(axis="y", alpha=0.3, linestyle=":")
    ax1.legend(loc="upper left", frameon=False)
    ax2.legend(loc="upper right", frameon=False)
    fig.tight_layout()
    fig.savefig(FIG_OUT, dpi=300, bbox_inches="tight")


def main():
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    apod, mars = load()
    combined = build_combined(apod, mars)

    print("=" * 62)
    print("COMBINED: APOD x Earth-Mars distance (left join on date)")
    print("=" * 62)
    print(f"APOD posts : {combined['title'].notna().sum():,}  (from {APOD_LOG.relative_to(PROJECT)})")
    print(f"Mars series: {len(mars):,} daily rows   (from {MARS_CSV.relative_to(PROJECT)})")
    merged = combined.dropna(subset=["distance_au"])
    print(f"rows with BOTH sources: {len(merged):,}")
    print(combined.head(4).to_string(index=False))

    plot(combined, mars)
    print(f"\nDashboard -> {FIG_OUT.relative_to(PROJECT)}")
    print("- tidy data: 'title' and 'distance_au' live in their own columns.")


if __name__ == "__main__":
    main()