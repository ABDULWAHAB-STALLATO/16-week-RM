# Open MCT CSV Demo — Troubleshooting & Notes

## Node version mismatch (the #1 Open MCT gotcha)

Open MCT's build is picky about the Node major version. With Node > 22 (or < 18)
`npm install` / `npm start` can fail with compiler or OpenSSL errors that are
hard to read.

**Fix — pin 22 LTS with nvm (Windows):**

```powershell
nvm install 22
nvm use 22
node --version        # v22.x
rm -rf node_modules    # (PowerShell: Remove-Item -Recurse -Force node_modules)
npm install
npm start
```

> Note: this repo's clone is already on Node 22.21.1, so you should not hit
> this unless you switch toolchains.

## Port 8080 already in use

Another Open MCT / webpack instance is probably running.

```powershell
Get-NetTCPConnection -LocalPort 8080 -State Listen
# note the OwningProcess PID, then:
Stop-Process -Id <PID> -Force
```

Or change the dev-server port in `.webpack/webpack.dev.mjs` (add
`port: 8090` under `devServer`).

## Plugin not showing in the Create menu

Check, in order:

1. **`openmct.install(...)` is actually called.** In this demo the plugin is
   self-installing: it reads the global `openmct` inside an IIFE and calls
   `openmct.install(...)`. If that line is missing, the type never registers.
2. **The script loads AFTER `openmct.js`.** The IIFE needs the global `openmct`
   to exist. The `<script defer ...>` tag must come after the UMD bundle tag.
3. **You restarted `npm start`.** The `CopyWebpackPlugin` and the `index.html`
   script tag are evaluated at build time; they are **not** hot-reloaded. Edit →
   restart.
4. Confirm in the browser console that you see:
   `[csv-telemetry] plugin installed (poll every 5s, ...)`

## Plot shows no data / goes stale

The chain is `Python -> CSV (HTTP :8099) -> adapter fetch -> Open MCT`. A gap at
any link kills the plot.

### a) Python server not running / wrong port

Poll the endpoint:

```powershell
Invoke-WebRequest -Uri http://localhost:8099/telemetry.csv
```

Expect `200` with a growing body. If it fails, start the generator:

```powershell
python py/telemetry_server.py --interval 2
```

### b) CORS (the sneaky one)

The browser page lives on `http://localhost:8080` but polls
`http://localhost:8099` — **a different origin**. Without
`Access-Control-Allow-Origin` the browser silently blocks the fetch and the
plot stays empty (console shows "Failed to fetch").

The Python server now sends:

```http
Access-Control-Allow-Origin: *
```

Verify with an `Origin` header request (see `py/telemetry_server.py` for the
handler). If you ever move the CSV to another host, this is the first thing to
re-add.

### c) Realtime vs fixed time bounds

Open MCT only asks for data inside the active time bounds. Use the **Realtime**
conductor preset (a short lookback like "1 Minute") or data "now" appears to be
missing in Fixed mode.

## Polling interval stress test (Day 59)

- `--interval 1` → rows every 1s. Adapter polling every 5s still only picks up
  batches every 5s, so the plot updates at the poll rate, not the write rate.
- The **adapter** poll interval is hard-set in `csv-telemetry.js`
  (`pollIntervalMs`) — lowering it to ~1000ms makes updates smoother but adds 1
  HTTP request/sec. Trade-off: latency vs. load.

## Anatomy of the working plugin

```
openmct/example/csv-telemetry/csv-telemetry.js
├── class CSVTelemetryProvider
│     ├── parseCsv()            text -> [{timestamp, value}]
│     ├── poll()                fetch -> parse -> emit ONLY new rows
│     ├── request()             historical load (returns buffered rows)
│     └── subscribe()           realtime: push rows, returns unsubscribe
├── CSVTelemetryPlugin(config)  factory -> install(openmct)
│     ├── openmct.types.addType('csv-telemetry', {...})   # Day 57
│     └── openmct.telemetry.addProvider(provider)          # Day 58
└── auto-install IIFE            reads global `openmct`
```

## Design choices worth knowing

- **Persistence** is `lastRowIndex` — the count of rows already emitted. On
  each poll, rows at/after that index are new; older rows are never replayed as
  "realtime" points. This is the CSV version of "keep reading from the last
  offset".
- **Historical buffer** is the in-memory `rows` array. A real system would cap
  it (e.g. keep last 10k points) to bound memory — see "buffer limits" in the
  Day 59 notes.
- **Polling vs push:** polling is simplest for a file, but a WebSocket/SSE feed
  would be lower-latency and the provider would just swap `subscribe()`.
