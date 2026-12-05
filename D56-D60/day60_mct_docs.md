# Day 60 - Open MCT wrap-up

This document describes the checked-in local implementation, inspected on
2026-12-05. The temperature values are simulated. No mission telemetry or
production deployment is claimed.

## Installation and Node.js

The local `openmct/package.json` identifies version `4.1.0-next`, requires
Node `>=18.14.2 <23`, and defines `npm start` as the webpack dev server.
Node `v22.21.1` and npm `10.9.4` were detected. `.nvmrc` says `lts/*`, which
can resolve beyond this checkout's supported range: use Node 22 for this checkout.

From the repository root, in terminal 1:

```powershell
cd openmct
npm.cmd ci   # only if dependencies need installing; node_modules already exists here
npm.cmd start
```

`npm.cmd` avoids a Windows PowerShell script-execution-policy error from
`npm.ps1`; changing the system execution policy is unnecessary.
In terminal 2, from the repository root:

```powershell
cd D56-D60/openmct_csv_demo
python py/telemetry_server.py --interval 2 --port 8099
```

Open `http://localhost:8080` and check
`http://localhost:8099/telemetry.csv`. Stop each process with Ctrl+C.
The Python server needs only the standard library. It serves the CSV's
directory, so keep that directory limited to this local demonstration.

## Structure and actual wiring

| Path | Purpose |
|---|---|
| `openmct_csv_demo/py/telemetry_server.py` | Append UTC ISO timestamps and simulated Celsius temperatures; serve CSV with CORS on 8099 |
| `openmct_csv_demo/js/plugin.js` | ES-module reference plugin factory |
| `openmct_csv_demo/js/CSVTelemetryProvider.js` | ES-module reference provider |
| `../openmct/example/csv-telemetry/csv-telemetry.js` (relative to repository root: `openmct/...`) | Actual browser-loaded, self-installing plugin |
| `openmct/index.html` (repository root) | Loads the browser plugin with a deferred script tag |
| `openmct/.webpack/webpack.common.mjs` | Copies example assets for the dev build |

The `openmct` directory is recorded as a Git gitlink, but this repository has
no `.gitmodules` entry. A fresh clone may therefore lack its source and the
custom integration. Do not assume `git submodule update` works. Preserve this
local checkout; manually clone the upstream repository into a separate directory
and recreate/review the small integration if building on another machine.
Upstream: https://github.com/nasa/openmct (Apache-2.0; inspect its LICENSE).

## Plugins, object models and telemetry adapters

A plugin is a function receiving `openmct`. It calls `types.addType` to register
`csv-telemetry`, shown as **CSV Temperature** in Create. `initialize` writes a
`telemetry` configuration containing URL and polling interval to the domain
object. The provider is constructed with plugin-level settings: editing an
individual object's URL does not currently reconfigure that provider.

Metadata describes `timestamp` as the UTC time domain and `value` as the numeric
temperature range. The CSV contract is `timestamp,temperature_celsius`; the
adapter converts rows to `{timestamp, value}`. `supportsRequest` and
`supportsSubscribe` accept only this object type.

```text
Python simulated sensor -> telemetry.csv -> HTTP :8099
                                              |
                                 browser polls every 5 seconds
                                              v
                            CSV provider -> Open MCT plot/table
```

## Real-time visualization and polling

Create **CSV Temperature** under My Items. Select a plot or table view and put
the time conductor in real-time mode with a recent lookback. The Python generator
defaults to a two-second write cadence; the installed adapter polls every five
seconds. Several new rows can arrive in one poll.

`subscribe()` registers a callback, starts a timer, and returns an unsubscribe
function. The timer stops when the last subscription is removed. `lastRowIndex`
avoids replaying previously seen rows during this browser session. `request()`
filters an in-memory buffer by start/end time; it does not fetch CSV history
independently. The first poll happens on the timer, so a new view can initially
be empty. This is polling, not a WebSocket stream.

## Troubleshooting and limitations

| Symptom | Check |
|---|---|
| `npm.ps1` blocked | Use `npm.cmd` |
| No CSV object in Create | Confirm plugin script loads after `dist/openmct.js`; inspect browser console and restart webpack after wiring changes |
| Empty plot | Start Python server, inspect CSV URL, allow a polling interval, check conductor time bounds and CORS |
| Stale after CSV truncation | Reload page: `lastRowIndex` does not reset automatically when a file shrinks |
| Port occupied | Inspect `Get-NetTCPConnection -LocalPort 8080,8099`; stop only a process you recognize or choose another port and update provider URL |
| Invalid rows | Parser checks numeric value but does not validate parsed timestamps; the parser supports only the simple two-column contract |

The entire CSV is fetched on every poll; memory/file size grows. Errors are
silently retried on the next poll. No durable server-side telemetry database,
authentication, request timeout, or push transport is implemented. The UI's
LocalStorage plugin stores user objects, not a durable telemetry archive.
Browser playback and current live operation have not been re-verified here.

## Verification, independent practice and summary

Verify that the CSV grows, timestamps are UTC, new points appear after a poll,
and leaving the view removes the subscription. Record observed cadence rather
than assuming it matches the generator interval.

1. On a copy of the plugin, validate timestamps with `Number.isFinite(Date.parse(...))`.
2. Design a reset rule when the incoming CSV has fewer rows than `lastRowIndex`.

You should be able to trace a simulated sensor row through HTTP, the telemetry
schema and a view, and explain the difference between object persistence and
the provider's temporary history buffer.
