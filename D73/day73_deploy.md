# Day 73 - Streamlit deployment guide

Status: prepared for local review; **not deployed**. Live URL: `[add after verified
deployment]`. Browser screenshots: `[capture your actual app after running it]`.

## 1. Prepare a clean repository

Keep `D76/capstone`, `roadmap_utils`, the Day 46 CSV and optional Day 70 PNG/JSON
in their current relative locations. The app discovers the root through its
own file location. Root `requirements.txt` supports all lessons; the adjacent
`D76/capstone/requirements.txt` is a smaller runtime-only dependency list.
No model binary is needed in Git: the app recreates it from the deterministic
training function when absent.

Review `.gitignore`, `DATA_SOURCES.md` and `roadmap_reports/secret_audit.json`.
Two historical `.env` files were tracked before this task. Adding ignore rules
does not remove tracked secrets or erase history. Review them privately; rotate
any real exposed credentials before publishing. If you choose to stop tracking
them while keeping local copies, run the commands below yourself:

```powershell
git rm --cached -- D33/.env 'D35 REV/.env'
```

This does not remove old versions from Git history. Plan any history cleanup
separately with repository collaborators. No Git history was changed here.

The existing `openmct` gitlink has no `.gitmodules` mapping. It is unnecessary
for this Streamlit app; do not spend deployment effort installing Node or
Open MCT. A fresh repository checkout still needs the committed Python files
and bundled Day 46 CSV.

## 2. Reproducible local environment

Use a separate environment; these commands use Python 3.13. Do not reuse the
older `.venv` Python 3.9 for this lesson set.

```powershell
py -3.13 -m venv .venv-roadmap
.\.venv-roadmap\Scripts\python.exe -m pip install -r requirements.txt
.\.venv-roadmap\Scripts\python.exe D71/train_model.py
.\.venv-roadmap\Scripts\python.exe D77/day77_tests.py --dry-run
.\.venv-roadmap\Scripts\python.exe -m pytest D77/day77_tests.py -v
.\.venv-roadmap\Scripts\python.exe -m streamlit run D76/capstone/app.py
```

For a lean app-only environment, install `D76/capstone/requirements.txt` instead
of the full lesson requirements. Start the app from the repository root so
Streamlit finds root `.streamlit/secrets.toml`. The feature contract, imputation
and estimator are saved together; rebuild an old joblib file after dependency
changes. Optional EO rasters need the full environment only when regenerating.

## 3. Configure secrets

Copy `.streamlit/secrets.example.toml` to `.streamlit/secrets.toml` and populate
`NASA_API_KEY` locally, or set an environment variable. No key is necessary
for the offline demonstration. Do not paste keys into code, screenshots, logs,
notebook outputs or public repository settings. `.env.example` documents the
variable name; no automatic dotenv loading is used.

```powershell
Copy-Item .streamlit/secrets.example.toml .streamlit/secrets.toml
# Edit the local secrets.toml privately, then restart Streamlit.
```

The app first reads `st.secrets`, then the process environment. API errors,
invalid JSON, missing fields, throttling or a missing key produce a clearly
labeled generated star-field example. Failure messages never include request
URLs because those URLs can contain credentials.

## 4. Review and publish source manually

Run `python scripts/verify_roadmap.py` in the full environment. Review its
report, PDFs, slides and notebooks before committing. Suggested Git commands
are in `D79/day79_links.md`; no commit, push or deployment is automated by this task.

## 5. Create the hosted application

Following the [official deployment guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app):

1. Sign in to Streamlit Community Cloud with the GitHub account holding the repository.
2. Select the repository and the reviewed branch. Set entry point to `D76/capstone/app.py`.
3. Select Python 3.13 if available in the platform's current advanced settings;
   otherwise select a supported Python version and rerun tests there before claiming compatibility.
4. Confirm that the adjacent app requirements are selected; inspect build logs.
   Avoid multiple competing dependency manifests in a separate deployment repository.
5. Put your NASA key into the hosting platform's secrets settings, using the same
   TOML field as the local example. Do not upload local `secrets.toml` to GitHub.
6. Deploy only after reviewing the source. Wait for success, then manually exercise
   every module, including offline mode, missing-key behavior and invalid CSV handling.
7. Record the actual URL, date, Python version and screenshots in Day 79. A successful
   local run or CI test alone does not establish that deployment happened.

If deploying a separate small repository, copy the shared package and data with
the same directory relationships and select a single applicable requirements file.
Do not copy the large Open MCT checkout, environments, raw keys or model binaries.

## Troubleshooting

| Failure | Resolution |
|---|---|
| Module not found | Check repository layout, correct interpreter and selected dependency file |
| App cannot find CSV | Commit `D46/psx_kse100.csv`; do not replace source-relative paths with local drive paths |
| Joblib version error | Regenerate the local model and restart Streamlit; never download an arbitrary model pickle |
| Missing secrets | Offline mode works; configure the key under hosting secrets and restart |
| API 401/429/timeout | Review key/rate limits privately; app falls back safely; do not retry in a tight loop |
| Missing EO map | Execute Day 70 and commit its small PNG/JSON outputs; raster binaries are optional |
| Memory/build limits | Use the runtime requirements; keep SHAP/XGBoost/notebook/document tools out of the app-only environment |
| Stale data/model | Clear Day 72 caches or restart; CSV cache lasts ten minutes, NASA metadata one hour |

## Independent practice and summary

1. Explain why a local secrets file must be excluded from source control and where its hosted replacement goes.
2. Build an app-only environment from the runtime requirements and record an actual startup result.

Deployment combines source, dependencies, configuration and a verified runtime.
Keep the deployment link a placeholder until you have observed the hosted app.
