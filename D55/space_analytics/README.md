# Space Analytics Mini Project

## Overview

A clean, reproducible pipeline that answers one question: *"What did APOD
feature, and how far was Mars, on any given day of 2026?"*

It combines two unrelated "space" datasets on a shared key (`date`):

1. **NASA APOD** (Astronomy Picture of the Day) metadata — the human side of
   space: images, titles, posts.
2. **Earth–Mars distance** — the physics side: computed from real NASA SPICE
   ephemerides, one vector call per day.

The two datasets are merged with a left join (Day 25 logic) and plotted on a
twin-axis dashboard (Day 28): the distance line on the left axis, APOD posts
as markers on the right, with a few post titles annotated.

This project consolidates Days 51–54 (Astronomy): the coordinate/unit
vocabulary in `docs/astro_notes.md`, the `astropy` + `spiceypy` tooling, the
merge + tidy-data discipline, and the Day 45 habit of logging which data
artifacts (kernels, files) produced each run.

```
space_analytics/
├── data/
│   ├── raw/              <- reusable inputs    (apod_log.jsonl, mars_distance_2026.csv)
│   └── kernels/          <- NASA SPICE kernels (gitignored, auto-downloaded)
├── docs/
│   ├── astro_notes.md    <- Day 51 glossary + RA/Dec diagram
│   └── processing_log.md <- kernel/artifact logging (Day 45 habit)
├── outputs/figures/      <- charts
├── src/
│   ├── fetch_apod.py     <- APOD metadata -> data/raw
│   ├── mars_distance.py  <- SPICE kernels -> data/raw + outputs
│   └── combine.py        <- merge -> outputs/figures/space_dashboard.png
├── .gitignore
├── README.md
└── requirements.txt
```

## Data Sources (with links + license)

| Data | Source | Link | License / credit |
|------|--------|------|------------------|
| APOD metadata | NASA APOD API | https://api.nasa.gov/ (free with key; `start_date`/`end_date` range, chunked monthly) | NASA's APOD usage: non-commercial public use; credit *Astronomy Picture of the Day* and the photographer per-post |
| Planetary ephemeris | NAIF JPL `de440s.bsp` | https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de440s.bsp | Public-domain science data from **NASA JPL Solar System Dynamics** (DE440 ephemeris); credit JPL/NAIF |
| Leap-seconds table | NAIF JPL `naif0012.tls` | https://naif.jpl.nasa.gov/pub/naif/generic_kernels/lsk/naif0012.tls | public domain; maintained by IERS / USNO via NAIF |

The SPICE kernels are deliberately **not committed** to git (they are 33 MB
binary files); `mars_distance.py` downloads them into `data/kernels/` on first
run and logs their versions to `docs/processing_log.md`.

## How to Run

The pipeline is three steps, in order:

```bash
pip install -r requirements.txt        # prefer a venv

python src/fetch_apod.py               # step 1: APOD metadata -> data/raw/apod_log.jsonl
python src/mars_distance.py            # step 2: daily Earth-Mars distance -> data/raw + outputs
python src/combine.py                  # step 3: merge + dashboard -> outputs/figures/
```

Notes:
- `fetch_apod.py` uses `NASA_API_KEY` if set in the environment, else the
  public `DEMO_KEY` (rate-limited). It only fetches dates the API actually
  publishes (up to "yesterday"), chunked by month because long ranges 500.
- `mars_distance.py` targets NAIF body **4** (Mars barycentre): the
  `de440s.bsp` kernel contains barycentres, not the individual planet body
  IDs (that is an error you will only meet by reading SPICE error messages —
  see the docstring).
- `combine.py` reads only from `data/raw/`, so it is re-runnable offline.

## Key Findings

- Earth–Mars distance in 2026 oscillated between **0.918 AU** (closest, late
  December, approaching opposition) and **2.410 AU** (farthest, New Year's
  Day) — the two planets' orbital dance, straight out of NASA ephemerides.
- The angular picture agrees with Day 52's `astropy` check: Mars stays within
  a few degrees of the Sun near conjunctions and swings wide elsewhere.
- 244 APOD posts (2026-01-01 → 2026-09-01) merged cleanly onto the 365-day
  distance series via a left join on `date`; title and distance never share a
  column (tidy data, Day 25).

## Screenshots

Combined dashboard (`outputs/figures/space_dashboard.png`):

![Space dashboard](outputs/figures/space_dashboard.png)

Mars-distance series (`outputs/figures/mars_distance.png`):

![Mars distance](outputs/figures/mars_distance.png)

## Notes / references

- RA/Dec, frames, epochs, AU — see `docs/astro_notes.md` (Day 51).
- Kernel provenance is logged in `docs/processing_log.md` (Day 45 discipline:
  *the fix for "SPICE says there's no data" is almost always a kernel you
  forgot to load*).
- Day 30's project structure standard: `data/` inputs, `src/` code,
  `outputs/` artifacts, `docs/` documentation.