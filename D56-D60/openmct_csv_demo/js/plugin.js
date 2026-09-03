/*****************************************************************************
 * plugin.js
 *
 * Registers a custom "CSV Temperature" object type (Day 57) and a CSV
 * telemetry adapter (Day 58) as an Open MCT plugin.
 *
 * Once installed this gives you:
 *   - a new creatable object in the Create menu ("CSV Temperature")
 *   - a telemetry provider so that object renders in Plot / Table views
 *
 * Day 57 concept: a plugin is just a function returning `install(openmct)`.
 *****************************************************************************/

import CSVTelemetryProvider from './CSVTelemetryProvider.js';

/**
 * Factory for the CSV telemetry plugin.
 * @param {Object} [config]
 * @param {string} [config.url] Where the CSV lives (defaults to the local
 *   Python telemetry server). Override if you serve the CSV elsewhere.
 * @param {number} [config.pollIntervalMs] How often to poll for new rows.
 *   Try 1000 (1s) vs 5000 (5s) in the Day 59 stress test.
 */
export default function CSVTelemetryPlugin(config = {}) {
  return function install(openmct) {
    const url = config.url || 'http://localhost:8099/telemetry.csv';
    const pollIntervalMs = config.pollIntervalMs || 5000;

    // ---- Day 57: define a tiny custom object type (appears in Create menu)
    openmct.types.addType('csv-telemetry', {
      name: 'CSV Temperature',
      description:
        'Temperature telemetry read live from a CSV served by the Python telemetry server.',
      cssClass: 'icon-telemetry',
      creatable: true,
      initialize: function (object) {
        object.telemetry = {
          url: url,
          pollIntervalMs: pollIntervalMs
        };
      }
    });

    // ---- Day 58: register the provider (metadata + data) for that type
    const provider = new CSVTelemetryProvider(url, pollIntervalMs);
    openmct.telemetry.addProvider(provider);
  };
}