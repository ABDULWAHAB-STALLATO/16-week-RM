"""
Day 54 - Space Analytics Mini Project: combining data sources
-------------------------------------------------------------
Two unrelated "space" datasets get merged on a shared key (date):
  1) APOD log from Day 34 (real file, D34/apod_log.jsonl)
  2) Earth-Mars distance series from Day 53 (D53/mars_distance_2026.csv)

Day 25 rules apply: pd.merge on 'date' with how='left', and the tidy-data
principle (one column = one variable). We do NOT cram 'APOD title' and
'Mars distance' into one column just because both are 'space data'.

Enrichment: the raw Day 34 log only covers a handful of rows. To get real
markers spread across the year, we fetch the full 2026 APOD set from the
NASA API (one start_date/end_date request), then dedupe with the seed log
by date. If the API is unreachable, the script degrades gracefully to the
seed log alone.

Deliverable: a polished twinx() dashboard (Day 28) - Mars distance line on
the left axis, APOD posts as markers on the right.
"""

import json
import os
import time
from datetime import date, timedelta
from pathlib import Path

import requests
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA_RAW = ROOT / "data" / "raw"
SEED_LOG = ROOT.parent / "D34" / "apod_log.jsonl"
MARS_CSV = ROOT.parent / "D53" / "mars_distance_2026.csv"
APOD_RAW = DATA_RAW / "apod_log.jsonl"
MARS_RAW = DATA_RAW / "mars_distance_2026.csv"
FIG = ROOT / "space_dashboard.png"

APOD_URL = "https://api.nasa.gov/planetary/apod"
YEAR_START = "2026-01-01"
# APOD publishes day-by-day; the API rejects dates after yesterday.
YEAR_END = min("2026-12-31", (date.today() - timedelta(days=1)).isoformat())
KM_PER_AU = 149_597_870.7


# ==============================
# 1. DATA ACQUISITION (APOD)
# ==============================

def fetch_apod_year(api_key):
    """Ranged APOD calls silently 500 past ~5 months, so we chunk by month.
    Each chunk gets 3 retries for NASA's flaky gateways."""
    chunks = list(_monthly_chunks(YEAR_START, YEAR_END))
    print(f"fetching {len(chunks)} monthly chunks from {YEAR_START}..{YEAR_END}")
    entries, failures = [], []
    for a, b in chunks:
        params = {"api_key": api_key, "start_date": a, "end_date": b}
        ok = False
        for attempt in range(3):
            try:
                r = requests.get(APOD_URL, params=params, timeout=45)
                r.raise_for_status()
                entries.extend(r.json())
                ok = True
                break
            except Exception as e:
                time.sleep(3 * (attempt + 1))
        if not ok:
            failures.append((a, b))
    return entries, failures


def _monthly_chunks(start, end):
    cursor = pd.Timestamp(start)
    end = pd.Timestamp(end)
    while cursor <= end:
        stop = min(cursor + pd.offsets.MonthEnd(1), end)
        yield cursor.date().isoformat(), stop.date().isoformat()
        cursor = stop + pd.Timedelta(days=1)


def ensure_apod_log():
    """Seed from the real Day 34 log, enrich with a 2026 fetch, dedupe by date."""
    DATA_RAW.mkdir(parents=True, exist_ok=True)

    rows = []
    if SEED_LOG.exists():
        seed = pd.read_json(SEED_LOG, lines=True)
        rows.append(seed[["date", "title", "media_type", "url"]])
        print(f"seed from Day 34 log: {len(seed)} rows ({SEED_LOG.name})")

    key = os.getenv("NASA_API_KEY", "DEMO_KEY")
    try:
        fetched, failures = fetch_apod_year(key)
        fetched = [e for e in fetched if e.get("date")]  # drop malformed
        rows.append(pd.DataFrame([{
            "date": e["date"],
            "title": e.get("title"),
            "media_type": e.get("media_type"),
            "url": e.get("url"),
        } for e in fetched]))
        note = f" {len(failures)} chunk(s) failed" if failures else ""
        print(f"fetched 2026 APOD year: {len(fetched)} posts{note}")
    except Exception as e:
        print(f"APOD fetch failed ({e}) -> using seed log only.")

    df = pd.concat(rows, ignore_index=True)
    n_before = len(df)
    df["date"] = pd.to_datetime(df["date"], errors="coerce")  # homogenise dtype
    df = df.dropna(subset=["date"])
    df = df.sort_values("date").drop_duplicates(subset="date", keep="last")
    print(f"dedupe by date: {n_before} rows -> {len(df)} unique dates")

    df.to_json(APOD_RAW, orient="records", lines=True,
               force_ascii=False, date_format="iso")
    return df


def ensure_mars_data():
    """Copy the Day 53 series into this project's data/raw for reproducibility."""
    DATA_RAW.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(MARS_CSV, parse_dates=["date"])
    df.to_csv(MARS_RAW, index=False)
    print(f"mars series: {len(df):,} rows from Day 53 -> {MARS_RAW.name}")
    return df


# ==============================
# 2. MERGE (Day 25 logic)
# ==============================

def build_combined(apod_df, mars_df):
    apod_df = apod_df.copy()
    apod_df["date"] = pd.to_datetime(apod_df["date"])
    mars_df = mars_df.copy()
    mars_df["date"] = pd.to_datetime(mars_df["date"])
    mars_df["distance_au"] = mars_df["distance_km"] / KM_PER_AU

    # one row = one APOD observation; Mars distance is the left-joined context
    combined = pd.merge(apod_df[["date", "title", "media_type"]],
                        mars_df[["date", "distance_au"]],
                        on="date", how="left")
    return combined.sort_values("date").reset_index(drop=True)


# ==============================
# 3. DASHBOARD (Day 28 twinx)
# ==============================

def plot_dashboard(combined, mars_df):
    mars_df = mars_df.sort_values("date").copy()
    mars_df["distance_au"] = mars_df["distance_km"] / KM_PER_AU
    apod_days = combined.dropna(subset=["title"])

    near = int(mars_df["distance_au"].idxmin())
    far = int(mars_df["distance_au"].idxmax())
    near_date, far_date = mars_df["date"].iloc[near], mars_df["date"].iloc[far]

    fig, ax1 = plt.subplots(figsize=(13, 6))
    ax1.plot(mars_df["date"], mars_df["distance_au"],
             color="#02F8E0", linewidth=1.9, label="Earth-Mars distance")
    ax1.axvline(near_date, color="#C0392B", linestyle="--",
                linewidth=1.1, alpha=0.7)
    ax1.set_ylabel("Earth-Mars distance (AU)", color="#1A1A1A")
    ax1.set_ylim(0, 2.6)
    ax1.set_xlim(pd.Timestamp("2025-12-25"), pd.Timestamp("2027-01-05"))
    ax1.annotate(f"closest {mars_df['distance_au'].iloc[near]:.3f} AU "
                 f"({near_date.date()})",
                 xy=(near_date, mars_df["distance_au"].iloc[near]),
                 xytext=(0.16, 0.80), textcoords="axes fraction",
                 arrowprops=dict(arrowstyle="->", color="#C0392B"),
                 fontsize=10, color="#C0392B")

    ax2 = ax1.twinx()                       # right axis = APOD presence
    ax2.scatter(apod_days["date"], [1.0] * len(apod_days),
                color="#333333", alpha=0.5, s=22, label="APOD post")
    ax2.set_yticks([])
    ax2.set_ylim(0, 1.6)

    # annotate a few APOD titles without overwhelming the chart
    def au_at(d):
        m = mars_df[mars_df["date"] <= d]
        return m["distance_au"].iloc[-1] if not m.empty else None

    pool = apod_days[["date", "title"]].drop_duplicates("date")
    anchors = pool[pool["date"].isin([near_date, far_date])]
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
    fig.savefig(FIG, dpi=300, bbox_inches="tight")
    print(f"Dashboard saved -> {FIG.name}")


def main():
    print("=" * 64)
    print("SPACE ANALYTICS: APOD x Earth-Mars distance")
    print("=" * 64)
    apod_df = ensure_apod_log()
    mars_df = ensure_mars_data()
    combined = build_combined(apod_df, mars_df)

    n_apod = combined["title"].notna().sum()
    print(f"\nmerged rows: {len(combined):,}  (left join keeps every APOD post)")
    print(f"APOD posts with Mars context: {n_apod}  (missing distance = {combined['distance_au'].isna().sum()})")
    print(combined.head(5).to_string(index=False))

    plot_dashboard(combined, mars_df)

    print("\n" + "-" * 64)
    print("Tidy-data check: 'title' stays in its own column, 'distance_au' in")
    print("its own - no cramming two space variables into one column (Day 25).")


if __name__ == "__main__":
    main()