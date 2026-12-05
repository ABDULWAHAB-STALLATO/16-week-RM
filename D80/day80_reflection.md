# Day 80 - Roadmap reflection and next goals

## Purpose and evidence boundary

This editable document provides a structured reflection on the 16-week,
80-day roadmap. It is based on repository artifacts and the requested curriculum.
Existing code indicates topic coverage, not personal mastery, completion of
every exercise, professional experience or emotional reactions. Fill the personal
sections yourself. The first 60 days use existing folders; their source files
were preserved. Newly generated work has separate execution evidence.

## All 16 weeks: artifact review map

Weeks are mapped to five-day ranges. D1-D15 groups the early exercises, so
its exact internal daily order has not been independently reconstructed.

| Week | Days | Review focus and visible artifacts |
|---|---|---|
| 1 | 1-5 | Python input, variables, conditionals and small scripts in D1-D15 |
| 2 | 6-10 | Functions, collections and file-handling exercises in D1-D15 |
| 3 | 11-15 | OOP, logging, JSON records and revision in D1-D15 |
| 4 | 16-20 | Timestamp logger, NumPy vectors, statistical summaries, scatter and simulations |
| 5 | 21-25 | Pandas, selection/filtering, CSV cleaning, sales summaries and joins |
| 6 | 26-30 | Matplotlib/Seaborn charts, student analysis, dashboards and project packaging |
| 7 | 31-35 | NASA/weather APIs, environment variables, APOD image/log workflows |
| 8 | 36-40 | Streamlit forms, CSV charts, responsive dashboards and dependency files |
| 9 | 41-45 | Text work, Pakistan maps, raster inspection, overlays and geo report packaging |
| 10 | 46-50 | Synthetic PSX-style series, returns, drawdown, candlesticks, backtesting and downloading |
| 11 | 51-55 | Astronomy notes, Astropy, SPICE distances and space analytics |
| 12 | 56-60 | Open MCT CSV telemetry, plugins, polling, real-time views and wrap-up docs |
| 13 | 61-65 | ML concepts, linear/logistic regression, KNN and evaluation/tuning |
| 14 | 66-70 | Trees/forests, XGBoost, SHAP, CV metrics and synthetic EO classification |
| 15 | 71-75 | Streamlit ML, caching/secrets, deployment guide, case study and outreach templates |
| 16 | 76-80 | Capstone, meaningful tests, presentation, portfolio index and reflection |

## Python programming and architecture

Review how functions separate calculation from presentation, how imports avoid
side effects, how exceptions communicate invalid input and how source-relative
paths support portability. Explain one earlier OOP exercise and one new reusable
module. Personal evidence: [name the code you can reproduce and explain].

## Data science and visualization

Review Pandas joins, missing values, NumPy arrays, descriptive statistics and
chart units. In the final lessons distinguish synthetic data from observations,
fit preprocessing only on training data and inspect residuals/confusion matrices
alongside average metrics. Personal observation: [write your own example].

## APIs and automation

Review query parameters, date/schema validation, timeouts, failed responses,
secret configuration, caches and offline fallbacks. Mocked tests establish
local error handling, not uptime or authorization on a live service. Explain
why exceptions containing request URLs must not reveal an API key.

## Financial analytics

Review percentage returns, rolling statistics, annualization assumptions,
running-peak drawdown and the difference between descriptive analysis and a
validated strategy. Earlier Day 46 PSX-style data is synthetic; weekday dates
do not incorporate a verified exchange calendar. Do not infer real-world
profitability or investment suitability from these practice charts.

## Earth Observation and geospatial data

Review vector/raster differences, CRS, transform, band ordering, NoData,
grid alignment and spatial leakage. Day 70 labels are generated, not real
ground truth. A real extension needs sensor/product documentation, cloud
masking and independent spatial or temporal validation.

## Astronomy and Open MCT

Review astronomical coordinates, units and ephemeris provenance before
interpreting earlier Astropy/SPICE outputs. Explain the distinction between
an APOD image, a computed Mars-distance series and simulated temperature
telemetry. Trace the Open MCT provider's metadata, request, subscription and
polling timer. Its history buffer is temporary, not a telemetry database.

## Machine learning

Review regression versus classification, probability thresholds, scaling,
cross-validation, model selection, bias/variance, ensembles and SHAP.
Distinguish coefficients, impurity importance, permutation importance and
SHAP contributions. None alone establishes causation. Report the data source,
split strategy and metric definition with every score. Execution status for
XGBoost and SHAP must be read from the verification report.

## Streamlit, testing, deployment and portfolio

Trace a UI input through validation and the saved pipeline. Explain cache_data
versus cache_resource and when resources are shared. Re-run the tests yourself
and explain an API failure, malformed CSV and model-shape test. A deployment
guide is preparation; personal account setup, publishing and live URL checks
remain separate. Review the case study, slides and source attribution before
making any portfolio claims.

## Self-assessment - complete personally

Rate each area from 1 (need substantial help) to 5 (can implement and explain
independently); leave blank until assessed. For each, attach one code example
and one question that remains open.

| Area | Score 1-5 | Independent evidence | Remaining question |
|---|---|---|---|
| Python/functions/OOP | [ ] | [your example] | [your question] |
| NumPy/Pandas/statistics | [ ] | [your example] | [your question] |
| Visualization | [ ] | [your example] | [your question] |
| APIs/automation/secrets | [ ] | [your example] | [your question] |
| Finance/time series | [ ] | [your example] | [your question] |
| Geospatial/EO | [ ] | [your example] | [your question] |
| Astronomy/Open MCT | [ ] | [your example] | [your question] |
| ML/evaluation/explanations | [ ] | [your example] | [your question] |
| Streamlit/testing/deployment | [ ] | [your example] | [your question] |

My most useful project: [complete yourself].
A problem I solved independently: [complete yourself with evidence].
A limitation I can now explain: [complete yourself].
The next project I choose and why: [complete yourself].

## Remaining gaps to assess

Potential gaps include experiment design, probability/calibration, time-series
validation, data leakage, actual EO ground truth, API monitoring, database/SQL
skills, packaging, typing, CI, security review and deployed application operation.
These are topics to assess, not declarations that you lack or have mastered them.
Review any skipped runtime checks and unresolved historical credential handling.

## Recommended next learning goals

1. Rebuild one small pipeline from a blank file and explain every line; complete
   both exercises in each lesson you choose to present publicly.
2. Learn SQL and connect a small validated dataset to an independently tested
   data workflow. Add a clear schema and data-quality checks.
3. Replace one simulated ML dataset with licensed real observations; set aside
   a defensible holdout, use a baseline and document uncertainty and calibration.
4. For EO, obtain documented imagery plus independent labels and use spatial
   or temporal validation. Compare against the synthetic exercise honestly.
5. Add lightweight CI, dependency review and structured logs without credentials.
   Measure failures rather than merely checking the happy path.
6. Deploy only after local review; personally verify the hosted UI, secrets,
   missing-data behavior and restart workflow, then record the genuine URL.

My next four-week plan: [three measurable outcomes, planned dates and evidence].

## Personal review checklist

- [ ] I have inspected the actual test and notebook execution reports.
- [ ] I can distinguish generated examples from real data in every demo.
- [ ] I have filled in my own assessment without claiming unearned mastery.
- [ ] I can present the capstone independently in three minutes.
- [ ] I have chosen a small, measurable next project.

Summary: use reproducible artifacts as evidence, assess your own understanding
separately, and select next goals based on questions you can state clearly.
