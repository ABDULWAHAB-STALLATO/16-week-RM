# Space, Finance & AI Analytics Dashboard

An implemented student capstone with independent NASA, finance, ML and optional
EO modules. Starts offline; it does not connect astronomy to market movements.

## Run from repository root

```powershell
.\.venv-roadmap\Scripts\python.exe -m pip install -r requirements.txt
.\.venv-roadmap\Scripts\python.exe D71/train_model.py
.\.venv-roadmap\Scripts\python.exe -m streamlit run D76/capstone/app.py
```

The app can also train the small model automatically when the trusted local
artifact is absent. Model files are ignored by Git. To deliberately retrain,
run `D71/train_model.py`; use Day 72's cache reset or restart Streamlit afterward.
Never load joblib/pickle files from untrusted sources. Rebuild artifacts after
dependency changes.

## Modules and data flow

```text
NASA API or generated example -> nasa.py -> NASA view
Day 46 CSV or user upload -> psx.py -> validated returns/MA/volatility/drawdown
Synthetic house data -> CV selection -> saved pipeline -> ml.py -> validated prediction
Day 70 synthetic map + metrics -> earth.py -> optional EO view
```

`modules/` selects views; `roadmap_utils/` contains the independently testable
API, validation, finance, data generation and training functions. `ui.py` contains
caching and presentation. Paths are resolved from source files, not hardcoded
drive names. Keep the repository layout when deploying; the capstone uses the
root shared package and Day 46 CSV.

## Sources, validation and fallbacks

- NASA: date validation, HTTP timeout, schema checks and explicit offline status.
  Offline uses a generated star field, not a cached copyrighted APOD photograph.
  Add `NASA_API_KEY` in root `.streamlit/secrets.toml` or the environment; see the
  example configuration. The key is never rendered or logged.
- PSX: bundled Day 46 **synthetic** CSV; upload actual historical data only when
  you have appropriate source/reuse rights. The app labels uploads as unverified.
  Cleaning removes invalid dates, nonpositive/nonfinite prices and duplicate dates.
- ML: synthetic house prices in arbitrary currency units. Input ranges match
  the training generator. Training-fold RMSE chooses between linear regression
  and a random forest, then the held-out test is evaluated once.
- EO: execute Day 70 for synthetic imagery, labels, map and metrics. If missing,
  the app gives instructions without failing.

## Verification and independent practice

Run `python D77/day77_tests.py --dry-run` for an offline functional check,
then `python -m pytest D77/day77_tests.py`. Full execution evidence lives in
`roadmap_reports/`. External NASA access, browser screenshots and hosting are
separate manual checks; local tests do not claim those occurred.

1. Extend the finance module with a second moving average and test invalid windows.
2. Add a validation test for a new ML input without changing the NASA module.

Summary: small services, explicit provenance and reproducible evaluation make
the dashboard easier to test, explain and maintain. See Day 73 for deployment,
Day 74 for the measured case study and Day 78 for presentation notes.
