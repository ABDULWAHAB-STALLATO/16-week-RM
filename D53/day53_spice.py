"""
Day 53 - SpiceyPy: Earth-Mars distance over one year
----------------------------------------------------
Conceptual pipeline (understand this BEFORE the API):

    Kernel (binary file from NASA)          e.g. naif0012.tls, de440s.bsp
        |
        v
    Ephemeris data (positions over time)
        |
        v
    State vector  spkezr() -> [x,y,z] km + [vx,vy,vz] km/s
        |
        v
    Distance      vnorm(position) in km
        |
        v
    Time series   daily loop over 2026
        |
        v
    Plot

A kernel is just a data file NASA publishes. SPK kernels = positions,
CK kernels = orientation (camera pointing). SPICE errors are almost always
"you forgot a kernel" - loading order matters: leapseconds (.tls) FIRST.

Kernels are versionsed (de440s.bsp may be revised), so this script logs the
filenames + receipt date to docs/processing_log.md (Day 45 discipline).
"""

import shutil
import urllib.request
from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import numpy as np
import pandas as pd

import spiceypy as spice

ROOT = Path(__file__).resolve().parent
KERNEL_DIR = ROOT / "data" / "kernels"
DOCS = ROOT / "docs"
CSV_OUT = ROOT / "mars_distance_2026.csv"
FIG_OUT = ROOT / "mars_distance.png"
LOG_FILE = DOCS / "processing_log.md"

# tiny (~20 KB) leapseconds kernel + compact planetary ephemeris (~33 MB)
KERNELS = {
    "naif0012.tls": "https://naif.jpl.nasa.gov/pub/naif/generic_kernels/lsk/naif0012.tls",
    "de440s.bsp": "https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp",
}

START, N_DAYS = "2026-01-01", 365
# de440s.bsp ships planets as BARYCENTERS: it contains object 4 (Mars
# barycenter) but NOT 499 (the Mars body itself, which has no moons loaded).
# For a gas-free small planet, body and barycenter coincide to sub-km.
TARGET, OBSERVER, FRAME, ABCORR = "4", "EARTH", "J2000", "NONE"

# astronomically-accurate AU in km
KM_PER_AU = 149_597_870.7


def ensure_kernels():
    """Idempotent download of NASA kernels into data/kernels/."""
    KERNEL_DIR.mkdir(parents=True, exist_ok=True)
    for name, url in KERNELS.items():
        dest = KERNEL_DIR / name
        if dest.exists() and dest.stat().st_size > 1000:
            print(f"kernel present: {name} ({dest.stat().st_size/1e6:.2f} MB)")
            continue
        print(f"downloading {name} ...")
        with urllib.request.urlopen(url, timeout=120) as r, dest.open("wb") as f:
            shutil.copyfileobj(r, f)
        print(f"  saved -> {dest} ({dest.stat().st_size/1e6:.2f} MB)")


def main():
    ensure_kernels()

    # --- load kernels: leapseconds FIRST, then the planetary ephemeris ----
    for name in KERNELS:
        spice.furnsh(str(KERNEL_DIR / name))
        print(f"furnsh'ed {name}")

    # --- daily loop over one year -----------------------------------------
    ets, dates, distances_km = [], [], []
    for i in range(N_DAYS):
        iso = (pd.Timestamp(START) + pd.Timedelta(days=i)).date().isoformat()
        et = spice.str2et(iso + "T12:00:00")          # noon UTC to dodge DST noise
        state, light_time = spice.spkezr(TARGET, et, FRAME, ABCORR, OBSERVER)
        ets.append(et)
        dates.append(iso)
        distances_km.append(spice.vnorm(state[0:3]))  # state[0:3] = position km
    spice.kclear()

    df = pd.DataFrame({"date": dates, "et": ets, "distance_km": distances_km})
    df.to_csv(CSV_OUT, index=False)

    # --- the orbital dance, in numbers -------------------------------------
    au = df["distance_km"] / KM_PER_AU
    near, far = int(au.idxmin()), int(au.idxmax())
    print("=" * 64)
    print(f"EARTH-MARS DISTANCE 2026   (spice.spkezr on {FRAME})")
    print("=" * 64)
    print(f"closest: {au.iloc[near]:.3f} AU = {df['distance_km'].iloc[near]/1e6:.2f} Mkm  on {dates[near]}")
    print(f"farthest:{au.iloc[far]:.3f} AU = {df['distance_km'].iloc[far]/1e6:.2f} Mkm  on {dates[far]}")
    print(f"range   : {au.min():.3f} - {au.max():.3f} AU  (spring near, autumn far)")

    # --- plot --------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(12, 5.5))
    ax.plot(pd.to_datetime(df["date"]), au, color="#02F8E0", linewidth=1.8)
    ax.scatter(pd.to_datetime(df["date"].iloc[[near, far]]), au.iloc[[near, far]],
               color="#C0392B", zorder=5)
    ax.set_title("Earth-Mars Distance in 2026 (NASA SPICE de440s)",
                 fontsize=14, fontweight="bold", loc="left", pad=14)
    ax.set_ylabel("Distance (AU)")
    ax.set_ylim(0.3, 2.7)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.3, linestyle=":")
    ax.annotate(f"opposition {au.iloc[near]:.3f} AU on {dates[near]}",
                xy=(pd.to_datetime(dates[near]), au.iloc[near]),
                xytext=(0.42, 0.85), textcoords="axes fraction",
                arrowprops=dict(arrowstyle="->", color="#C0392B"),
                fontsize=10, color="#C0392B")
    fig.tight_layout()
    fig.savefig(FIG_OUT, dpi=300, bbox_inches="tight")
    print(f"\nCSV  -> {CSV_OUT.name}   ({len(df):,} rows)")
    print(f"Chart -> {FIG_OUT.name}")

    # --- processing log (Day 45 hook: record WHICH kernels were used) ------
    DOCS.mkdir(exist_ok=True)
    lines = [
        "# Processing log — Earth–Mars distance (SPICE)",
        "",
        "| Date | Script | Kernels loaded | Covering | Output |",
        "|------|--------|----------------|----------|--------|",
    ]
    for name in KERNELS:
        kpath = KERNEL_DIR / name
        size_mb = kpath.stat().st_size / 1e6 if kpath.exists() else 0.0
        lines.append(f"| {date.today().isoformat()} | day53_spice.py | "
                     f"`{name}` ({size_mb:.2f} MB) | 2026-01-01..2026-12-31 | "
                     f"`mars_distance_2026.csv` |")
    LOG_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Log  -> {LOG_FILE.name}")


if __name__ == "__main__":
    main()