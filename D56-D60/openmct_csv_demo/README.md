# Open MCT CSV Telemetry Demo

Consolidates Days 56–60: feed **live temperature data** from a small Python
generator into **NASA's Open MCT** mission-control dashboard and watch it plot
in realtime — no manual charting code.

```
Python telemetry_server.py  ──writes──▶  telemetry.csv  ──serves :8099──▶  Open MCT CSV adapter  ──polls──▶  Plot / Table view
```

## What this is

- A Python "sensor" that appends a `timestamp,temperature_celsius` row every
  few seconds and serves the CSV over HTTP (port 8099, CORS-enabled).
- A tiny Open MCT plugin (`csv-telemetry`) that registers:
  - a **custom object type** named *CSV Temperature* (appears in the Create menu), and
  - a **telemetry provider** that polls the CSV and feeds it to Open MCT,
    so any Plot / Table pointed at the object updates live with zero chart code.

## Setup instructions

### 1. Node version (picky — pin 22.x LTS)

```powershell
node --version   # want v22.x (this repo was tested on 22.21.1)
```

If you don't have 22, use `nvm` (see troubleshooting). Open MCT 4.x is not
happily compatible with newer major Node versions — a cryptic `npm install`
failure usually means the wrong Node.

### 2. Install & start Open MCT

```powershell
git clone https://github.com/nasa/openmct.git
cd openmct
npm install        # first time only
npm start          # webpack dev server on http://localhost:8080
```

### 3. Enable the CSV plugin

This demo adds a self-contained plugin (no ES-module build step needed). It is
already wired up:

- `openmct/example/csv-telemetry/csv-telemetry.js` — the plugin (IIFE that
  auto-installs into the running `openmct` global).
- `openmct/index.html` — a `<script defer src="csv-telemetry/csv-telemetry.js">`
  tag loads it after the Open MCT UMD bundle.
- `openmct/.webpack/webpack.common.mjs` — a `CopyWebpackPlugin` entry copies the
  plugin into `dist/` so the dev server can serve it.

After **editing any of those**, restart `npm start` (the copy plugin and the
script tag are read at build time, not hot-reloaded).

### 4. Run the Python telemetry generator

PowerShell, from `D56-D60/openmct_csv_demo`:

```powershell
python py/telemetry_server.py --interval 2
```

It writes `telemetry.csv` (one row every 2s) and serves it on
`http://localhost:8099/telemetry.csv`.

### 5. See it live

1. Open `http://localhost:8080`.
2. In the **Create** menu pick **CSV Temperature** (a My Items -> new object).
3. Open that object — you'll see data. Add a **Plot** view and switch the
   conductor to **Realtime** (a few-seconds lookback) to watch it stream.
4. Try `--interval 1` vs `--interval 5` to stress-test polling cadence.

## Common errors

| Symptom | Cause / fix |
| --- | --- |
| `npm install` fails cryptically | Wrong Node major version. Pin 22 LTS with `nvm install 22 && nvm use 22`, then `rm -rf node_modules && npm install`. |
| Port 8080 already in use | Kill the process (`Get-NetTCPConnection -LocalPort 8080`) or change the dev port in `.webpack/webpack.dev.mjs`. |
| Plugin not in the Create menu | `openmct.install(...)` not called, or you edited files and didn't restart `npm start`. Also confirm the script tag loads after the UMD bundle. |
| Plot shows nothing / stale | Python server not running or CORS missing. Re-add `Access-Control-Allow-Origin` (see `py/telemetry_server.py`). |

## Project layout

```
D56-D60/openmct_csv_demo/
├── py/telemetry_server.py   <- Python generator + HTTP server (the "sensor")
├── js/CSVTelemetryProvider.js, js/plugin.js
│                             <- ES-module reference copies of the plugin
├── docs/troubleshooting.md  <- extended gotchas & notes
└── telemetry.csv            <- generated live data (gitignored)

openmct/example/csv-telemetry/csv-telemetry.js   <- the actual deployed plugin
```

## Architecture diagram

```
       ┌──────────────────  Python  ──────────────────┐
       │  telemetry_server.py                         │
       │    every N s: append row to telemetry.csv    │
       │    serve telemetry.csv over HTTP :8099 (CORS)│
       └──────────────────────┬──────────────────────┘
                              │  fetch /telemetry.csv (poll)
                              ▼
       ┌──────────── Open MCT CSV adapter ────────────┐
       │  parse rows -> {timestamp, value}            │
       │  persistence: lastRowIndex (no reprocessing) │
       │  historical request() + realtime subscribe() │
       └──────────────────────┬──────────────────────┘
                              ▼
                       Plot / Table views
                       (realtime, no chart code)
```

## Next steps

- Add a second telemetry column (pressure, humidity) and give the metadata
  provider more range series.
- Replace polling with a **push** channel (WebSocket/SSE) for lower latency.
- Load historical buffer from the whole CSV instead of an in-memory cache.
- Add a CouchDB or local JSON persistence so the object survives a refresh.
