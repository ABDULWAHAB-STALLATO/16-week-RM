"""
fetch_apod.py - Pull a year of NASA APOD metadata into data/raw.
-----------------------------------------------------------------
NASA's APOD API 500s on ranges longer than ~5 months, so we chunk by
month. Each chunk tolerates transient CDN failures with retries.
Output: data/raw/apod_log.jsonl  (one JSON object per line, ISO dates)
"""

import os
import time
from datetime import date, timedelta
from pathlib import Path

import requests
import pandas as pd

PROJECT = Path(__file__).resolve().parents[1]
DATA_RAW = PROJECT / "data" / "raw"
APOD_LOG = DATA_RAW / "apod_log.jsonl"

APOD_URL = "https://api.nasa.gov/planetary/apod"
YEAR_START = "2026-01-01"
YEAR_END = min("2026-12-31",
               (date.today() - timedelta(days=1)).isoformat())  # API caps at "yesterday"


def _monthly_chunks(start, end):
    cursor = pd.Timestamp(start)
    end = pd.Timestamp(end)
    while cursor <= end:
        stop = min(cursor + pd.offsets.MonthEnd(1), end)
        yield cursor.date().isoformat(), stop.date().isoformat()
        cursor = stop + pd.Timedelta(days=1)


def fetch_year(api_key):
    chunks = list(_monthly_chunks(YEAR_START, YEAR_END))
    print(f"fetching {len(chunks)} monthly chunks {YEAR_START}..{YEAR_END}")
    entries, failures = [], []
    for a, b in chunks:
        params = {"api_key": api_key, "start_date": a, "end_date": b}
        for attempt in range(3):
            try:
                r = requests.get(APOD_URL, params=params, timeout=45)
                r.raise_for_status()
                entries.extend(r.json())
                break
            except Exception:
                time.sleep(3 * (attempt + 1))
        else:
            failures.append((a, b))
    if failures:
        print(f"WARNING: {len(failures)} chunk(s) failed: {failures}")
    return entries


def main():
    DATA_RAW.mkdir(parents=True, exist_ok=True)
    api_key = os.getenv("NASA_API_KEY", "DEMO_KEY")
    rows = [e for e in fetch_year(api_key) if e.get("date")]

    df = pd.DataFrame([{
        "date": e["date"],
        "title": e.get("title"),
        "media_type": e.get("media_type"),
        "url": e.get("url"),
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
    } for e in rows])

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"])
    df = df.sort_values("date").drop_duplicates(subset="date", keep="last")

    df.to_json(APOD_LOG, orient="records", lines=True,
               force_ascii=False, date_format="iso")
    print(f"APOD posts written -> {APOD_LOG.relative_to(PROJECT)}  ({len(df)} dates)")


if __name__ == "__main__":
    main()