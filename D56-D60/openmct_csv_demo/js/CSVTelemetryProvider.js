/*****************************************************************************
 * CSVTelemetryAdapter.js
 *
 * A minimal Open MCT telemetry provider that polls a temperature CSV served
 * over HTTP and emits the rows as {timestamp, value} telemetry points.
 *
 * Concepts exercised:
 *   - Polling      : fetch the CSV every `pollIntervalMs` looking for new rows
 *   - Persistence  : `lastRowIndex` tracks how many rows we've already emitted
 *                    so past data is never reprocessed as "new"
 *   - Historical   : `request()` loads buffered data once when a chart opens
 *   - Realtime     : `subscribe()` streams new points as the file grows
 *
 * The CSV contract (columns): timestamp,temperature_celsius
 *****************************************************************************/

export default class CSVTelemetryProvider {
  constructor(url, pollIntervalMs = 5000) {
    this.url = url;
    this.pollIntervalMs = pollIntervalMs;
    this.lastRowIndex = 0; // "persistence" — how many rows we've consumed
    this.subscriptions = []; // { callback } pairs to notify on new data
    this.rows = []; // cached parsed rows (historical buffer)
    this.rawJson = ''; // used to detect changes without re-parsing on every poll
    this.timer = null;
  }

  // ------------------------------------------------------------------ utils

  parseCsv(text) {
    // Very small parser on purpose; a real system would use a proper CSV lib.
    const lines = text.split(/\r?\n/).filter((l) => l.trim().length > 0);
    const out = [];
    for (const line of lines) {
      if (line.startsWith('#') || line.startsWith('timestamp')) {
        continue; // skip schema comments and header
      }
      const [timestamp, valueStr] = line.split(',');
      const value = Number(valueStr);
      if (Number.isFinite(value)) {
        out.push({ timestamp: Date.parse(timestamp), value });
      }
    }
    return out;
  }

  // --------------------------------------------------------------- polling

  async poll() {
    try {
      const res = await fetch(this.url);
      if (!res.ok) {
        return;
      }
      const text = await res.text();

      // Skip work if the file hasn't changed since the last poll.
      if (text === this.rawJson) {
        return;
      }
      this.rawJson = text;

      const fresh = this.parseCsv(text);
      this.rows = fresh;

      // Only emit rows that are new since our last read (persistence).
      let i = Math.max(0, this.lastRowIndex);
      for (; i < fresh.length; i += 1) {
        const point = fresh[i];
        this.subscriptions.forEach(({ callback }) => callback(point));
      }
      // Remember where we caught up to so old rows aren't replayed.
      this.lastRowIndex = Math.max(this.lastRowIndex, fresh.length);
    } catch (err) {
      // The CSV server may be briefly down (e.g. restarted). Try again next poll.
      // console.warn('[CSV] poll failed:', err.message);
    }
  }

  start() {
    if (this.timer === null) {
      this.timer = setInterval(() => this.poll(), this.pollIntervalMs);
    }
  }

  stop() {
    if (this.timer !== null) {
      clearInterval(this.timer);
      this.timer = null;
    }
  }

  // ---------------------------------------------------------- Open MCT API

  isSupported(domainObject) {
    return domainObject.type === 'csv-telemetry';
  }

  canProvideTelemetry(domainObject) {
    return this.isSupported(domainObject);
  }

  // Provide the "schema": which keys exist and how to format/plot them.
  getMetadata(domainObject) {
    return {
      values: [
        {
          key: 'timestamp',
          name: 'Time',
          format: 'utc',
          source: 'timestamp',
          hints: { domain: 1 }
        },
        {
          key: 'value',
          name: 'Temperature',
          unit: 'celsius',
          format: 'float',
          hints: { range: 1 }
        }
      ]
    };
  }

  supportsMetadata(domainObject) {
    return this.isSupported(domainObject);
  }

  // Historical load: return previously buffered rows, clamped to the request.
  request(domainObject, request) {
    const start = request && request.start;
    const end = request && request.end;
    return Promise.resolve(
      this.rows.filter(
        (d) => (start === undefined || d.timestamp >= start) && (end === undefined || d.timestamp <= end)
      )
    );
  }

  supportsRequest(domainObject) {
    return this.isSupported(domainObject);
  }

  // Realtime: register a callback, start polling, return an unsubscribe fn.
  subscribe(domainObject, callback, options) {
    const entry = { callback };
    this.subscriptions.push(entry);
    this.start();
    return () => {
      const idx = this.subscriptions.indexOf(entry);
      if (idx !== -1) {
        this.subscriptions.splice(idx, 1);
      }
      if (this.subscriptions.length === 0) {
        this.stop();
      }
    };
  }

  supportsSubscribe(domainObject) {
    return this.isSupported(domainObject);
  }
}