"""
mars_distance.py - Daily Earth-Mars distance via NASA SPICE kernels.
---------------------------------------------------------------------
Pipeline: kernel -> ephemeris -> spkezr state vector -> vnorm distance
-> time series -> plot. de440s.bsp carries planets as BARYCENTERS
(object 4 = Mars barycenter; the 499 body itself is absent from the
file), which is identical to Mars' centre to sub-km precision.

Kernels are downloaded into data/kernels/ on first run (gitignored).
Kernel versions are recorded in docs/processing_log.md (Day 45 habit).
Outputs: data/raw/mars_distance_2026.csv, outputs/figures/mars_distance.png
"""

import shutil
import urllib.request
from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import pandas as pd
import spiceypy as spice

PROJECT = Path(__file__).resolve().parents[1]
KERNEL_DIR = PROJECT / "data" / "kernels"
DATA_RAW = PROJECT / "data" / "raw"
FIG_DIR = PROJECT / "outputs" / "figures"
DOCS = PROJECT / "docs"

CSV_OUT = DATA_RAW / "mars_distance_2026.csv"
FIG_OUT = FIG_DIR / "mars_distance.png"
LOG_FILE = DOCS / "processing_log.md"

KERNELS = {
    "naif0012.tls": "https://naif.jpl.nasa.gov/pub/naif/generic_kernels/lsk/naif0012.tls",
    "de440s.bsp": "https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp",
}

START, N_DAYS = "2026-01-01", 365
TARGET, OBSERVER, FRAME, ABCORR = "4", "EARTH", "J2000", "NONE"  # 4 = Mars barycentre
KM_PER_AU = 149_597_870.7


def ensure_kernels():
    KERNEL_DIR.mkdir(parents=True, exist_ok=True)
    for name, url in KERNELS.items():
        dest = KERNEL_DIR / name
        if dest.exists() and dest.stat().st_size > 1000:
            print(f"kernel present: {name}")
            continue
        print(f"downloading {name} ...")
        with urllib.request.urlopen(url, timeout=120) as r, dest.open("wb") as f:
            shutil.copyfileobj(r, f)
        print(f"  saved -> {dest}")


def main():
    DATA_RAW.mkdir(parents=True, exist_ok=True)
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    DOCS.mkdir(parents=True, exist_ok=True)
    ensure_kernels()

    for name in KERNELS:                     # leapseconds FIRST!
        spice.furnsh(str(KERNEL_DIR / name))

    rows = []
    for i in range(N_DAYS):
        iso = (pd.Timestamp(START) + pd.Timedelta(days=i)).date().isoformat()
        et = spice.str2et(iso + "T12:00:00")
        state, _ = spice.spkezr(TARGET, et, FRAME, ABCORR, OBSERVER)
        rows.append((iso, et, spice.vnorm(state[0:3])))
    spice.kclear()

    df = pd.DataFrame(rows, columns=["date", "et", "distance_km"])
    df.to_csv(CSV_OUT, index=False)

    df["distance_au"] = df["distance_km"] / KM_PER_AU
    near, far = int(df["distance_au"].idxmin()), int(df["distance_au"].idxmax())
    print("=" * 62)
    print(f"EARTH-MARS DISTANCE 2026  (spice.spkezr on {FRAME})")
    print("=" * 62)
    print(f"closest : {df['distance_au'].iloc[near]:.3f} AU on {df['date'].iloc[near]}")
    print(f"farthest: {df['distance_au'].iloc[far]:.3f} AU on {df['date'].iloc[far]}")
    print(f"wrote {len(df):,} rows -> {CSV_OUT.relative_to(PROJECT)}")

    fig, ax = plt.subplots(figsize=(12, 5.5))
    ax.plot(pd.to_datetime(df["date"]), df["distance_au"],
            color="#02F8E0", linewidth=1.8)
    ax.scatter(pd.to_datetime(df["date"].iloc[[near, far]]),
               df["distance_au"].iloc[[near, far]], color="#C0392B", zorder=5)
    ax.set_title("Earth-Mars Distance in 2026 (NASA SPICE de440s)",
                 fontsize=14, fontweight="bold", loc="left", pad=14)
    ax.set_ylabel("Distance (AU)")
    ax.set_ylim(0, 2.8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.3, linestyle=":")
    fig.tight_layout()
    fig.savefig(FIG_OUT, dpi=300, bbox_inches="tight")
    print(f"plot        -> {FIG_OUT.relative_to(PROJECT)}")

    log_rows = [f"| {date.today().isoformat()} | mars_distance.py | "
                f"`{k}` | 2026-01-01..2026-12-31 | `mars_distance_2026.csv` |"
                for k in KERNELS]
    if LOG_FILE.exists():
        text = LOG_FILE.read_text(encoding="utf-8").rstrip()
    else:
        text = ("# Processing log — space_analytics\n\n"
                "| Date | Script | Kernel | Covering | Output |\n"
                "|------|--------|--------|----------|--------|\n")
    LOG_FILE.write_text(text + "\n" + "\n".join(log_rows) + "\n", encoding="utf-8")
    print(f"log         -> {LOG_FILE.relative_to(PROJECT)}")


if __name__ == "__main__":
    main()