"""
Day 52 - Astropy: Coordinates, Units & Time
-------------------------------------------
SkyCoord is a point on the sky; Time is an astronomy-grade timestamp; and
astropy.units (aliased as u) is the units system that makes the classic
"forgot to convert degrees to radians" bug (Day 19) unrepresentable.

Two demonstrations:
  1) Angular separation between two FIXED stars -> constant over the year.
  2) Angular separation between the SUN and MARS  -> swings wildly, because
     the planets (unlike stars) move against the sky background.
The fixed-star case is the same math you would hand-roll with spherical trig;
.separation() does it in one call and returns an Angle you can read in degrees,
arcminutes or radians.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import astropy.units as u
from astropy.time import Time
from astropy.coordinates import SkyCoord, get_body, solar_system_ephemeris

from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIG = ROOT / "angular_separation.png"

# One year of dates, expressed as Time + unit arithmetic.
# t = Time("2026-01-01"); t + 30*u.day  =>  date arithmetic but unit-aware,
# exactly like Day 16's timedelta but with explicit units.
START, N_DAYS = "2026-01-01", 365
dates = Time(START) + np.arange(N_DAYS) * u.day
print(f"Generating {len(dates)} daily timestamps from {dates[0].iso} to {dates[-1].iso}")

# --- the two "fixed stars" from the task notes (ICRS) ----------------------
star1 = SkyCoord(ra=10.68 * u.degree, dec=41.27 * u.degree, frame="icrs")
star2 = SkyCoord(ra=83.82 * u.degree, dec=-5.39 * u.degree, frame="icrs")

print("=" * 66)
print("CORE 1: units prevent the degrees/radians bug")
print("=" * 66)
# An Angle remembers what it is: read it off however you like.
sep_fixed = star1.separation(star2)
print(f"fixed stars  sep = {sep_fixed.degree:.4f} deg "
      f"= {sep_fixed.arcminute:.2f} arcmin = {sep_fixed.radian:.6f} rad")
print("same Angle object, three units -> no manual /57.2958 anywhere")

print("\n" + "=" * 66)
print("CORE 2: Time objects")
print("=" * 66)
t = Time("2026-01-01T00:00:00", format="isot", scale="utc")
print(f"t    = {t.iso}    scale={t.scale}")
print(f"t+30d= {(t + 30*u.day).iso}    (unit-aware arithmetic)")
print(f"t+1h = {(t + 1*u.hour).iso}")
print(f"t-2y = {(t - 2*u.year).iso}")

print("\n" + "=" * 66)
print("CORE 3: separation over a year")
print("=" * 66)

# (a) two fixed stars with constant (RA, Dec) => separation never changes
fixed_seps = np.full(len(dates), sep_fixed.degree)

# (b) Sun vs Mars: positions must be computed per date.
#     'de432s' is a compact NASA planetary ephemeris; astropy downloads and
#     caches it on first use, then get_body() returns a SkyCoord per date.
solar_system_ephemeris.set("de432s")
sun = get_body("sun", dates)
mars = get_body("mars", dates)
sm_seps = sun.separation(mars).degree

lo_i = int(np.argmin(sm_seps))
hi_i = int(np.argmax(sm_seps))
print(f"fixed-star separation: flat at {fixed_seps[0]:.4f} deg "
      f"(extent {fixed_seps.max()-fixed_seps.min():.2e} deg)")
print(f"sun-mars separation   : min {sm_seps[lo_i]:.2f} deg on {dates[lo_i].iso[:10]}")
print(f"sun-mars separation   : max {sm_seps[hi_i]:.2f} deg on {dates[hi_i].iso[:10]}")
print("-> stars are pinned to the ICRS frame; planets cruise across it.")

# --- plot (Day 26/29 style) -------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

ax1.plot(dates.plot_date, fixed_seps, color="#02F8E0", linewidth=2)
ax1.axhline(sep_fixed.degree, color="#02F8E0", linewidth=1.6)
ax1.set_title("Two Fixed Stars (ICRS)", fontsize=13, fontweight="bold", loc="left")
ax1.set_ylabel("Angular separation (deg)")
ax1.text(0.02, 0.90, f"{sep_fixed.degree:.3f}°  every day",
         transform=ax1.transAxes, fontsize=11, color="#333333")

ax2.plot(dates.plot_date, sm_seps, color="#FF6B6B", linewidth=1.8)
ax2.scatter(dates[lo_i].plot_date, sm_seps[lo_i], color="#C0392B", zorder=5)
ax2.annotate(f"min {sm_seps[lo_i]:.2f}°\n{dates[lo_i].iso[:10]}",
             xy=(dates[lo_i].plot_date, sm_seps[lo_i]),
             xytext=(0.62, 0.20), textcoords="axes fraction",
             arrowprops=dict(arrowstyle="->", color="#C0392B"),
             fontsize=10, color="#C0392B")
ax2.set_title("Sun vs Mars (ICRS, de432s)", fontsize=13, fontweight="bold", loc="left")
ax2.set_ylabel("Angular separation (deg)")
ax2.set_xlabel("Mars swings east/west of the Sun by a few degrees all year")

for ax in (ax1, ax2):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", alpha=0.3, linestyle=":")

fig.tight_layout()
fig.savefig(FIG, dpi=300, bbox_inches="tight")
print(f"\nChart saved -> {FIG.name}")

print("\n" + "-" * 66)
print("Takeaway: SkyCoord(ra=..., dec=..., frame=...) + .separation() + Time()")
print("are the exact names from Day 51's glossary, now callable.")