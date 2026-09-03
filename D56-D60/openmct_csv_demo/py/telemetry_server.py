# -*- coding: utf-8 -*-
"""
telemetry_server.py
-------------------
Generates a timestamp/value CSV (the "sensor") AND serves it over HTTP so the
Open MCT CSV adapter (browser-side) can poll it.

Data flow:
    Python generator  -->  telemetry.csv  -->  HTTP :8099/telemetry.csv
                                                    (Open MCT adapter polls this)

Usage:
    python telemetry_server.py                  # default 2s cadence
    python telemetry_server.py --interval 1     # stress test 1s vs 5s
    python telemetry_server.py --port 8099 --csv telemetry.csv

Contract (schema): columns are
    # timestamp,temperature_celsius
Rows are appended live.
"""
import argparse
import csv
import http.server
import os
import random
import socketserver
import threading
import time
from datetime import datetime, timezone

# ---------------------------------------------------------------- generate ----

HEADER = ["timestamp", "temperature_celsius"]


def iso_now():
    """ISO-8601 with UTC + millisecond precision (Open MCT-friendly)."""
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


def append_row(csv_path, temperature):
    """Append one row. `newline=''` avoids blank lines on Windows."""
    timestamp = iso_now()
    with open(csv_path, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, round(temperature, 3)])
    return timestamp


# ------------------------------------------------------------- HTTP server ----

class CSVHandler(http.server.SimpleHTTPRequestHandler):
    """Serves the telemetry.csv file (read-only), CORS-enabled.

    CORS is required: the browser page runs on http://localhost:8080 but polls
    this CSV server on http://localhost:8099 — a different origin. Without an
    ``Access-Control-Allow-Origin`` header the browser blocks the fetch and the
    Open MCT plot would stay empty.
    """

    def __init__(self, *args, **kwargs):
        self.directory = kwargs.pop("static_dir")
        super().__init__(*args, directory=self.directory, **kwargs)

    def end_headers(self):
        # Allow the Open MCT dev origin to read the CSV cross-origin.
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        # Serve as plain text (not downloaded as an attachment).
        self.send_header("Content-Type", "text/csv; charset=utf-8")
        super().end_headers()

    def do_OPTIONS(self):
        """Pre-flight: browsers ask about CORS before the real request."""
        self.send_response(200)
        self.end_headers()

    def log_message(self, fmt, *args):
        # keep the console clean; telemetry polled every few seconds
        pass


def serve(csv_path, port):
    """Start a tiny static server exposing the CSV file."""
    static_dir = os.path.dirname(os.path.abspath(csv_path)) or "."
    handler = lambda *a, **k: CSVHandler(*a, static_dir=static_dir, **k)  # noqa: E731
    httpd = socketserver.ThreadingTCPServer(("", port), handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    print(f"[http] serving {csv_path} -> http://localhost:{port}/{os.path.basename(csv_path)}")
    return httpd


# --------------------------------------------------------------------- main ----

def main():
    parser = argparse.ArgumentParser(description="CSV telemetry generator + server")
    parser.add_argument("--interval", type=float, default=2.0,
                        help="seconds between new samples (default 2.0)")
    parser.add_argument("--port", type=int, default=8099,
                        help="HTTP port to serve the CSV on (default 8099)")
    parser.add_argument("--csv", default="telemetry.csv",
                        help="path of the telemetry CSV to write (default telemetry.csv)")
    args = parser.parse_args()

    # If the file is brand new or empty, seed it with the schema header.
    if not os.path.exists(args.csv) or os.path.getsize(args.csv) == 0:
        with open(args.csv, "w", newline="", encoding="utf-8") as f:
            f.write("# timestamp,temperature_celsius\n")
            csv.writer(f).writerow(HEADER)
        print(f"[init] created {args.csv} with schema header")
    else:
        print(f"[init] appending to existing {args.csv}")

    serve(args.csv, args.port)
    print(f"[gen ] writing a sample every {args.interval}s (Ctrl+C to stop)")

    try:
        while True:
            # temperature drifting around 25 with slow noise: easier to eyeball a
            # realtime plot than pure uniform noise.
            temperature = 25 + 3 * random.uniform(-1, 1)
            append_row(args.csv, temperature)
            time.sleep(args.interval)
    except KeyboardInterrupt:
        print("\n[stop] generator stopped")


if __name__ == "__main__":
    main()