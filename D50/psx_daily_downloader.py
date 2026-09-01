"""
Day 50 - Automation: psx_daily_downloader.py
--------------------------------------------
Reuses the Day 35 hardening skeleton (NASA APOD downloader) but pointed
at market data and upgraded for unattended daily runs:

    fetch     -> pull OHLCV for a symbol from a free public finance API
    save      -> write to a DATED filename (symbol_YYYY-MM-DD.csv)
    log       -> rotating logfile (RotatingFileHandler caps its size)
    retry     -> exponential backoff on transient failures
    dry-run   -> --dry-run logs what WOULD happen without writing files
    schedule  -> optional schedule.every().day.at("18:00").do(...) loop

PSX (Pakistan Stock Exchange) has no official free CSV API, so this
exercise pulls daily OHLCV from Yahoo Finance's public chart API (the
yfinance-style approach) for a configurable symbol. Structure, logging,
retry and dry-run are the point.
"""

import argparse
import logging
import time
from datetime import datetime
from pathlib import Path

# schedule is imported lazily (only needed with --schedule) so that
# - dry-run and one-shot runs never require a scheduler dependency.
import requests
from logging.handlers import RotatingFileHandler

# ------------------------------------------------------------------
# CONFIG (paths always built from __file__ so the script is portable)
# ------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
LOG_FILE = BASE_DIR / "psx_downloader.log"

# Yahoo Finance chart API (yfinance-style, no API key). It returns JSON,
# which we pivot into the same Date/Open/High/Low/Close/Volume CSV shape
# the analysis days (46-49) expect. A browser User-Agent keeps Yahoo happy.
CHART_URL = "https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
CHART_PARAMS = {
    "range": "2y",
    "interval": "1d",
}
HEADERS = {"User-Agent": "Mozilla/5.0"}  # some free endpoints require it

# ------------------------------------------------------------------
# LOGGING SETUP (with rotation - one giant file is never allowed)
# ------------------------------------------------------------------
_handler = RotatingFileHandler(LOG_FILE, maxBytes=1_000_000, backupCount=3)
_handler.setFormatter(logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s"
))
_logger = logging.getLogger("psx_downloader")
_logger.setLevel(logging.INFO)
_logger.addHandler(_handler)

# ------------------------------------------------------------------
# HELPERS
# ------------------------------------------------------------------

def dated_filename(prefix, ext="csv"):
    """e.g. dated_filename('kse100') -> 'kse100_2026-09-01.csv'"""
    today = datetime.now().strftime("%Y-%m-%d")
    return f"{prefix}_{today}.{ext}"


def fetch_csv(symbol):
    """Return daily OHLCV as CSV text for the symbol, or raise on failure."""
    url = CHART_URL.format(symbol=symbol)
    _logger.info("Requesting %s (range=%s)", url, CHART_PARAMS["range"])
    resp = requests.get(url, params=CHART_PARAMS, headers=HEADERS, timeout=15)
    resp.raise_for_status()                     # 4xx/5xx -> exception

    data = resp.json()
    result = data["chart"].get("result")
    if not result:
        raise ValueError(f"No chart data returned for {symbol}")

    ts = result[0]["timestamp"]
    quote = result[0]["indicators"]["quote"][0]

    rows = []
    for i, t in enumerate(ts):
        try:
            o, h, l, c = (quote[k][i] for k in ("open", "high", "low", "close"))
        except TypeError:
            continue                            # a null bar (holiday gap)
        v = quote["volume"][i] or 0
        if c is None:
            continue
        day = datetime.utcfromtimestamp(t).strftime("%Y-%m-%d")
        rows.append(f"{day},{o},{h},{l},{c},{v}")

    if not rows:
        raise ValueError(f"No valid OHLCV bars for {symbol}")

    header = "Date,Open,High,Low,Close,Volume"
    return "\n".join([header] + rows)


def download_with_retry(fetch_fn, retries=3):
    """Call fetch_fn up to `retries` times with exponential backoff."""
    for attempt in range(1, retries + 1):
        try:
            return fetch_fn()
        except Exception as e:
            _logger.warning("Attempt %d/%d failed: %s", attempt, retries, e)
            if attempt < retries:
                time.sleep(2 ** (attempt - 1))   # 1s, 2s, 4s...
    raise RuntimeError(f"All {retries} download attempts failed")


# ------------------------------------------------------------------
# MAIN WORKFLOW
# ------------------------------------------------------------------

def run_daily_download(symbol, dry_run=False):
    """One full pipeline run. With dry_run=True we only log the plan."""

    target_name = dated_filename(symbol)
    target_path = DATA_DIR / target_name

    _logger.info("run started: symbol=%s dry_run=%s", symbol, dry_run)

    if dry_run:
        # Log the plan WITHOUT touching the network or the filesystem.
        _logger.info("[DRY-RUN] would fetch %s from %s",
                     symbol, CHART_URL.format(symbol=symbol))
        _logger.info("[DRY-RUN] would save %s rows to %s",
                     "(n/a)", target_path)
        print(f"[DRY-RUN] Would fetch {symbol} -> {target_name}")
        print("[DRY-RUN] No network call, no file written. Safe test.")
        return True

    # Real path: fetch with retry, then persist.
    csv_text = download_with_retry(lambda: fetch_csv(symbol))

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(target_path, "w", encoding="utf-8") as f:
        f.write(csv_text + "\n")

    _logger.info("saved %s (%d bytes)", target_path, len(csv_text.encode("utf-8")))
    print(f"Saved {target_path} ({len(csv_text.splitlines())} rows)")
    return True


def main():
    parser = argparse.ArgumentParser(
        description="Daily PSX-market CSV downloader (Yahoo Finance API)."
    )
    parser.add_argument("--symbol", default="^KSE",
                        help="symbol to download (default: ^KSE / KSE-100)")
    parser.add_argument("--dry-run", action="store_true",
                        help="log what would happen, write nothing, no network")
    parser.add_argument("--schedule", action="store_true",
                        help="run once now, then every day at 18:00 (loop)")
    args = parser.parse_args()

    # --- one-shot (default): run immediately and exit ---
    run_daily_download(args.symbol, dry_run=args.dry_run)

    # --- optional scheduled loop ---
    if args.schedule:
        import schedule
        schedule.every().day.at("18:00").do(
            run_daily_download, args.symbol, False
        )
        _logger.info("scheduler armed: next daily run at 18:00")
        print("Scheduler armed - runs once now and daily at 18:00. Ctrl+C to stop.")
        while True:
            schedule.run_pending()
            time.sleep(60)


if __name__ == "__main__":
    main()
