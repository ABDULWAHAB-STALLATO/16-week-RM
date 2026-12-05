# Day 74 - Case study: Space, Finance & AI Analytics Dashboard

## Project overview

This case study describes the implemented local Python capstone in
`D76/capstone`. It brings three independent subject areas into one Streamlit
interface: NASA astronomy content, descriptive PSX-style price analytics and
an introductory house-price ML lab. An optional view displays Day 70's synthetic
land-cover exercise. It is a student portfolio implementation, not a production
financial or scientific decision system. Hosting and live NASA access have not
been verified during the offline checks.

## Problem and objectives

A collection of separate practice scripts can be difficult to demonstrate
reproducibly. The project organizes them into a readable app with reusable
functions, explicit provenance, input validation and an offline path. Objectives
are to preserve earlier work, show independent modules, retain preprocessing
with model inference, measure held-out performance, and verify failure handling.
The dashboard makes no causal claim relating space events to stock prices.

## Technologies and architecture

Python, NumPy and Pandas support preparation; scikit-learn provides pipelines,
cross-validation and estimators; Matplotlib creates reviewable figures;
Streamlit provides the UI; requests handles bounded HTTP access; joblib saves
trusted local models; Rasterio supports the optional land-cover exercise;
pytest checks service behavior. SHAP and XGBoost are separate lessons, not
mandatory runtime dependencies for the capstone.

`app.py` selects a view in `modules/`. `roadmap_utils/nasa.py` owns date/schema
validation and API fallback; `finance.py` cleans CSVs and computes returns,
moving averages, volatility and drawdown; `ml.py` generates a reproducible
training workflow and validates named input columns; `ui.py` presents data and
owns Streamlit caches. These small modules avoid a large framework or hidden
cross-domain coupling.

![Generated architecture diagram](../D76/outputs/architecture.png)

## Data preparation and provenance

The default finance data is the existing Day 46 synthetic KSE-100-style CSV,
generated with seed 42. It contains 782
valid observations in the verified dry run. Weekday dates are not a verified
PSX trading calendar. User uploads require Date and Close columns and are
explicitly labeled unverified in the interface.

The ML dataset consists of 400 simulated houses with area, bedrooms and age.
Prices are arbitrary currency units, not local market valuations. The model
uses 320 training rows and 80 held-out test rows. The optional EO raster is
64 by 64 synthetic pixels with four idealized spectral bands and labels.
NASA offline content is a generated star field, not a copied APOD photograph.
See `DATA_SOURCES.md` for sources, license notes and reuse limitations.

## Implementation and data flow

1. Resolve data paths from source-file locations so moving the repository does
   not depend on a particular drive name or working directory.
2. Clean prices by removing invalid dates, nonfinite/nonpositive closes and
   duplicate dates; sort before calculating percentage changes.
3. Compare linear regression and random forest using the same five training
   folds and RMSE scoring. Select the winner before evaluating the held-out test.
4. Save the complete imputer/estimator pipeline with the exact feature order.
   Validate ranges, missingness and named columns before predicting.
5. Use bounded NASA requests with schema checks; any handled failure yields an
   explicit offline source/status. Never echo exception URLs containing keys.
6. Present independent modules, clear data labels, model metrics and charts.

![Generated finance analytics; synthetic observations](../D76/outputs/finance_dashboard.png)

## Verified results

The executed house-price workflow selected **Linear regression**
using training CV. Held-out RMSE was **16,872.49 arbitrary currency units** and
R² was **0.9798**. These scores measure this synthetic data-generating process,
not real property appraisal accuracy. Source values are in
`D76/outputs/ml_metrics.json` and the notebook's actual outputs.

Automated checks: 47 tests, 0 failures/errors (see roadmap_reports/pytest.xml).
The dry run checked offline NASA behavior, finance calculations and one-row
prediction output. Notebook execution method: Sequential plain Python; not Jupyter kernel verification.
Successfully executed notebooks in this verification: 9.
Skipped lessons: D67/day67_xgboost.ipynb: Missing dependency: xgboost, D68/day68_shap.ipynb: Missing dependency: shap.
Streamlit check status: skipped.

![Generated ML importance plot; association is not causation](../D76/outputs/ml_importance.png)

## Earth Observation extension

The optional map uses northern training pixels and southern validation pixels,
separated by an eight-row buffer. Its measured synthetic validation accuracy is
0.9938616071428571. CRS, affine transform, dimensions and
NoData are preserved in the classified GeoTIFF. Easily separated simulated
spectral signatures can yield near-perfect scores and do not establish real
remote-sensing performance.

![Generated educational land-cover simulation](../D70/outputs/landcover_map.png)

## Limitations and future improvements

The app has no verified public deployment, production monitoring, authentication,
or load testing. Live NASA behavior is covered by mocked errors and success
responses, not a claimed live fetch. Model artifacts should be regenerated
when dependencies change. Cache resources are shared and treated as read-only.
Synthetic finance, housing and EO datasets limit external validity. Add actual
licensed data, independently collected EO labels, time/spatial holdouts, API
observability without secrets, and a reviewed deployment before making stronger
claims. Review the historical tracked environment files before publication.

## Reproduce and review independently

Run the capstone notebook, `python D71/train_model.py`,
`python D77/day77_tests.py --dry-run`, and
`python -m pytest D77/day77_tests.py`. Start the UI with
`python -m streamlit run D76/capstone/app.py`. Full dependencies and exact local
evidence are in the requirements and roadmap reports. No Git commit or publishing
operation is included.

Practice: explain a failing input from the tests, then trace a prediction through
the saved pipeline. Write your own assessment of what you can explain without
the generated notes. Summary: evidence, reproducibility and honest limitations
make a learning project reviewable.
